# TASK-016 — Phase 3 QA gate

Status: `BLOCKED` (waits for TASK-014 and TASK-015)
Role: QA
Repository: `/Users/lazuardifadhilah/Code/portofolio` (evidence), plus both code repos
Branch: `test/TASK-016-phase3-qa`

## Scope

Verify the assembled Phase 3 integration branches end-to-end against the contract in `docs/API.md`. Run only after the PM assembles integration branches; do not run in parallel with developers.

## Checks

1. **Contract conformance** — every Phase 3 path/method in `docs/API.md` exists with the documented status codes and response shapes.
2. **Authz matrix** — for each of the six roles: which reads/writes succeed (`2xx`) and which are refused (`403`/`401`). Table in the report, one row per role × endpoint group.
3. **SALES scoping** — two SALES users cannot see or mutate each other's quotations/SOs; ADMIN sees all.
4. **Validation** — bad NPWP (14/17 digits, letters), empty items, qty 0, negative price, unknown `customerId`, oversized `limit` → `400` with field errors.
5. **State machine** — send/lose/convert from invalid states → `409`; convert twice → one SO only.
6. **Numbering** — sequential unique `QTN-`/`SO-` numbers per month under repeated creates.
7. **UI flow** — real browser against the FE dev server wired to the real BE: create customer → create quotation → send → convert → see SO detail. Desktop and mobile.
8. **Evidence** — screenshots per state, HTTP transcript, `npm test` output from both repos.

## Verdict

Report format per `references/qa-verification.md`: PASS/FAIL per check, with the exact command or screenshot backing each line. A behavior-only PASS with missing evidence is a FAIL.
