---
name: impeccable-visual-craft
description: Redesign or refine a web interface with a clear visual point of view, precise hierarchy, and production-level finish.
---

# Impeccable visual craft

Use for a full visual redesign or a substantial refinement of an existing interface.

## Workflow
1. Identify the surface's job and mode: this project is an interactive research tool plus read-oriented system and methodology references.
2. Preserve product truth, scientific caveats, controls, navigation, and all working functionality. Replace the old visual treatment rather than layering random decoration over it.
3. Establish one coherent visual world and apply it consistently to all public pages.
4. Prioritize first-viewport hierarchy, input discoverability, result hierarchy, wayfinding, responsive behavior, and visible states.
5. Before each edit, inspect the relevant markup and existing CSS. Keep changes local and avoid speculative abstractions.
6. Verify rendered pages at desktop and mobile sizes when a browser is available. If not, use static checks and hosted browser CI, and state that manual visual inspection remains outstanding.

## Craft floor
- Body copy should remain comfortably readable, with a 65–75 character measure where practical.
- Normal text contrast: at least 4.5:1; large text: at least 3:1.
- Check spacing rhythm, real content wrapping, table overflow, focus rings, selection, caret, and keyboard states.
- Account for empty, loading, error, disabled, and populated states.
- Use deliberate transitions on named properties only; respect reduced motion.
- Do not use generic card grids as a substitute for hierarchy, gratuitous eyebrow labels, gradient text, hard offset shadows, glass effects, or emoji as interface icons.
- Decorative architecture must remain subtle and be hidden from assistive technology.

## Source inspiration
Adapted from the redesign and craft-floor guidance in https://github.com/pbakaus/impeccable/tree/ba1ff6f68a9f5ac8b0ef3275214765a0ec41a83f. Upstream license: Apache-2.0. This project-local skill does not include the upstream launcher or scripts.
