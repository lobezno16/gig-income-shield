## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.
## 2026-06-14 - aria-pressed on custom toggle buttons
**Learning:** Custom interactive elements acting as toggle or selection buttons (like platform or plan selectors in the worker registration flow) were missing the `aria-pressed` attribute, failing to convey their active state to screen readers.
**Action:** Always add `aria-pressed={selected}` to any custom button component functioning as a toggle or selection option to ensure accessibility.
