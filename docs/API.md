# API Contract — OrderTrack

Status: **DRAFT — human review required before implementation**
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

Quotation, sales order, vendor PO, goods receipt, shipping, delivery order, documents, invoices, payments, notifications, activity logs, and cron reminders require their own task card and endpoint definitions before implementation.
