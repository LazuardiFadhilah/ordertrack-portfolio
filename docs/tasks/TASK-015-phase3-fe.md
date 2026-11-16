# TASK-015 — Phase 3 frontend: master data, quotations, sales orders

Status: `READY`
Role: FE
Repository: `/Users/lazuardifadhilah/Code/ordertrack-fe`
Branch: `feat/TASK-015-phase3-fe`
Worktree: `/Users/lazuardifadhilah/Code/ordertrack-fe/.worktrees/phase3-fe`

## Scope

Build the client screens for the Phase 3 contract in `/Users/lazuardifadhilah/Code/portofolio/docs/API.md`. The API is fixed; do not invent fields or endpoints.

Routes (App Router, under `app/`):

- `/customers` — paginated table, search box (name/NPWP), create + edit dialog (ADMIN only sees the write controls; other roles read-only). Fields: name, address, contact, npwp, npwpName, taxAddress.
- `/vendors` — same pattern with name + contact.
- `/quotations` — list with status filter, customer filter, and a "Buat Quotation" action for SALES/ADMIN.
- `/quotations/new` — form: customer select, dynamic item rows (sku, name, qty, unitPrice), live line totals and grand total, submit → detail.
- `/quotations/[id]` — header with number/status/customer, items table, totals, actions: Send (DRAFT), Lose (DRAFT/SENT), Convert to SO (SENT, with optional `customerPoNumber`).
- `/sales-orders` — list with status filter, SALES sees own only (server already enforces; just render what the API returns).
- `/sales-orders/[id]` — header, item table with qty ordered/received/shipped/invoiced progress, totals.

Shared work:

- `lib/api-client.js`: authenticated `fetch` wrapper with `credentials: 'include'`, JSON parsing, and the contract's error envelope → typed exception. Reuse the existing `readResponse` behavior from `app/auth-client.js` instead of duplicating it where practical.
- `lib/master-data.js` or equivalent: pure helpers (currency formatting `Rp 1.234.567`, status label/tone maps, NPWP normalization + validation) that unit tests can import without React.
- Navigation: extend the existing authenticated shell so the new sections appear per role (Customers/Vendors for ADMIN, Quotations for SALES/ADMIN, Sales Orders for all). Keep the current visual language — do not redesign the shell.
- Add `sonner` for ephemeral success/error toasts (project standard). Wire `<Toaster />` once in the authenticated layout.

## UI standard (non-negotiable)

- `shadcn/ui`-style primitives on Tailwind, Montserrat, tokens already defined in `app/globals.css` / `docs/design-tokens.md`.
- Icons from `react-icons` only.
- Sonner for toasts. No other toast library.
- Tables must be readable at 375px: no horizontal overflow of the page; wrap tables in their own scroll container.
- Empty states, loading states, and error states for every list/detail screen.
- Indonesian UI copy, sentence case, no lorem ipsum.

## Out of scope

- Any backend change, any new API field, deployment, dashboards per role, invoices, documents, notifications.
- Redesigning the existing login page or dashboard hero.

## Allowed files

- `app/**`, `components/**`, `lib/**`, `test/**`, `package.json`, `package-lock.json`, `tailwind.config.js`, `app/globals.css` (token additions only if unavoidable).

Do not edit `next.config.mjs` rewrites or the auth cookie flow.

## Acceptance criteria

1. Every contracted Phase 3 endpoint is exercised by at least one screen.
2. Role gating matches the contract table; a SALES user never sees another user's quotation or SO.
3. Quotation create/edit computes totals client-side for display, but the displayed saved totals come from the server response.
4. Invalid NPWP is blocked client-side and also surfaces the server field error.
5. Convert flow shows the resulting SO number and links to `/sales-orders/[id]`.
6. `npm run check`, `npm test`, and `npm run build` pass.
7. Tests cover the pure helpers (currency, NPWP, status mapping, total computation) — no snapshot-only tests.
8. Desktop (1440x900) and mobile (375x812) screenshots exist for: customers list, quotation create, quotation detail, sales order detail.

## Required evidence

- Changed-file list and commit SHA.
- `npm run check`, `npm test`, `npm run build` output.
- The eight screenshots above, stored under `docs/qa-evidence/phase3/` in this repo, captured against the local dev server with `API_SERVER_URL` pointing at the QA/BE stack.
