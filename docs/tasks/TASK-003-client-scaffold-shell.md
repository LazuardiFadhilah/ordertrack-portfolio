# TASK-003 — Client scaffold and visual shell

Status: `TODO`
Owner: `FE`
Branch: `feat/TASK-003-client-scaffold-shell`
Depends on: `TASK-001` contract approval
Allowed files: `/client/**`

## Scope

Create the Next.js App Router client foundation and a minimal responsive OrderTrack shell using `docs/design-tokens.md`. The shell proves the visual system without pretending domain data exists.

## Out of scope

- Authentication flow
- Domain screens and API data fetching
- Business logic or Next.js Route Handlers
- Server changes
- Copying Stitch HTML as application markup
- New dependencies without PM approval

## Acceptance criteria

- [ ] `/client` is a reproducible Next.js App Router package with install, dev, and build commands.
- [ ] Geist and Space Grotesk are loaded through `next/font` or an equivalent local-safe implementation; no required runtime font fetch.
- [ ] Global styles implement the zero-radius, 1px-border industrial visual direction.
- [ ] Root page renders a responsive OrderTrack shell with semantic landmarks and a clear placeholder state.
- [ ] Keyboard focus is visible and text/background contrast is usable.
- [ ] No hardcoded customer, vendor, company, or document data from the visual references is reused.
- [ ] `npm run build` succeeds.

## Evidence required

- Build command and output.
- Manual route check at desktop and mobile widths, with screenshots if available.
- List of changed files.
- Commit SHA using `feat(client): ... [TASK-003]`.

## Handoff

Report any shared root-config request to PM. Do not edit `/server`, `SPEC.md`, `docs/API.md`, or Stitch reference files.
