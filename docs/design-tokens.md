# Design Tokens — OrderTrack

Source: `stitch_ordertrack_b2b_dashboard/industrial_terminal/DESIGN.md` and Stitch screen references.
Role: visual guidance for FE, not a pixel-perfect markup contract.

## Direction

Industrial operational terminal: dense information, sharp structure, zero-radius controls, 1px borders, no ambient shadows or blur. Prefer clear hierarchy and scanability over decoration.

## Core colors

| Token | Value | Use |
|---|---|---|
| `surface` | `#FAF8FF` | page canvas |
| `surface-container-lowest` | `#FFFFFF` | working panels/cards |
| `surface-container-low` | `#F2F3FF` | recessed surfaces |
| `surface-container` | `#EAEDFF` | secondary panel surface |
| `surface-container-high` | `#E2E7FF` | active/recessed control surface |
| `on-surface` | `#131B2E` | primary text |
| `on-surface-variant` | `#464553` | secondary text |
| `outline` | `#777584` | structural outline |
| `outline-variant` | `#C8C4D5` | subtle border |
| `primary` | `#1F108E` | focus/active interaction |
| `primary-container` | `#3730A3` | primary action |
| `on-primary` | `#FFFFFF` | primary action text |
| `error` | `#BA1A1A` | errors |

## Status colors

| Meaning | Background | Border | Text |
|---|---|---|---|
| Draft | `#F1F5F9` | `#CBD5E1` | `#475569` |
| In progress | `#EFF6FF` | `#93C5FD` | `#1D4ED8` |
| Waiting / overdue | `#FFFBEB` | `#FCD34D` | `#B45309` |
| Done / paid | `#ECFDF5` | `#6EE7B7` | `#047857` |
| Problem | `#FEF2F2` | `#FCA5A5` | `#B91C1C` |

## Typography

- Headings and display: `Space Grotesk`, weight 600–700.
- Body, labels, metadata, and numbers: `Geist`.
- Currency and identifiers use tabular numerals (`font-variant-numeric: tabular-nums`).
- Small operational labels are uppercase with expanded letter spacing.

## Layout

- Desktop: 240px utility rail, 12-column workspace, 16px gutters, 24px outer margin.
- Tablet: 64px icon rail, 8-column workspace, 16px margin.
- Mobile: single column, 12px outer margin; tables become key-value ledger blocks.
- Base spacing: `4px`, `8px`, `12px`, `20px`, `32px`.
- Controls: 36px dense input height where practical.
- Shapes: `border-radius: 0` for buttons, inputs, cards, badges, tables, and modals.
- Borders: structural 1px borders; depth comes from surface stepping, not blur.

## FE rules

- Stitch HTML/CSS is inspiration only. Rebuild semantic, reusable React components.
- Keep the interface responsive and keyboard-usable; never trade accessibility for visual matching.
- Use dummy data only until the API contract for a screen exists.
- If SPEC and the visual reference conflict, follow SPEC and report the visual deviation.
