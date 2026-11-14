# Agent Team Operating Model

Status: approved operating model. Phase 1 workers have been spawned; QA remains gated on integration.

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
- Montserrat for UI/display typography with a robust local/system fallback
- shadcn/ui components on top of Tailwind, customized to the OrderTrack design tokens
- `react-icons` for icons; keep one coherent icon family per surface and avoid hand-built SVG icons
- shadcn Sonner for ephemeral toast feedback; persistent notification-center records use the backend Notification model
- Stitch output is visual inspiration, not an icon-library requirement
- Calls the Express API through same-origin `/api/*` rewrites
- Owns loading, empty, error, responsive, and role-specific UI states
- Applies the shared `agentic-team/references/frontend-design-quality.md` bundle: UI/UX structure, contextual anti-slop review, purposeful motion, accessibility, and Web Interface Guidelines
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
2. PM writes `docs/API.md` and task cards; human approves them.
3. BE and FE may run in parallel only after the contract is stable and their file scopes do not overlap.
4. DevOps runs in parallel only for isolated infrastructure work.
5. PM verifies each branch with diff review and real commands, then assembles an `integration/<task>` branch.
6. QA tests the assembled integration branch and reports only.
7. After QA PASS and human approval, DevOps merges the integration branch into `main` and deploys when the task requires it.

## Communication

- Ardi communicates with PM only.
- Worker threads are one-way progress logs: spawn, gate, blocked, verified, and done.
- A worker summary is not proof; PM verifies the files and command output before marking work verified.
