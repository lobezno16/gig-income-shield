## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.
## 2026-07-04 - Custom Toggle Buttons Accessibility
**Learning:** Custom interactive elements acting as toggle or selection buttons (e.g., plan selectors, platform selectors) require the `aria-pressed` attribute to convey their active state to screen readers.
**Action:** Always include `aria-pressed={selected}` on custom selection buttons.
