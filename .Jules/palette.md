## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.

## 2024-06-19 - Accessibility state for custom selection buttons
**Learning:** Custom interactive elements that act as toggle or selection buttons (e.g., plan or platform selectors) often lack accessibility attributes to convey their active state to assistive technologies, making it difficult for screen reader users to know which option is currently selected.
**Action:** Always add the `aria-pressed={selected}` attribute to custom `<button>` elements used for toggling or selection to accurately convey their active state to assistive technologies.
