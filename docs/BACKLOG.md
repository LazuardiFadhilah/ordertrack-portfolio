# Backlog

Status per 2026-11-16. Fase 1 + Fase 2 + Fase 3 shipped: FE https://ordertrack-fe.vercel.app, BE https://ordertrack-be.vercel.app.

## Fase 3 QA Gate (Selesai 2026-11-16)

- **TASK-016 (Phase 3 E2E QA Gate):** `PASS` (Dokumentasi di `docs/QA-REPORT-005-phase3.md`).
  - BE Tests (`ordertrack-be`): 19/19 tests pass (`npm test`).
  - FE Build & Verification (`ordertrack-fe`): Dependencies (`sonner`) fixed, `npm run check` & `npm run build` pass.
  - E2E Flow Browser: Customer creation -> Quotation (Draft -> Sent -> Convert) -> Sales Order creation (`SO-2026-11-0001`) terverifikasi 100%.
  - Bukti 8 screenshot tersimpan di `docs/qa-evidence/phase3-*.png`.

## Bug hunt & Environment Setup (Selesai 2026-11-15)

- **Option A (Smoke Test Prod & Bug Hunt Autopilot):** `PASS` (Dokumentasi di `docs/QA-REPORT-004-prod-smoketest.md`).
  - Auth 6 role (`ADMIN`, `SALES`, `PURCHASING`, `GA`, `AR`, `AP`) 100% lulus login, cookie session (`HttpOnly; SameSite=Lax; Secure`), profile fetch `/api/auth/me`, dan logout.
  - Security guard 401 unauthenticated & 401 wrong password terverifikasi.
  - UI Mobile (375px) dan Desktop (1512px) terverifikasi rapi di browser engine.
- **Option B (Vercel Preview Env Setup):** `PASS`.
  - `API_SERVER_URL` ditambahkan ke FE Preview.
  - `MONGODB_URI`, `JWT_SECRET`, `AUTH_COOKIE_SECURE=true` ditambahkan ke BE Preview.

## Utang teknis yang sudah diselesaikan

- [x] Env Vercel Preview diisi (`API_SERVER_URL` di FE, `MONGODB_URI`/`JWT_SECRET` di BE).
- [x] `AGENTS.md` di repo FE dimasukkan ke `.gitignore`.
- [x] Swagger UI interaktif aktif di `https://ordertrack-be.vercel.app/api/docs`.

## Kerjaan fase berikutnya (Fase 3 & SPEC §11)

- **BE Documentation:** Buat Postman Collection (`ordertrack-be.postman_collection.json`) & OpenAPI/Swagger spec di repo BE untuk kemudahan testing endpoint.
- Fase 3: master customer/vendor + Quotation CRUD + convert ke SO.
- Fase 6: upload dokumen (butuh keputusan storage: Vercel Blob vs Cloudinary).
- Fase 9: notifikasi in-app + ActivityLog.
- Fase 11: cron reminder (butuh `CRON_SECRET` + perhatian limit free tier).
