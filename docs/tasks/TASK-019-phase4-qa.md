# TASK-019 — Phase 4 E2E QA Gate

Status: **READY FOR DEV**
Role: QA
Worktree: `.worktrees/qa`
Branch: `feat/TASK-019-phase4-qa`

## Objective

Verify Phase 4 end-to-end integration across Backend and Frontend using automated tests and real browser automation.

## Scope & Flow Verification

1. **Backend Tests**: Run `npm test` in `ordertrack-be` (must pass 100%).
2. **Frontend Verification**: Run `npm run check` and `npm run build` in `ordertrack-fe`.
3. **E2E Browser Automated Flow**:
   - Step 1: Login as `purchasing@example.test`.
   - Step 2: Open Sales Order detail (`SO-2026-11-0001` or new SO converted from QTN).
   - Step 3: Create Vendor PO for Vendor `CV Dummy Supply` (or selected vendor).
   - Step 4: Verify SO status transitions to `PROCURING`.
   - Step 5: Login as `ga@example.test`.
   - Step 6: Open the Sales Order detail.
   - Step 7: Create Goods Receipt (partial or full qty).
   - Step 8: Verify SO status transitions to `PARTIAL_RECEIVED` or `GOODS_RECEIVED` and items progress indicators update.
4. **Evidence & Artifacts**:
   - Save screenshots to `docs/qa-evidence/phase4-*.png`.
   - Document verdict in `docs/QA-REPORT-006-phase4.md`.

## Acceptance Criteria

- All unit and integration tests pass.
- E2E flow verified with screenshots.
- QA Report status marked `PASS`.
