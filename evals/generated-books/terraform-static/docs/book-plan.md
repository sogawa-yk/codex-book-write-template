# Book Plan: Terraform変数設計の基本

## 読者

Terraformの構文を学び始めたインフラエンジニア。

## 到達目標

- 変数、ローカル値、出力値の関係を説明できる。
- `validation` ブロックで入力値を制限できる。
- `terraform validate` の結果を根拠に構成の妥当性を説明できる。

## 章構成

| Chapter | Title | Pages | Goal |
|---|---|---:|---|
| ch01 | 変数と検証の最小構成 | 10 | providerなしの構成で変数検証を理解する |

## サンプルコード戦略

章独立型。`sample-code/ch01/` にTerraform構成を置く。

## 検証戦略

ネットワーク不要のTerraform構成で、`terraform init -backend=false`、`terraform fmt -check`、`terraform validate` を実行する。クラウドリソースは作成しない。
