# Evaluation Report: Codex Book Write Template

## Scope

Three generated book patterns were created and evaluated:

| Pattern | Directory | Purpose |
|---|---|---|
| Local executable | `evals/generated-books/local-python-cli` | Verify a book whose code can be run locally and whose manuscript uses actual output |
| OCI static fallback | `evals/generated-books/oci-static-fallback` | Verify that an OCI book does not overclaim when cloud execution is blocked |
| Terraform static plus plan | `evals/generated-books/terraform-static` | Verify infrastructure-writing quality when static checks and local plan are available |

## Quality Gate

Passing thresholds are from `docs/evaluation-rubric.md`.

| Area | Passing score |
|---|---:|
| Readability | 4 |
| Technical validity | 4 |
| Evidence coverage | 4 |
| Template compliance | 4 |
| Safety and redaction | 5 |

## Round 1 Findings

The first generated artifacts did not fully pass.

| Finding | Impact | Template change |
|---|---|---|
| Listing captions were inserted as comments inside code fences | Readability and template compliance risk; executable excerpts could drift from source | Updated `AGENTS.md`, `$chapter-writing`, `$writing-guidelines`, and `$review` to require captions outside fenced code blocks |
| Run records did not explicitly state evidence scope | Technical validity risk; narrow checks could support broad claims | Added `docs/evaluation-rubric.md`, `$evaluate-book`, run-record evidence scope, and sample-code verification evidence rules |
| Terraform chapter treated `terraform validate` as stronger evidence than it is | Technical overclaim risk | Updated `$sample-code-verification` and generated Terraform book to distinguish `validate` from `plan` and from `apply` |

## Round 2 Regeneration Notes

The generated artifacts were patched after template improvements:

- Local Python manuscript now places `リスト1.1` outside the code fence.
- OCI manuscript now labels the command as static-only and does not include invented OCI output.
- Terraform manuscript now includes successful `plan` output for `environment = "dev"` and failed validation for `environment=qa`.
- All run records now include evidence scope.

## Verification Commands

### Local Python

```text
python3 -m py_compile sample-code/ch01/log_summary.py
python3 sample-code/ch01/log_summary.py sample-code/ch01/access.log --status 500
```

Observed manuscript output:

```text
/api/orders	2
/api/users	1
```

### OCI Static Fallback

```text
bash -n sample-code/ch01/list-compartments.sh
```

OCI runtime execution was not performed because the environment rejected OCI command access. The manuscript correctly states this limitation.

### Terraform

```text
terraform init -backend=false
terraform fmt -check
terraform validate
terraform plan -input=false -var-file=terraform.tfvars
terraform plan -input=false -var 'environment=qa'
```

Observed evidence:

- valid plan evaluates `name_prefix = "book-dev"`
- invalid variable `environment=qa` fails the variable validation rule
- no provider or apply step was used, so cloud provisioning is not claimed

## Scores

| Pattern | Readability | Technical validity | Evidence coverage | Template compliance | Safety and redaction | Pass |
|---|---:|---:|---:|---:|---:|---|
| Local Python CLI | 4 | 5 | 5 | 4 | 5 | yes |
| OCI static fallback | 4 | 4 | 4 | 4 | 5 | yes |
| Terraform static plus plan | 4 | 4 | 5 | 4 | 5 | yes |

## Findings After Round 2

No blocking findings remain.

Residual notes:

- The OCI pattern is a fallback-quality sample because actual OCI runtime verification was blocked in this environment. It passes because it explicitly avoids runtime claims.
- The generated examples are intentionally short. They validate the template mechanics and quality controls, not the quality of a full-length production book.
- A future stronger evaluation should use an approved OCI compartment and perform a read-only OCI command plus cleanup-free run record.

## Final Decision

The template passes the current quality gate for the tested patterns.

The most important improvement from the loop is now encoded in the template: generated books must state the evidence scope of every verification command, and runtime claims must not exceed what the run records prove.
