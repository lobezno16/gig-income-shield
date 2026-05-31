## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.
## 2024-05-31 - Accessibility missing from custom selection buttons
**Learning:** Custom interactive elements acting as toggle or selection buttons (like the plan or platform selectors in registration) are often implemented using standard buttons but lack the `aria-pressed` attribute, preventing assistive technologies from knowing their active state.
**Action:** When inspecting or adding custom selection toggles, ensure the `aria-pressed={selected}` attribute is applied to the interactive element.
