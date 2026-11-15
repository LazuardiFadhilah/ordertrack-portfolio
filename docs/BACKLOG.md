# Backlog

Status per 2026-11-15. Fase 1 + Fase 2 shipped: FE https://ordertrack-fe.vercel.app, BE https://ordertrack-be.vercel.app, 6 user seed di Atlas.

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

## Kerjaan fase berikutnya (Fase 3 & SPEC §11)

- Fase 3: master customer/vendor + Quotation CRUD + convert ke SO.
- Fase 6: upload dokumen (butuh keputusan storage: Vercel Blob vs Cloudinary).
- Fase 9: notifikasi in-app + ActivityLog.
- Fase 11: cron reminder (butuh `CRON_SECRET` + perhatian limit free tier).
