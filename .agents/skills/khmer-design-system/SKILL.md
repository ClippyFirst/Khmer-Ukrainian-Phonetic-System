---
name: khmer-design-system
description: Establish and evolve a cohesive design-token system for the Khmer–Ukrainian research interface without introducing a new UI framework.
---

# Khmer design system

Use this skill when creating or changing the visual language across the service, system reference, or methodology pages.

## Required approach
- Inspect the existing HTML, CSS, routes, content, and interactions before changing the design.
- Keep product truth, all existing user-facing information, input/output IDs, and application behavior intact.
- Use three token layers: primitive values, semantic roles, and component-level aliases. Keep them in CSS custom properties.
- Use the existing plain HTML, JavaScript, and CSS stack. Do not introduce React, Tailwind, shadcn, component packages, remote fonts, analytics, or runtime services merely for styling.
- Build a distinct Cambodian/Khmer-inspired visual identity from restrained architectural geometry, warm paper, deep temple blue, terracotta red, and muted gold. Avoid generic gradients, random iconography, or decorative overload.
- Make the same token system work on all public pages and at narrow widths.
- Keep Khmer glyphs, IPA typography, Ukrainian output, and long research tables legible.

## Quality gates
- Check normal-text contrast at 4.5:1 and large-text/UI contrast at 3:1.
- Define a consistent spacing, type, border, and radius scale.
- Preserve visible keyboard focus and 44px practical control heights.
- Test realistic long text, tables, and narrow viewports.
- Prefer native semantic elements and existing project patterns.

## Source inspiration
Adapted from the design-system guidance in https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/2d52958f3e7ff0c32b8955f2693b9a8fee6f3222. The upstream repository is MIT-licensed; this project-local skill is a concise adaptation, not a bundled copy of its scripts or repository.
