# TASK-014 — Phase 3 backend: master data, quotations, sales order

Status: `READY`
Role: BE
Repository: `/Users/lazuardifadhilah/Code/ordertrack-be`
Branch: `feat/TASK-014-phase3-be`
Worktree: `/Users/lazuardifadhilah/Code/ordertrack-be/.worktrees/phase3-be`

## Scope

Implement the Phase 3 section of `docs/API.md` (`/Users/lazuardifadhilah/Code/portofolio/docs/API.md`) exactly as contracted.

Models (`src/models/`):

- `Customer`: `name`, `address`, `contact`, `npwp` (digits only, 15 or 16), `npwpName`, `taxAddress`, timestamps.
- `Vendor`: `name`, `contact`, timestamps.
- `Quotation`: `number` (unique), `customerId`, `customerName`, `items[{sku,name,qty,unitPrice,lineTotal}]`, `totalAmount`, `status` (`DRAFT|SENT|CONVERTED|LOST`), `createdBy{id,name}`, `salesOrderId`, timestamps.
- `SalesOrder`: `soNumber` (unique), `customerPoNumber`, `customerId`, `customerName`, `quotationId`, `quotationNumber`, `salesId`, `salesName`, `items[{sku,name,qtyOrdered,qtyReceived,qtyShipped,qtyInvoiced,unitPrice}]`, `totalAmount`, `status` (`PO_RECEIVED` only for now), timestamps.

Services (`src/services/`), controllers (`src/controllers/`), routes (`src/routes/`):

- `customers`: list (search on name/npwp, paginated), get, create, update.
- `vendors`: list (search on name), get, create, update.
- `quotations`: list (filter status/customerId, SALES scoped to own), get, create, update (DRAFT only), send, lose, convert.
- `salesOrders`: list (SALES scoped to own), get.
- Number generation helper shared by quotations and sales orders: `QTN-YYYY-MM-NNNN` / `SO-YYYY-MM-NNNN`, per-month sequence, retry once on duplicate key.

Also:

- Wire `authenticateUser` + `requireRole` exactly per the role table in the contract. `requireRole` finally gets used here.
- Register routers in `src/app.js` under `/api/customers`, `/api/vendors`, `/api/quotations`, `/api/sales-orders`.
- Extend the Swagger document in `src/routes/docs.js` with the Phase 3 paths (same hand-written OpenAPI object, no new dependency).
- Extend `scripts/seed-users.js` or add `scripts/seed-master.js` for demo customers/vendors (dummy data only per SPEC §0: no real company names).
- Add `npm run check` coverage for every new file.

## Contract details that are easy to get wrong

- List envelope: `data: { items, total, page, limit }`; `limit` default 20, max 100.
- `totalAmount` and `lineTotal` are computed server-side; ignore client-supplied totals.
- `npwp` normalized to digits before validation and storage.
- `SALES` may read/mutate only their own quotations and read only their own sales orders; other roles read all and cannot write.
- Converting a quotation requires status `SENT`, sets it to `CONVERTED`, stores `salesOrderId`, and creates exactly one Sales Order with `status: PO_RECEIVED` and zeroed `qtyReceived/qtyShipped/qtyInvoiced`.
- No direct create/update/delete endpoints for Sales Orders.
- Validation errors: `400` + `errors: [{ field, message }]`. Conflicts: `409`. Missing: `404`.

## Out of scope

- Vendor PO, goods receipt, shipping, delivery order, documents, invoices, payments, notifications, ActivityLog, `recomputeSoStatus`.
- Frontend work, production deploy, running seeds against Atlas.

## Allowed files

- `src/**`, `test/**`, `scripts/**`, `package.json`, `package-lock.json`, `.env.example`, `README.md` (test instructions only).

## Acceptance criteria

1. All contracted endpoints exist with the exact response shapes, status codes, and role rules.
2. Pagination, search, and filtering behave as specified.
3. NPWP normalization/validation rejects 14 and 17 digits with a field error.
4. Quotation transitions reject invalid source states with `409`.
5. Convert creates one Sales Order and is idempotent-safe (second call returns `409`, no duplicate order).
6. Number generation produces unique sequential numbers per month.
7. Tests run without a live MongoDB (dependency-injected fakes or equivalent) and cover: authz per role, SALES scoping, validation errors, transitions, conversion.
8. `npm run check` and `npm test` pass with no regressions to the 11 existing tests.
9. No secret, URI, or password is committed.
10. `src/routes/docs.js` documents every new path.

## Required evidence

- Changed-file list and commit SHA.
- `npm run check` and `npm test` output.
- HTTP evidence from a local `node src/server.js` run using injected fakes or a local DB stand-in: create customer, create quotation, send, convert, list sales orders.
