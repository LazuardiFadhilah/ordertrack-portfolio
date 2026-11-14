# Agent Team Operating Model

Status: role and stack decisions. No worker has been spawned yet.

## Fixed roster

- **PM — Lead session**: owns planning, contract, gates, coordination, and verification. Does not write application code.
- **BE — Backend worker**: owns `/server` and backend tests.
- **FE — Frontend worker**: owns `/client` and UI implementation.
- **QA — Verification worker**: runs tests and reports findings. Does not fix application code.
- **DevOps — Infrastructure worker**: owns deployment/configuration. Does not change application logic.

No FE/BE sub-teams for the first build. Split a role only when the work has independent boundaries and file ownership.

## Model routing

Workers inherit the PM session's active model and provider. `delegation.model` and `delegation.provider` stay unset. Per-role model routing is not used for this project.

## Stack decisions

### FE

- Next.js App Router
- JavaScript ES modules for the first build; no TypeScript migration unless explicitly approved
- Tailwind CSS
- `next/font` for Geist and Space Grotesk
- Material Symbols pattern from the Stitch reference; do not add an icon library without approval
- Calls the Express API through same-origin `/api/*` rewrites
- Owns loading, empty, error, responsive, and role-specific UI states
- Uses Stitch output only as visual inspiration, not as application markup

### BE

- Node.js + Express
- JavaScript ES modules
- Mongoose + MongoDB Atlas
- Zod for request validation
- JWT in httpOnly cookies + bcrypt for authentication
- Layering: routes → controllers → services → models
- Business rules, authorization, and `recomputeSoStatus(soId)` stay in services
- Owns API tests or runnable request checks for every endpoint

### QA

- `node:test` and runnable HTTP checks where suitable
- Browser verification for user-facing flows
- Acceptance criteria come from `docs/tasks/TASK-XXX.md`
- Writes `docs/QA-REPORT-XXX.md`; PASS requires evidence for every criterion

### DevOps

- Vercel: separate projects for `/client` and `/server`
- MongoDB Atlas environment configuration
- `.env.example`, Vercel configuration, build/start checks, and deployment documentation
- Storage and Vercel Cron are introduced only in their assigned phases
- No production deployment before QA PASS and human approval

## File ownership

- PM: `docs/API.md`, `docs/tasks/`, `docs/design-tokens.md`, planning/status documents, and approved context-file edits
- BE: `/server`
- FE: `/client`
- QA: `docs/QA-REPORT-*.md` and test evidence; no application-code fixes
- DevOps: deployment/configuration files and `docs/ENV.md`, `docs/CHANGELOG.md`; no application-code fixes
- Shared files (`package.json`, lockfiles, root config, shared schemas) have one named owner per task card. PM serializes access when needed.

## Spawn and merge gates

1. PM reads `SPEC.md`, `AGENTS.md`, and the Stitch design reference.
2. PM writes and gets human approval for `docs/API.md` and task cards.
3. BE and FE may run in parallel only after the contract is stable and their file scopes do not overlap.
4. DevOps runs in parallel only for isolated infrastructure work.
5. PM verifies each branch with diff review and real commands.
6. QA runs after the implementation is assembled for the task; QA reports only.
7. Merge and deploy happen only after QA PASS and human approval.

## Communication

- Ardi communicates with PM only.
- Worker threads are one-way progress logs: spawn, gate, blocked, verified, and done.
- A worker summary is not proof; PM verifies the files and command output before marking work verified.
