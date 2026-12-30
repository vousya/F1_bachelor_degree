---
name: f1-debug
description: Investigate failing tests, incorrect numerical results, exceptions, intermittent behavior or performance regressions. Skip speculative optimization and unrelated cleanup.
---

# F1 Debug

Capture the expected behavior, actual result, relevant versions and smallest failing input. Reproduce safely when feasible. For intermittent failures record conditions and frequency. If data corruption is possible, stop affected operations and report the risk first.

Trace the failing value backward to its first divergence. Compare a working case. Form a falsifiable hypothesis and test one variable at a time. For telemetry, check session clock origin, units, ordering and missing samples before changing the reconstruction method.

If authorized, fix the smallest confirmed cause and add a failing regression case first when practical. Investigation-only requests stay read-only. Discuss contract, dependency, architecture, data or methodology changes first. Never mask symptoms with unexplained waits, retries, swallowed exceptions, weaker tolerances or skipped tests.

After one failed fix reconsider the hypothesis. After two, broaden the investigation. After three stop speculative edits, preserve owner work and present evidence and next probes. Remove temporary instrumentation you added.

Rerun the reproducer and relevant neighboring tests. Report cause, fix, verification and remaining uncertainty. If reproduction or verification failed, say exactly what remains unconfirmed.
