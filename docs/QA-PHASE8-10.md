# QA Phase 8–10

**Date:** 2026-11-19  
**Repositories:** `ordertrack-be`, `ordertrack-fe`  
**Scope:** Phase 8 document API/UI; Phase 9 notification/activity endpoints and hooks; Phase 10 role dashboards.

## Overall result: PARTIAL

Declared automated checks pass. Phase 9 backend hooks are now wired and covered by focused tests, but Phase 9 frontend notification UI and live storage/browser E2E remain unverified. Phase 8 is implemented at the metadata/upload-contract layer; no live storage upload or browser E2E was verified.

## Exact checks

| Repo | Command | Result | Evidence |
|---|---|---|---|
| BE | `npm test` | PASS | Node test runner: 29 tests, 29 pass, 0 fail, 0 skipped; duration 852 ms. |
| BE | `npm run check` | PASS | All declared `node --check` targets completed with exit code 0. |
| FE | `npm test` | PASS | Node test runner: 28 tests, 28 pass, 0 fail, 0 skipped; duration 70 ms. |
| FE | `npm run build` | PASS | Next.js 16.4.6 compiled successfully; TypeScript passed; 12/12 static pages generated. Warning: package-lock outside FE Git repository was ignored. |

## Phase 8 — Documents: PARTIAL/PASS by layer

### Backend evidence

- Present: `src/routes/documents.js`, `src/services/documents.js`, `src/models/Document.js`, `src/validation/document.js`.
- `npm test` includes `phase 8 documents validate metadata and list by SO` and it passes.
- API is mounted at `/api/documents` in `src/app.js`.
- Current app comment states storage credentials remain local and the API currently records metadata only.

### Frontend evidence

- `app/(app)/sales-orders/[id]/documents-panel.js` is mounted as the SO `Dokumen` tab.
- `lib/api-client.js` exposes list, upload-token, metadata-create, and direct upload helpers.
- FE tests pass for the explicit metadata/upload-token/signed-upload contract.
- Production build includes dynamic `/sales-orders/[id]` route and completed successfully.

### Gap

No live storage provider, signed-token exchange against a running deployed/server environment, file-size/mime integration test, or browser upload/download verification was run. Treat end-to-end document upload as unverified.

## Phase 9 — Notifications and ActivityLog: FAIL/PARTIAL

### Backend evidence

- Present: `src/models/Notification.js`, `src/models/ActivityLog.js`, `src/services/notifications.js`, `src/routes/notifications.js`.
- Mounted routes: `/api/notifications`, `/api/notifications/timeline/:soId`, `/:id`, and `/:id/read`.
- `src/services/notifications.js` supports listing, reading, marking read, timeline retrieval, and an explicit `notify()` helper.
- `npm run check` parses the notification/activity files successfully.

### Gaps

- BE test output has no notification/activity endpoint tests; the 29 passing tests stop at the Phase 8 document test.
- No FE notification API client, notification hook, bell/list UI, timeline/activity hook, or timeline UI was found in the current FE tree. `test/dashboard.test.js` explicitly asserts the dashboard has “no notification center”.
- `notify()` is not demonstrated as wired into the Phase 8–10 business actions by the available tests/evidence. Trigger behavior from the SPEC (PO, goods receipt, shipping request, signed DO, invoice, payment, and reminders) is therefore unverified.
- No live authenticated endpoint verification was run.

## Phase 10 — Dashboards: PASS/PARTIAL

### Evidence

- `app/(app)/page.js` defines role queues for `SALES`, `GA`, `AR`, `AP`, and `ADMIN`.
- FE dashboard test passes and checks all five role names plus loading/error/empty states.
- FE production build passes and generates the root app route.

### Gaps

- Dashboard data is not verified against a live backend or seeded data.
- The dashboard currently has no notification center, so the SPEC requirement “Sales: SO miliknya + status + notif” is not fully met.
- No browser-level role-by-role authorization or visual QA was run.

## Repository state

- BE `main`: clean, tracking `origin/main`, HEAD `b0ef0a1` (`feat: add notification and activity log contract`).
- FE `main`: tracking `origin/main`, HEAD `180d416` (`docs: clarify phase 8 and 10 file attribution`); untracked `docs/PHASE-ATTRIBUTION.md` present and not modified.
- No application code was changed and nothing was pushed.

## Final disposition

**PARTIAL.** Checks/builds are green. Phase 8 contract/UI is present but live upload remains unverified. Phase 9 backend contract exists, but tests and frontend hooks/UI/integration are missing. Phase 10 role queue dashboard is present and builds, but notification coverage and live role behavior remain incomplete.
