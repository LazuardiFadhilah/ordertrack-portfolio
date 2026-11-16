# API Contract — OrderTrack

Status: **APPROVED — Gate 1 approved by human**
Version: `0.1.0`
Base path: `/api`

This contract covers service health, authentication, master data, quotation, sales orders, and phase 4 procurement & receiving.

## Conventions

- Request and response bodies use `application/json`.
- Timestamps use ISO 8601 UTC strings.
- Success response:

```json
{
  "success": true,
  "data": {}
}
```

- Error response:

```json
{
  "success": false,
  "message": "Human-readable message",
  "errors": []
}
```

- Validation errors use `errors` as an array of `{ "field": "string", "message": "string" }`.
- Authentication uses an httpOnly cookie named by server configuration. The cookie value is a JWT; the value never appears in JSON.
- Protected endpoints return `401` when no valid session exists and `403` when the session role is not allowed.
- No endpoint returns password hashes, tokens, or other secrets.

## Phase 1 — service health

### `GET /api/health`

Purpose: verify that the Express service is running. This endpoint does not require authentication and does not expose environment values.

**200**

```json
{
  "success": true,
  "data": {
    "service": "server",
    "status": "ok"
  }
}
```

## Phase 2 — authentication

### `POST /api/auth/login`

Purpose: authenticate a seeded user and set the httpOnly JWT cookie.

Request:

```json
{
  "email": "sales@example.test",
  "password": "dummy-password"
}
```

Rules:

- `email` is required and must be a valid email.
- `password` is required and must be a non-empty string.
- Failed authentication uses one generic message and does not reveal whether the email exists.

**200**

```json
{
  "success": true,
  "data": {
    "user": {
      "id": "string",
      "name": "string",
      "email": "sales@example.test",
      "role": "SALES"
    }
  }
}
```

Response also sets the configured httpOnly JWT cookie.

**400** — invalid request shape
**401** — invalid credentials

### `POST /api/auth/logout`

Purpose: clear the current authentication cookie. The endpoint is safe to call without an active session.

**200**

```json
{
  "success": true,
  "data": null
}
```

### `GET /api/auth/me`

Purpose: return the authenticated user's safe profile.

**200**

```json
{
  "success": true,
  "data": {
    "user": {
      "id": "string",
      "name": "string",
      "email": "sales@example.test",
      "role": "SALES"
    }
  }
}
```

**401** — no valid session

## Roles

The role enum is fixed by `SPEC.md`:

`SALES | PURCHASING | GA | AR | AP | ADMIN`

Role-specific permissions are defined with each domain endpoint. Authentication does not grant domain access by itself.

---

# Phase 3 — Master data, Quotation, Sales Order

Status: **APPROVED — Phase 3 Shipped**

Scope per `SPEC.md` §11 item 3: Customer and Vendor master data, Quotation CRUD, and Quotation → Sales Order conversion.

## Shared conventions for Phase 3 & 4

- List endpoints return `data: { items: [], total, page, limit }`. Default `page=1`, `limit=20`, maximum `limit=100`.
- `id` is the MongoDB `_id` as a string. Responses never include `__v`, `passwordHash`, or raw ObjectId objects.
- Reference fields (`customerId`, `quotationId`, `salesId`, `vendorId`, `soId`, `vendorPoId`) are returned as strings along with denormalized display names.
- Duplicate or state conflicts use `409`; a missing document uses `404`.
- Every write endpoint validates its body with `zod` in the service layer and returns `400` with `errors: [{ field, message }]`.
- `npwp` is stored normalized to digits only.

## Roles for Phase 3 & 4

| Endpoint group | Read | Write |
|---|---|---|
| Customers | all authenticated roles | `ADMIN` |
| Vendors | all authenticated roles | `ADMIN` |
| Quotations | `SALES` (own only), `ADMIN` (all), `AR`/`AP`/`GA`/`PURCHASING` (all, read-only) | `SALES` and `ADMIN` |
| Sales Orders | `SALES` (own only), others all | created via quotation conversion |
| Vendor POs | `SALES` (own SOs only), others all | `PURCHASING`, `ADMIN` |
| Goods Receipts | `SALES` (own SOs only), others all | `GA`, `ADMIN` |

---

# Phase 4 — SO Core & Procurement

Status: **DRAFT — Gate 1 approved by human**

Scope per `SPEC.md` §11 item 4: Vendor PO creation by Purchasing, Goods Receipt recording by GA, and automatic SO status recomputation (`PO_RECEIVED` → `PROCURING` → `PARTIAL_RECEIVED` → `GOODS_RECEIVED`).

## Vendor PO (`/api/vendor-pos`)

Schema:
```json
{
  "id": "string",
  "poNumber": "VPO-2026-11-0001",
  "soId": "string",
  "soNumber": "SO-2026-11-0001",
  "vendorId": "string",
  "vendorName": "PT Vendor Supplier Utama",
  "items": [
    {
      "soItemIndex": 0,
      "sku": "PROD-001",
      "name": "Reagent Kits A",
      "qty": 5
    }
  ],
  "status": "ISSUED",
  "createdBy": { "id": "string", "name": "Dummy PURCHASING User" },
  "createdAt": "2026-11-16T02:00:00.000Z"
}
```

