# Verification Environments

## Environment: local-terraform

- Purpose: Terraform syntax and validation examples.
- Runtime target: local shell.
- Required CLI/tools: `terraform`.
- Static verification commands:
  - `terraform init -backend=false`
  - `terraform fmt -check`
  - `terraform validate`
- Runtime verification commands: none; this chapter intentionally creates no cloud resources.
- Cleanup method: remove `.terraform/` if needed.
- Prohibited actions: `terraform apply`.
