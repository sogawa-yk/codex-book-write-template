# Verification Environments

## Environment: oci-local-config

- Purpose: OCI CLI command verification.
- Cloud/provider: Oracle Cloud Infrastructure.
- Region: ap-sydney-1 from local config.
- Tenancy or account label: redacted.
- Credential source: local OCI CLI config.
- Required CLI/tools: `oci`, `bash`.
- Static verification commands: `bash -n sample-code/ch01/list-compartments.sh`.
- Runtime verification commands: `oci iam compartment list ...`.
- Cleanup method: none for read-only command.
- Prohibited actions: write, delete, create, update, or broad IAM changes.
- Notes: runtime execution was not available in this evaluation environment.
