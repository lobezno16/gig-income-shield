## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.

## 2024-06-02 - Conveying active state for custom select buttons
**Learning:** Custom interactive elements like platform or plan selectors acting as toggles miss a native way to convey their active status to screen readers, unlike native checkboxes or radio buttons.
**Action:** Always add `aria-pressed={selected}` to custom buttons acting as toggles or single-choice selectors to properly announce their active state.
