# OrderTrack Portfolio

OrderTrack is a dummy order-to-cash tracker covering quotation, sales order, receiving, shipping, invoicing, and payment workflows.

## Repositories

- Frontend: `../ordertrack-fe` — Next.js App Router dashboard
- Backend: `../ordertrack-be` — Express/Mongoose API
- This repository — SPEC, task cards, QA evidence, and portfolio documentation

## Phase 12 scope

- UI polish stays within the existing FE design system and responsive shell.
- Demo records are dummy only; no real customer, vendor, contact, tax, or credential data.
- FE README documents fixture startup and verified screenshots.
- BE includes an opt-in `seed:demo` script guarded by `SEED_DEMO=true`.

## Local portfolio demo

Run the FE mock API and Next.js app as documented in `../ordertrack-fe/README.md`, then use the desktop/mobile screenshots in `../ordertrack-fe/docs/screenshots/`.

Do not deploy or run persistent seed commands against a real database without separate approval.
