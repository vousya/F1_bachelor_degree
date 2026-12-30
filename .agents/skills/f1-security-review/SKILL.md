---
name: f1-security-review
description: Only for an explicit defensive security review or approved checkpoint. Assess applicable protections and deployment readiness read-only. Skip automatic full audits.
---

# F1 Security Review

Confirm the review scope and deployment assumptions. Trace untrusted inputs, privileged operations, sensitive data and trust boundaries. Distinguish public playback access from protected preparation and publication operations.

Inspect relevant code, configuration, manifests and infrastructure definitions. Check authorization, validation, query parameterization, resource limits, browser rendering, logging, credential handling, dependency advisories, container permissions, CI and MCP access as applicable. Consult current authoritative defensive guidance for material security claims. Select controls proportionate to the actual exposure.

Remain read-only. Use only existing non-mutating defensive checks. Never retrieve secret values, disclose credentials, install scanners, change permissions, probe live services or execute untrusted code. Redact sensitive evidence. Stop and surface scope limitations when a check requires more access.

Order findings by severity from P0 critical through P1 high, P2 medium and P3 low. Separate confirmed control failures, plausible risks and optional hardening. For each cite the affected location, evidence, confidence, exposure conditions, impact, remediation and safe verification procedure.

End with remediation order, deployment blockers and material gaps. Avoid claiming security from an incomplete review. Stop without applying changes or delegating.
