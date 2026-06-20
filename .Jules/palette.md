## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.
## 2026-06-20 - Accessibility state for toggle buttons\n**Learning:** Custom toggle buttons used for selecting platforms or plans need `aria-pressed` attributes to communicate their active state to screen readers.\n**Action:** Always add `aria-pressed={isSelected}` to custom interactive `button` elements that act as toggles or single-select options.
