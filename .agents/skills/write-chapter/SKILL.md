---
name: write-chapter
description: Write a specified book chapter from its chapter spec, including steering files, verified sample code, real-environment run records, manuscript text, figures, review fixes, and retrospective notes.
---

# Write Chapter

Use this skill when the user asks to write, rewrite, or complete a specific chapter.

## Inputs

- Chapter number, such as `4` or `04`.
- `AGENTS.md`.
- `docs/book-plan.md`.
- `docs/book-architecture.md`.
- `docs/writing-guidelines.md`.
- `docs/glossary.md`.
- `docs/chapter-specs/chNN-spec.md`.
- `docs/verification-environments.md` when executable examples exist.
- Previous and next chapter manuscript/spec files when available.

## Outputs

- `.steering/YYYYMMDD-chNN-writing/requirements.md`
- `.steering/YYYYMMDD-chNN-writing/design.md`
- `.steering/YYYYMMDD-chNN-writing/tasklist.md`
- `sample-code/` updates when the chapter requires code
- `docs/run-records/YYYYMMDD-chNN-topic.md`
- `manuscript/chNN/chNN.md`
- `manuscript/chNN/figures/`
- updates to `docs/figure-list.md`, `docs/glossary.md`, or other persistent docs when needed

## Procedure

1. Normalize the chapter number to two digits.
2. Read the required inputs and summarize the chapter objective.
3. Read prior steering retrospectives and carry forward relevant lessons.
4. Create the steering directory and three steering files.
5. In `requirements.md`, capture chapter scope, required sections, figures, code examples, verification requirements, and continuity with adjacent chapters.
6. In `design.md`, define the writing approach, figure plan, code-listing plan, run-record plan, and review plan.
7. In `tasklist.md`, create concrete tasks for:
   - context reading
   - sample-code implementation or update
   - static verification
   - real-environment verification
   - run-record creation
   - figure creation
   - manuscript writing
   - quiz writing
   - review and fixes
   - retrospective notes
8. If the chapter has executable examples, use the `sample-code-verification` criteria before writing those examples into the manuscript.
9. Write the manuscript from the chapter spec, writing guidelines, glossary, and verified evidence.
10. Use code listings from `sample-code/`; do not create manuscript-only executable snippets that can drift.
11. Add figures under `manuscript/chNN/figures/`.
12. Review the chapter using the `review` skill criteria.
13. Fix review findings and update the task list.
14. Add retrospective notes to `tasklist.md`.

## Real-Environment Rule

If `docs/verification-environments.md` defines an accessible environment for the chapter, executable examples must be run there before the manuscript claims runtime behavior. For OCI examples, use the configured OCI environment and record command outputs, resource names, region, and cleanup status with sensitive details redacted.

If no environment is available, create a run record explaining the limitation and label the manuscript example as static-only, conceptual, or unverified as appropriate.

## Completion Criteria

- All task-list items are complete or explicitly marked not applicable with a reason.
- The chapter manuscript exists and follows writing guidelines.
- Required figures and code listings exist.
- Required run records exist for executable examples.
- Review findings have been fixed or documented.
- Retrospective notes are present.