Status enum: `ISSUED | PARTIAL_RECEIVED | RECEIVED`

### `POST /api/vendor-pos`
- **Role**: `PURCHASING`, `ADMIN`
- **Body**:
```json
{
  "soId": "string",
  "vendorId": "string",
  "items": [
    { "soItemIndex": 0, "qty": 5 }
  ]
}
```
- **Rules**:
  - `poNumber` auto-generated as `VPO-<YYYY>-<MM>-<4-digit sequence>`.
  - Validates `soId` exists and `vendorId` exists.
  - Validates `soItemIndex` is valid for `so.items` and `qty > 0`.
  - Triggers `recomputeSoStatus(soId)`: if SO status is `PO_RECEIVED`, SO status becomes `PROCURING`.
- **Response**: **201** → `data: { vendorPo }`. **400** validation, **404** absent SO/vendor, **403** unauthorized role.

### `GET /api/vendor-pos?soId=&vendorId=&page=&limit=`
- **200** → list envelope.

### `GET /api/vendor-pos/:id`
- **200** → `data: { vendorPo }`.

---

## Goods Receipt (`/api/goods-receipts`)

Schema:
```json
{
  "id": "string",
  "grNumber": "GR-2026-11-0001",
  "soId": "string",
  "soNumber": "SO-2026-11-0001",
  "vendorPoId": "string",
  "vendorPoNumber": "VPO-2026-11-0001",
  "items": [
    {
      "soItemIndex": 0,
      "sku": "PROD-001",
      "name": "Reagent Kits A",
      "qtyReceived": 5
    }
  ],
  "receivedBy": { "id": "string", "name": "Dummy GA User" },
  "receivedAt": "2026-11-16T02:00:00.000Z"
}
```

### `POST /api/goods-receipts`
- **Role**: `GA`, `ADMIN`
- **Body**:
```json
{
  "soId": "string",
  "vendorPoId": "string",
  "items": [
    { "soItemIndex": 0, "qtyReceived": 5 }
  ]
}
```
- **Rules**:
  - `grNumber` auto-generated as `GR-<YYYY>-<MM>-<4-digit sequence>`.
  - Validates `soId` and `vendorPoId` exist, and `vendorPo.soId === soId`.
  - Validates `qtyReceived > 0`.
  - Validates `so.items[soItemIndex].qtyReceived + qtyReceived <= so.items[soItemIndex].qtyOrdered` (cannot receive more than ordered).
  - Increments `so.items[soItemIndex].qtyReceived += qtyReceived`.
  - Updates `vendorPo` status: `RECEIVED` if all vendorPo item quantities are fully received; `PARTIAL_RECEIVED` if partially received.
  - Triggers `recomputeSoStatus(soId)`:
    - If total `qtyReceived` across all items == total `qtyOrdered` across all items, SO status becomes `GOODS_RECEIVED`.
    - If total `qtyReceived` > 0 and < total `qtyOrdered`, SO status becomes `PARTIAL_RECEIVED`.
- **Response**: **201** → `data: { goodsReceipt }`. **400** validation / over-receiving error, **404** absent SO/VPO, **403** unauthorized role.

### `GET /api/goods-receipts?soId=&vendorPoId=&page=&limit=`
- **200** → list envelope.

### `GET /api/goods-receipts/:id`
- **200** → `data: { goodsReceipt }`.

---

## Extended Sales Order Detail (`GET /api/sales-orders/:id`)

Phase 4 extends `GET /api/sales-orders/:id` response to include linked `vendorPos` and `goodsReceipts` summary arrays for FE rendering:

```json
{
  "success": true,
  "data": {
    "salesOrder": {
      "id": "string",
      "soNumber": "SO-2026-11-0001",
      "customerPoNumber": "PO/CUST/2026/001",
      "customerId": "string",
      "customerName": "PT Dummy Nusantara",
      "quotationId": "string",
      "quotationNumber": "QTN-2026-11-0001",
      "salesId": "string",
      "salesName": "Dummy SALES User",
      "items": [
        {
          "sku": "PROD-001",
          "name": "Reagent Kits A",
          "qtyOrdered": 10,
          "qtyReceived": 5,
          "qtyShipped": 0,
          "qtyInvoiced": 0,
          "unitPrice": 500000
        }
      ],
      "totalAmount": 5000000,
      "status": "PARTIAL_RECEIVED",
      "vendorPos": [
        {
          "id": "string",
          "poNumber": "VPO-2026-11-0001",
          "vendorName": "PT Vendor Supplier Utama",
          "status": "PARTIAL_RECEIVED",
          "createdAt": "2026-11-16T02:00:00.000Z"
        }
      ],
      "goodsReceipts": [
        {
          "id": "string",
          "grNumber": "GR-2026-11-0001",
          "vendorPoNumber": "VPO-2026-11-0001",
          "receivedAt": "2026-11-16T02:00:00.000Z"
        }
      ],
      "createdAt": "2026-11-16T02:00:00.000Z"
    }
  }
}
```
