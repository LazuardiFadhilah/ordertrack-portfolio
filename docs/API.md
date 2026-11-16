# API Contract — OrderTrack

Status: **APPROVED — Gate 1 approved by human**
Version: `0.1.0`
Base path: `/api`

This contract covers the phase 1 health endpoint and phase 2 authentication. Domain endpoints are added here before their implementation phase; agents must not invent endpoints or fields.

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

## Not yet contracted

Vendor PO, goods receipt, shipping, delivery order, documents, invoices, payments, notifications, activity logs, and cron reminders require their own task card and endpoint definitions before implementation.

---

# Phase 3 — Master data, Quotation, Sales Order

Status: **DRAFT — awaiting Gate 1 approval**

Scope per `SPEC.md` §11 item 3: Customer and Vendor master data, Quotation CRUD, and Quotation → Sales Order conversion. Sales Order is created here as an aggregate root with order quantities only; receiving, shipping, invoicing, and payment phases extend the same document in later phases.

## Shared conventions for this phase

- List endpoints return `data: { items: [], total, page, limit }`. Default `page=1`, `limit=20`, maximum `limit=100`.
- `id` is the MongoDB `_id` as a string. Responses never include `__v`, `passwordHash`, or raw ObjectId objects.
- Reference fields (`customerId`, `quotationId`, `salesId`) are returned as strings. List and detail responses also include the denormalized display names shown below so the client needs no extra lookup.
- Duplicate or state conflicts use `409`; a missing document uses `404`.
- Every write endpoint validates its body with `zod` in the service layer and returns `400` with `errors: [{ field, message }]`.
- `npwp` is stored normalized to digits only (dots, dashes, spaces stripped). Accepted input length is 15 or 16 digits; anything else is a `400`.

## Roles for this phase

| Endpoint group | Read | Write |
|---|---|---|
| Customers | all authenticated roles | `ADMIN` |
| Vendors | all authenticated roles | `ADMIN` |
| Quotations | `SALES` (own only), `ADMIN` (all), `AR`/`AP`/`GA`/`PURCHASING` (all, read-only) | `SALES` and `ADMIN` |
| Sales Orders | `SALES` (own only), others all | created only by quotation conversion |

## Customer

Fields: `name` (2–120 chars, required), `address` (required), `contact` (required, 3–80 chars), `npwp` (required, 15 or 16 digits), `npwpName` (required, legal name on the tax card), `taxAddress` (required).

The last three fields exist so AR can issue a tax invoice and copy the tax block; they are required on create and may not be blanked on update.

```json
{
  "id": "string",
  "name": "PT Dummy Nusantara",
  "address": "Jl. Contoh Raya No. 1, Jakarta",
  "contact": "Rani - 081200000001",
  "npwp": "0123456789012345",
  "npwpName": "PT Dummy Nusantara",
  "taxAddress": "Jl. Contoh Raya No. 1, Jakarta",
  "createdAt": "2026-11-16T02:00:00.000Z",
  "updatedAt": "2026-11-16T02:00:00.000Z"
}
```

### `GET /api/customers?search=&page=&limit=`

`search` matches `name` or `npwp` case-insensitively. **200** → list envelope of the object above.

### `GET /api/customers/:id`

**200** → `data: { customer }`. **404** when absent.

### `POST /api/customers`

Body: the six writable fields. **201** → `data: { customer }`. **400** validation. **403** non-admin.

### `PATCH /api/customers/:id`

Body: any subset of the six fields. `npwp` re-normalized and re-validated when present. **200** → `data: { customer }`. **404**, **400**, **403** as above.

## Vendor

Fields: `name` (2–120 chars, required), `contact` (required, 3–80 chars).

```json
{
  "id": "string",
  "name": "CV Dummy Supply",
  "contact": "Sari - 081200000002",
  "createdAt": "2026-11-16T02:00:00.000Z",
  "updatedAt": "2026-11-16T02:00:00.000Z"
}
```

### `GET /api/vendors?search=&page=&limit=`
### `GET /api/vendors/:id`
### `POST /api/vendors` → **201**
### `PATCH /api/vendors/:id` → **200**

Same envelope, role rules, and error codes as Customers.

## Quotation

