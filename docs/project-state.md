# Project state

The repository contains the [product scope](requirements/playback.md), [approved environment design](architecture/ai-environment.md), root agent instructions and shared file conventions.

Start Codex from the trusted repository root so the [project configuration](../.codex/config.toml) loads with this checkout as the workspace. It requests workspace writes and routes escalation requests to the user. Network access, reasoning effort, plugins and global hooks follow the local environment. Check the active permissions when resuming an older session.

All eight [project skills](../.agents/skills/) are available from the repository root. Codex can select brainstorming, planning, debugging, research and review when relevant. For the three explicit-only workflows, invoke `$f1-challenge`, `$f1-explain` or `$f1-security-review` followed by the subject. Their descriptions are hidden from automatic selection.

The [local safeguards](development.md) require Git hook activation and Codex hook trust per checkout. They help prevent accidental changes while the owner retains control of main. CI, project MCP servers and the bootstrap script are pending.

The FastF1 importer and reconstruction experiments remain in the separate research project. No application code has been migrated. There is no runnable application or application test suite here yet.

Before migrating a component, review its dependencies and decide what to reuse, refactor, extract, redesign or retire. Preserve the original artifacts for comparison.
