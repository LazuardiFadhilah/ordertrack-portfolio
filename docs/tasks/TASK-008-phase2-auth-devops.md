# TASK-008 — Phase 2 authentication environment baseline

Status: `READY_FOR_QA`
Role: DevOps
Repository: `/Users/lazuardifadhilah/Code/ordertrack-be`
Branch: `feat/TASK-008-auth-devops`
Worktree: created after BE dependency/config ownership is reconciled

## Scope

Document and validate the runtime configuration required by authentication without changing application logic.

- Ensure the server `.env.example` names the auth variables already reserved in `docs/ENV.md`: `JWT_SECRET`, `JWT_EXPIRES_IN`, `AUTH_COOKIE_NAME`, `AUTH_COOKIE_SECURE`, and existing server variables.
- Ensure local and Vercel configuration guidance distinguishes development from production cookie behavior.
- Add a precise configuration/secret scan check for the task.
- Update deployment/environment documentation with variable names only.

## Out of scope

- Real secret values.
- Production/Vercel changes.
- Atlas seed execution.
- Application code or dependency changes.

## Acceptance criteria

1. Every auth runtime variable used by the server appears in `.env.example` and `docs/ENV.md` with no values.
2. Production guidance requires a non-placeholder JWT secret and secure cookies.
3. No credential, URI, token, or password is committed.
4. `git diff --check` and the documented secret scan pass.

## Required evidence

- Changed-file list and commit SHA.
- `git diff --check` output.
- Secret/config scan output.
