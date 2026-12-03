# ExeScope Security Policy

## Project status

ExeScope is in early planning. There are no released application versions or supported-version guarantees yet.

## Reporting a vulnerability

Please do not report security vulnerabilities in public issues or discussions. Use GitHub's **Report a vulnerability** option in the repository's Security tab when it is enabled. If private vulnerability reporting is unavailable, contact the repository maintainers privately through GitHub.

Include the affected revision or version, operating system, steps to reproduce, expected and actual behavior, and any relevant logs with secrets and personal data removed. Do not attach an unknown executable publicly. If a sample is essential, describe it by hash and coordinate a safe private handling method with the maintainers.

The project has no published response-time commitment yet. The maintainers will update this policy as release and support practices are established.

## Security scope

The project's intended workflow is static inspection and extraction. Input executables and extracted files must be treated as untrusted. A report about unsafe parsing, archive path traversal, unintended execution, or exposure of local data is in scope. Do not assume that a scan result certifies a file as safe.
