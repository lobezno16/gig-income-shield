## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.

## 2024-06-28 - Custom Toggle Buttons Accessibility
**Learning:** Custom selection buttons acting as toggles (e.g., plan or platform selectors) need explicit state conveyance for screen readers. Using visual styling alone (like borders or backgrounds) is insufficient for visually impaired users.
**Action:** Always add `aria-pressed={selected}` to `<button>` elements that function as toggles or single-select options in custom UI components.
