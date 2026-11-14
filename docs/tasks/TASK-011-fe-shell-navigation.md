# TASK-011 — FE shell alignment and mobile navigation

Status: `READY_FOR_REVIEW`
Role: FE
Repository: `/Users/lazuardifadhilah/Code/ordertrack-fe`
Base: `feat/TASK-010-fe-visual-polish`
Branch: `feat/TASK-010-fe-visual-polish`
Commit: `832fd6b68604021449634172414a2f190de57612`
Worktree: `/Users/lazuardifadhilah/Code/ordertrack-fe/.worktrees/visual-polish`

## Scope

- Consolidate brand, workspace/page context, and session controls into one aligned application header.
- Keep desktop navigation aligned beneath the shared header without duplicate brand rows.
- Replace the compact mobile navigation with an accessible hamburger drawer.
- Close the drawer through the close button, Escape, backdrop, and navigation-item selection.
- Preserve auth behavior, API contracts, content, and existing FE visual system.

## Out of scope

- Backend or API changes.
- New dependencies.
- Production deployment or merge to `main`.
- Domain dashboard screens.

## Acceptance criteria

1. Desktop header aligns brand, workspace context, and user/session controls in one row.
2. Desktop sidebar and main content share consistent alignment and spacing.
3. Mobile hides the sidebar by default and exposes a hamburger button.
4. Mobile drawer supports close button, Escape, backdrop, navigation selection, focus restoration, and `aria-expanded`/`aria-controls`.
5. No horizontal overflow at 1440px and 375px viewports.
6. Auth endpoints, payloads, cookie credentials, redirects, and logout behavior remain unchanged.
7. `npm run check`, `npm test`, `npm run build`, and `git diff --check` pass.
8. Fresh desktop and mobile screenshots are captured and visually inspected.

## Evidence

- Desktop: `/Users/lazuardifadhilah/.hermes/cache/scratch/ordertrack-task-011-desktop-1440x900.png` — 1440x900.
- Mobile closed: `/Users/lazuardifadhilah/.hermes/cache/scratch/ordertrack-task-011-mobile-closed-375x812.png` — 375x812.
- Mobile drawer open: `/Users/lazuardifadhilah/.hermes/cache/scratch/ordertrack-task-011-mobile-drawer-open-375x812.png` — 375x812.
- `npm run check`: PASS.
- `npm test`: PASS, 6/6 tests.
- `npm run build`: PASS; `/`, `/_not-found`, and `/login` generated.
- `git diff --check`: PASS.
- Browser desktop/mobile flow: PASS; no console errors or horizontal overflow.

## Review note

The mobile page continues below the 812px viewport as normal document scrolling; no horizontal clipping was observed. User visual review remains the merge gate.
