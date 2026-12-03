# ExeScope UI Design Plan

## Goal

Build a compact, clean, developer-focused desktop interface with a consistent visual language. Reuse global design tokens and shared components so a visual change is made once and propagates across all pages.

This document describes the UI architecture and planned workflow. Implemented parts are identified below; analysis and extraction behavior remain out of scope until separately implemented.

## Architecture

```text
src/exescope/ui/
|-- main_window.py
|-- design_system/
|   |-- tokens.py       # semantic colors, spacing, typography, sizing
|   `-- theme.py        # palettes, app-wide QSS, and system theme tracking
|-- components/
|   |-- buttons.py      # shared primary and navigation buttons
|   |-- cards.py        # shared section/card container
|   |-- forms.py        # shared labeled input patterns
|   `-- theme_selector.py
|-- shell/
|   |-- app_shell.py    # compact top bar, sidebar, and persistent page layout
|   `-- sidebar.py      # narrow shared navigation surface
`-- pages/
    `-- analyze_page.py # workflow composition; no local visual styles
```

## Ownership Rules

- **Tokens:** `design_system/tokens.py` is the single source for semantic color, spacing, typography, sizing, and corner-radius values.
- **Theme:** `design_system/theme.py` turns tokens into one application-wide QSS stylesheet, applied once during application startup.
- **Components:** `components/` owns shared widget behavior and object names/properties used by global QSS. Components do not define private colors or one-off styles.
- **Shell:** `shell/` owns the frameless window's token-styled one-pixel outer frame, draggable top app bar, app monogram, current-location breadcrumb, one-pixel themed divider, compact minimize/maximize/restore/close controls, and persistent page frame with a bounded, user-resizable sidebar.
- **Pages:** `pages/` composes shared components and standard Qt controls to implement workflows. The Analyze workspace uses a resizable vertical split with executable selection above File details and Activity tabs. Page titles are not repeated in page content; current location belongs in the top-bar breadcrumb. Pages do not use `setStyleSheet()`, hard-code visual values, or create page-specific component styles.
- **Forms:** Use standard Qt input controls with global styling. Wrap repeated label/help/input patterns in a shared form component.

## Design Guidance

- Keep the primary workflow visible and compact; show filesystem metadata and selection activity without implying that binary analysis is available.
- Use restrained semantic colors with clear contrast for background, surface, text, borders, accent, and status states.
- Keep button, input, card, navigation, and page spacing consistent through shared tokens.
- Represent loading, empty, error, and completed states using reusable patterns rather than page-specific styling.
- Keep Qt event handlers responsive; future long-running analysis work must run outside the GUI thread.
- Prefer standard Qt controls unless a custom component provides meaningful shared behavior or a necessary visual pattern.

## Theme Behavior

- First launch defaults to Dark. The selected Dark, Light, or System mode is persisted through `QSettings`.
- System mode follows Qt's `QStyleHints.colorSchemeChanged` signal. If the system scheme is unknown, Dark is used as the fallback.
- Theme palettes and global QSS are generated centrally by `ThemeManager`; pages and components never choose a palette locally.
- The Analyze page can select an `.exe` file and display filesystem metadata and session selection activity; it does not inspect executable contents.

## Change Workflow

1. Add or update semantic tokens in one place.
2. Update the global theme or shared component that consumes those tokens.
3. Compose the component in a page without local styles.
4. Check existing pages and states for consistent appearance.
5. Add focused tests for shared component behavior where practical.

## Current Status

- Implemented: dark/light semantic palettes, global stylesheet and Qt palette, persisted Dark/Light/System selector, OS theme signal tracking, compact shared typography and controls, shared buttons/cards/forms, a frameless window with a token-styled one-pixel outer border and draggable top app bar, supplied brand logo, `Home > Analyze` breadcrumb, visible one-pixel themed divider, compact icon-based minimize/maximize/restore/close controls, bounded resizable sidebar, resizable Analyze target/details/activity panels, filesystem metadata display, and session selection activity.
- Not implemented: executable-content inspection, extraction, scanning, analysis results, and decompiler/tool-runner workflows.
