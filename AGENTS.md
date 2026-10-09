# AGENTS.md — Super Asian Wok

## Overview
Super Asian Wok is an ultra-luxury takeaway dining website featuring authentic Malaysian & Thai street cuisine and signature wok-hei culinary theatre.

## Project Structure
- index.html: Main landing page with hero, repertoire menu grid, philosophy section, and slide-out cart drawer.
- style.css: High-end typography, dark obsidian theme with gold accents, animations, responsive layouts, and accessibility styling.
- app.js: Dynamic menu rendering, interactive category filters, and stateful shopping cart selection system.
- assets/: Photography and visual media assets for all signature dishes, appetizers, entrees, desserts, and beverages.
- poster/: Large-format storefront window announcement poster (`poster.html`, `poster.css`, `render_poster.py`, and `dist/` PDF/PNG outputs).
- tests/: Automated end-to-end and UI regression tests.

## Development & Testing
- To run tests: pytest tests/
- Local preview: python -m http.server 8000
- Render storefront window poster: python3 poster/render_poster.py

## Token-Saving Workflow (Session Start)
1. Repomix: npx repomix . --output repomix-output.xml
2. Graphify: graphify update . --no-cluster
