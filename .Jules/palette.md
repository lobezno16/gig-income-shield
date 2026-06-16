## 2025-02-18 - Improve Custom Toggle Button Accessibility
**Learning:** Custom interactive elements acting as toggle or selection buttons (e.g., plan or platform selectors) need explicit state indicators for assistive technologies since native `<button>` tags don't inherently communicate toggled state without `aria-pressed` or `aria-selected`.
**Action:** Always verify that components mimicking toggle groups or radio selectors have `aria-pressed={selected}` applied to properly convey their active state to screen readers.
