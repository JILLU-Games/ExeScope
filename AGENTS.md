# ExeScope Agent Rules

## Global UI Design System

- All ExeScope UI colors, typography, spacing, sizing, borders, and reusable visual styles must come from `src/exescope/ui/design_system/tokens.py` and `theme.py`.
- Apply the global theme once when the `QApplication` starts. Do not add page-level or one-off `setStyleSheet()` calls, inline QSS, or hard-coded visual values in pages and widgets.
- Pages must compose shared components from `src/exescope/ui/components/` and standard Qt controls. They must not define their own visual design or duplicate component styling.
- Put shared shell, sidebar, and navigation UI in `src/exescope/ui/shell/`. Put reusable custom controls in `components/`; add a component only when it provides repeated UI or useful shared behavior.
- If a page needs a visual variant, add a semantic token or reusable component variant in the design system. Do not solve it with a page-specific override.
- Keep page modules focused on layout and workflow composition. Keep visual constants and QSS selectors centralized, and use tokens for layout spacing as well as stylesheet values.
- When changing the design system, check all existing consumers and update the shared source so the change remains consistent throughout the app.

See `project/UI_DESIGN_PLAN.md` for the intended component structure and implementation status.

## Clean, Compact UI Copy

- Keep visible UI text only when it is needed to identify a feature, control, action, state, validation issue, or safety limitation.
- Remove decorative taglines, redundant subtitles/descriptions, duplicate status notices, implementation-roadmap text, and other copy that does not help complete the current workflow.
- Prefer concise labels and compact layouts. Keep typography and spacing modest, using shared design-system tokens; do not shrink text below comfortable readability or remove accessibility-critical names and feedback.
- Use a compact global scale for page and section headers, body text, buttons, controls, and layout spacing. Reduce oversized hierarchy and padding consistently through shared tokens rather than page-specific overrides.
- Keep desktop pages inside a compact shared shell with a top app bar and narrow left navigation sidebar. Place the current-location breadcrumb in the top bar and workflow navigation in the sidebar.
- Use a token-sized splitter for user-resizable sidebars; keep a visible 1px sidebar divider and enforce comfortable minimum and maximum widths.
- Keep frameless application windows inside a shared 1px outer border frame styled from the design tokens.
- Do not put page titles inside page content. Show the current location only in the top bar as a concise breadcrumb, beginning with `Home` (for example, `Home > Analyze`). Keep breadcrumb text small and use the shared design tokens.
- Do not expose placeholder copy for features that are not implemented. Clearly communicate a limitation only when omitting it could mislead the user about an available action or result.
