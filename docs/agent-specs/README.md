# Agent Specs

Project-scoped Codex custom agents are stored in `.codex/agents`.

These agents are optional specialists for explicit subagent workflows. They should not be required for ordinary single-thread writing.

Minimum agent requirements:

- Each file is TOML.
- Each file defines `name`, `description`, and `developer_instructions`.
- Reviewer agents prioritize findings with file paths and concrete evidence.
- Verification agents must not invent command output or source citations.
