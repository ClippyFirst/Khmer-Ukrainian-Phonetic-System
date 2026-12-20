---
name: addy-frontend-ui-engineering
description: Build polished, responsive, maintainable interfaces with accessible native components and a coherent visual system.
---

# Frontend UI engineering

- Prefer composition and semantic HTML over over-configured components.
- Separate presentation from behavior; preserve the existing public API and stable DOM IDs.
- Use the existing stack and project commands. Do not add a framework, test runner, or type checker just to support a visual change.
- Build mobile-first layouts and verify breakpoints, zoom, overflow, focus, and real content.
- Use references as evidence, not templates. The product's own content, constraints, and identity determine the final interface.
- Avoid generic AI aesthetics: random purple gradients, oversized rounded cards, excessive shadows, stock card grids, and filler copy.
- Make states explicit: empty, loading, error, disabled, active, and populated.
- Keep the diff focused and inspect adjacent patterns before changing code.

Source inspiration: https://github.com/addyosmani/agent-skills/tree/6d9652ef3c1d10676d2bd61284e66c86cd3c6b41/skills/frontend-ui-engineering. Upstream repository license: MIT. This is a project-local summary, not a wholesale copy.
