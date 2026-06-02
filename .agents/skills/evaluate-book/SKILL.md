---
name: evaluate-book
description: Evaluate generated book artifacts for readability, technical validity, evidence coverage, and template fit; produce a score report and template improvement recommendations.
---

# Evaluate Book

Use this skill after generating book artifacts or when the user asks to judge whether the template output is good enough.

## Inputs

- Generated book directory.
- `docs/book-plan.md`.
- `docs/chapter-specs/`.
- `docs/writing-guidelines.md`.
- `docs/glossary.md`.
- `manuscript/`.
- `sample-code/`.
- `docs/run-records/`.

## Quality Gate

Score each area from 1 to 5.

| Area | Passing score | What to check |
|---|---:|---|
| Readability | 4 | chapter flow, paragraph clarity, headings, reader guidance |
| Technical validity | 4 | commands, code, tool behavior, version assumptions, no overclaims |
| Evidence coverage | 4 | executable claims backed by run records or explicitly marked static-only |
| Template compliance | 4 | docs, captions, glossary, figures, steering files |
| Safety and redaction | 5 | no secrets, no full sensitive identifiers, cleanup status clear |

The generated book passes only if every area reaches its passing score.

## Procedure

1. Inspect the generated book files directly.
2. Cross-check manuscript claims against chapter specs, sample code, and run records.
3. Run lightweight verification commands when feasible and safe.
4. Identify whether each run record proves exactly what the manuscript claims.
5. Record findings in an evaluation report.
6. If any score is below the gate, recommend template changes and regenerate or patch the affected generated artifacts after applying the template change.

## Evidence Scope Rule

For each verification command, state what it proves and what it does not prove.

Examples:

- `terraform validate` proves Terraform configuration syntax and internal references are valid. It does not prove provider behavior or cloud resource creation.
- `terraform plan` with concrete variables proves variable validation and planned output evaluation for that input. It does not prove successful apply.
- `kubectl --dry-run` proves API acceptance for the manifest. It does not prove pods can start.
- A CLI `--help` check proves the command exists. It does not prove the target API call succeeds.

## Output Format

```markdown
# Evaluation Report: {book}

## Scores

| Area | Score | Pass | Notes |
|---|---:|---|---|

## Findings

## Template Improvements

## Regeneration Notes

## Final Decision
```

## Completion Criteria

- Scores are justified by concrete evidence.
- Technical findings distinguish proof, partial proof, and missing proof.
- Any template changes needed for quality are listed.
- Final decision is pass only when all gates pass.
