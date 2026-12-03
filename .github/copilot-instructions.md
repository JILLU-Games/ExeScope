# Copilot Instructions

These instructions apply to all work in this repository. Read `project/MEMORY.md` at the start of a task to avoid repeating broad repository discovery, then inspect only the files needed for the current request. Treat source files and project configuration as more authoritative than memory when they conflict, and update memory when the verified state changes.

## Project-Specific Guidance

- This is the early-planning ExeScope project. Do not present README roadmap items as implemented features. Confirm the current repository state before giving setup, build, or test commands.
- Python and PySide6 are integrated in a minimal starter shell. Executable analysis/extraction features remain unimplemented. No database or analysis dependency has been selected unless a later source/configuration change explicitly establishes one.
- Keep changes scoped and preserve user edits. Do not add dependencies or perform unrelated refactors without a task-specific reason.
- Treat analyzed executables and extracted content as untrusted. The intended workflow is static inspection; do not execute the input executable as part of extraction. Preserve path-traversal protections, private-data handling, and explicit format limitations.
- Document newly selected tools and libraries with versions and license/attribution requirements. Do not include private, proprietary, or real-world sensitive executables in public examples or reports.
- Follow `project/AI_INSTRUCTIONS.md` for general workflow, verification, and repository safety rules.

## Permanent Memory Update Rule

**CRITICAL RULE: Whenever a change, update, bug fix, or new feature is implemented in this project during our conversation, you (the AI) must automatically prompt me to update the `MEMORY.md` file, or directly write/suggest the exact markdown updates needed to keep the project memory 100% up-to-date in real-time.**

Operationally, check whether the completed work changes any confirmed project facts. If it does, update `project/MEMORY.md` directly in the same task whenever possible, and mention that update in the completion summary. If direct editing is not possible, provide the exact Markdown text to add/change and explicitly prompt the user to apply it. If no memory change is warranted, say so rather than inventing one. Do not finish a substantive implementation task without addressing this rule.
