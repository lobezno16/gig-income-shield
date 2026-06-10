## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.

## 2024-06-10 - Accessibility toggles on registration selections
**Learning:** Custom interactive elements acting as toggle or selection buttons (like plan or platform selectors) are not announced as toggled/selected by default by screen readers.
**Action:** Always add `aria-pressed={selected}` to accurately convey their active state to assistive technologies.
