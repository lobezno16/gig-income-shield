## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.
## 2025-06-11 - Add aria-pressed to custom selection elements
**Learning:** Custom interactive elements acting as toggle or selection buttons (e.g., plan or platform selectors) should use the `aria-pressed={selected}` attribute to accurately convey their active state to assistive technologies.
**Action:** Ensure `aria-pressed` is added to any custom button behaving as a toggle or radio-like selector.
