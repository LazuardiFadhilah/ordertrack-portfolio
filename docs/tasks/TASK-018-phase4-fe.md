# TASK-018 — Phase 4 Frontend (SO Core & Procurement UI)

Status: **READY FOR DEV**
Role: Frontend (FE)
Worktree: `.worktrees/fe`
Branch: `feat/TASK-018-phase4-fe`

## Objective

Implement UI components, forms, and pages for Phase 4 (SO Detail, Vendor PO creation, and Goods Receipt input) according to `API.md`.

## Deliverables

1. **Sales Order Detail Page (`/sales-orders/[id]`)**:
   - Header showing `soNumber`, `customerPoNumber`, Customer Name, Sales Name, & Status Badge (`PO_RECEIVED`, `PROCURING`, `PARTIAL_RECEIVED`, `GOODS_RECEIVED`).
   - Items Table with progress bars / indicators for item quantities: `qtyOrdered`, `qtyReceived`, `qtyShipped`, `qtyInvoiced`.
   - Action Buttons (conditional on user role):
     - For `PURCHASING` / `ADMIN`: "Buat Vendor PO" button.
     - For `GA` / `ADMIN`: "Input Penerimaan Barang (Goods Receipt)" button.
   - Tabs section:
     - Tab "Vendor PO": list of linked Vendor POs with status badge.
     - Tab "Penerimaan Barang": list of linked Goods Receipts.
2. **Modal Form: Buat Vendor PO**:
   - Vendor select dropdown (from `/api/vendors`).
   - Item selection with qty input (max `qtyOrdered`).
   - Submit handler calling `POST /api/vendor-pos` with toast notification (`sonner`).
3. **Modal Form: Input Goods Receipt**:
   - Vendor PO select dropdown (from `/api/vendor-pos?soId=...`).
   - Item list showing remaining qty to receive (`qtyOrdered - qtyReceived`).
   - Input `qtyReceived` per item.
   - Submit handler calling `POST /api/goods-receipts` with toast notification (`sonner`).
4. **Navigation & Verification**:
   - Link from `/sales-orders` list rows to `/sales-orders/[id]`.
   - Verified responsive at Desktop (`1440px`) and Mobile (`375px`).

## Acceptance Criteria

- `npm run check` and `npm run build` pass cleanly.
- Visual elements conform to shadcn/ui + Tailwind design standards.
