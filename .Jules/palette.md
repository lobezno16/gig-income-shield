## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.

## 2024-05-28 - Custom toggle/selection buttons accessibility
**Learning:** Custom interactive elements that act as toggle or selection buttons (e.g., plan or platform selectors) need explicit state indicators for screen readers, otherwise users won't know which option is currently selected.
**Action:** Always add `aria-pressed={selected}` to custom buttons that function as state toggles or single-choice selectors.
