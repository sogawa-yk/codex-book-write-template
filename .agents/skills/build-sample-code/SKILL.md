---
name: build-sample-code
description: Build or update sample code for a chapter, run static checks, execute it in an available real environment such as OCI, capture run records, and clean up resources.
---

# Build Sample Code

Use this skill when the user wants to construct and verify chapter sample code independently of manuscript writing.

## Inputs

- Chapter number.
- `docs/chapter-specs/chNN-spec.md`.
- `docs/sample-code-spec/` when present.
- `docs/book-plan.md`.
- `docs/verification-environments.md`.

## Outputs

- `sample-code/chNN/` or cumulative `sample-code/` updates.
- Tests or validation scripts.
- `docs/run-records/YYYYMMDD-chNN-topic.md`.
- Screenshots or logs when useful.
- Steering files for the build task.

## Procedure

1. Determine whether the sample is chapter-independent or cumulative.
2. Read the chapter spec and sample-code spec.
3. Create `.steering/YYYYMMDD-sample-code-[topic]/`.
4. Implement or update the sample code in the correct `sample-code/` location.
5. Run static checks appropriate to the code type:
   - application tests and lint
   - `docker build` or compose validation
   - Terraform format, validate, and plan
   - Kubernetes dry-run validation
   - CLI syntax and help checks
6. If an environment is available, deploy or run the sample there.
7. Capture evidence in a run record.
8. Clean up created resources and record cleanup.
9. Fix issues and repeat until the acceptance criteria pass or a true blocker is reached.

## Completion Criteria

- Sample code exists in the expected path.
- Static checks pass.
- Real-environment verification passes when an environment is available.
- Run record exists.
- Cleanup is complete or remaining resources are documented.
