# Run Record: Chapter 01 Terraform Validate

## Summary

- Date: 2026-06-02
- Timezone: Asia/Tokyo
- Chapter: ch01
- Topic: Terraform variable validation
- Environment: local-terraform
- Runtime target: local shell
- Result: pass

## Inputs

- Sample code path: `sample-code/ch01/main.tf`
- Variable file: `sample-code/ch01/terraform.tfvars`
- Chapter spec: `docs/chapter-specs/ch01-spec.md`
- Related manuscript path: `manuscript/ch01/ch01.md`

## Tool Versions

```json
{
  "terraform_version": "1.6.6",
  "platform": "darwin_arm64",
  "provider_selections": {},
  "terraform_outdated": false
}
```

## Commands Executed

```text
terraform init -backend=false
terraform fmt -check
terraform validate
terraform plan -input=false -var-file=terraform.tfvars
terraform plan -input=false -var 'environment=qa'
```

## Results Used In Manuscript

```text
terraform init -backend=false: pass
terraform fmt -check: pass
terraform validate: Success. The configuration is valid.
terraform plan -input=false -var-file=terraform.tfvars: output name_prefix = "book-dev"
terraform plan -input=false -var 'environment=qa': fails variable validation with "environment must be one of dev, staging, or prod."
```

The result confirms that the provider-free Terraform configuration is syntactically valid and formatted. The plan commands confirm that `environment = "dev"` evaluates `name_prefix` as `book-dev`, and `environment=qa` is rejected by the variable validation rule. It does not prove that any cloud resources can be created, because no provider or apply step is used in this chapter.

## Evidence Scope

- `terraform validate` proves Terraform configuration validity.
- `terraform plan -var-file=terraform.tfvars` proves planned output evaluation for the valid `dev` input.
- `terraform plan -var 'environment=qa'` proves the validation rule rejects that invalid input.
- These commands do not prove `terraform apply` success or any cloud provider behavior.

## Screenshots And Logs

- Screenshot: none
- Log: command output above

## Failures And Retries

- Failure: none
- Retry result: not needed

## Cleanup

No cloud resources were created.

- Cleanup result: not applicable
- Remaining resources: none

## Redaction Notes

- Redacted values: none
- Identifier policy: local-only validation
