## 2026-04-24 - Accessibility labels on admin dashboard selects
**Learning:** Native `<select>` elements used within control panels often miss explicit labels to save space, breaking screen reader navigation.
**Action:** Always add `aria-label` to standalone or inline `<select>` inputs used for filtering or controls when no explicit `<label>` element is present.

## 2024-06-09 - Accessible toggle buttons
**Learning:** Custom interactive elements that act as radio buttons or toggles (like the platform and plan cards in `Registration.tsx` that are styled as `<button>` elements) need an `aria-pressed` or `aria-checked` attribute to convey their active state to screen readers. Relying solely on visual cues like a background color change or border highlight makes them inaccessible.
**Action:** When creating custom `<button>` based toggles or selectable cards, always include `aria-pressed={selected}` (or `aria-checked` if acting like a radio group with `role="radio"`) to bind the visual selection state to the accessibility tree.
