# Workflows

This document describes the intended Codex workflows. Invoke the matching skill with `$skill-name` when you want Codex to follow the workflow strictly.

## Initial Setup

Prompt example:

```text
Use $setup-book to create the initial book documents from docs/ideas/book-concept.md.
Target length: 200 pages.
```

Expected outputs:

- `docs/book-plan.md`
- `docs/book-architecture.md`
- `docs/writing-guidelines.md`
- `docs/glossary.md`
- `docs/chapter-specs/chNN-spec.md`
- `docs/figure-list.md`
- `docs/repository-structure.md`
- `docs/sample-code-spec/` when the book needs an executable sample project

## Chapter Writing

Prompt example:

```text
Use $write-chapter to write chapter 3.
Use the oci-dev environment for executable examples.
```

Main steps:

1. Read project instructions and persistent documents.
2. Create `.steering/YYYYMMDD-chNN-writing/`.
3. Plan chapter structure, figures, code examples, and verification needs.
4. Build or update sample code when required.
5. Run static and real-environment verification.
6. Record results in `docs/run-records/`.
7. Write `manuscript/chNN/chNN.md` from the spec and verified evidence.
8. Review and fix issues.
9. Update glossary, figure list, and retrospective notes.

## Sample Code Build

Prompt example:

```text
Use $build-sample-code for chapter 5 with the oci-dev environment.
```

Use this when you want to build and verify sample code before writing or rewriting the chapter.

## Sample Code Redeploy

Prompt example:

```text
Use $deploy-sample-code for chapter 5 with the oci-dev environment.
```

Use this when sample code already exists and you need to confirm that it still deploys and behaves as described.

## Review

Prompt example:

```text
Use $review-chapter to review chapter 4.
Check run records, citations, figures, and quiz format.
```

For parallel review:

```text
Use $review-chapter to review chapter 4. Spawn specialist subagents for technical verification, citation checking, Mermaid checking, and quiz format checking, then consolidate the findings.
```

Subagents are used only when the prompt explicitly asks for them.

## Quality Evaluation

Prompt example:

```text
Use $evaluate-book to evaluate the generated book under manuscript/.
Check readability, technical validity, run-record coverage, template compliance, and safety.
```

The quality gate is defined in `docs/evaluation-rubric.md`. If the generated book fails the gate, update the template instructions that caused the failure, regenerate or patch the affected artifacts, and evaluate again.

## Feedback Fixes

Prompt example:

```text
Use $fix-feedback to apply docs/feedbacks/2026-06-02-ch04-review.md.
```

The workflow should convert feedback into a steering task list, update manuscript and related docs, rerun necessary checks, and record the result.
