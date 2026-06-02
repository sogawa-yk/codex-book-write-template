# Project Instructions

## Project Overview

This repository is a Codex-first template for writing technical books with a spec-driven workflow. The expected output is a book project that uses persistent planning documents, chapter-level specifications, verified sample code, run records, and manuscript files.

The most important rule is that technical claims based on executable examples must be grounded in real verification whenever an accessible environment exists. For OCI, Kubernetes, Terraform, CLI, API, or application examples, write from actual command output, logs, screenshots, and cleanup records rather than invented or assumed results.

## Codex Surfaces

- Repository instructions live in `AGENTS.md`.
- Reusable workflows live in `.agents/skills`.
- Optional project-scoped custom subagent definitions live in `.codex/agents`.
- Codex custom prompts are not the primary workflow mechanism. Use repository skills instead.

## Spec-Driven Writing Flow

Use this basic sequence for book work:

1. Create persistent documents in `docs/` that define what to write.
2. Create task-specific steering files in `.steering/` for each writing or verification unit.
3. Build and verify sample code before quoting it in the manuscript.
4. Write manuscript files under `manuscript/`.
5. Review for chapter consistency, technical accuracy, citations, figure quality, and quiz format.
6. Record lessons learned and update persistent documents when needed.

## Persistent Documents

The normal setup produces these files:

- `docs/book-plan.md`: target readers, goals, scope, chapter list, page budget, sample-code strategy.
- `docs/book-architecture.md`: chapter dependencies and the conceptual arc of the book.
- `docs/writing-guidelines.md`: voice, notation, headings, captions, code listing rules.
- `docs/glossary.md`: canonical terms and Japanese/English notation.
- `docs/chapter-specs/chNN-spec.md`: chapter requirements, figures, code examples, verification needs.
- `docs/figure-list.md`: figures across all chapters.
- `docs/repository-structure.md`: how the book project is organized.
- `docs/verification-environments.md`: available environments such as OCI tenancies, local clusters, or staging systems.
- `docs/run-records/`: records of executed verification.
- `docs/feedbacks/`: review comments and reader feedback.

## Steering Files

For each task, create `.steering/YYYYMMDD-[topic]/` with:

- `requirements.md`: what this unit must accomplish.
- `design.md`: how to approach writing, implementation, figures, and verification.
- `tasklist.md`: executable checklist with progress and retrospective notes.

Update `tasklist.md` as work progresses. Do not mark a task complete until its output exists and has been checked.

## Mandatory Real-Environment Verification

For executable technical content, follow this policy:

- If an accessible real environment is configured, run the example there before using the result in the manuscript.
- For OCI content, prefer actual OCI CLI, Terraform, Kubernetes, application, or API execution against the configured tenancy or compartment.
- For local-only topics, use a real local runtime, container, cluster, or test harness.
- Static checks are required but are not a substitute for real execution when the environment is available.
- If no environment is available, state that only static verification was possible and do not present runtime behavior as confirmed.
- Always clean up cloud and cluster resources after verification unless the environment specification explicitly says to keep them.

Each verification run must produce a run record in `docs/run-records/`. The record must include:

- date and timezone
- chapter or feature
- environment name
- region or runtime target when applicable
- tool versions
- commands executed
- summarized outputs used in the manuscript
- screenshots or log paths when applicable
- failure notes and retries
- cleanup commands and cleanup result

For every verification command, state what the command proves and what it does not prove. Do not use a narrow check as evidence for a broader runtime claim. For example, `terraform validate` proves configuration validity, not successful cloud provisioning; `bash -n` proves shell syntax, not command success against OCI.

Never record secrets, API keys, auth tokens, private key material, complete OCIDs, or sensitive tenancy details. Redact identifiers that are not needed for reader understanding.

## Writing Rules

- Use Japanese plain style by default unless the book plan says otherwise.
- Introduce technical terms as `日本語（English）` on first use.
- Keep reader-facing claims precise and traceable to specs, docs, or run records.
- Each major section should include a useful figure, table, command output, code listing, or architecture artifact when it improves understanding.
- Figures use `図X.Y` captions. Code listings use `リストX.Y: path/to/file` captions when quoted from `sample-code/`.
- Put listing captions outside fenced code blocks. Do not hide captions as comments inside executable code excerpts unless the comment exists in the source file.
- Avoid decorative diagrams. Diagrams must explain structure, flow, dependency, lifecycle, or decision points.
- Chapter-end quizzes should test the chapter objectives rather than trivia.

## Code And Command Examples

- Put executable sample code under `sample-code/`.
- Use `sample-code/chNN/` for chapter-independent samples.
- Use `sample-code/` plus chapter snapshots when the book uses a cumulative sample.
- Quote code from verified files. Do not type separate manuscript-only code that can drift from `sample-code/`.
- Mark pseudocode clearly inside the code block or caption.
- Include exact command output only when it is short, relevant, and safe. Otherwise summarize it and link the run record.

## Review Expectations

Review chapters for:

- alignment with `docs/book-plan.md` and the chapter spec
- consistency with `docs/writing-guidelines.md`
- glossary compliance
- verified code and run-record coverage
- accurate source attribution
- figure and Mermaid syntax quality
- quiz format and answer quality
- continuity with previous and next chapters

Codex subagents are optional. Use `.codex/agents` definitions when the user explicitly asks for subagents, parallel review, or delegated checks. Otherwise, perform review in the main thread.

## Environment And Safety

- Read `docs/verification-environments.md` before running deployment or cloud commands.
- Ask for approval when commands require network access, cloud credentials, GUI access, or changes outside the workspace.
- Prefer dry-run or plan commands before applying infrastructure changes.
- Use least-scope resources, clear naming prefixes, and cleanup commands.
- Do not run destructive cleanup against resources that were not created for the current verification unless the environment spec explicitly permits it.

## Expected Completion Criteria

A chapter is complete only when:

- the chapter manuscript exists under `manuscript/chNN/chNN.md`
- required figures are present
- required sample code exists and has passed the required checks
- real-environment run records exist for executable examples when an environment is available
- review findings are fixed or explicitly documented
- steering retrospective notes are written

Generated book artifacts are acceptable only after a quality evaluation passes the rubric in `docs/evaluation-rubric.md`.
