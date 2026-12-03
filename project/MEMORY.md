# ExeScope Project Memory

> Last verified: 2026-10-07. This file records confirmed repository state. Planned capabilities are explicitly labeled and must not be represented as implemented.

## Project Overview

ExeScope is the canonical project name for this early-planning open-source desktop UI project. It is intended to help developers inspect Windows executables and extract recoverable files and metadata. The initial focus is on Python applications packaged with PyInstaller or compiled with Nuitka.

The repository has a minimal runnable PySide6 shell. Executable analysis, extraction, and scanning described in the README are still planned and unavailable.

## Tech Stack & Dependencies

- **Language:** Python 3.10+.
- **UI framework:** PySide6, declared as `PySide6>=6.8,<7` in `pyproject.toml`.
- **Packaging:** `pyproject.toml` with setuptools and a `src/` package layout.
- **Analysis libraries/tools:** None integrated. Candidate directions in `README.md` include PE parsers, PyInstaller-focused extractors, archive/resource utilities, and YARA-compatible scanning. Specific tools, versions, and licenses remain undecided.
- **Database:** None present or planned in current documentation.
- **Tests:** Standard-library `unittest`; package, UI composition, and theme-switching smoke tests exist.
- **Startup validation:** The offscreen PySide6 app-shell smoke test confirms the window initializes in the current environment; that check includes a dark default theme state and a 900x580 default window size.
- **Platform support:** Windows executables are the intended analysis input. The application host platform and supported OS matrix have not been decided.

Do not infer installed dependencies from the product goals. PySide6 is declared as a runtime dependency, but may not be installed in a given environment. Analysis dependencies remain undecided.

## Architecture & Folder Structure

The starter application includes a shared design system and compositional UI shell; executable-analysis business modules are not implemented. Current repository layout:

```text
.
|-- .github/
|   |-- copilot-instructions.md
|   |-- ISSUE_TEMPLATE/
|   |   |-- bug_report.md
|   |   `-- feature_request.md
|   `-- PULL_REQUEST_TEMPLATE.md
|-- AGENTS.md
|-- .gitignore
|-- CHANGELOG.md
|-- CODE_OF_CONDUCT.md
|-- CONTRIBUTING.md
|-- LICENSE
|-- README.md
|-- run.bat
|-- SECURITY.md
|-- SUPPORT.md
|-- pyproject.toml
|-- src/
|   `-- exescope/
|       |-- __init__.py
|       |-- __main__.py
|       |-- analyzers/
|       |   `-- __init__.py
|       |-- core/
|       |   `-- __init__.py
|       |-- extraction/
|       |   `-- __init__.py
|       |-- reporting/
|       |   `-- __init__.py
|       |-- security/
|       |   `-- __init__.py
|       `-- ui/
|           |-- __init__.py
|           |-- main_window.py
|           |-- design_system/
|           |   |-- __init__.py
|           |   |-- tokens.py
|           |   `-- theme.py
|           |-- components/
|           |   |-- __init__.py
|           |   |-- buttons.py
|           |   |-- cards.py
|           |   |-- forms.py
|           |   `-- theme_selector.py
|           |-- shell/
|           |   |-- __init__.py
|           |   |-- app_shell.py
|           |   `-- sidebar.py
|           `-- pages/
|               |-- __init__.py
|               `-- analyze_page.py
|-- tests/
|   |-- unit/
|   |   |-- test_package.py
|   |   `-- test_ui_shell.py
|   |-- integration/
|   |   `-- README.md
|   `-- fixtures/
|       `-- README.md
|-- project/
	|-- AI_INSTRUCTIONS.md
	|-- MEMORY.md
	|-- UI_DESIGN_PLAN.md
	`-- README.md
