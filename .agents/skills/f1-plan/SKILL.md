---
name: f1-plan
description: Plan approved features, migrations or changes spanning components. Use after authorization to plan or on a direct planning request. Skip isolated routine fixes.
---

# F1 Plan

Check scope, previous approvals and the current implementation. Identify prerequisites, affected interfaces, unknowns and significant exclusions. If a foundational choice is unresolved, expose it as a blocker and ask for the decision before committing to a direction.

Order work by dependencies. Prefer small units the owner can review and verify independently. For each unit, describe the behavior delivered, affected files or components, acceptance criteria and the smallest checks that give useful evidence. Explain rollback, migration safety, baseline measurements or costs only when material. Avoid speculative scaffolding, time estimates and prewriting implementations.

Keep the plan in chat unless explicitly requested or substantial work spans sessions. Use an existing plan when one already covers the task. Present the plan and wait for approval. A planning request alone never authorizes edits to the implementation.

During authorized execution, complete one agreed unit, verify and self-review it, then stop for owner review. Adapt local details as needed. Pause before changing public contracts, architecture, dependencies, scope or research assumptions. A larger review unit requires explicit owner agreement.
