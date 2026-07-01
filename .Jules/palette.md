## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.
## 2026-04-24 - Accessibility states for custom toggle buttons
**Learning:** Custom selection buttons (like platform or plan cards) that function as toggles or single-select options often lack proper state indication, making it impossible for screen reader users to know which option is currently selected.
**Action:** Always add `aria-pressed={selected}` to custom interactive elements acting as toggle or selection buttons to accurately convey their active state to assistive technologies.
