## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.

## 2023-10-25 - Use aria-pressed for Toggle Buttons
**Learning:** Custom selection buttons that behave as toggles or radios (e.g., plan/platform selectors) miss explicit state indicators for screen readers.
**Action:** Always add `aria-pressed={selected}` to custom buttons acting as selectable or toggleable items so their state is conveyed accurately to assistive technology.
