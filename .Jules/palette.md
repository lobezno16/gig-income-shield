## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.

## 2026-06-18 - ARIA State on Custom Selectors
**Learning:** Custom interactive elements (like plan or platform selectors) that act as toggle buttons must accurately convey their active state to screen readers.
**Action:** Use the `aria-pressed={selected}` attribute on these elements to ensure their selected state is accessible.
