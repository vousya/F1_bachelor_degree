# Project state

The repository contains the [product scope](requirements/playback.md), [approved environment design](architecture/ai-environment.md), root agent instructions and shared file conventions. The instructions currently rely on agent compliance. Project hooks, CI, custom skills, MCP servers and the bootstrap script are pending.

The FastF1 importer and reconstruction experiments remain in the separate research project. No application code has been migrated. There is no runnable application or application test suite here yet.

Before migrating a component, review its dependencies and decide what to reuse, refactor, extract, redesign or retire. Preserve the original artifacts for comparison.
