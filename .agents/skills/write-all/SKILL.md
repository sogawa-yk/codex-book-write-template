---
name: write-all
description: Write multiple chapters or the full book in sequence, maintaining progress state, chapter steering files, sample-code verification, run records, reviews, and resumability.
---

# Write All

Use this skill when the user asks to write all chapters or a range of chapters.

## Inputs

- `docs/book-plan.md`
- `docs/chapter-specs/`
- Optional chapter range from the user prompt
- `docs/verification-environments.md`

## Outputs

- `.steering/book-progress.json`
- Chapter outputs produced by the `write-chapter` workflow

## Procedure

1. Read the book plan and chapter specs to determine chapter order.
2. Create or update `.steering/book-progress.json`.
3. For each chapter in scope:
   - check whether it is already complete
   - run the `write-chapter` workflow criteria
   - run review criteria
   - update progress state
4. Stop only for true blockers such as missing required credentials, missing source specs, unsafe environment state, or repeated verification failure.
5. When resuming, continue from the first incomplete chapter in the progress file.

## Progress File Shape

Use JSON with these fields:

```json
{
  "book": "title",
  "updated_at": "YYYY-MM-DD",
  "chapters": [
    {
      "chapter": "ch01",
      "status": "pending|writing|reviewing|complete|blocked",
      "manuscript": "manuscript/ch01/ch01.md",
      "steering": ".steering/YYYYMMDD-ch01-writing",
      "run_records": []
    }
  ]
}
```

## Completion Criteria

- Every chapter in scope is complete or explicitly blocked.
- Progress state is current.
- Cross-chapter glossary, figure list, and repository structure docs are updated.
