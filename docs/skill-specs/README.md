# Skill Specs

The active Codex skills are stored in `.agents/skills`.

This directory is for design notes when a skill needs to be changed. Keep user-facing workflow instructions in the skill itself, and keep architecture-level rationale in `docs/architecture.md`.

Minimum skill requirements:

- Each skill has a `SKILL.md`.
- The front matter includes `name` and `description`.
- The name matches the directory name.
- The description states when the skill should trigger.
- The body defines inputs, outputs, steps, and completion criteria.
