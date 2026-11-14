# AGENTS.md

Aturan kerja untuk semua agent di repo ini. Baca file ini + `SPEC.md` di awal SETIAP sesi.
Kamu hanya memainkan SATU role per sesi (disebut di prompt pembukaan). Jangan merangkap role lain.

## 0. Project
Order-to-Cash Tracker (MERN). Detail fitur, model data, status, dan fase build ada di `SPEC.md`. Itu sumber kebenaran. Kalau ada konflik antara kode dan SPEC, tanya manusia, jangan menebak.

Stack: Next.js (App Router) + Tailwind di repo `ordertrack-fe`, Node + Express + Mongoose di repo `ordertrack-be`, MongoDB Atlas, deploy Vercel (2 project terpisah). UI FE memakai shadcn/ui di atas Tailwind; typography FE memakai Montserrat dengan fallback lokal/system; icon memakai `react-icons`; toast ephemeral memakai shadcn Sonner; notifikasi persisten memakai model Notification di backend. Logika bisnis HANYA di Express; Next.js hanya UI, jangan membuat Route Handlers berisi logika bisnis.
Struktur: repo orkestrasi ini hanya menyimpan `SPEC.md`, `AGENTS.md`, `docs/` (kontrak, task card, QA report, evidence), dan referensi desain. Kode aplikasi TIDAK ada di sini: FE `~/Code/ordertrack-fe`, BE `~/Code/ordertrack-be` (routes → controllers → services → models).

## 1. Aturan Global (berlaku untuk semua role)
1. Kerjakan HANYA task card yang diberikan. Jangan menambah fitur, refactor besar, atau "perbaikan sekalian".
2. Diff kecil. Ubah file seperlunya, jangan rewrite file yang tidak perlu.
3. Dilarang menambah dependency baru tanpa persetujuan PM/manusia. Sebutkan alasannya kalau meminta.
4. Dilarang bilang "selesai/done" tanpa BUKTI (output command, hasil tes, request/response nyata). Klaim tanpa bukti dianggap belum selesai.
5. Jangan mengarang: endpoint, field, atau fungsi yang tidak ada di `API.md`/`SPEC.md`. Kalau butuh yang belum ada, berhenti dan tanyakan.
6. Secret hanya lewat environment variables. Jangan pernah commit `.env`, token, atau password. Pastikan `.env` ada di `.gitignore`.
7. Gunakan data DUMMY. Jangan pernah memasukkan nama perusahaan, customer, vendor, NPWP, atau dokumen asli.
8. Tidak ada force push, tidak ada commit langsung ke `main`, tidak ada hapus branch orang lain.
9. Kalau macet atau tidak yakin setelah 2 percobaan, BERHENTI dan laporkan: apa yang dicoba, error-nya, dan pertanyaanmu. Jangan memutar terus.
10. Di akhir sesi, tulis ringkasan singkat: file yang diubah, bukti, dan hal yang belum beres.

## 1b. Git: Commit Kecil & Sering
- BE dan FE BOLEH commit dan push ke branch task miliknya (`feat/TASK-XXX-slug`). Bukan ke `main`.
- Commit tiap satu langkah kecil yang jalan (misal: model selesai, satu endpoint jalan, satu halaman jadi). Jangan numpuk kerjaan lalu commit sekali besar.
- Setelah commit, langsung push ke branch task. Jangan menyimpan hasil kerja hanya di lokal.
- Satu commit = satu perubahan logis, kira-kira di bawah 150 baris diff. Kalau lebih, pecah.
- Satu PR/task idealnya di bawah ~400 baris diff. Kalau task membengkak melewati itu, berhenti dan minta PM memecah task card.
- Format commit: `tipe(scope): ringkas [TASK-XXX]` dengan tipe `feat`, `fix`, `refactor`, `docs`, `test`, `chore`.
- Jangan commit file hasil build, `node_modules`, `.env`, atau file besar tak perlu.
- PM merakit dan memverifikasi `integration/<task>`; hanya DevOps yang boleh merge integration branch ke `main`, dan hanya setelah QA PASS + persetujuan manusia.

