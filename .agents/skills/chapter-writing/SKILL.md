---
name: chapter-writing
description: Write manuscript chapters in Japanese technical-book style from chapter specs, verified code, run records, figures, glossary, and writing guidelines.
---

# Chapter Writing

Use this skill when drafting manuscript text.

## Style

- Use Japanese plain style unless the book's guidelines override it.
- Keep paragraphs concise and conceptually ordered.
- Define terms on first use with Japanese and English notation.
- Prefer concrete mechanisms and verified behavior over vague claims.
- Avoid unsupported superlatives and invented benchmark-like statements.

## Structure

Each chapter should include:

- chapter opening that states the problem and learning outcome
- sections that build from concept to implementation to verification
- figures, tables, command output, or listings where they clarify the text
- chapter summary
- quiz or comprehension checks when required by the spec

## Code Listings

- Quote from `sample-code/` whenever the code is executable.
- Caption as `リストX.Y: path/to/file`.
- Place the caption immediately before the fenced code block, outside the code block.
- Do not insert manuscript-only caption comments into executable code excerpts.
- Keep excerpts short enough to teach the point.
- Explain omitted parts when using excerpts.
- Mark pseudocode clearly.

## Run Results

Use run records for:

- CLI output
- deployed resource status
- test results
- screenshots
- observed runtime behavior

Do not invent output. If output is long, summarize it and preserve the full evidence in `docs/run-records/`.

For each result, explain the evidence scope. State what the command proves and avoid broader claims. For example, a syntax check proves syntax only; it does not prove runtime behavior.
