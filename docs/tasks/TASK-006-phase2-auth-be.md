# TASK-006 — Phase 2 backend authentication

Status: `READY_FOR_QA`
Role: BE
Repository: `/Users/lazuardifadhilah/Code/ordertrack-be`
Branch: `feat/TASK-006-auth-be`
Worktree: `/Users/lazuardifadhilah/Code/ordertrack-be/.worktrees/auth-be`

## Scope

Implement the server-side authentication contract in `docs/API.md` and the reusable role middleware required by later domain phases.

- Add the `User` Mongoose model with `name`, `email`, `passwordHash`, and fixed roles: `SALES`, `PURCHASING`, `GA`, `AR`, `AP`, `ADMIN`.
- Add request validation for login.
- Add password hashing/verification using the approved bcrypt stack.
- Add JWT signing/verification using server environment configuration.
- Set and clear a configured httpOnly authentication cookie.
- Implement `POST /api/auth/login`, `POST /api/auth/logout`, and `GET /api/auth/me` exactly as contracted.
- Add reusable `authenticateUser` and `requireRole(...roles)` middleware without adding domain routes.
- Add a dummy-user seed command for all six roles. Do not execute it against Atlas without PM/user approval.
- Add endpoint and middleware tests that do not require real credentials in the repository.

## Out of scope

- Customer, vendor, quotation, dashboard, or domain endpoints.
- Production deployment.
- Running the seed against the real Atlas database.
- Returning password hashes, JWTs, or secrets in JSON/logs.

## Allowed files

- `src/**`
- `test/**`
- `scripts/**`
- `package.json` and `package-lock.json` for dependencies/scripts required by this task
- `.env.example`
- `README.md` only for auth test instructions

Do not change the client or orchestration docs.

## Acceptance criteria

1. Login validates malformed input with `400` and the standard error shape.
2. Invalid credentials return the same generic `401` response whether the email is unknown or the password is wrong.
3. Valid login returns only the safe user profile and sets the configured httpOnly cookie.
4. `GET /api/auth/me` returns `401` without a valid cookie and the safe profile with one.
5. Logout clears the cookie and returns the contracted `200` response, including without an active session.
6. Role middleware is reusable and returns `403` for a disallowed authenticated role.
7. Seed covers all six roles with dummy data and is never run as part of normal test/build commands.
8. `npm run check` and `npm test` pass; tests include cookie and secret non-disclosure checks.
9. No `.env`, real URI, password, token, or credential is committed.

## Required evidence

- Changed-file list and commit SHA.
- `npm run check` output.
- `npm test` output.
- Runnable HTTP evidence for login, logout, me, invalid credentials, and protected middleware.
- Confirmation that the seed was not run against Atlas.
