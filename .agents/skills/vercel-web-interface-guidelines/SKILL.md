---
name: vercel-web-interface-guidelines
description: Review semantic HTML, interaction, responsive content, typography, and web-interface quality before shipping.
---

# Web interface guidelines

Use as a final implementation review for the public web pages.

## Review
- Use buttons for actions and anchors for navigation; prefer native semantic HTML over ARIA substitutes.
- Give every form control a visible or programmatic label. Preserve paste and native keyboard behavior.
- Maintain a visible :focus-visible state; do not remove outlines without an equivalent replacement.
- Keep headings hierarchical, include a skip link, and make anchored headings visible when scrolled to.
- Respect prefers-reduced-motion and animate only deliberate, bounded properties.
- Use readable typography, typographic ellipsis, balanced headings, and tabular numerals for numeric data.
- Handle empty states and long or mixed-script content without clipping or horizontal page overflow.
- Ensure touch targets and spacing meet WCAG 2.2 AA requirements.
- Give images dimensions and appropriate alt text; decorative visuals must be hidden from assistive technology.
- Check locale-specific content and punctuation instead of imposing English defaults.

## Output
Report concrete file/line findings, severity, and the smallest supported correction. Never claim an automated audit passed unless it was run.

## Source inspiration
The review checklist is adapted from https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/web-design-guidelines. The upstream skill points to the Vercel Web Interface Guidelines snapshot; this local summary links to the source rather than redistributing its full checklist.
