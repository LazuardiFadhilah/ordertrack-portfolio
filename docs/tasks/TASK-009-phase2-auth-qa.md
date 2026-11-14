# TASK-009 — Phase 2 authentication QA

Status: `IN_PROGRESS`
Role: QA
Repository: assembled Phase 2 integration workspace
Branch: `test/TASK-009-phase2-auth`

## Scope

Verify TASK-006, TASK-007, and TASK-008 together after PM assembles the FE and BE changes. QA reports only and does not fix application code.

## Required checks

- Server syntax, tests, and runnable HTTP checks for login/logout/me.
- Cookie flags and absence of tokens/password hashes in response bodies/logs.
- Invalid input, invalid credentials, missing session, valid session, logout, and disallowed-role behavior.
- Client check/test/build.
- Browser desktop/mobile login, error, protected shell, and logout flow.
- Environment-template consistency and precise secret scan.
- `git diff --check` and changed-file scope.

## Verdict rule

PASS only when every acceptance criterion in TASK-006, TASK-007, and TASK-008 has evidence. Any uncertainty is FAIL. QA may report findings but must not modify application code.

## Required output

Write `docs/QA-REPORT-003.md` with PASS/FAIL, command output or request/response evidence, screenshots for user-facing flows, findings, and any unverified criterion.
