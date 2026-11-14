# QA-REPORT TASK-009 — Phase 2 authentication

Hasil: **PASS**

Branch: `test/TASK-005-phase1-rerun` (QA worktree used because no dedicated TASK-009 QA worktree exists)
Date: `2026-11-14`
Scope: Cross-repository verification of assembled BE `/Users/lazuardifadhilah/Code/ordertrack-be/.worktrees/integration-auth` and FE `/Users/lazuardifadhilah/Code/ordertrack-fe/.worktrees/integration-auth`. QA only; no application code, configuration, or seed data was changed.

## Tested revisions

- BE branch: `integration/TASK-009-phase2-auth`, HEAD `48109143155d6fe5efaf8c329fac660d02b24bcd`.
  - Integrated auth commit: `3147f990900b5d2129169af78eba2b8f87fd4d6a`.
  - Integrated environment commit: `48109143155d6fe5efaf8c329fac660d02b24bcd`.
- FE branch: `integration/TASK-009-phase2-auth`, HEAD `6d95837262bbac560879d64d491a6333aa52555b`.
- The source SHAs supplied in the handoff were present in the source repositories: BE `9eaa40d`, `68627ef`; FE `d57bda9`. The assembled worktrees contain equivalent integrated commits with the SHAs above.
- Worktree status was clean before and after QA, except generated runtime artifacts were not tracked; the FE-generated `AGENTS.md` was removed from the FE worktree and application repositories remain untouched.

## Checklist acceptance criteria

### TASK-006 backend authentication

- [x] Login validates malformed input with `400` and standard error shape.
  - In-memory fixture HTTP request to `/api/auth/login` with malformed email and empty password returned `400`:
    `{"success":false,"message":"Invalid request","errors":[{"field":"email",...},{"field":"password",...}]}`.
- [x] Unknown email and wrong password return the same generic response.
  - Runnable fixture comparison returned `invalidCredentialsEqual: true`.
  - Both returned `401`, message `Invalid email or password`, and `errors: []`.
- [x] Valid login returns only the safe profile and sets an httpOnly cookie.
  - Fixture response returned `200` and only `id`, `name`, `email`, and `role` under `data.user`.
  - `Set-Cookie` attributes: `Path=/; HttpOnly; SameSite=Lax`.
- [x] `GET /api/auth/me` requires a valid cookie and returns the safe profile with one.
  - No cookie: `401`, `Authentication required`.
  - Valid fixture cookie: `200` with the safe profile only.
- [x] Logout clears the cookie and is safe without a session.
  - With and without a session: `200`, `{"success":true,"data":null}`.
  - Clearing cookie attributes: `Path=/; HttpOnly; SameSite=Lax; Max-Age=0`.
  - Reusing the cleared cookie produced `401` from `/api/auth/me`.
- [x] Role middleware is reusable and rejects a disallowed authenticated role.
  - In-memory SALES session sent to a route protected by `requireRole('ADMIN')` returned `403`, `{"success":false,"message":"Forbidden","errors":[]}`.
- [x] Seed covers all six roles and is not part of normal test/build commands.
  - `scripts/seed-users.js` maps exactly `USER_ROLES` (`SALES`, `PURCHASING`, `GA`, `AR`, `AP`, `ADMIN`).
  - `package.json` keeps it as a separate `seed:users` script; QA did not execute it.
- [x] Server checks and tests pass.
  - `npm run check`: exit `0`.
  - `npm test`: `11` tests, `11` pass, `0` fail.
  - `npm audit --omit=dev`: `found 0 vulnerabilities`.
  - `git diff --check`: exit `0`, no output.
- [x] No secrets are returned or committed.
  - Fixture responses and FE rewrite responses contained no `passwordHash`, token, or JWT value in JSON.
  - Tracked-file scan found no tracked `.env`/`.env.local`, MongoDB URI, or private-key pattern.

### TASK-007 frontend authentication

- [x] `/login` renders an accessible form with labels, password masking, and keyboard focus.
  - Real browser at desktop and `375x812` showed labels `Email address` and `Password`, input types `email` and `password`, and a `Sign in` button.
  - At `375px`, input and button computed minimum height was `44px`.
  - Tab sequence focused `INPUT#email`, then `INPUT#password`.
- [x] Empty and malformed fields are handled before submission.
  - Real browser empty submit showed `Review the highlighted fields before signing in.` and field errors for both inputs.
  - `aria-invalid="true"` and `aria-describedby` pointed to both field errors.
- [x] Login sends the contract payload with credentials and same-origin path.
  - FE source test: `6` tests, `6` pass; exact path `/api/auth/login`, `POST`, JSON payload, and `credentials: 'include'` verified.
  - Production FE browser submitted through same-origin `/api/auth/login` with the real Express fixture API behind the Next rewrite.
- [x] Invalid credentials show a generic message without account enumeration.
  - Real browser unknown-account flow showed `Unable to sign in. Check your email and password and try again.`.
  - Direct request through FE rewrite returned backend `401` generic response.
