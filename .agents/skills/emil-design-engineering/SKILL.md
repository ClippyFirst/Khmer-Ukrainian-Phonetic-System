---
name: emil-design-engineering
description: Polish UI interactions and motion so controls feel immediate, predictable, and consistent.
---

# Design engineering

Apply when implementing or reviewing hover, focus, active, disclosure, and transition behavior.

## Rules
- Every animation must have a purpose: feedback, state indication, spatial continuity, or explaining a change.
- Frequent interactions should be immediate; avoid animation on high-frequency actions.
- Use short durations: roughly 100–160ms for press feedback and 125–250ms for small interface transitions.
- Prefer explicit properties and a responsive ease-out curve. Never use transition: all or ease-in for UI interactions.
- Use transform and opacity for motion where possible. Keep transitions interruptible.
- Give pressed controls a clear active response, and keep hover, focus, disabled, and loading states distinct.
- Honor prefers-reduced-motion globally.
- If motion does not improve understanding or feedback, remove it.

## Source inspiration
Adapted from https://github.com/emilkowalski/skills/tree/82d613b20ae1ef6e8c1951232d8f8edabf784f95/skills/emil-design-eng. Upstream repository license: MIT. No animation library or runtime dependency is included.
