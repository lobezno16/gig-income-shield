## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.
## 2024-06-26 - Adding aria-pressed to custom selection buttons
**Learning:** Custom interactive elements that act as toggle or selection buttons (like plan or platform selectors) need explicit `aria-pressed={selected}` attributes. Without this, screen readers only announce them as 'button' and users cannot perceive their active/selected state.
**Action:** Always verify that custom selection buttons use `aria-pressed` to accurately convey their state to assistive technologies.
