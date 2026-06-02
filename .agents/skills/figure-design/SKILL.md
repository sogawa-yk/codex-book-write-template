---
name: figure-design
description: Design technical figures, tables, and Mermaid diagrams that explain architecture, sequence, dependency, lifecycle, or verification flow in manuscript chapters.
---

# Figure Design

Use this skill when creating or reviewing figures.

## Figure Types

- Architecture diagram.
- Sequence diagram.
- Data flow.
- Deployment topology.
- Dependency graph.
- State or lifecycle diagram.
- Verification flow.
- Comparison table.

## Rules

- Every figure must answer a concrete reader question.
- Captions use `図X.Y`.
- Keep labels consistent with `docs/glossary.md`.
- Prefer Mermaid for diagrams that benefit from source control.
- Use tables when comparison is clearer than a diagram.
- Do not use decorative diagrams.

## Mermaid Guidance

- Use simple node labels.
- Avoid overly large diagrams in a single figure.
- Validate syntax before treating the figure as complete.
- Keep colors readable in light and dark contexts when colors are used.