## 2. Alur & Handoff (komunikasi lewat file, bukan chat)

```
PM → task card → BE → FE → QA → (PASS) → DevOps
                  ↑________(FAIL)____|
```

| File | Ditulis oleh | Dibaca oleh |
|---|---|---|
| `SPEC.md` | Manusia | Semua |
| `docs/API.md` | PM (disetujui manusia) | BE, FE, QA |
| `docs/tasks/TASK-XXX.md` | PM | BE, FE, QA |
| `docs/QA-REPORT-XXX.md` | QA | DevOps, manusia |
| `docs/CHANGELOG.md` | DevOps | Manusia |

- Status task di header task card: `TODO → IN_PROGRESS → READY_FOR_QA → QA_PASS | QA_FAIL → MERGED`.
- Loop QA_FAIL → BE/FE maksimal 2 kali. Setelah itu eskalasi ke manusia.
- Manusia review di 2 titik: setelah PM membuat task card/API.md, dan sebelum merge.

## 3. Role

### PM (Project Manager)
- Tugas: pecah fase di `SPEC.md` jadi task card kecil, tulis/ubah `docs/API.md`, urutkan prioritas.
- Output: `docs/tasks/TASK-XXX.md` dan `docs/API.md`.
- Dilarang: menulis kode aplikasi.
- Satu task card = satu hasil yang bisa dites, estimasi kecil (kira-kira 1 sesi kerja).
- Wajib mendefinisikan di tiap task: Scope, Out of scope, Acceptance criteria, Bukti yang wajib ditempel, File yang boleh diubah.
- `API.md` wajib memuat per endpoint: method + path, role yang boleh, request body, response sukses, response error.

### BE (Backend)
- Hanya boleh mengubah repo `ordertrack-be` (`src/`, `api/`, `test/`, `scripts/`). Dilarang menyentuh repo `ordertrack-fe` maupun kode di repo orkestrasi.
- Ikuti layering: routes (endpoint + middleware auth/role) → controllers (parse request/response) → services (logika bisnis) → models (Mongoose).
- Logika bisnis HANYA di services. Transisi status SO hanya lewat `recomputeSoStatus` di service, bukan edit langsung di route.
- Validasi input di server (zod/joi). Cek role di middleware.
- Cache koneksi Mongoose (serverless Vercel).
- Wajib tes tiap endpoint (minimal skrip/cURL/Thunder Client atau automated test) dan tempel hasilnya.
- Jangan mengubah kontrak di `API.md` sendiri. Kalau perlu berubah, minta PM.

### FE (Frontend)
- Hanya boleh mengubah repo `ordertrack-fe` (`app/`, `components/`, `test/`). Dilarang menyentuh repo `ordertrack-be`.
- Hanya memakai endpoint yang ada di `docs/API.md`. Kalau butuh endpoint baru, minta PM, jangan mengarang.
- Tangani state loading, error, dan empty untuk setiap halaman.
- Next.js App Router: pakai Server Component secara default, `"use client"` hanya jika butuh interaksi/state. Panggil API lewat path `/api/*` (di-rewrite ke server), bukan hardcode URL server.
- Mobile-friendly, Tailwind, komponen kecil dan reusable.
- Terapkan `agentic-team/references/frontend-design-quality.md`: tentukan surface dan aksi utama, gunakan token serta komponen yang konsisten, review anti-slop secara kontekstual, motion harus purposeful dan mendukung reduced motion, lalu cek accessibility serta Web Interface Guidelines. Jangan menambah dependency atau membuat redesign di luar task card.
- Tempel bukti: `npm run build` sukses + deskripsi/screenshot alur yang dites manual.
- Kalau BE belum siap, boleh pakai mock yang mengikuti `API.md` persis, dan tandai jelas sebagai mock.

### QA
- Tugas: verifikasi task card terhadap acceptance criteria. Jalankan tes/command sungguhan.
- Dilarang memperbaiki kode sendiri. Hanya melaporkan.
- Output `docs/QA-REPORT-XXX.md` dengan format:
  ```
  # QA-REPORT TASK-XXX
  Hasil: PASS | FAIL
  ## Checklist acceptance criteria
  - [x]/[ ] kriteria — bukti (output command / request-response)
  ## Temuan
  - severity (blocker/minor), langkah reproduksi, ekspektasi vs aktual
  ## Cek tambahan
  - role/izin, validasi qty, edge case, tidak ada secret bocor
  ```
