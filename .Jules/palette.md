## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.

## 2024-05-18 - Aria-pressed for Selection Buttons
**Learning:** For custom-built choice elements (like the platform and plan selection buttons) that use an active visual style rather than traditional radio buttons, screen readers cannot implicitly infer which option is selected without ARIA attributes.
**Action:** Ensure `aria-pressed={selected}` (or `aria-selected` depending on the role) is applied to all custom selection toggles within the design system and forms to convey their state clearly to assistive technologies.
