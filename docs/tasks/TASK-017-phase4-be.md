# TASK-017 — Phase 4 Backend (SO Core & Procurement)

Status: **READY FOR DEV**
Role: Backend (BE)
Worktree: `.worktrees/be`
Branch: `feat/TASK-017-phase4-be`

## Objective

Implement Phase 4 backend endpoints, database models, and service logic for OrderTrack according to `API.md` (Phase 4 section).

## Deliverables

1. **Database Models**:
   - `src/models/VendorPO.js`: `poNumber` (unique string), `soId` (ObjectId ref SalesOrder), `vendorId` (ObjectId ref Vendor), `vendorName` (string), `items` (`soItemIndex`, `sku`, `name`, `qty`), `status` (`ISSUED`, `PARTIAL_RECEIVED`, `RECEIVED`), `createdBy` (`id`, `name`), `createdAt`.
   - `src/models/GoodsReceipt.js`: `grNumber` (unique string), `soId` (ObjectId ref SalesOrder), `vendorPoId` (ObjectId ref VendorPO), `vendorPoNumber` (string), `items` (`soItemIndex`, `sku`, `name`, `qtyReceived`), `receivedBy` (`id`, `name`), `receivedAt`.
2. **Service Logic & Recomputation**:
   - `src/services/salesOrder.js`: implement `recomputeSoStatus(soId)` logic:
     - `PO_RECEIVED` → `PROCURING` if VendorPO created.
     - `PROCURING` / `PO_RECEIVED` → `PARTIAL_RECEIVED` if `sum(qtyReceived) > 0` and `< sum(qtyOrdered)`.
     - `GOODS_RECEIVED` if `sum(qtyReceived) >= sum(qtyOrdered)`.
   - `src/services/vendorPo.js`: CRUD & validation (Purchasing/Admin role check, number generator `VPO-YYYY-MM-NNNN`, status update).
   - `src/services/goodsReceipt.js`: CRUD & validation (GA/Admin role check, number generator `GR-YYYY-MM-NNNN`, increment `so.items[i].qtyReceived`, update `vendorPo` status, call `recomputeSoStatus(soId)`).
3. **Controllers & Routes**:
   - `src/controllers/vendorPo.js` & `src/routes/vendorPo.js`: `POST /api/vendor-pos`, `GET /api/vendor-pos`, `GET /api/vendor-pos/:id`.
   - `src/controllers/goodsReceipt.js` & `src/routes/goodsReceipt.js`: `POST /api/goods-receipts`, `GET /api/goods-receipts`, `GET /api/goods-receipts/:id`.
   - Extend `GET /api/sales-orders/:id` to include `vendorPos` and `goodsReceipts` summary lists.
4. **Automated Testing**:
   - Add unit/integration tests in `test/phase4.test.js` exercising:
     - Vendor PO creation & SO status transition to `PROCURING`.
     - Goods Receipt partial receiving & SO status transition to `PARTIAL_RECEIVED`.
     - Full Goods Receipt receiving & SO status transition to `GOODS_RECEIVED`.
     - Role permissions (Sales cannot create Vendor PO, Purchasing cannot create Goods Receipt).
     - Over-receiving error (qtyReceived > qtyOrdered returns 400).

## Acceptance Criteria

- `npm run check` and `npm test` pass cleanly.
- All endpoints conform to `API.md` (Phase 4).
- No secrets committed.
