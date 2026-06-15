## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.
## 2025-05-18 - Accessibility on Custom Selection Buttons
**Learning:** Custom interactive elements acting as toggle or selection buttons (e.g., plan or platform selectors) lack native state reporting to assistive technologies.
**Action:** Always add `aria-pressed={selected}` to accurately convey their active state to screen readers.
