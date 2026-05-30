## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.
## 2024-05-30 - Custom toggle buttons lacking aria-pressed

**Learning:** Interactive `<button>` elements used for single-choice or toggle selections (like the platform and plan choices in the registration flow) often lack intrinsic state communication to screen readers when `className` or inline styles are used to show selection visually.
**Action:** Always add `aria-pressed={selected}` to custom interactive buttons that act as toggles or selection options to ensure assistive technologies can announce their active state.
