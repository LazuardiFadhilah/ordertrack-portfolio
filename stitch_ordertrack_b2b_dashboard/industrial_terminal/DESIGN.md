---
name: Industrial Terminal
colors:
  surface: '#faf8ff'
  surface-dim: '#d2d9f4'
  surface-bright: '#faf8ff'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f2f3ff'
  surface-container: '#eaedff'
  surface-container-high: '#e2e7ff'
  surface-container-highest: '#dae2fd'
  on-surface: '#131b2e'
  on-surface-variant: '#464553'
  inverse-surface: '#283044'
  inverse-on-surface: '#eef0ff'
  outline: '#777584'
  outline-variant: '#c8c4d5'
  surface-tint: '#544fc0'
  primary: '#1f108e'
  on-primary: '#ffffff'
  primary-container: '#3730a3'
  on-primary-container: '#a9a7ff'
  inverse-primary: '#c3c0ff'
  secondary: '#515f74'
  on-secondary: '#ffffff'
  secondary-container: '#d5e3fc'
  on-secondary-container: '#57657a'
  tertiary: '#511c00'
  on-tertiary: '#ffffff'
  tertiary-container: '#752c00'
  on-tertiary-container: '#fe9562'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#e2dfff'
  primary-fixed-dim: '#c3c0ff'
  on-primary-fixed: '#0f0069'
  on-primary-fixed-variant: '#3b35a7'
  secondary-fixed: '#d5e3fc'
  secondary-fixed-dim: '#b9c7df'
  on-secondary-fixed: '#0d1c2e'
  on-secondary-fixed-variant: '#3a485b'
  tertiary-fixed: '#ffdbcc'
  tertiary-fixed-dim: '#ffb694'
  on-tertiary-fixed: '#351000'
  on-tertiary-fixed-variant: '#7a3003'
  background: '#faf8ff'
  on-background: '#131b2e'
  surface-variant: '#dae2fd'
typography:
  display-lg:
    fontFamily: Space Grotesk
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.03em
  headline-lg:
    fontFamily: Space Grotesk
    fontSize: 24px
    fontWeight: '700'
    lineHeight: 32px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Space Grotesk
    fontSize: 18px
    fontWeight: '600'
    lineHeight: 24px
    letterSpacing: -0.01em
  headline-sm:
    fontFamily: Space Grotesk
    fontSize: 14px
    fontWeight: '600'
    lineHeight: 20px
    letterSpacing: 0em
  body-lg:
    fontFamily: Geist
    fontSize: 15px
    fontWeight: '400'
    lineHeight: 22px
    letterSpacing: 0em
  body-md:
    fontFamily: Geist
    fontSize: 13px
    fontWeight: '400'
    lineHeight: 18px
    letterSpacing: 0em
  body-sm:
    fontFamily: Geist
    fontSize: 11px
    fontWeight: '400'
    lineHeight: 16px
    letterSpacing: 0.01em
  label-md:
    fontFamily: Geist
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
    letterSpacing: 0.02em
  label-sm:
    fontFamily: Geist
    fontSize: 10px
    fontWeight: '600'
    lineHeight: 14px
    letterSpacing: 0.06em
  code-num:
    fontFamily: Geist
    fontSize: 13px
    fontWeight: '500'
    lineHeight: 18px
    letterSpacing: -0.01em
spacing:
  gutter: 1rem
  margin: 1.5rem
  space-xs: 0.25rem
  space-sm: 0.5rem
  space-md: 0.75rem
  space-lg: 1.25rem
  space-xl: 2rem
---

## Brand & Style

The design system projects mission-critical reliability, uncompromising technical precision, and industrial velocity. Designed specifically for high-throughput enterprise order-to-cash workflows, it treats data as an operational asset where latency, ambiguity, and superfluous decoration are eliminated. 

The aesthetic is an experimental union of Brutalist square structure and refined utilitarian terminal architecture. Every element adheres to an exacting, monolithic rhythm: razor-sharp corners, architectural 1px dividing borders, dense spatial economy, and calculated typographic scale. The interface evokes the authoritative gravitas of financial market switchboards and logistical flight control desks, empowering enterprise operators to audit high-volume Rupiah pipelines with absolute structural clarity.

## Colors

The palette balances a deliberate, commanding deep indigo core against architectural slate structural values and strict functional status indicators.

- **Primary (`#3730A3`)**: Deep technical indigo. Applied to primary execution points, active tab registers, focused input bounds, and anchor navigation markers.
- **Secondary (`#475569`)**: Industrial slate steel. Dictates secondary utility controls, metadata headers, column classifications, and structural demarcations.
- **Surface & Backgrounds**: The foundation relies on a crystalline white (`#FFFFFF`) working canvas, offset by an operational slate-tinted canvas backdrop (`#F8FAFC`) and alternating data grid tracks (`#F1F5F9`).
- **Dividers & Structural Borders**: Strict 1px borders rendered in calibrated slate (`#E2E8F0` and `#CBD5E1`), organizing data fields into absolute structural matrices.
- **Operational Semantics**:
  - `Draft`: Neutral slate (`#64748B`) on cool ash surface (`#F1F5F9`).
  - `In Progress`: Metric cobalt (`#2563EB`) on crisp sky surface (`#EFF6FF`).
  - `Waiting / Overdue Risk`: Warning amber (`#D97706`) on parchment amber surface (`#FFFBEB`).
  - `Done / Paid`: Operational emerald (`#059669`) on mint surface (`#ECFDF5`).
  - `Problem / Kendala`: Critical crimson (`#DC2626`) on pale coral surface (`#FEF2F2`).

