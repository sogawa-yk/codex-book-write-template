---
name: sample-code-verification
description: Verify executable book sample code with static checks and real-environment execution, especially OCI or other configured environments, then record evidence and cleanup results.
---

# Sample Code Verification

Use this skill when a chapter includes executable code, commands, manifests, Terraform, Docker, Kubernetes, OCI, or API examples.

## Classification

Classify each example:

| Type | Static checks | Runtime checks |
|---|---|---|
| app | tests, lint, type checks | run service, smoke test, E2E |
| cli | syntax/help checks, shellcheck when relevant | execute command against target environment |
| api | schema/request validation | call real or approved test endpoint |
| docker | build, compose config | run container and smoke test |
| k8s | client/server dry-run | apply to configured cluster and verify status |
| terraform | fmt, validate, plan | apply to configured environment and verify resources |
| oci | command syntax, config/profile check | run against configured OCI tenancy/compartment |

## Procedure

1. Read the chapter spec and sample-code spec.
2. Identify all executable examples.
3. Confirm the target environment from `docs/verification-environments.md`.
4. Create or update steering files for the verification task.
5. Run static checks first.
6. If a real environment is available, run or deploy the example there.
7. Capture tool versions and commands.
8. Capture the output needed for the manuscript.
9. For each command, record what it proves and what it does not prove.
10. Capture screenshots or logs when useful.
11. Clean up created resources.
12. Create a run record in `docs/run-records/`.
13. Fix failures and rerun checks until pass or a true blocker is documented.

## OCI Requirements

For OCI examples:

- Use the configured OCI CLI profile, environment variables, or approved credential source.
- Confirm the target region and compartment label before applying changes.
- Prefer resource names with a chapter-specific prefix.
- Prefer plan or dry-run commands before apply.
- Redact complete OCIDs and sensitive tenancy details from run records.
- Record cleanup with `oci` reads or Terraform state outputs when possible.

## Static-Only Fallback

Static-only verification is acceptable only when:

- no accessible environment is configured
- credentials are unavailable
- the user explicitly scopes the work to static checks
- the example is intentionally pseudocode

When using the fallback, the run record and manuscript must say that runtime behavior was not confirmed.

## Evidence Scope Examples

- `python3 -m py_compile`: Python syntax only.
- `bash -n`: shell syntax only.
- `terraform validate`: Terraform configuration validity only; not variable-value behavior or cloud provisioning.
- `terraform plan`: planned behavior for the supplied variables; not successful apply.
- `oci ... list`: runtime evidence only for the configured profile, tenancy, region, and command used.

## Completion Criteria

- Every executable example has a status: verified, static-only, pseudocode, or blocked.
- Verified examples have run records.
- Run records state evidence scope.
- Cleanup is recorded.
- Manuscript-ready outputs are safe and redacted.
