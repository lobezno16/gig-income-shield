## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.
## 2024-05-24 - Accessibility states for Custom Toggles
**Learning:** Custom interactive elements built out of standard HTML buttons (e.g. platform/plan toggles in Registration) do not natively convey their active 'selected' state to assistive tech, requiring explicit `aria-pressed` properties. Furthermore, disabled states on buttons don't inherit expected visual cues (opacity/cursor) by default, requiring inline styles or CSS modifications to visually denote inactivity.
**Action:** Always verify that 'toggle' behaviors on generic components correctly utilize `aria-pressed={selected}` and that `disabled` properties include related visual feedback like `opacity` and `cursor: not-allowed` in this app's design system.
