---
name: f1-review
description: Review requested changes read-only, or self-review the current approved implementation unit before handoff. Avoid unrelated audits, style noise and delegation.
---

# F1 Review

Use the requested scope. Otherwise inspect staged and unstaged diffs plus relevant untracked files, including the initial commit case. For a branch review verify the comparison base. Ask if ambiguous. Read affected callers, contracts and tests before judging a change.

Check realistic failure paths, data integrity, scientific assumptions, API behavior, security, coupling, resource cost and performance where relevant. Look for missing or redundant tests. Focus on problems introduced or exposed by the change. Keep unrelated pre-existing concerns separate.

Explicit review is read-only. Run only checks safe for the scope. In lightweight self-review you may fix your own in-scope mistakes before handoff, then rerun checks and inspect the resulting diff. Never invoke a separate reviewer automatically.

Lead with findings sorted by severity. P0 covers critical exposure, data loss or fundamental incorrectness. P1 covers serious defects or regressions. P2 covers material reliability, design or performance issues. P3 covers minor actionable improvements. Cite file and line, triggering condition, evidence, impact and a concrete correction. Avoid arbitrary finding quotas.

End with checks performed, meaningful coverage gaps and readiness for owner review. If clean, say so briefly. Never merge or commit as part of review.
