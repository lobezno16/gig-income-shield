## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.
## 2024-05-27 - Added aria-pressed to custom selection buttons
**Learning:** Custom interactive elements that act as selectors/toggles (like plan or platform selectors) need `aria-pressed` to convey their active state to screen readers.
**Action:** Always add `aria-pressed={isSelected}` to buttons that function as toggles or single-select options.
