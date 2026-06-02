---
name: chapter-spec-writing
description: Create chapter specification files that define objectives, structure, figures, code examples, verification requirements, quiz items, and links to adjacent chapters.
---

# Chapter Spec Writing

Use this skill when creating or revising `docs/chapter-specs/chNN-spec.md`.

## Chapter Spec Template

```markdown
# Chapter NN Spec: {Title}

## Purpose

## Reader Outcomes

## Prerequisites

## Section Plan

| Section | Purpose | Target pages | Required artifacts |
|---|---|---:|---|

## Figures And Tables

| ID | Type | Purpose | Output path |
|---|---|---|---|

## Code And Command Examples

| Listing | Source path | Purpose | Verification |
|---|---|---|---|

## Real-Environment Verification

- Required: yes/no
- Environment:
- Commands or scenario:
- Expected evidence:
- Evidence scope:
- What this verification does not prove:
- Cleanup:

## Citations And Sources

## Quiz Requirements

## Previous Chapter Connection

## Next Chapter Connection

## Out Of Scope
```

## Rules

- Every executable example must have a verification expectation.
- Every verification expectation must state the evidence scope.
- If OCI or another live platform is involved, specify the environment label from `docs/verification-environments.md`.
- Figures must explain a learning objective, not decorate the chapter.
- Quiz requirements must map to reader outcomes.
