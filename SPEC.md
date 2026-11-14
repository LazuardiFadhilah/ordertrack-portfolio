# SPEC: Order-to-Cash Tracker (MERN)

Aplikasi tracking alur order dari quotation sampai pembayaran vendor, dengan satu sumber status bersama dan folder dokumen per Sales Order.
Semua data pakai DUMMY. Jangan pakai nama perusahaan/customer/vendor asli.

## 1. Masalah
- Sales tidak tahu barang sudah diterima GA, sudah dikirim, bahkan sudah ditagih.
- Dokumen (PO customer, DO ttd, tanda terima tukar faktur) tercecer.
- Penagihan bisa bertahap (DP / termin), pengiriman bisa parsial.

## 2. Stack
- Client: Next.js (App Router) + Tailwind. Deploy: Vercel (project terpisah, Root Directory `/client`).
- Server: Node + Express + Mongoose. Deploy: Vercel (project terpisah, Root Directory `/server`, serverless, entry `api/index.js`).
- Koneksi client-server: pakai `rewrites` di `next.config.js` (`/api/*` diteruskan ke URL server) supaya same-origin dan cookie httpOnly JWT tidak ribet soal CORS/SameSite. Next.js hanya sebagai frontend, TIDAK menulis logika bisnis di Route Handlers.
- Proteksi halaman per role: Next.js `middleware.js` (cek cookie) + cek role lagi di server (sumber kebenaran tetap di Express).
- DB: MongoDB Atlas free tier. Cache koneksi Mongoose (serverless).
- File storage: Vercel Blob ATAU Cloudinary. Upload langsung dari browser (signed/client upload) karena limit body function ~4.5MB.
- Auth: JWT (httpOnly cookie) + bcrypt.
- Cron: Vercel Cron untuk reminder status mandek (cek limit free tier).
- Email: di luar MVP. Auth pakai password manual (user dibuat lewat seed/admin). Kalau nanti butuh kirim email, pakai Resend.
- Skip: RabbitMQ/Kafka, payment gateway.

## 3. Role & Hak Akses
| Role | Bisa |
|---|---|
| SALES | Buat quotation, convert ke SO, input permohonan kirim, lihat SO miliknya |
| PURCHASING | Buat Vendor PO dari SO |
| GA | Input goods receipt, proses pengiriman, upload DO ttd |
| AR | Buat invoice (DP/termin/final), input tanda terima tukar faktur, catat pembayaran customer |
| AP | Catat pembayaran ke vendor |
| ADMIN | Kelola user, master customer/vendor, lihat semua |

Semua role bisa lihat timeline & dokumen SO yang relevan (read-only di luar wewenangnya).

## 4. Model Data (Mongoose)
- User: name, email, passwordHash, role
- Customer: name, address, contact, npwp (15/16 digit, validasi format), npwpName (nama sesuai NPWP), taxAddress (alamat sesuai NPWP). Dipakai AR buat bikin faktur pajak; tampilkan di form invoice dan tombol "copy data pajak".
- Vendor: name, contact
- Quotation: number, customerId, items[], status(DRAFT|SENT|CONVERTED|LOST), createdBy
- SalesOrder (INDUK): soNumber, customerPoNumber, customerId, quotationId, salesId, items[{sku, name, qtyOrdered, qtyReceived, qtyShipped, qtyInvoiced, unitPrice}], totalAmount, status, createdAt
- VendorPO: poNumber, soId, vendorId, items[{soItemIndex, qty}], status(ISSUED|PARTIAL_RECEIVED|RECEIVED)
- GoodsReceipt: soId, vendorPoId, items[{soItemIndex, qtyReceived}], receivedBy, receivedAt
- ShippingRequest: soId, items[{soItemIndex, qty}], requestedBy, status(REQUESTED|PROCESSED)
- DeliveryOrder: doNumber, soId, shippingRequestId, items[{soItemIndex, qty}], status(SHIPPED|SIGNED_RETURNED)
- Invoice: invoiceNumber, soId, type(DP|TERMIN|FINAL), amount, dueDate, status(ISSUED|RECEIPT_EXCHANGED|PARTIAL_PAID|PAID)
- CustomerPayment: invoiceId, amount, paidAt, reference, recordedBy
- VendorPayment: vendorPoId, amount, paidAt, reference, recordedBy
- Document: soId, refType(PO_CUSTOMER|VENDOR_PO|GOODS_RECEIPT|DO_SIGNED|INVOICE|RECEIPT_EXCHANGE|PAYMENT_PROOF|OTHER), refId, fileUrl, fileName, mimeType, size, uploadedBy, uploadedAt
- Notification: userId (atau role), soId, message, readAt, createdAt
- ActivityLog: soId, actorId, action, detail, createdAt

Index penting: SalesOrder.soNumber (unique), Document.soId, Notification.userId+readAt, ActivityLog.soId.