- [x] Successful login reaches the protected shell and exposes only safe profile fields.
  - Real browser against production FE + real Express fixture reached `/` and displayed `QA Dummy Sales` and `SALES · qa-sales@example.test`.
  - No password or token appeared in the DOM; `document.cookie` was empty because the session cookie was httpOnly.
- [x] Unauthenticated protected-shell access redirects to `/login`.
  - After logout, navigation to `/` redirected to `http://localhost:4321/login` and rendered the login form.
- [x] Logout calls the contracted endpoint and returns to `/login`.
  - Real browser sign-out returned to `/login`; direct FE rewrite request returned `200`, `data: null`, and `Max-Age=0` cookie.
- [x] Desktop and `375px` mobile states have no horizontal overflow or inaccessible controls.
  - Desktop `1440x900`: `scrollWidth=1425`, `clientWidth=1425`, no overflow, sign-out control present.
  - Mobile `375x812`: `scrollWidth=375`, `clientWidth=375`, no overflow; login and protected shell controls were present and usable.
- [x] FE checks, tests, and build pass.
  - `npm run check`: exit `0`.
  - `npm test`: `6` tests, `6` pass, `0` fail.
  - `npm run build`: exit `0`; routes `/`, `/_not-found`, and `/login` generated.
  - `npm audit --omit=dev`: `found 0 vulnerabilities`.
  - `git diff --check`: exit `0`, no output.
- [x] Required screenshot evidence for login, error, protected, and logout states.
  - Fresh browser session captured and saved four PNG artifacts under `docs/qa-evidence/`:
    - `auth-login.png`
    - `auth-error.png`
    - `auth-protected.png`
    - `auth-logout.png`
  - PNG files are valid `756x413` images and were visually inspected. The login artifact shows the OrderTrack sign-in page; the error artifact shows the generic authentication error; the protected artifact shows the authenticated shell, safe profile, and sign-out control; the logout artifact shows the returned sign-in page.
  - Browser DOM/state evidence also passed for all four flows at desktop and mobile widths.

### TASK-008 environment baseline

- [x] Auth runtime variables are documented in both server templates/docs.
  - Server `.env.example` includes `JWT_SECRET`, `JWT_EXPIRES_IN`, `AUTH_COOKIE_NAME`, and `AUTH_COOKIE_SECURE`.
  - `docs/ENV.md` documents all four and production guidance.
- [x] Production guidance requires a non-placeholder JWT secret and secure cookies.
  - `docs/ENV.md` explicitly requires a long random non-placeholder `JWT_SECRET` and `AUTH_COOKIE_SECURE` enabled for production HTTPS.
  - Fixture probe with secure settings returned `Secure; HttpOnly; SameSite=Lax` on login and logout cookies.
- [x] No credential, URI, token, or password is committed.
  - Tracked-file scan in both integration worktrees: no tracked local env files and no MongoDB URI/private-key patterns.
  - Templates contain names only and blank values.
- [x] `git diff --check` and documented secret scan pass.
  - Server documented config/secret scan: `config/secret scan: PASS`.
  - Additional scan in both worktrees found no tracked local env file or credential-bearing pattern.
  - Both integration worktrees: `git diff --check` exit `0`.

## Real cross-repo integration evidence

The FE was run from its assembled integration worktree with `API_SERVER_URL=http://127.0.0.1:4317`, and the BE was run from its assembled integration worktree with an in-memory user fixture. The production FE build manifest contained:

```json
{
  "source": "/api/:path*",
  "destination": "http://127.0.0.1:4317/api/:path*"
}
```

Requests sent to the FE origin were proxied to Express, evidenced by `x-powered-by: Express`:

- `GET http://127.0.0.1:4321/api/health` → `200`, `{"success":true,"data":{"service":"server","status":"ok"}}`.
- Invalid login through FE rewrite → `401`, generic `Invalid email or password`.
- Valid login through FE rewrite → `200`, safe profile, `HttpOnly; SameSite=Lax` cookie.
- `/api/auth/me` through FE rewrite with cookie → `200`, safe profile.
- Logout through FE rewrite → `200`, `data: null`, `Max-Age=0`.
- `/api/auth/me` after logout → `401`, `Authentication required`.
- Real browser login, protected shell, invalid-login message, logout, mobile layout, and desktop layout all passed without captured JavaScript errors (`window.__qa_errors: []`).

The first production-server probe was run while the fixture API was stopped and correctly returned `500`/`ECONNREFUSED`; the final cross-repo run started both services and passed. This is not an application finding.

## Findings

1. **Resolved — screenshot evidence retry.** The first browser session timed out during screenshot capture. A fresh browser session captured and visually verified the required login/error/protected/logout PNG artifacts; no application defect was reproduced.

## Files changed by QA

- `docs/QA-REPORT-003.md`

No application repository files were changed. The in-memory fixture harness was written under `/Users/lazuardifadhilah/.hermes/cache/scratch/` only and was not committed.

## Verdict and handoff

**PASS.** Authentication behavior, API contract, cookie flags, role middleware, same-origin FE/BE integration, responsive browser states, checks, tests, build, environment consistency, secret scan, scope, diff checks, and required screenshot artifacts all passed.
