# ExeScope

ExeScope is an open-source desktop UI for inspecting Windows executables and safely extracting the files and metadata they contain. It aims to bring practical, developer-focused analysis workflows for applications built with PyInstaller and Nuitka into one place.

> **Project status:** Early planning. The repository contains a compact PySide6 UI shell with a dark-first global design system and an EXE file picker. Executable analysis, extraction, and scanning features below are planned and are not implemented yet.

## Mission

Make executable inspection approachable and repeatable for developers. ExeScope will combine established open-source parsers and extraction tools behind a clear interface, with an emphasis on transparent results, safe handling, and extensibility.

## Planned capabilities

- Identify Windows PE files and report useful headers, sections, imports, resources, and other basic metadata.
- Detect common Python packaging and compilation patterns, including PyInstaller and Nuitka, and explain the confidence and limitations of each result.
- List embedded entries before extraction; let users select files, choose an output directory, and inspect extraction logs.
- Extract recoverable bundled assets and data files, and expose Python bytecode or package contents when the executable format makes them available.
- Provide configurable scans for suspicious indicators, hashes, file types, and optionally YARA rules, with findings that can be reviewed and exported.
- Offer batch processing, searchable results, progress and cancellation, and machine-readable reports.
- Support an extensible backend/tool adapter model so additional formats and open-source analysis tools can be added over time.

### Format notes

PyInstaller bundles commonly contain an archive that specialized extractors can inspect. Nuitka compiles Python into native code and handles bundled data differently; the files recoverable depend on how the application was built. Extracting resources does **not** generally restore the original Python source from a compiled Nuitka executable. The app should report these distinctions rather than promise universal recovery.

## Safety

Extracting an executable is not the same as proving it safe. The intended workflow is static inspection: do not launch the target executable as part of extraction. Treat extracted files as untrusted, write them only to a user-selected destination, prevent archive path traversal, and consider using an isolated environment for unknown samples. Any future dynamic-analysis feature should be opt-in and sandboxed.

## Technology direction

### Selected UI framework

**PySide6** is the framework for ExeScope's desktop UI. The global theme defaults to Dark; Light and System modes are also available, and System follows Qt's operating-system color-scheme change signal. Python 3.10+ and the PySide6 version range are declared in `pyproject.toml`. Before distribution, review the applicable Qt/PySide licensing obligations for the modules and packaging model used.

The implementation is expected to use maintained, open-source libraries and command-line tools where they fit, rather than reimplementing every binary format. Candidate analysis integrations may include PE parsers, PyInstaller-focused extractors, archive/resource utilities, and YARA-compatible scanning. Specific tools, versions, and licenses will be documented as they are selected; each dependency will retain its own license and attribution requirements. Internal development notes are in [`project/`](project/README.md).

## Roadmap

1. Define the desktop UI and a plugin-friendly analysis backend.
2. Add PE identification, metadata inspection, and safe output handling.
3. Add PyInstaller detection and extraction, then report-oriented Nuitka inspection and data extraction.
4. Add scan rules, batch workflows, and exportable reports.
5. Document supported versions, test fixtures, and dependency licenses.

## Getting started

Requires Python 3.10 or newer. From the repository root, create an environment and install ExeScope in editable mode:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m exescope
```

The current UI can select a Windows executable, but does not inspect or extract it yet. Internal development notes are in [`project/`](project/README.md).

## Tests

Run the package and offscreen UI smoke tests with:

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests/unit
```

## Contributing

Contributions are welcome once the project implementation begins. Please include reproducible test samples where possible, avoid committing real-world sensitive binaries, and document the license and source of any new tool or rule set.

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines, [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) for community standards, [SECURITY.md](SECURITY.md) for private vulnerability reporting, and [SUPPORT.md](SUPPORT.md) for help and questions. Project changes are tracked in [CHANGELOG.md](CHANGELOG.md).

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
