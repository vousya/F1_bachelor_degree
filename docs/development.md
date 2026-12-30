# Local development

## Set up a Windows checkout

Open the repository root in PowerShell. Git, Python 3.11 or later and PyYAML are required for setup. Review the [setup script](../scripts/dev/setup.ps1) and [Git hooks](../.githooks/) before enabling them. With the owner's approval, run:

```powershell
.\scripts\dev\setup.ps1
```

For verification without configuration changes, run `.\scripts\dev\setup.ps1 -CheckOnly`. Both modes check tool availability, Python dependencies, the optional Context7 configuration, JSON syntax and hook files. Missing companion tools produce warnings. These local checks do not verify service connectivity, Docker availability beyond its CLI, or account access.

Setup enables the reviewed hooks through local Git configuration only when no competing hook configuration or existing hooks are detected. It never installs software, grants trust or changes your PowerShell execution policy. If a check fails, resolve the reported prerequisite or hook conflict before rerunning it.

## VS Code

Open the repository folder in VS Code. The [recommended extensions](../.vscode/extensions.json) support EditorConfig, PowerShell and Python. Choose a Python interpreter with PyYAML for the safeguard tests. [Workspace settings](../.vscode/settings.json) keep generated telemetry and caches out of search and file watching. Test Explorer discovers the existing unittest suite in `scripts/dev`. Extend discovery when the application gains its own tests.

## Tools and documentation

Run commands from the repository root. Use Git over SSH for repository operations, `rg` for search and `jq` for JSON. Use `rtk proxy` when a diff, diagnostic or numerical result must retain the original output.

For GitHub API operations, use `gh` from PATH or the official Windows executable at `.local/bin/gh.exe` in this checkout. The portable executable is ignored by Git and does not travel with clones. Verify downloads against the [official GitHub CLI release](https://github.com/cli/cli/releases). SSH access and GitHub CLI authorization are separate. When PR or issue access is needed, the owner can sign in from PowerShell using:

```powershell
.\.local\bin\gh.exe auth login --hostname github.com --git-protocol ssh --skip-ssh-key --web
```

The optional [Context7 server](https://context7.com/docs/clients/codex) is configured in [project settings](../.codex/config.toml). Launch Codex from this trusted checkout. Use `resolve-library-id` to select a library, then `query-docs` for a focused question. Send only public library names, versions and sanitized questions. Keep source code, logs, credentials and unpublished research out of hosted queries.

The initial lookup worked without a key. If the server is unavailable or rate-limited, use the library's official documentation. Verify version-sensitive behavior against the installed version.

## Safeguard activation

Open the trusted checkout in Codex CLI. Review the project [hook definition](../.codex/hooks.json) and [guard](../.codex/hooks/guard.py) before trusting the hook in the CLI. Project trust alone does not approve a hook. Restart from the repository root after config changes. Use `/hooks` to inspect status.

Git for Windows supplies the hook shell. Inspect `git config --show-origin --get core.hooksPath` to identify the active configuration. Git executes code from the current checkout, so review hook changes before switching to untrusted branches.

## What runs

| Control | Behavior and limits |
| --- | --- |
| [Local branch](../.githooks/reference-transaction) | With the Codex session marker present, Git rejects prepared updates to the local main ref, including fast-forward merges. A rejected transaction can leave working tree changes. Inspect status before continuing. |
| [Remote branch](../.githooks/pre-push) | Checks every actual destination ref, including implicit pushes and deletions. A destination of refs/heads/main stops the whole Codex push. |
| [Staged files](../.githooks/check.py) | For all users, check added or changed index blobs for sensitive filenames, selected credential patterns, a 5 MiB limit, JSON, TOML and YAML syntax. Git also checks added whitespace errors and conflict markers. No file contents appear in diagnostics. |
| Commit subject | Use a Conventional Commit such as `fix(playback): align session timestamps`. Standard merge and revert subjects are accepted. |
| Codex tool guard | Blocks common literal sensitive paths and patch targets under the original F1_project. It cannot interpret computed paths, all shell writes or external tools. |
| [Execution rules](../.codex/rules/safety.rules) | Request review for selected direct command prefixes involving destructive Git actions, installations, database deletion and cloud changes when Codex evaluates the rules. Wrappers, aliases and different flag orders can escape matching. |

Git identifies agent sessions by the presence of a nonempty `CODEX_THREAD_ID`. Use a separate ordinary terminal for owner actions. The marker is not authentication. Hooks cannot guarantee owner-only access with shared credentials, prevent API writes or replace server-side protection. A missing hook, untrusted configuration or hook error can leave operations unchecked.

Approval remains mandatory for destructive actions, persistent data changes, cloud operations, new dependencies and safeguards. Use restricted database and cloud identities when available. Keep the original research outside the writable workspace and credentials outside readable project paths. Pattern matching misses some credentials. If a check flags a file, inspect the staged version locally, remove sensitive values, assess exposure and stage only the corrected changes.

## Verification

Run `python scripts/dev/test_safeguards.py -v` from the root. It uses disposable repositories, a local bare remote and synthetic fixtures. It does not change this checkout's Git configuration. Test execution and real checkout activation are separate.
