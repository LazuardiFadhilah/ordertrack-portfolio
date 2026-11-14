# TASK-005 — Phase 1 verification

Status: `BLOCKED — waits for TASK-002, TASK-003, and TASK-004`
Owner: `QA`
Branch: `test/TASK-005-phase1-qa`
Allowed files: `/docs/QA-REPORT-001.md` and test evidence files only

## Scope

Verify the assembled phase 1 baseline against the task cards and `docs/API.md`. QA reports findings and does not repair application code.

## Acceptance criteria

- [ ] Server install/check command works from `/server`.
- [ ] `GET /api/health` returns the contracted response and unknown routes return the standard error shape.
- [ ] Client install/build command works from `/client`.
- [ ] Root client route renders at desktop and mobile widths without a console error that blocks use.
- [ ] Environment templates contain names only and the repository has no committed secret.
- [ ] `git diff --check` passes on the assembled result.

## Evidence required

Write `docs/QA-REPORT-001.md` with PASS or FAIL, command output, route response, responsive checks, findings, and reproduction steps for every failure.

## Handoff

PASS is a gate for DevOps/merge. FAIL returns the issue to the owning BE, FE, or DevOps task. After two fix loops, escalate to PM and human.
