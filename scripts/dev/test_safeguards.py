"""Run with python scripts/dev/test_safeguards.py. No remote network required."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[2]


class Safeguards(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name) / "test checkout"
        self.repo.mkdir()
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull,
                        GIT_ALLOW_PROTOCOL="file", CODEX_THREAD_ID="fixture")
        self.git("init", "-q", "-b", "feature")
        self.git("config", "user.name", "Test")
        self.git("config", "user.email", "test@example.invalid")
        shutil.copytree(ROOT / ".githooks", self.repo / ".githooks")
        for script in (self.repo / ".githooks").iterdir():
            script.chmod(0o755)
        self.git("config", "core.hooksPath", ".githooks")

    def git(self, *args, denied=None):
        run = subprocess.run(["git", *args], cwd=self.repo, env=self.env,
                             capture_output=True, text=True)
        if denied:
            self.assertNotEqual(run.returncode, 0)
            self.assertIn(denied, run.stderr)
        else:
            self.assertEqual(run.returncode, 0, run.stderr)
        return run

    def stage(self, name, data):
        (self.repo / name).write_bytes(data)
        self.git("add", "--", name)

    def test_staged_snapshot(self):
        sample = b"ghp_" + b"x" * 36
        self.stage("sample file", sample)
        (self.repo / "sample file").write_bytes(b"safe\n")
        failure = self.git("commit", "-m", "test: snapshot", denied="possible credential")
        self.assertNotIn(sample.decode(), failure.stderr + failure.stdout)
        self.git("add", "sample file")
        self.git("commit", "-m", "missing type", denied="Conventional Commit")
        self.git("commit", "-m", "test(repo): safe example")

    def test_content_checks(self):
        for name, data, error in [
            (".env", b"x", "sensitive filename"),
            ("file.dat", b"0" * (5 * 1024 * 1024 + 1), "5 MiB"),
            ("file.json", b"{", "invalid encoding or syntax"),
            ("file.toml", b"[", "invalid encoding or syntax"),
            ("file.yaml", b"list: [", "invalid YAML syntax"),
            ("file.txt", b"<<<<<<< example\n", "conflict markers"),
        ]:
            with self.subTest(name=name):
                self.stage(name, data)
                self.git("commit", "-m", "test: reject", denied=error)
                self.git("rm", "--cached", "--", name)
        self.stage(".env.example", b"PASSWORD=\n")
        self.git("commit", "-m", "docs: example")

    def test_main_and_remote_refs(self):
        self.git("commit", "--allow-empty", "-m", "test: initial")
        self.git("branch", "main", denied="Owner only")
        self.git("init", "--bare", "../remote.git")
        self.git("remote", "add", "origin", "../remote.git")
        self.git("push", "-u", "origin", "feature")
        self.git("push", "origin", "HEAD:refs/heads/main", denied="Owner only")
        self.env.pop("CODEX_THREAD_ID")
        self.git("switch", "-c", "main")
        self.git("push", "-u", "origin", "main")
        self.git("commit", "--allow-empty", "-m", "test: owner")
        self.env["CODEX_THREAD_ID"] = "fixture"
        self.git("commit", "--allow-empty", "-m", "test: agent", denied="Owner only")
        self.git("push", denied="Owner only")
        self.git("push", "origin", ":main", denied="Owner only")
        self.assertEqual(self.git("rev-parse", "origin/main").stdout,
                         self.git("rev-parse", "feature").stdout)

    def test_fast_forward(self):
        self.git("commit", "--allow-empty", "-m", "test: base")
        self.env.pop("CODEX_THREAD_ID")
        self.git("branch", "main")
        self.git("commit", "--allow-empty", "-m", "test: feature")
        self.git("switch", "main")
        before = self.git("rev-parse", "main").stdout
        self.env["CODEX_THREAD_ID"] = "fixture"
        self.git("merge", "--ff-only", "feature", denied="Owner only")
        self.assertEqual(self.git("rev-parse", "main").stdout, before)

    def test_codex_guard(self):
        shutil.copytree(ROOT / ".codex/hooks", self.repo / ".codex/hooks")
        hooks = json.loads((ROOT / ".codex/hooks.json").read_text())
        command = hooks["hooks"]["PreToolUse"][0]["hooks"][0]["command"]
        for tool, arg, deny in [
            ("Bash", "git status", False),
            ("Bash", "Get-Content .env.example", False),
            ("Bash", r"Get-Content '.\.env.local'", True),
            ("apply_patch", "*** Update File: ../F1_project/db/test.py", True),
            ("apply_patch", "*** Add File: docs/test.md\n+Use .env locally", False),
        ]:
            with self.subTest(arg=arg):
                payload = json.dumps({"tool_name": tool, "tool_input": {"command": arg}})
                out = subprocess.check_output(command, input=payload, shell=True, text=True,
                                              cwd=self.repo / ".codex", env=self.env)
                if deny:
                    self.assertEqual(json.loads(out)["hookSpecificOutput"]["permissionDecision"], "deny")
                else:
                    self.assertEqual(out, "")


if __name__ == "__main__":
    unittest.main()
