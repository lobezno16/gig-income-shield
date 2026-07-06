## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.
## 2024-07-24 - Accessibility improvements for toggle buttons
**Learning:** Found multiple instances of custom buttons acting as toggle/selection elements (e.g. platform selector, plan selector in registration flow, and filter tabs in admin dashboard) that lacked `aria-pressed` attributes. This leaves screen reader users unaware of the currently selected option among a set.
**Action:** Added `aria-pressed={selected}` state dynamically to these buttons. This ensures that their active/toggled state is accurately communicated to assistive technologies. Going forward, any interactive element acting as a toggle or selection must utilize the `aria-pressed` attribute.
