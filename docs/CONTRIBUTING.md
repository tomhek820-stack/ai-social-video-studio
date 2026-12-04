# Contributor and Coding Agent Guide

## Before changing code

1. Read README.md.
2. Read AGENTS.md.
3. Read docs/PROJECT_OVERVIEW.md.
4. Read docs/ARCHITECTURE.md.
5. Read docs/FEATURES.md.
6. Read docs/ROADMAP.md.
7. Inspect the actual source files.

## Coding rules

- Preserve the zero-external-AI-API policy.
- Keep the interface Arabic-first and RTL.
- Design for smartphone screens.
- Prefer small, testable modules.
- Keep rendering logic separate from HTTP routes.
- Handle subprocess errors.
- Validate user input.
- Avoid unsafe path construction.
- Preserve user-generated project files.
- Do not claim unimplemented features exist.
- Update documentation whenever architecture changes.

## Dependency rules

Before adding a dependency:
- Explain why it is needed.
- Check license compatibility.
- Check Android/Termux compatibility when relevant.
- Check whether it requires external services.
- Avoid mandatory paid services.

## Pull request expectations

Every meaningful change should include:
- Description.
- Files changed.
- Tests performed.
- Known limitations.
- Documentation updates.

## Agent handoff

When finishing a task, report:
- Current commit.
- Implemented features.
- Tests passed.
- Tests not run.
- Known bugs.
- Recommended next task.
