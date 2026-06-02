# Chapter 01 Spec: OCI CLIの最初の読み取り操作

## Purpose

OCI CLIでコンパートメント一覧を取得する読み取り操作の構造を説明する。

## Reader Outcomes

- `--profile` と `--compartment-id` の役割を理解する。
- 読み取り操作でも実環境確認が必要であることを理解する。
- 実行不可時に未検証範囲を明示できる。

## Code And Command Examples

| Listing | Source path | Purpose | Verification |
|---|---|---|---|
| リスト1.1 | sample-code/ch01/list-compartments.sh | OCIコンパートメント一覧取得 | bash syntax check only in this evaluation |

## Real-Environment Verification

- Required: yes when OCI access is available
- Environment: oci-local-config
- Commands or scenario: list accessible compartments
- Expected evidence: JSON or table output with redacted compartment names
- Cleanup: none for read-only command
- Current evaluation status: runtime blocked by environment policy
