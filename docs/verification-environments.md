# Verification Environments

Define the environments Codex may use to verify executable examples. Leave unknown fields blank until they are known. Do not store secrets in this file.

## Policy

- Use real execution results for manuscript claims whenever an environment is available.
- Prefer the smallest environment that proves the behavior.
- Record each run in `docs/run-records/`.
- Redact secrets, tokens, private keys, complete OCIDs, and sensitive tenancy details.
- Clean up created resources unless this file explicitly says otherwise.
- If a command needs network, cloud credentials, or writes outside the workspace, Codex should request approval before running it.

## Environment Template

Copy this section for each environment.

```markdown
### Environment: oci-dev

- Purpose:
- Owner:
- Allowed chapters or topics:
- Cloud/provider:
- Region:
- Tenancy or account label:
- Compartment/project/namespace label:
- Credential source:
- Required CLI/tools:
- Required environment variables:
- Deployment method:
- Static verification commands:
- Runtime verification commands:
- Screenshot/log capture method:
- Cleanup method:
- Resource naming prefix:
- Cost or quota constraints:
- Prohibited actions:
- Notes:
```

## Example: OCI

```markdown
### Environment: oci-dev

- Purpose: Verify OCI CLI, Terraform, Kubernetes, and application examples for manuscript chapters.
- Owner: {team or person}
- Allowed chapters or topics: {chapter list}
- Cloud/provider: Oracle Cloud Infrastructure
- Region: {region identifier}
- Tenancy or account label: {redacted label, not full OCID}
- Compartment/project/namespace label: {redacted label, not full OCID}
- Credential source: local OCI CLI profile or approved environment variables
- Required CLI/tools: `oci`, `terraform`, `kubectl`, `docker`
- Required environment variables: document names only, not values
- Deployment method: chapter-specific commands in `sample-code/chNN/README.md`
- Static verification commands: `terraform validate`, `terraform plan`, `kubectl --dry-run=server`
- Runtime verification commands: chapter-specific smoke tests and CLI reads
- Screenshot/log capture method: terminal transcript, CLI JSON output, screenshots under `manuscript/chNN/figures/`
- Cleanup method: `terraform destroy`, `kubectl delete`, or chapter-specific cleanup script
- Resource naming prefix: `book-chNN-`
- Cost or quota constraints: {limits}
- Prohibited actions: production resources, broad delete commands, credential changes
- Notes: redact OCIDs except shortened suffixes when necessary for correlation
```

## No Environment Available

If no environment is available for a chapter, write a run record explaining:

- which checks were performed
- which checks were skipped
- why real execution was not possible
- how the manuscript labels the example

Do not claim runtime behavior was confirmed.
