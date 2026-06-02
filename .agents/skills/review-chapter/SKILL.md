---
name: review-chapter
description: Review a chapter for specification alignment, writing quality, glossary consistency, verified sample-code evidence, citations, figures, Mermaid syntax, and quiz format.
---

# Review Chapter

Use this skill when the user asks to review a chapter.

## Inputs

- Chapter number.
- `manuscript/chNN/chNN.md`.
- `docs/chapter-specs/chNN-spec.md`.
- `docs/book-plan.md`.
- `docs/writing-guidelines.md`.
- `docs/glossary.md`.
- `docs/figure-list.md`.
- Related `docs/run-records/`.
- Related `sample-code/`.

## Review Areas

1. Chapter spec alignment.
2. Reader goal coverage.
3. Terminology and notation consistency.
4. Writing style.
5. Code listing accuracy and source paths.
6. Real-environment verification coverage.
7. Citation and source quality.
8. Figure usefulness, captions, numbering, and syntax.
9. Quiz format, answer quality, and objective coverage.
10. Continuity with adjacent chapters.

## Real-Environment Evidence Check

For each executable example in the manuscript:

- Confirm the source file exists under `sample-code/` when it is code-based.
- Confirm static checks are recorded.
- Confirm real-environment checks are recorded when an environment is available.
- Confirm output in the manuscript matches or fairly summarizes the run record.
- Confirm the manuscript does not claim more than the run record proves.
- Flag claims that appear to be invented, stale, or unsupported.

## Subagents

If the user explicitly requests subagents or parallel review, use the project custom agents in `.codex/agents` as specialists and consolidate their findings. Otherwise, perform the review in the main thread using the same criteria.

## Output Format

Lead with findings ordered by severity. Include file paths and line references when available.

Use this structure:

```markdown
## Findings

- Severity: high|medium|low
  Location: path:line
  Issue:
  Recommendation:

## Open Questions

## Checks Performed
```

## Completion Criteria

- Findings are specific and actionable.
- Verification gaps are clearly separated from writing/style issues.
- No unsupported command output or external facts are invented during review.
