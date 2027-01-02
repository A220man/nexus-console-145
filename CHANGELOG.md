# Changelog

## 1.13.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.12.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.11.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.8.0 — work-in-progress checkpoint

- **sloplint**: Theme descriptions updated to pass Floor rules cliche-phrases checks
  - `clean-minimal`: "Content-first with zero decoration" → "Minimalist design system"
  - `editorial-magazine`: "Storytelling through visual hierarchy" → "Visual hierarchy emphasis"
  - `technical-docs`: "Built for documentation and specs" → "Documentation-focused architecture"
- Static checks now report FINISH with 0 failures across all 6 themes

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

- **sloplint**: Fixed cliche-phrases detection to scan full theme content instead of only `## Usage Notes` section. Previously all themes incorrectly passed FINISH. Now correctly detects: `clean-minimal` (content-first, zero decoration), `editorial-magazine` (storytelling), `technical-docs` (built for).

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.2.0 — work-in-progress checkpoint

### theme-system
- Theme CLI (`scripts/theme.mjs`) with deal, draw, scaffold, validate, list commands
- 6 themes across 3 genres: clean (clean-minimal), expressive (editorial-magazine, warm-organic, brutalist), technical (technical-docs, dark-mode-first)
- Theme index (`references/themes/index.json`) and individual theme files with design tokens
- Theme deal: selects 3 themes, optionally filtered by genre
- Theme draw: infers page anatomy from job description
- Theme scaffold: emits tokens.css and base.css for a theme
- Theme validate: checks theme file contract for required tokens
- Tests for theme system (`tests/test_theme.py`)

Partial code published for continued development. Known issues: STATUS.md.
## 1.1.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.0.0 — work-in-progress checkpoint

### core-skeleton
- FastAPI/React skeleton with install script
- FastAPI backend with `/health`, `/api/themes`, `/api/themes/deal` endpoints
- React frontend with theme listing and deal functionality
- Install script (`scripts/install.mjs`) validates source structure and copies skill files
- Tests for backend (`tests/test_backend.py`) and install script (`tests/test_install.py`)
- TypeScript configuration for frontend (`tsconfig.json`, `tsconfig.node.json`)
- Frontend styling (`src/App.css`, `src/index.css`)

Partial code published for continued development. Known issues: STATUS.md.
