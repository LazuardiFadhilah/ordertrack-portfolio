# TASK-013 — FE reference shell alignment

Status: `READY_FOR_REVIEW`
Role: FE
Repository: `/Users/lazuardifadhilah/Code/ordertrack-fe`
Base: `feat/TASK-010-fe-visual-polish`
Branch: `feat/TASK-010-fe-visual-polish`
Worktree: `/Users/lazuardifadhilah/Code/ordertrack-fe/.worktrees/visual-polish`

## Scope

Restore the user-approved reference shell while correcting alignment only:

- Fixed desktop sidebar on the left with brand block and primary navigation.
- Content header on the right with workspace context and account/session controls.
- Sidebar and content header use one shared height and aligned border line.
- Sidebar/content vertical boundary uses one shared column edge.
- Preserve the mobile hamburger drawer below the desktop breakpoint.
- Preserve current dashboard content, auth behavior, typography, components, and palette.

## Out of scope

- Dashboard content redesign.
- Backend, API, auth, cookie, or session changes.
- New dependencies.
- New navigation pattern or additional menu items.
- Production deploy or merge to `main`.

## Acceptance criteria

1. At desktop width, sidebar brand row and content header share the same height and horizontal border baseline.
2. Sidebar right border and content column left edge are one continuous vertical alignment.
3. Brand remains in the sidebar; workspace context remains in the content header as shown in the reference.
4. Existing mobile hamburger behavior remains accessible and functional.
5. No horizontal overflow at 1440px and 375px.
6. `npm run check`, `npm test`, `npm run build`, and `git diff --check` pass.
7. Fresh desktop and mobile screenshots are captured and visually inspected.

## Evidence

- FE commit: `bea9cbb8969f7d1e09a02f154872e717d7beac85` (`feat(ui): align reference shell grid [TASK-013]`).
- Desktop screenshot: `/Users/lazuardifadhilah/.hermes/cache/scratch/ordertrack-task-013-desktop.png` — 1440x900.
- Mobile screenshot: `/Users/lazuardifadhilah/.hermes/cache/scratch/ordertrack-task-013-mobile.png` — 375x812.
- Preview: `http://localhost:4321/login` returns HTTP 200 from the visual-polish worktree.
- Browser review: desktop shared baseline at 80px, sidebar/content boundary at 240px, mobile hamburger visible, no horizontal overflow.
- `npm run check`: PASS.
- `npm test`: PASS, 6/6 tests.
- `npm run build`: PASS; `/`, `/_not-found`, and `/login` generated.
- `git diff --check`: PASS.

## Review note

The shell now follows the reference structure: brand/navigation on the left, workspace header on the right, with shared border alignment. User visual review remains the merge gate.
