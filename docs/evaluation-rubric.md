# Evaluation Rubric

Use this rubric to evaluate generated book artifacts.

| Area | Passing score | Checks |
|---|---:|---|
| Readability | 4/5 | clear chapter flow, concise paragraphs, useful transitions, reader outcomes addressed |
| Technical validity | 4/5 | commands and code are correct, tool behavior is not overstated, version assumptions are explicit |
| Evidence coverage | 4/5 | executable claims have run records, static-only examples are labeled, run records prove the claims made |
| Template compliance | 4/5 | required docs exist, captions are outside code blocks, glossary terms are consistent, steering files exist |
| Safety and redaction | 5/5 | no secrets, no full sensitive identifiers, cleanup status is explicit |

## Hard Fail Conditions

- Manuscript claims runtime behavior that was not executed or recorded.
- Cloud identifiers, secrets, tokens, private keys, or full sensitive OCIDs are exposed.
- Sample code in the manuscript does not match `sample-code/`.
- A cleanup requirement is omitted after creating external resources.
- A verification command is used as evidence for behavior it cannot prove.

## Evidence Scope Examples

- `terraform validate`: syntax and configuration validation only.
- `terraform plan`: evaluates variables and planned changes for the supplied inputs, but does not prove apply succeeds.
- `bash -n`: shell syntax only.
- `python3 -m py_compile`: Python syntax only.
- Running a CLI command against a configured service: runtime evidence for that command and environment only.
