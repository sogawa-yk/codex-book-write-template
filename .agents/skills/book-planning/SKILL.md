---
name: book-planning
description: Create or revise docs/book-plan.md for a technical book, including audience, goals, chapter plan, page budget, sample-code strategy, and verification strategy.
---

# Book Planning

Use this skill when creating or revising `docs/book-plan.md`.

## Required Content

- Working title and subtitle candidates.
- Target readers and prerequisites.
- Reader goals after finishing the book.
- Scope and non-goals.
- Chapter list with one-paragraph purpose per chapter.
- Page budget per chapter.
- Sample-code strategy:
  - no sample code
  - chapter-independent samples under `sample-code/chNN/`
  - cumulative sample under `sample-code/`
- Verification strategy:
  - target environments
  - which examples require real execution
  - expected run-record coverage
- Source and citation strategy.

## Quality Bar

The plan must be concrete enough for chapter specs to be generated without deciding the book's direction again. If the book topic depends on OCI or another live platform, the plan must name the expected verification environment class and the evidence to capture.
