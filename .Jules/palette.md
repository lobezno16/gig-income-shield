## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.
## 2024-05-18 - Platform and Plan Toggle Buttons
**Learning:** Custom interactive elements acting as toggle or selection buttons (like platform and plan selectors in the registration flow) often lack proper ARIA states, making their active state invisible to screen readers.
**Action:** Always add `aria-pressed={selected}` to custom toggle buttons to ensure assistive technologies can convey their current state.
