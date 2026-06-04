## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.

## 2026-04-24 - Interactive toggle states for custom elements
**Learning:** Custom selection buttons or interactive elements acting as toggles (like platform or plan selectors) must properly communicate their active state programmatically to assistive technologies, beyond just visual cues.
**Action:** Always add `aria-pressed={selected}` to custom toggle buttons to convey their selected status.
