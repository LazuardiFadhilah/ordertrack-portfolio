# TASK-010 — FE visual polish with shadcn/ui

Status: `READY_FOR_QA`
Role: FE
Repository: `/Users/lazuardifadhilah/Code/ordertrack-fe`
Base: `integration/TASK-009-phase2-auth`
Branch: `feat/TASK-010-fe-visual-polish`
Worktree: `/Users/lazuardifadhilah/Code/ordertrack-fe/.worktrees/visual-polish`

## Scope

Revise the Phase 2 auth UI before merge without changing auth behavior or API contracts.

- Adopt shadcn/ui source components where they improve consistency: Button, Input, Card or equivalent minimal primitives.
- Keep Tailwind as the styling layer and use Montserrat as the primary UI/display typeface with a robust local/system fallback; preserve the existing OrderTrack palette.
- Replace the current hard square treatment with an intentional radius system: rounded auth panel/controls, restrained radius on fields and status blocks, and no arbitrary rounding on every element.
- Use `react-icons` for any needed UI icons; do not add another icon library or hand-build SVG icons.
- Improve login and authenticated-shell visual hierarchy, spacing, control states, and responsive behavior.
- Keep auth flow, API payloads, cookie behavior, loading/error states, and safe profile display unchanged.

## Out of scope

- New auth endpoints or server changes.
- Dashboard domain screens.
- Persistent notification center.
- Replacing ephemeral feedback with a new toast package.
- Production deploy or merge to `main`.

## Allowed files

- FE repository source, components, styles, tests, and package manifests/lockfile.
- No BE or orchestration application code changes.

## Acceptance criteria

1. FE uses committed shadcn/ui-style components or generated shadcn components for the revised controls; no unused scaffolding remains.
2. Login and shell no longer look like an all-square wireframe; radii, borders, shadows, and spacing form a coherent system.
3. Login remains accessible: labels, keyboard focus, visible validation, disabled/loading state, and 44px minimum controls.
4. Auth behavior remains contract-identical: same `/api/auth/*` paths, payloads, `credentials: include`, redirects, and logout.
5. No new icon library beyond `react-icons`; icons are used only where they improve scanning.
6. Desktop and 375px mobile have no horizontal overflow or clipped controls.
7. `npm run check`, `npm test`, and `npm run build` pass; dependency audit has no production vulnerability.
8. Capture and inspect fresh desktop login, desktop protected shell, and mobile login screenshots.

## Required evidence

- Changed-file list and commit SHA.
- Check, test, build, audit, and diff-check output.
- Screenshot paths and a short visual verification note.
- Confirmation that auth behavior and API contract were not changed.
