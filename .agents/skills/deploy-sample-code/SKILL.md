---
name: deploy-sample-code
description: Redeploy existing sample code for a chapter, rerun runtime verification in a configured environment, update run records, and clean up resources.
---

# Deploy Sample Code

Use this skill when sample code already exists and the user wants to confirm that it still deploys or runs as described.

## Inputs

- Chapter number.
- Existing `sample-code/`.
- `docs/verification-environments.md`.
- Existing run records if any.

## Procedure

1. Locate the chapter sample code.
2. Read the environment definition and cleanup policy.
3. Run preflight static checks.
4. Deploy or execute the sample in the configured environment.
5. Run smoke tests or chapter-specific verification commands.
6. Capture outputs, screenshots, logs, and version details.
7. Create a new run record or update a rerun record.
8. Clean up created resources.

## Completion Criteria

- Redeploy verification result is recorded.
- Any manuscript-impacting behavior changes are reported.
- Cleanup status is recorded.
