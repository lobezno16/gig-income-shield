## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.

## 2024-06-01 - Accessible State for Custom Selection Elements
**Learning:** In the worker registration flow, custom card-based buttons are used for selecting options (like delivery platforms and coverage plans) instead of native radio inputs. Without explicit state indicators, screen reader users cannot perceive which option is currently active or selected.
**Action:** When creating or modifying custom interactive elements that act as toggle or selection buttons, ensure `aria-pressed={selected}` is applied to accurately convey their active state to assistive technologies.
