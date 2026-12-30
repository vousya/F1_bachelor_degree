"""Validate the Git index or commit message. Requires Python 3.11+."""

import json
from pathlib import Path
import re
import subprocess
import sys
import tomllib

LIMIT = 5 * 1024 * 1024
SENSITIVE = re.compile(r"(?:\.env(?:\..+)?|.*\.(?:key|pem|p12|pfx)|id_(?:rsa|ed25519))$", re.I)
SECRET = re.compile(
    rb"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----"
    rb"|(?:gh[pousr]_|github_pat_)[A-Za-z0-9_]{30,}"
    rb"|(?:AKIA|ASIA)[A-Z0-9]{16}"
    rb"|sk-(?:proj-)?[a-zA-Z0-9_-]{32,}"
    rb"|(?i:postgres(?:ql)?://[^/\s:@]+:[^/\s@]+@)"
)


def git(*args):
    return subprocess.check_output(["git", *args])


def check_blob(oid, name):
    if SENSITIVE.fullmatch(name):
        if not (name.startswith(".env.") and name.endswith(".example")):
            return "sensitive filename"
    if int(git("cat-file", "-s", oid)) > LIMIT:
        return "over 5 MiB, keep large data outside Git"
    data = git("cat-file", "blob", oid)
    if SECRET.search(data):
        return "possible credential, remove it and check exposure"
    try:
        if name.endswith(".json"):
            json.loads(data)
        elif name.endswith(".toml"):
            tomllib.loads(data.decode("utf-8"))
        elif name.endswith((".yaml", ".yml")):
            try:
                import yaml
            except ImportError:
                return "PyYAML is required to check staged YAML"
            try:
                # Parse the stream without constructing objects or resolving custom tags.
                for _ in yaml.parse(data, Loader=yaml.SafeLoader):
                    pass
            except yaml.YAMLError:
                return "invalid YAML syntax"
    except ValueError:
        return "invalid encoding or syntax"
    return None


def check_index():
    # Read object IDs directly to cover partial staging and paths with spaces.
    raw = git("diff", "--cached", "--raw", "--no-abbrev", "--no-renames",
              "--diff-filter=ACMT", "-z")
    fields = iter(raw.split(b"\0")[:-1])
    failed = False
    for metadata in fields:
        path = next(fields).decode("utf-8", "replace")
        mode, _, oid, _ = metadata.split()[1:]
        if mode == b"160000":  # gitlink
            continue
        issue = check_blob(oid.decode("ascii"), Path(path).name)
        if issue:
            print(f"{path!r}: {issue}", file=sys.stderr)
            failed = True
    # Git's conflict check can print staged lines, so suppress its output.
    result = subprocess.run(["git", "diff", "--cached", "--check"], stdout=subprocess.DEVNULL)
    if result.returncode:
        sys.exit("Check staged whitespace and conflict markers.")
    if failed:
        sys.exit(1)


def check_message(path):
    text = Path(path).read_text(encoding="utf-8")
    subject = text.partition("\n")[0]
    if subject.startswith(("Merge ", "Revert \"")):
        return
    if not re.fullmatch(r"[a-z][a-z0-9-]*(?:\([^()\r\n]+\))?!?: \S.*", subject):
        sys.exit("Use a Conventional Commit, e.g. fix(playback): align timestamps")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        check_message(sys.argv[1])
    else:
        check_index()
