# Backlog

Status per 2026-11-14 malam. Fase 1 + Fase 2 shipped: FE https://ordertrack-fe.vercel.app, BE https://ordertrack-be.vercel.app, 6 user seed di Atlas.

## Bug hunt (sesi berikutnya)

- Coba semua 6 role lewat UI production, catat yang aneh (fokus dulu di auth/redirect/logout).
- Cek perilaku sesi: cookie expiry (`JWT_EXPIRES_IN` default `1h`), request setelah token mati, logout di dua tab.
- Cek akses langsung ke BE (`/api/auth/me`) tanpa lewat rewrite FE.
- Cek render mobile production (375px), bukan cuma localhost.

## Utang teknis yang sudah diketahui

- `requireRole` belum dipakai route mana pun. Baru kepakai di fase 3 saat ada endpoint per-role.
- Env Vercel baru diisi untuk **Production**. Preview deployment akan gagal connect DB sampai env preview diisi.
- Belum ada CI (GitHub Actions). Gate masih dijalankan manual di mesin ini.
- `portofolio` tidak punya `.gitignore` untuk `.vercel` kalau nanti di-link.
- `AGENTS.md` di repo FE itu file yang di-generate `next dev`, sengaja tidak di-commit.

## Kerjaan fase berikutnya (SPEC §11)

- Fase 3: master customer/vendor + Quotation CRUD + convert ke SO.
- Fase 6: upload dokumen (butuh keputusan storage: Vercel Blob vs Cloudinary).
- Fase 9: notifikasi in-app + ActivityLog.
- Fase 11: cron reminder (butuh `CRON_SECRET` + perhatian limit free tier).
