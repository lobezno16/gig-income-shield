## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.

## 2025-06-30 - ARIA pressed states on custom selection buttons
**Learning:** Custom interactive elements that act as toggle or selection buttons (e.g., plan selectors, platform selection, filter tabs) often rely purely on visual CSS changes (like borders, background color, or `is-active` classes) to show selection state, leaving screen reader users without context about which option is active.
**Action:** Always add `aria-pressed={selected}` (or equivalent state variable) to custom `<button>` elements used as toggles or single-select options to accurately convey their active state to assistive technologies.
