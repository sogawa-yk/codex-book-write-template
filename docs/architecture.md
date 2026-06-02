# Template Architecture

## Overview

This template adapts a coding-agent book-writing workflow into Codex-native repository surfaces.

The architecture has four layers:

1. `AGENTS.md`: durable repository instructions and project-wide rules.
2. `.agents/skills`: reusable Codex skills for workflows and writing knowledge.
3. `.codex/agents`: optional custom subagents for explicit parallel review or verification.
4. `docs/`, `.steering/`, `manuscript/`, and `sample-code/`: generated book artifacts.

## Layer Responsibilities

| Layer | Location | Responsibility |
|---|---|---|
| Project instructions | `AGENTS.md` | Global writing, verification, safety, and review rules |
| Workflow skills | `.agents/skills/*/SKILL.md` | Reusable task procedures such as setup, chapter writing, review, and sample-code verification |
| Custom agents | `.codex/agents/*.toml` | Optional specialist instructions for explicitly requested subagent runs |
| Book artifacts | `docs/`, `manuscript/`, `sample-code/`, `.steering/` | Plans, specs, source code, run records, and manuscript output |

## Codex Mapping

The template uses Codex-native surfaces:

| Concern | Codex surface |
|---|---|
| Project-wide instructions | `AGENTS.md` |
| Reusable workflow knowledge | `.agents/skills` |
| Optional specialist subagents | `.codex/agents` |
| User-facing workflows | skills such as `$setup-book` and `$write-chapter` |
| Skill activation | explicit `$skill-name` mention or implicit Codex skill matching |
| `Task` subagent call | explicit user-requested Codex subagent workflow |

Codex custom prompts are intentionally not used as the main workflow mechanism because repository skills are shareable and are the documented surface for reusable workflows.

## Artifact Flow

```text
docs/ideas/book-concept.md
        |
        v
$setup-book
        |
        v
docs/book-plan.md
docs/book-architecture.md
docs/writing-guidelines.md
docs/glossary.md
docs/chapter-specs/
docs/figure-list.md
docs/repository-structure.md
        |
        v
$build-sample-code / $write-chapter
        |
        v
sample-code/
docs/run-records/
manuscript/chNN/
        |
        v
$review-chapter / $fix-feedback
        |
        v
$evaluate-book
        |
        v
template improvements when the quality gate fails
```

## Verification Architecture

Executable examples are validated in two stages:

1. Static verification: syntax checks, tests, lint, `terraform validate`, `terraform plan`, `kubectl --dry-run`, or equivalent.
2. Real-environment verification: run or deploy the example in an accessible environment such as OCI, a local cluster, a staging namespace, or a container runtime.

When a real environment is available, both stages are required. The manuscript should cite or summarize run records rather than inventing outputs.

## Subagent Use

The template includes `.codex/agents` definitions for specialized review and verification. These are available when a user explicitly asks Codex to spawn subagents or run checks in parallel. The normal single-thread workflow can still use the same review criteria without spawning subagents.
