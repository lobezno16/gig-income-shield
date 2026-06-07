## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.
## 2024-06-07 - Accessible Toggle Buttons
**Learning:** Custom interactive elements acting as toggle or selection buttons (like the platform and plan selectors in Registration.tsx) often miss critical accessibility attributes when built with standard HTML buttons. Without `aria-pressed`, screen readers announce them merely as buttons rather than communicating their active selection state to the user.
**Action:** Always add `aria-pressed={selected}` to any custom button component functioning as a toggle or exclusive selector to accurately reflect its state to assistive technologies.
