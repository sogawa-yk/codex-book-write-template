---
name: steering
description: Create and maintain task-specific steering files under .steering with requirements, design, task lists, progress updates, and retrospective notes.
---

# Steering

Use this skill for task planning and progress management.

## Directory Naming

Use:

```text
.steering/YYYYMMDD-[topic]/
```

Examples:

- `.steering/20260602-ch04-writing/`
- `.steering/20260602-sample-code-oke-deploy/`
- `.steering/20260602-fix-feedback-ch03/`

## Files

### requirements.md

Include:

- task goal
- scope
- inputs
- acceptance criteria
- verification requirements
- out of scope

### design.md

Include:

- approach
- affected files
- data or writing flow
- environment and safety notes
- review strategy

### tasklist.md

Use checkboxes:

```markdown
- [ ] Read source specs
- [ ] Implement or write section
- [ ] Run verification
- [ ] Record results
- [ ] Review
- [ ] Write retrospective
```

## Progress Rules

- Update checkboxes as work completes.
- Split tasks that are too large to finish safely.
- Do not mark verification complete until evidence exists.
- Add a retrospective section at completion.
