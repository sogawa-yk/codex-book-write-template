---
name: setup-book
description: Set up a technical book project from docs/ideas/book-concept.md by creating the persistent planning documents, chapter specs, writing rules, glossary, figure list, repository structure, and sample-code specs when needed.
---

# Setup Book

Use this skill when the user wants to initialize a book project from ideas or asks for the equivalent of a book setup workflow.

## Inputs

- Required: `docs/ideas/book-concept.md` or equivalent idea files under `docs/ideas/`.
- Optional: target page count from the user prompt or idea files.
- Optional: verification environment notes in `docs/verification-environments.md`.

## Outputs

Create or update:

- `docs/book-plan.md`
- `docs/book-architecture.md`
- `docs/writing-guidelines.md`
- `docs/glossary.md`
- `docs/chapter-specs/chNN-spec.md`
- `docs/figure-list.md`
- `docs/repository-structure.md`
- `docs/sample-code-spec/` when the book needs executable sample code

## Procedure

1. Read `AGENTS.md`, `docs/ideas/`, and any existing persistent documents.
2. Infer the target readers, goals, scope, prerequisites, book length, and expected technical environments.
3. If the book contains executable examples, explicitly model how those examples will be verified in real environments such as OCI, local clusters, containers, or staging systems.
4. Create `docs/book-plan.md` with:
   - title candidates
   - reader profile
   - learning goals
   - scope and non-goals
   - chapter list with page budget
   - sample-code strategy: chapter-independent or cumulative
   - verification policy and expected environments
5. Create `docs/book-architecture.md` with chapter dependencies, learning progression, and cross-chapter sample-code flow.
6. Create `docs/writing-guidelines.md` using the `writing-guidelines` skill criteria.
7. Create `docs/glossary.md` using the `glossary-creation` skill criteria.
8. Create one chapter spec per planned chapter using the `chapter-spec-writing` skill criteria.
9. Create `docs/figure-list.md` with planned figures and tables.
10. Create `docs/repository-structure.md` describing how manuscript, sample code, run records, and steering files are organized.
11. If executable sample code is required, create `docs/sample-code-spec/` with product requirements, functional design, architecture, and development guidelines.

## Verification Requirements

The setup output must not treat real-environment verification as optional when the book topic depends on runtime behavior and an accessible environment exists. Chapter specs must state:

- which examples require static checks
- which examples require real execution
- which environment should be used
- what evidence must be captured in `docs/run-records/`

## Completion Criteria

- All persistent documents listed in Outputs exist.
- Every chapter has a spec.
- Sample-code and environment assumptions are explicit.
- The repository can proceed to `write-chapter` without inventing missing structure.
