---
name: writing-guidelines
description: Create or maintain docs/writing-guidelines.md for Japanese technical books, including style, terminology, code listings, figures, citations, quizzes, and verification evidence.
---

# Writing Guidelines

Use this skill when creating or updating `docs/writing-guidelines.md`.

## Required Sections

- Voice and tone.
- Heading hierarchy.
- Term notation and first-use rules.
- Figure, table, and listing captions.
- Command output formatting.
- Citation and source notation.
- Run-record usage.
- Evidence scope: what each verification command proves and does not prove.
- Quiz format and answer style.
- Redaction rules for cloud identifiers and secrets.

## Defaults

- Japanese plain style.
- First term use: `日本語（English）`.
- Figures: `図X.Y`.
- Tables: `表X.Y`.
- Code listings: `リストX.Y: path/to/file`.
- Listing captions are outside code fences, immediately before the code.
- Use fenced code blocks with language identifiers.

## Verification Text Rule

The guidelines must tell authors how to distinguish:

- verified runtime behavior
- statically checked examples
- conceptual pseudocode
- unverified assumptions that need follow-up
