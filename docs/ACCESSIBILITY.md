# Accessibility

The static showcase uses semantic landmarks, a skip link, visible focus outlines, descriptive link names, model-selection buttons with aria-pressed, status regions, table captions and scoped headers. Model selection is available by keyboard and emulated touch. The layout adapts to narrow viewports and uses a horizontally scrollable metric table rather than overflowing the page.

Automated Chromium checks cover 1440×900 and 390×844 layouts, skip-link focus, keyboard activation, selected state, aggregate matrix updates, reduced-motion preference, mobile tap and no horizontal page overflow. See [verification](VERIFICATION.md). These tests do not establish WCAG compliance, screen-reader compatibility, contrast conformance in every state, physical mobile hardware or all browsers.

When reviewing changes, navigate from the first Tab press, activate each model with Enter and Space, inspect focus visibility and ensure that no information depends solely on color. Check zoom and assistive technologies manually where available. Report accessibility problems without sharing personal or medical information via [support](../SUPPORT.md).
