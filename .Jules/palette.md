## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.

## 2026-04-24 - Accessibility states on custom toggle/selection buttons
**Learning:** Custom interactive elements acting as toggle or selection buttons (like platform or plan selectors) often lack explicit active state for screen readers, relying solely on visual styling (like borders or background colors).
**Action:** Always add `aria-pressed={selected}` to custom `<button>` elements used as toggles or single-choice selection options to accurately convey their active state to assistive technologies.