## 5. Status SalesOrder
`PO_RECEIVED → PROCURING → PARTIAL_RECEIVED → GOODS_RECEIVED → SHIPPING_REQUESTED → PARTIAL_SHIPPED → SHIPPED → DO_RETURNED → INVOICING → PAID → VENDOR_PAID → CLOSED`

Aturan:
- Status SO diturunkan dari qty item (qtyReceived/qtyShipped/qtyInvoiced) dan status anak, bukan diedit manual.
- Satu fungsi `recomputeSoStatus(soId)` dipanggil setiap ada perubahan anak.
- Transisi hanya boleh oleh role berwenang (middleware cek role).
- Validasi: qtyShipped <= qtyReceived, qtyReceived <= qtyOrdered, total invoice <= totalAmount.

## 6. Notifikasi In-App (tanpa queue)
Dipicu langsung di service layer saat aksi terjadi:
| Aksi | Notifikasi ke |
|---|---|
| Vendor PO dibuat | GA |
| Goods receipt input | Sales pemilik SO (ini inti masalah) |
| Shipping request dibuat | GA |
| DO ttd di-upload | AR |
| Invoice dibuat / tanda terima di-upload | Sales |
| Pembayaran customer tercatat (lunas) | AP + Sales |
| Reminder: barang diterima > 2 hari tanpa shipping request | Sales |
| Reminder: DO ttd > 2 hari belum ditagih | AR |
Reminder dijalankan oleh endpoint cron `/api/cron/reminders` (dilindungi secret header).

## 7. Dokumen
- Tiap SO punya "folder" = semua Document dengan soId yang sama, dikelompokkan per refType.
- Upload: client minta signed URL/token ke server → upload langsung ke storage → simpan metadata ke Document.
- Tipe file: PDF, JPG, PNG. Maks 10MB. Validasi di server (mime + size).
- Tampilan SO detail: tab "Dokumen" dengan preview dan download.
- Status tertentu mewajibkan dokumen: SIGNED_RETURNED butuh DO_SIGNED, RECEIPT_EXCHANGED butuh RECEIPT_EXCHANGE.

## 8. Penagihan Termin / DP
- Satu SO bisa punya banyak Invoice (DP, TERMIN, FINAL).
- Invoice punya persentase atau nominal; total semua invoice tidak boleh melebihi totalAmount SO.
- Pembayaran parsial per invoice diperbolehkan. Rekonsiliasi = AR mencocokkan CustomerPayment dengan Invoice, sisa tagihan dihitung otomatis.

## 9. Halaman (Client)
- Login
- Dashboard per role:
  - Sales: SO miliknya + status + notif
  - GA: antrean terima barang & antrean kirim
  - AR: DO ttd belum ditagih, invoice jatuh tempo
  - AP: SO lunas yang vendor-nya belum dibayar
- SO list (filter status, customer, tanggal)
- SO detail: ringkasan, item + progres qty, timeline (ActivityLog), tab Dokumen, tab Invoice & Pembayaran
- Form per aksi (sesuai role)
- Notifikasi (bell + list)
- Admin: user, customer, vendor

## 10. Struktur Folder

Kode aplikasi tinggal di dua repo terpisah. Repo ini hanya orkestrasi (kontrak + docs).

```
ordertrack-fe/            Next.js App Router
  app/                    route + layout + halaman
  components/ui/          primitive shadcn-style
  test/                   node:test

ordertrack-be/            Express: routes -> controllers -> services -> models
  src/routes/
  src/controllers/
  src/services/           semua transisi status wajib lewat sini
  src/models/
  src/middleware/
  api/index.js            entry serverless
  test/
  scripts/                seed, tooling satu-kali

portofolio/               repo ini: SPEC.md, AGENTS.md, docs/ (kontrak, task card, QA, evidence)
```

Service layer terpisah dari controller. Semua transisi status lewat service, bukan langsung di route.

## 11. Fase Build (satu prompt satu fase, commit tiap fase jalan)
1. Scaffold monorepo + koneksi Atlas + deploy kosong ke Vercel
2. Auth + role middleware + seed user dummy per role
3. Master customer/vendor + Quotation CRUD + convert ke SO
4. SO + Vendor PO + Goods Receipt + recomputeSoStatus
5. ShippingRequest + DeliveryOrder (parsial)
6. Upload dokumen (storage + folder per SO + validasi)
7. Invoice termin + pembayaran customer + rekonsiliasi
8. Vendor payment + status CLOSED
9. Notifikasi in-app + ActivityLog timeline
10. Dashboard per role
11. Cron reminder
12. Polish UI, seed data dummy, README + screenshot untuk portofolio

## 12. Aturan untuk AI (taruh di tiap sesi)
- Ikuti SPEC.md. Jangan ubah skema tanpa bilang.
- Kerjakan satu fase saja per permintaan.
- Jangan tambah library baru tanpa alasan.
- Validasi input di server (zod/joi).
- Jangan simpan secret di repo; pakai env vars.
- Setelah selesai, tulis cara mengetes manual fitur tersebut.
