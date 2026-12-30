# Local safeguards

## Activation

Open the trusted checkout in Codex CLI. Review the project [hook definition](../.codex/hooks.json) and [guard](../.codex/hooks/guard.py) before trusting the hook in the CLI. Project trust alone does not approve a hook. Restart from the repository root after config changes. Use `/hooks` to inspect status.

Git hooks need Git, Python 3.11 or later on PATH and PyYAML in that Python environment for staged YAML. Git for Windows supplies the shell. Inspect `git config --show-origin --get core.hooksPath` and the existing hooks before activation. If another hook set is active, stop and resolve the conflict with the owner.

Once approved, activate for this checkout with `git config --local core.hooksPath .githooks`. Verify with `git config --local --get core.hooksPath`. Git executes code from the current checkout, so review hook changes before switching to untrusted branches. No global setup is required.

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
