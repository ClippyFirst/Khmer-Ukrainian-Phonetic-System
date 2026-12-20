---
name: addy-accessibility-engineering
description: Audit and remediate the public interface against WCAG 2.2 AA, using automated checks and manual keyboard review.
---

# Accessibility engineering

## Audit checklist
- Keyboard: all controls are reachable, ordered logically, visibly focused, and usable without traps.
- Screen readers: one clear page title, meaningful landmarks, hierarchical headings, descriptive links/buttons, labeled fields, and announced dynamic status updates.
- Visual: normal text contrast at least 4.5:1, large text and essential UI contrast at least 3:1; never communicate state by color alone.
- Forms: visible labels, clear instructions, specific inline errors, and no paste blocking.
- Content: declared language, descriptive title, meaningful empty state, and long content that remains usable at 200% zoom.
- Touch: meet WCAG 2.2 AA 24px target-size-or-spacing requirements; aim for 44px where practical.
- Motion: honor reduced motion and avoid flashing or unnecessary movement.
- Images: meaningful images need useful alternative text; decorative SVGs need assistive-technology hiding.

## Verification
Use the project's existing browser tests and pinned accessibility tooling when available. Automated checks are a smoke test, not proof of screen-reader conformance. Record any manual keyboard or assistive-technology checks that could not be performed.

Source inspiration: https://github.com/addyosmani/agent-skills/tree/6d9652ef3c1d10676d2bd61284e66c86cd3c6b41/skills/accessibility-engineering. Upstream repository license: MIT. This is a project-local summary, not a wholesale copy.
