## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.

## 2026-07-08 - Accessible custom selection buttons
**Learning:** Custom interactive elements acting as toggle or selection buttons (like plan selectors or filter tabs) often lack native state communication for screen readers.
**Action:** Always use the `aria-pressed` attribute on custom toggle or selection buttons to accurately convey their active state to assistive technologies.
