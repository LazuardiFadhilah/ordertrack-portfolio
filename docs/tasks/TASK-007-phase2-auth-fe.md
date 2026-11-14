# TASK-007 — Phase 2 frontend authentication

Status: `READY_FOR_QA`
Role: FE
Repository: `/Users/lazuardifadhilah/Code/ordertrack-fe`
Branch: `feat/TASK-007-auth-fe`
Worktree: `/Users/lazuardifadhilah/Code/ordertrack-fe/.worktrees/auth-fe`

## Scope

Implement the user-facing login flow against the approved auth API contract.

- Add a `/login` page matching the existing OrderTrack visual language.
- Submit email/password to `/api/auth/login` with same-origin cookie behavior.
- Show loading, validation, generic authentication error, and success states.
- Add a protected application shell check using the approved cookie/session flow. Do not implement business-role pages yet.
- Add logout UI/action and a session-aware placeholder for the current user.
- Keep server-side business logic in Express; do not add Next.js Route Handlers for auth.
- Use dummy test credentials only in documentation or test fixtures, never real credentials.

## Out of scope

- Dashboard domain data.
- Role-specific navigation beyond displaying the returned role.
- New API endpoints or changes to `docs/API.md`.
- Middleware bypasses or client-only authorization claims.

## Allowed files

- `app/**`
- `middleware.js` or `middleware.mjs` if needed for the protected shell
- `test/**`
- `README.md` only for local auth test instructions
- `next.config.mjs` only if the existing same-origin rewrite needs a minimal correction

Do not change the server or orchestration docs.

## Acceptance criteria

1. `/login` renders an accessible form with labels, keyboard focus, and password input masking.
2. Empty/invalid fields are handled before submission where appropriate.
3. Login sends the exact contract payload to `/api/auth/login` and includes credentials for cookie handling.
4. Loading state prevents duplicate submission; `400` and `401` responses show a useful generic message without exposing account existence.
5. Successful login reaches a protected shell and displays only the safe profile fields returned by the API.
6. Unauthenticated access to the protected shell redirects to `/login` without creating an authorization decision in the client.
7. Logout calls the contracted endpoint and returns the user to `/login`.
8. Responsive desktop/mobile checks show no horizontal overflow or inaccessible controls.
9. `npm run check`, `npm test`, and `npm run build` pass.

## Required evidence

- Changed-file list and commit SHA.
- Check, test, and build output.
- Desktop and mobile screenshots or equivalent browser evidence for login, error, protected, and logout states.
- Confirmation that no real credentials are present.
