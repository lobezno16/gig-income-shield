## 2024-08-01 - Accessible Toggle Buttons
**Learning:** Custom interactive elements acting as toggle or selection buttons (e.g., plan or platform selectors) must use the `aria-pressed={selected}` attribute to accurately convey their active state to assistive technologies, ensuring screen readers announce them properly as toggle buttons.
**Action:** When creating or reviewing custom selection UI elements (like cards acting as radio buttons), ensure `aria-pressed` is dynamically bound to the selection state.