```json
{
  "id": "string",
  "number": "QTN-2026-11-0001",
  "customerId": "string",
  "customerName": "PT Dummy Nusantara",
  "items": [
    { "sku": "DUM-001", "name": "Barang Dummy A", "qty": 10, "unitPrice": 150000, "lineTotal": 1500000 }
  ],
  "totalAmount": 1500000,
  "status": "DRAFT",
  "createdBy": { "id": "string", "name": "Dummy SALES User" },
  "salesOrderId": null,
  "createdAt": "2026-11-16T02:00:00.000Z",
  "updatedAt": "2026-11-16T02:00:00.000Z"
}
```

Rules:

- `number` is server-generated as `QTN-<YYYY>-<MM>-<4-digit sequence>` using the server's UTC date. The client never sends it. The sequence is per month and unique; generation retries once on a duplicate-key error.
- `items` requires at least one entry. Each item: `sku` (2–40 chars, required), `name` (2–120 chars, required), `qty` (integer ≥ 1), `unitPrice` (number ≥ 0, max 2 decimals).
- `totalAmount` is the sum of `lineTotal` and is always computed by the server; a client-provided total is ignored.
- `status` starts at `DRAFT` and only changes through the transition endpoints below.
- Only `SALES` and `ADMIN` may create. `SALES` sees and mutates only quotations where `createdBy.id` equals their own user id.

### `GET /api/quotations?status=&customerId=&page=&limit=`

**200** → list envelope. `status` filters on the enum.

### `GET /api/quotations/:id`

**200** → `data: { quotation }`. `404` absent, `403` when a `SALES` user requests another user's quotation.

### `POST /api/quotations`

Body: `{ customerId, items[] }`. **201** → `data: { quotation }`. **400** validation (including unknown `customerId`, which is a field error on `customerId`).

### `PATCH /api/quotations/:id`

Body: optional `{ customerId, items[] }`. Allowed only while `status` is `DRAFT`; otherwise **409**. **200** → `data: { quotation }`.

### `POST /api/quotations/:id/send`

`DRAFT` → `SENT`. **200** → `data: { quotation }`. **409** when the current status is not `DRAFT`.

### `POST /api/quotations/:id/lose`

`DRAFT` or `SENT` → `LOST`. **200** → `data: { quotation }`. **409** otherwise.

### `POST /api/quotations/:id/convert`

Body: `{ customerPoNumber? }` (optional, ≤ 60 chars).

`SENT` → `CONVERTED`, and creates one Sales Order. A `DRAFT` quotation returns **409**; converting twice returns **409**.

**201**

```json
{
  "success": true,
  "data": {
    "quotation": { "id": "string", "number": "QTN-2026-11-0001", "status": "CONVERTED", "salesOrderId": "string" },
    "salesOrder": { "id": "string", "soNumber": "SO-2026-11-0001", "status": "PO_RECEIVED" }
  }
}
```

## Sales Order

```json
{
  "id": "string",
  "soNumber": "SO-2026-11-0001",
  "customerPoNumber": "PO/DUMMY/001",
  "customerId": "string",
  "customerName": "PT Dummy Nusantara",
  "quotationId": "string",
  "quotationNumber": "QTN-2026-11-0001",
  "salesId": "string",
  "salesName": "Dummy SALES User",
  "items": [
    {
      "sku": "DUM-001",
      "name": "Barang Dummy A",
      "qtyOrdered": 10,
      "qtyReceived": 0,
      "qtyShipped": 0,
      "qtyInvoiced": 0,
      "unitPrice": 150000
    }
  ],
  "totalAmount": 1500000,
  "status": "PO_RECEIVED",
  "createdAt": "2026-11-16T02:00:00.000Z"
}
```

Rules:

- `soNumber` is server-generated as `SO-<YYYY>-<MM>-<4-digit sequence>`, unique, same retry rule as quotations.
- `salesId` is the quotation's `createdBy`.
- Quantities start at `qtyReceived = qtyShipped = qtyInvoiced = 0`; later phases only increment them through services.
- `status` starts at `PO_RECEIVED` and is recomputed by `recomputeSoStatus(soId)` from phase 4 onward. Phase 3 does not implement recomputation.
- There is no direct create, update, or delete endpoint. Sales Orders are born from conversion only.

### `GET /api/sales-orders?status=&customerId=&page=&limit=`

**200** → list envelope. `SALES` receives only orders where `salesId` is their own id.

### `GET /api/sales-orders/:id`

**200** → `data: { salesOrder }`. `404` absent, `403` when a `SALES` user requests another user's order.

## Out of scope for phase 3

Vendor PO, goods receipt, shipping request, delivery order, document upload, invoices, payments, notifications, activity log, dashboards, and cron reminders stay unbuilt until their own phase.
