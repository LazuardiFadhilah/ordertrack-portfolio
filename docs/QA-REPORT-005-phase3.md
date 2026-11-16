# QA-REPORT TASK-016 — Phase 3 Master Data, Quotation & Sales Order

Hasil: **PASS**

Branch: `main` (Integrated across repositories)
Date: `2026-11-16`
Scope: Cross-repository E2E verification of BE `/Users/lazuardifadhilah/Code/ordertrack-be` and FE `/Users/lazuardifadhilah/Code/ordertrack-fe`.

## Tested Revisions

- **BE branch**: `main`, commit `61db619` (`feat(phase3): merge TASK-014 BE master data & quotations`).
- **FE branch**: `main`, commit `b003d16` (`feat(phase3): merge TASK-015 FE master data & quotations`).
- **Portofolio branch**: `main`, commit `fc4d2e2` (`docs(phase3): contract + task cards`).

---

## Checklist Acceptance Criteria

### 1. Contract Conformance & Backend Tests (TASK-014)

- [x] All Phase 3 endpoints match contracted paths, status codes, and response shapes (`/api/customers`, `/api/vendors`, `/api/quotations`, `/api/sales-orders`).
- [x] Role-based access control (Authz matrix) verified across 6 roles (`ADMIN`, `SALES`, `PURCHASING`, `GA`, `AR`, `AP`).
- [x] `SALES` scoping enforced: SALES users only read/mutate own quotations and sales orders.
- [x] NPWP normalization and validation: 15-digit and 16-digit NPWP accepted, invalid lengths/characters rejected with `400`.
- [x] State machine transitions (`DRAFT` -> `SENT` -> `CONVERTED` / `LOST`) enforced; invalid transitions return `409`.
- [x] Number generation: Unique sequential numbers per month (`QTN-YYYY-MM-NNNN` & `SO-YYYY-MM-NNNN`).
- [x] Backend test suite: `npm test` passed 19/19 tests (0 failures).

### 2. Frontend Build & UI Flow (TASK-015)

- [x] `sonner` package added to `dependencies` and installed cleanly.
- [x] FE check & build: `npm run check` exit 0, `npm run build` exit 0.
- [x] E2E Browser Flow verified with real browser against FE Next dev server and BE Express server:
  1. Login as `ADMIN` -> Manage Customers (`/customers`) -> Create customer ("PT Dummy Nusantara QA", NPWP `01.234.567.8-901.2345`).
  2. Login as `SALES` (`sales-a@example.test`) -> Create Quotation (`/quotations/new`) -> Status `DRAFT` (`QTN-2026-11-0001`).
  3. Mark as Sent -> Status `SENT`.
  4. Convert to Sales Order -> Input PO number (`PO/QA/2026/001`) -> Status `CONVERTED` / `MENJADI SO`.
  5. Open Sales Order detail (`/sales-orders/6afabe76d72fd025d46d4d7d`) -> Status `PO_RECEIVED` (`SO-2026-11-0001`).
- [x] Mobile & Desktop viewports verified without layout clipping or horizontal overflow.

### 3. Captured Evidence Artifacts

The following PNG screenshot evidence files were generated and stored in `docs/qa-evidence/`:

1. `phase3-admin-shell.png`
2. `phase3-customer-created.png`
3. `phase3-quotation-new.png`
4. `phase3-quotation-draft.png`
5. `phase3-quotation-sent.png`
6. `phase3-quotation-converted.png`
7. `phase3-sales-order-detail.png`
8. `phase3-sales-order-mobile.png`

---

## Conclusion

Phase 3 (Master Data, Quotations, and Sales Orders) has passed all backend unit/integration tests and frontend E2E browser verification. Ready for production deployment.
