## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.

## 2024-06-21 - Custom toggle/selection buttons accessibility
**Learning:** Custom interactive elements that act as toggle or selection buttons often miss conveying their active state to screen readers.
**Action:** Always add the `aria-pressed` attribute (e.g., `aria-pressed={selected}`) to custom selection buttons to properly announce their state to assistive technologies.
