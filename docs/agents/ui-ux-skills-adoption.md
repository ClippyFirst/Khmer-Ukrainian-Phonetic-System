# UI/UX skill adoption for the Khmer public interface

**Date:** 2026-12-20  
**Purpose:** make the selected design, frontend, interaction, and accessibility procedures discoverable to coding agents working in this repository.

The project-local skills live in .agents/skills. They are concise, task-specific adaptations, not complete upstream repository installations. No upstream repository, launcher, helper script, framework, or runtime package is vendored. The instructions deliberately adapt to this repository's static HTML, CSS, JavaScript, Vite, and GitHub Pages architecture.

## Selected upstream sources

| Source | Pinned upstream snapshot | Adopted procedure | Local skill |
|---|---|---|---|
| nextlevelbuilder/ui-ux-pro-max-skill | 2d52958f3e7ff0c32b8955f2693b9a8fee6f3222 | Three-layer design tokens and consistent design-system decisions | khmer-design-system |
| pbakaus/impeccable | ba1ff6f68a9f5ac8b0ef3275214765a0ec41a83f | Redesign direction, hierarchy, responsive craft, contrast and state checks | impeccable-visual-craft |
| emilkowalski/skills | 82d613b20ae1ef6e8c1951232d8f8edabf784f95 | Purposeful motion, immediate feedback, bounded transitions | emil-design-engineering |
| vercel-labs/agent-skills | 18e8440f8e9eebe072fe1617bf19af957e942a97 | Semantic HTML, focus, forms, typography, responsive content review | vercel-web-interface-guidelines |
| addyosmani/agent-skills | 6d9652ef3c1d10676d2bd61284e66c86cd3c6b41 | Production UI construction and WCAG 2.2 AA review | addy-frontend-ui-engineering; addy-accessibility-engineering |

## Scope and compatibility

- Keep the current HTML/CSS/JavaScript stack and the existing application behavior.
- Do not add Tailwind, shadcn/ui, React, remote fonts, image services, analytics, or other runtime dependencies for this redesign.
- Keep all Khmer parsing, phonology, IPA adaptation, romanization, worker, and fallback code unchanged.
- Keep GitHub Pages as the only public hosting target.
- The visual direction is Khmer Heritage / Modern Research Interface: warm paper, deep Cambodian temple blue, restrained terracotta red and muted gold, with subtle Khmer architectural line art.
- Keep the service, system reference, and canonical methodology pages within one visual system.

## Licensing and attribution

The selected UI UX Pro Max, Emil Kowalski, and Addy Osmani repositories declare MIT licensing. Impeccable declares Apache-2.0. The Vercel Agent Skills repository did not expose a root LICENSE file in the inspected snapshot; therefore only a short independently worded checklist and an upstream reference are retained here, not its full skill or bundled guideline text.

All local skill files are project-specific summaries with upstream links and pinned commit references. No upstream source files, executable scripts, assets, or runtime code are copied.

## Verification boundary

The GitHub connector can write repository files and inspect hosted Actions, but it does not provide a project shell or a live browser session. Local skill discovery via the Skills CLI, local npm/python commands, screenshots, and manual screen-reader testing cannot be asserted from this environment. Use the hosted exact-commit CI and browser checks where available; keep manual visual/accessibility review explicitly open if no screenshot/browser evidence exists.