```

The UI uses dark/light semantic palettes in `design_system/tokens.py`, a persisted Dark/Light/System manager and app-wide stylesheet in `design_system/theme.py`, reusable controls in `components/`, persistent navigation in `shell/`, and workflow composition in `pages/`. The Light palette uses neutral light surfaces, dark slate text, and light sidebar states; Dark and Light tokens feed the same global stylesheet. Supplied logo and multi-size icon assets live in `ui/brand/`, are loaded through `ui/brand_assets.py`, and are included in built packages. Primary buttons use a muted blue with coordinated hover and pressed shades; global accent states use theme-specific tones. The compact 34px title bar vertically centers its logo, breadcrumb, and full-height window control buttons, which align flush to the right edge with no gaps; close hover uses a neutral raised surface and theme-aware error icon. The Analyze workspace uses a resizable vertical split with a target picker above a full-width themed tab panel, filesystem details, and a session activity log; the sidebar splitter retains a 6px drag target with a single 1px theme-aware divider and no separate gutter. The main content wrapper has no inset at the sidebar-facing edge and uses compact 5px padding on its other edges. It reads only filesystem metadata and does not inspect executable contents. Theme-selector options render in a token-styled child popup constrained to the app frame, exactly matching the trigger width and opening flush above it when space permits; combo popups and QMenu context menus use deep/light surfaces, subtle borders, compact rows, and muted hover/checked states. Shared controls use a 24px height; sidebar content uses 4px internal spacing. System mode follows Qt's OS color-scheme signal; Unknown falls back to Dark. Root `AGENTS.md` prohibits page-local visual styling. `run.bat` prefers `.venv` and otherwise falls back to an available Python command. Analysis adapters remain unimplemented.

## Business Logic & Features

### Implemented

- Project, contribution, community, security, and support documentation.
- GitHub issue and pull-request Markdown templates.
- MIT licensing text.
- Installable Python package metadata and a minimal PySide6 main-window shell with 24px shared controls and compact sidebar spacing.
- Dark-first global theme with Light/System modes, neutral borders and compact sidebar navigation states (muted inactive text, subtle hover, outlined active item with accent indicator); globally compact button/dropdown padding with 24px controls; token-styled combo/context menus with compact rows, neutral borders, and subdued selection states; a visibly darker title bar with tested contrast from the page in both palettes; compact shared typography/spacing/control tokens and global dropdown styling with a directly painted arrow and sidebar-aware theme selector states; reusable button/card/form/theme-selector components; supplied compact logo in the top bar and multi-size application/window icon; a frameless main window inside a token-styled 1px outer border, with draggable top bar, visible one-pixel themed header divider, compact icon-based minimize/maximize/restore/close controls, small `Home > Analyze` breadcrumb, bounded resizable sidebar with a 1px right border, and an Analyze page without an in-content page title.
- Root `AGENTS.md` enforces global design tokens and reusable component styling.
- UI architecture documented in `project/UI_DESIGN_PLAN.md`.
- A Windows `run.bat` development launcher.
- Standard-library package, offscreen UI-shell, and theme-switching smoke tests.
- Public `ThemeManager.theme_mode` compatibility property restored so the app shell and theme controls can query the active mode reliably.
- No executable inspection, extraction, scanner, or analysis adapter.

### Planned

- Identify Windows PE files and inspect headers, sections, imports, resources, and metadata.
- Detect PyInstaller and Nuitka builds, show confidence/limitations, and expose recoverable contents.
- Preview archive entries and safely extract selected content with logs.
- Scan hashes, file types, suspicious indicators, and potentially YARA rules; provide reviewable/exportable results.
- Add batch workflows and additional format/tool adapters.

PyInstaller archives may expose bundled entries and Python bytecode. Nuitka compiles Python into native code; recoverable data depends on build options, and original Python source generally cannot be restored from compiled output. Never document universal source recovery as a feature.

## Coding & Project Conventions

- Keep changes focused; preserve user edits and avoid unrelated refactors, dependencies, or broad scans.
- Treat `AI_INSTRUCTIONS.md` as the repository's general AI workflow guidance and this file as the project-specific state snapshot. Check relevant source/configuration before relying on potentially stale memory.
- Do not describe planned behavior as implemented. Use the README's setup and test commands; those commands cover only the starter shell and package smoke test.
- Treat input executables and extracted files as untrusted. The intended workflow is static inspection; extraction must not execute the input. Prevent archive path traversal and write only to an intentional destination.
- Do not claim a scan certifies a file as safe. Any future dynamic analysis should be opt-in and sandboxed.
- Do not publish private, proprietary, or real-world sensitive executable samples in issues or pull requests. Remove secrets and personal data from diagnostics.
- Document new tools/libraries with versions, licenses, and attribution requirements.
- Follow root `AGENTS.md`: do not add page-level styles or hard-coded visual values; update shared tokens, theme, and reusable components instead.
- Follow root `AGENTS.md` clean-copy rules: retain only concise, workflow-critical UI text; omit decorative, duplicate, and unimplemented-feature placeholder copy while preserving necessary state, accessibility, validation, and safety feedback.
- Keep UI event handlers responsive; future long-running analysis/extraction work belongs outside the GUI thread.
- PySide6 licensing depends on the Qt modules and distribution model; review obligations before distributing builds.
- Follow the contribution and community policies in `CONTRIBUTING.md` and `CODE_OF_CONDUCT.md`; report vulnerabilities privately according to `SECURITY.md`.
- Use Markdown headings and concise lists consistent with the existing project docs. No source-code style guide has been established yet.

## Memory Maintenance

After each substantive project change, update this file in the same task when confirmed project facts change. Keep implemented state, planned scope, architecture, dependencies, and conventions accurate; preserve unknowns as unknown rather than guessing.
