# TASK-001 — Phase 1 contracts and team operating model

Status: `APPROVED`
Owner: `PM`
Reviewed by: `Human`
Allowed files: `/docs/API.md`, `/docs/TEAM.md`, `/docs/design-tokens.md`, `/docs/tasks/**`, `/.gitignore`

## Scope

Define the phase 1 API contract, visual tokens, role ownership, task boundaries, and gates before implementation workers start.

## Acceptance criteria

- [x] `docs/API.md` defines the phase 1 health endpoint and shared response/error conventions.
- [x] `docs/design-tokens.md` translates the Stitch references into implementation guidance.
- [x] Phase 1 task cards define scope, out of scope, acceptance criteria, evidence, and allowed files.
- [x] BE, FE, QA, DevOps, and PM ownership is explicit.
- [x] Parallel work has isolated file scopes; shared integration files have a named owner and are serialized.
- [x] Gate 1 was approved by the human before workers were spawned.
- [x] QA runs against an assembled integration branch before DevOps merges to `main`.

## Evidence

- Gate 1 approval received in the PM thread.
- Planning commit: `61d6c6a docs(planning): add phase 1 agent contracts`.
- Worktree layout commit: `3d6be6b chore(git): keep agent worktrees under project`.
