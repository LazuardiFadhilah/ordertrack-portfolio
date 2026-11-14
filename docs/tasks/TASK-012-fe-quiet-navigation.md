# TASK-012 — FE quiet sidebar and compact header

Status: `READY_FOR_REVIEW`
Role: FE
Repository: `/Users/lazuardifadhilah/Code/ordertrack-fe`
Base: `feat/TASK-010-fe-visual-polish`
Branch: `feat/TASK-010-fe-visual-polish`
Worktree: `/Users/lazuardifadhilah/Code/ordertrack-fe/.worktrees/visual-polish`

## Scope

Try a calmer navigation hierarchy based on user review:

- Compact shared header around 64px.
- Header contains brand, page context, user/session controls.
- Sidebar remains desktop navigation but becomes visually quiet and aligned.
- Sidebar contains a small `Workspace` label and primary destinations only.
- Remove the `Environment` block from the sidebar.
- Replace full purple active navigation treatment with a restrained active background/text/indicator.
- Remove decorative internal labels such as `ROUTE / OVERVIEW` where they do not aid navigation.
- Preserve mobile hamburger drawer behavior from TASK-011.

## Out of scope

- Backend, API, auth behavior, and content data.
- New dependencies.
- Production deploy or merge to `main`.
- Reworking the dashboard content panels.

## Acceptance criteria

1. Desktop header is compact and has one clear hierarchy.
2. Sidebar reads as primary navigation without competing with the header.
3. Active item is visually clear but not a large purple pill.
4. Environment/status metadata is removed from navigation chrome.
5. Mobile hamburger and drawer behavior remain intact.
6. No horizontal overflow at 1440px and 375px.
7. `npm run check`, `npm test`, `npm run build`, and `git diff --check` pass.
8. Fresh desktop and mobile screenshots are captured and inspected.

## Evidence

- FE commit: `c80db0c90a329d9298089ba65673385c71d237d7` (`feat(ui): quiet shell navigation [TASK-012]`).
- Desktop screenshot: `/Users/lazuardifadhilah/.hermes/cache/scratch/ordertrack-task-012-desktop.png` — 1440x900.
- Mobile screenshot: `/Users/lazuardifadhilah/.hermes/cache/scratch/ordertrack-task-012-mobile.png` — 375x812.
- Preview: `http://localhost:4321` returns HTTP 200 from the visual-polish worktree.
- Browser review: header/sidebar alignment, active navigation, mobile hamburger, and no horizontal overflow verified.

## Review note

Lower content continues below the mobile viewport as normal document scrolling; no horizontal clipping was observed. User visual review remains the merge gate.