## Typography

Typographic hierarchy enforces strict scannability across dense data surfaces. 

`Space Grotesk` delivers an assertive, mechanical presence across display titles, metric scorecards, ledger headers, and section boundaries. Its geometric quirks reinforce the brutalist technical terminal ethos.

`Geist` governs content density: tabular figures, execution logs, and data rows. Tabular numerals (`tnum`) must be enforced globally for financial currency displays (`Rp`) and order identifiers to maintain uninterrupted vertical alignment throughout the ledger. All technical metadata, statuses, and field titles are styled in uppercase through `label-sm` with widened letter-spacing to mirror industrial telemetry readouts.

## Layout & Spacing

The layout operates on a strict multi-pane modular grid system designed for complete operational visibility without extraneous scroll travel. 

- **Desktop (1280px+)**: A fixed 240px utility rail on the left, an analytical KPI dock at the top, and a high-density 12-column split data pane below (16px gutters, 24px margins). Cells prefer compact vertical padding to maximize visible records per viewport.
- **Tablet (768px - 1279px)**: Side rail compresses to an icon-only 64px structural column; workspace shifts to an 8-column layout with 16px margins. 
- **Mobile (<768px)**: Collapses to a single-column flow with 12px outer canvas margins. Dense transactional tables convert to vertical key-value ledger modules.

Spacing tokens prioritize compact internal gaps (`space-xs` to `space-md`) within functional groups, while structural panels and macro sections are locked by clear boundaries using `space-lg` and `space-xl`.

## Elevation & Depth

This design system deliberately rejects ambient drop shadows, soft blurs, and skeuomorphic layered diffusions. Depth is produced entirely through structural containment, tonal plane stepping, and crisp 1px borders.

1. **Base Ground**: `#F8FAFC` provides the foundational canvas level.
2. **Operational Tier**: `#FFFFFF` creates the working workspace plane, encased in a hard `1px solid #CBD5E1` border.
3. **Sub-panel Tier**: Recessed panels, data table heads, and metadata wells use `#F1F5F9` framed with `1px solid #E2E8F0`.
4. **Interactive Overlays & Flyouts**: Modals and dropdown inspect panels rest directly on the working canvas bounded by a prominent `1px solid #0F172A` structural outline, paired with an offset non-blurred industrial shadow: `4px 4px 0px 0px #0F172A`.

## Shapes

The geometric framework is strictly zero-radius (`roundedness: 0`). 

Every element—including buttons, input containers, data cells, badges, modals, and metric frames—terminates in pure 90-degree right angles. This architectural discipline maximizes pixel efficiency, delivers clear tabular alignments across multi-dimensional matrices, and reinforces the mission-critical terminal environment.

## Components

### Buttons
- **Primary**: Solid `#3730A3` background, pure white text, 0px radius, 1px border (`#3730A3`). Active state snaps to `#1E1B4B`. Padding: 8px 16px.
- **Secondary**: Crisp white surface with 1px border (`#475569`), slate text (`#0F172A`). Hover transitions to `#F1F5F9`.
- **Destructive**: Sharp 1px border and fill using `#DC2626`, white text.
- **State**: Focus states leverage a 2px offset solid outline in `#3730A3` without soft glows.

### Status Chips (Indikator Status)
Square-cut micro-tags (`0px` radius) utilizing a subtle colored ground, strict 1px matched borders, uppercase Geist label font (`label-sm`), and a 6px square status indicator dot:
- **Draft**: Background `#F1F5F9`, border `#CBD5E1`, text `#475569`.
- **In Progress**: Background `#EFF6FF`, border `#93C5FD`, text `#1D4ED8`.
- **Waiting / Overdue Risk**: Background `#FFFBEB`, border `#FCD34D`, text `#B45309`.
- **Done / Paid**: Background `#ECFDF5`, border `#6EE7B7`, text `#047857`.
- **Problem / Kendala**: Background `#FEF2F2`, border `#FCA5A5`, text `#B91C1C`.

### Cards & Ledger Containers
Sharp-edged surfaces (`#FFFFFF`) bound by `1px solid #E2E8F0`. Header bands feature a flat `#F8FAFC` top strip carrying the section title in `Space Grotesk` (`headline-sm`) accompanied by an operational identifier code.

### Input Fields & Search Bars
Zero-radius white boxes with `1px solid #CBD5E1` framing. Height: 36px for dense terminal operation. Typography: `body-md` Geist. Focus shifts border to `1px solid #3730A3` with a zero-radius inner inset line. Currency inputs display a dedicated, slate-filled prefix block reading `Rp` locked by a right border.

### Checkboxes & Selection Controls
Sharp 16x16px boxes with a 1px solid slate perimeter. When checked, the background fills with `#3730A3` displaying a crisp geometric check glyph.

### Data Tables (Daftar Pesanan & Kas)
Monolithic data grid layout. Headers are pinned `#F8FAFC` with uppercase slate labels and 1px bottom border. Numerical monetary values (`Rp`) are right-aligned using tabular figures. Alternate row striping using `#FFFFFF` and `#F8FAFC` guarantees readability across wide enterprise displays.