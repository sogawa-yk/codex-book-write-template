---
name: review
description: Apply the book template's review rubric for manuscript quality, technical accuracy, citations, figures, quizzes, sample code, and run-record evidence.
---

# Review

Use this skill for chapter or book-level review.

## Rubric

Check:

- reader outcomes from the book plan and chapter spec
- section completeness
- continuity with adjacent chapters
- writing guideline compliance
- glossary consistency
- figure quality and syntax
- code listing source paths
- static and real-environment verification evidence
- citation and source quality
- quiz format and answer validity
- redaction of secrets and sensitive identifiers
- evidence scope: whether run records prove the manuscript claims and no more

## Findings

Prioritize issues that can make the book wrong:

1. Unsupported technical claims.
2. Missing real-environment verification where required.
3. Code that does not match `sample-code/`.
4. Incorrect commands, manifests, or Terraform.
5. Missing cleanup or unsafe cloud guidance.
6. Reader-blocking explanation gaps.
7. Captions embedded inside code fences instead of placed as manuscript captions.

## Output

Return findings first, with severity and locations. Keep summary brief.
