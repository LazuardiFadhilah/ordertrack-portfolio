# TASK-004 — Deployment and environment baseline

Status: `READY_FOR_QA`
Owner: `DevOps`
Branch: `feat/TASK-004-deployment-baseline`
Allowed files: `/.gitignore`, `/client/.env.example`, `/server/.env.example`, `/docs/ENV.md`, `/docs/CHANGELOG.md`, and deployment configuration explicitly approved by PM

## Scope

Prepare the repository for two Vercel projects: client rooted at `/client` and server rooted at `/server`. Document required environment variable names without values.

## Out of scope

- Production deployment
- Real secrets, tokens, database URLs, or credentials
- Application-code changes
- Storage provider setup
- Cron implementation
- Changing `SPEC.md`, `AGENTS.md`, or `docs/API.md`

## Acceptance criteria

- [ ] `.gitignore` excludes secrets, dependencies, build output, logs, and `.DS_Store` while allowing `.env.example`.
- [ ] `/client/.env.example` documents only client-side variable names required by the approved architecture.
- [ ] `/server/.env.example` documents names for `MONGODB_URI`, JWT configuration, CORS/origin configuration, and future storage/cron settings without values.
- [ ] `docs/ENV.md` maps each variable to its owner, scope, and Vercel project; it never contains a secret value.
- [ ] `docs/CHANGELOG.md` records the baseline setup.
- [ ] Vercel root-directory and build/start instructions are documented and internally consistent.

## Evidence required

- Secret scan of the diff.
- `git diff --check` output.
- List of changed files.
- Commit SHA using `chore(infra): ... [TASK-004]`.

## Handoff

Do not merge or deploy. PM verifies the baseline; deployment waits for QA PASS and human approval.
