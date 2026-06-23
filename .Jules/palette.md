## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.

## 2026-04-24 - Accessibility state on custom selection buttons
**Learning:** Custom interactive elements acting as toggle or selection buttons (like plan or platform selectors) miss out on native state communication, failing to convey their active state to assistive technologies.
**Action:** Always add `aria-pressed={selected}` attributes to custom buttons used for selections to accurately communicate their active toggle state to screen readers.
