# TASK-002 — Server scaffold and health endpoint

Status: `TODO`
Owner: `BE`
Branch: `feat/TASK-002-server-scaffold-health`
Depends on: `TASK-001` contract approval
Allowed files: `/server/**`

## Scope

Create the Express server foundation described in `AGENTS.md` and implement `GET /api/health` exactly as defined in `docs/API.md`.

## Out of scope

- Authentication
- MongoDB models or migrations
- Domain endpoints
- Client changes
- New dependencies without PM approval

## Acceptance criteria

- [ ] `/server` is an isolated Node.js ES-module package with a reproducible install and start/check commands.
- [ ] Express app is separated from the serverless entry at `/server/api/index.js`.
- [ ] `GET /api/health` returns HTTP 200 and the exact success shape in `docs/API.md`.
- [ ] A malformed or unknown route returns the standard error shape without a stack trace.
- [ ] Environment parsing has a clear place for future `MONGODB_URI`, JWT, and storage settings; no secret is committed.
- [ ] Mongoose connection caching is scaffolded without requiring a live Atlas secret for the health endpoint.
- [ ] A runnable test or request check proves the health response.

## Evidence required

- Commands used and their output.
- Health request and exact response.
- List of changed files.
- Commit SHA using `feat(server): ... [TASK-002]`.

## Handoff

Report any dependency or root-config request to PM. Do not edit `/client`, root package files, `SPEC.md`, or `docs/API.md`.
