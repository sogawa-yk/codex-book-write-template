---
name: fix-feedback
description: Apply reviewer or reader feedback to manuscript and related book documents using a steering task list, then rerun affected checks and record the result.
---

# Fix Feedback

Use this skill when the user points to a feedback file or asks to apply review comments.

## Inputs

- Feedback file under `docs/feedbacks/`, or feedback text in the prompt.
- Affected manuscript and docs.
- Related chapter specs and run records.

## Outputs

- `.steering/YYYYMMDD-fix-feedback-[topic]/`
- Updated manuscript or docs.
- Updated run records when verification changes.
- Updated feedback status notes.

## Procedure

1. Read the feedback and classify each item as content, technical, source, figure, code, or style.
2. Create steering files with a task for each feedback item.
3. Apply changes narrowly.
4. If feedback changes executable behavior, rerun the affected static and real-environment checks.
5. Update or create run records when commands, outputs, screenshots, or cleanup behavior changed.
6. Review the modified sections.
7. Mark feedback items complete with a short note.

## Completion Criteria

- Every feedback item is fixed, rejected with a reason, or blocked with a concrete missing input.
- Affected verification evidence is current.
- The manuscript remains consistent with the chapter spec and glossary.
