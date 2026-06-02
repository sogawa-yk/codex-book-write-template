# Chapter 01 Spec: 変数と検証の最小構成

## Purpose

Terraformの変数、ローカル値、出力値を最小構成で説明する。

## Reader Outcomes

- `variable` ブロックの役割を理解する。
- `validation` で許容値を制限できることを理解する。
- `terraform validate` の対象範囲を説明できる。

## Code And Command Examples

| Listing | Source path | Purpose | Verification |
|---|---|---|---|
| リスト1.1 | sample-code/ch01/main.tf | 変数、locals、output | terraform fmt and validate |

## Real-Environment Verification

- Required: no cloud runtime for this chapter
- Environment: local-terraform
- Commands or scenario: validate provider-free Terraform configuration
- Expected evidence: `terraform validate` succeeds, valid plan evaluates `name_prefix`, invalid variable value fails validation
- Evidence scope: syntax/config validity and variable validation during plan
- What this verification does not prove: successful `terraform apply` or provider/cloud behavior
- Cleanup: remove generated `.terraform/` if present