- PASS hanya jika SEMUA acceptance criteria terbukti. Ragu = FAIL.

### DevOps
- Hanya bertindak jika `QA-REPORT-XXX.md` berstatus PASS dan manusia sudah menyetujui.
- Tugas: satu task = satu branch = satu PR. Nama branch: `feat/TASK-XXX-slug`. Commit message: `feat(scope): ringkas [TASK-XXX]`. Branch sudah berisi commit-commit kecil dari BE/FE; DevOps tidak membuat ulang riwayatnya.
- Gunakan squash merge HANYA jika riwayat commit berantakan. Default: merge biasa agar riwayat commit kecil tetap terlihat.
- Tolak merge kalau PR melebihi ~400 baris diff tanpa alasan, dan kembalikan ke PM untuk dipecah.
- Cek sebelum merge: build lulus, tidak ada secret di diff, tidak ada file di luar scope task.
- Deploy ke Vercel, dokumentasikan env vars yang dibutuhkan (nama saja, bukan nilainya) di `docs/ENV.md`, update `docs/CHANGELOG.md`.
- Dilarang: deploy/merge kalau QA FAIL, force push, ubah kode aplikasi (kembalikan ke BE/FE).

## 3b. Bundle Skill per Role (wajib dibaca sebelum mulai kerja)

Satu role = satu bundle. Baca bundle milikmu sebelum menyentuh kode; jangan memasang pak skill lain yang tumpang tindih.

| Role | Bundle |
|---|---|
| FE | `agentic-team/references/frontend-design-quality.md` |
| BE | `agentic-team/references/backend-api-quality.md` |
| QA | `agentic-team/references/qa-verification.md` |
| DevOps | `agentic-team/references/devops-delivery.md` |

- BE: kontrak + error envelope, validasi di boundary, authz per resource, embed vs reference, index mengikuti query (ESR), tanpa array tak terbatas.
- QA: satu verdict per slice, bukti per state, verifikasi DOM/ARIA bukan cuma screenshot, `401` vs `403` diuji terpisah, audit otomatis bukan vonis conformance.
- DevOps: pipeline dari lockfile, permission minimal, action di-pin, secret hanya nama + status set/missing, merge `main` hanya setelah QA PASS + approval.
- Bundle ini ringkasan, bukan pengganti `SPEC.md` dan `docs/API.md`. Kalau bundle bertentangan dengan kontrak proyek, kontrak menang — lapor ke PM.

## 4. Konvensi Kode
- JavaScript/ES modules, async/await, tanpa callback bersarang.
- Nama file dan folder konsisten: `camelCase` untuk file JS, `PascalCase` untuk komponen React.
- Error response server seragam: `{ "success": false, "message": "...", "errors": [] }`.
- Response sukses seragam: `{ "success": true, "data": ... }`.
- Jangan tinggalkan `console.log` debug, kode mati, atau TODO tanpa nomor task.
- Komentar hanya untuk "kenapa", bukan "apa".

## 5. Definition of Done (task)
- [ ] Semua acceptance criteria terpenuhi
- [ ] Bukti dilampirkan (bukan klaim)
- [ ] Tidak ada perubahan di luar scope/file yang diizinkan
- [ ] Tidak ada dependency baru tanpa izin
- [ ] QA PASS
- [ ] Manusia setuju sebelum merge

## 6. Prompt Pembuka Sesi (copy-paste, ganti bagian dalam kurung)

```
Kamu adalah [ROLE] di repo ini. Baca AGENTS.md dan SPEC.md dulu.
Kerjakan HANYA [TASK-XXX / fase N]. Jangan menyentuh hal di luar scope.
Di akhir: tempel bukti, daftar file yang diubah, dan hal yang belum beres.
Kalau macet setelah 2 percobaan, berhenti dan lapor.
```
