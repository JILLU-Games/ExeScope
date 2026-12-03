# Contributing to ExeScope

Thanks for your interest in ExeScope. The project is in early planning and does not yet have a runnable application. Design proposals, documentation improvements, and focused implementation contributions are welcome.

## Before you start

- Check existing issues and pull requests to avoid duplicate work.
- For substantial changes, open an issue first to discuss the approach and scope.
- Keep changes focused and explain the developer problem they solve.

## Pull requests

- Describe the change, its motivation, and any user-visible behavior.
- Add or update tests when the affected code has a test suite. Do not claim tests passed if they were not run.
- Update documentation when behavior, supported formats, or setup steps change.
- List new libraries and tools, their versions, and their licenses or attribution requirements.
- Do not include proprietary, private, or real-world sensitive executable samples. Use small, purpose-built test fixtures where possible.
- Never make extraction depend on executing the input executable.

For the current editable setup and smoke-test commands, see [Getting started](README.md#getting-started) and [Tests](README.md#tests) in the README. The current test covers package setup only; it does not validate executable analysis or extraction.

## Reporting bugs and proposing features

Use the [bug report](.github/ISSUE_TEMPLATE/bug_report.md) or [feature request](.github/ISSUE_TEMPLATE/feature_request.md) template. Do not include secrets, personal data, or potentially harmful binaries in public issues.

By participating, you agree to follow the community standards in [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
