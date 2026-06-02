# Codex Book Write Template

Codexを使って技術書を執筆するためのテンプレートです。

このテンプレートは、技術書の本文を単なる机上の説明で終わらせず、アクセス可能な実環境で動かした結果を根拠にして執筆することを前提にしています。特にOCI、Kubernetes、Terraform、CLI、API、アプリケーションコードを扱う章では、実行結果、ログ、スクリーンショット、クリーンアップ結果を記録してから本文へ反映します。

## Scope

Phase 1は技術書の執筆に特化しています。

- アプリケーションコード、CLI例、API呼び出し、Terraform、Kubernetesマニフェストなどを含む書籍
- OCIなどの実クラウド環境、ローカル環境、検証用クラスタで動作確認する書籍
- 図表、用語集、章末の理解度チェック問題を含む書籍
- 章ごとの仕様書に基づき、原稿・サンプルコード・検証記録を積み上げる書籍

## Quick Start

1. このリポジトリをフォークまたはコピーします。
2. `docs/ideas/book-concept.md` に書籍アイデアを書きます。
3. 必要に応じて `docs/verification-environments.md` に検証環境を記入します。
4. Codexをこのリポジトリで起動します。
5. `$setup-book` スキルを明示して初期セットアップを依頼します。

例:

```text
Use $setup-book to create the initial book documents from docs/ideas/book-concept.md.
Target length: 200 pages.
```

初期セットアップ後は、次のように章ごとの執筆を依頼します。

```text
Use $write-chapter to write chapter 4.
Use the oci-dev environment in docs/verification-environments.md for executable examples.
```

## Main Skills

Codexはリポジトリ内の `.agents/skills` を読み込みます。明示起動する場合は `$skill-name` の形式で依頼してください。

| Skill | Purpose |
|---|---|
| `$setup-book` | 書籍企画、構成、ガイドライン、用語集、章仕様書を作成 |
| `$write-chapter` | 指定章の計画、検証、執筆、セルフレビューを実行 |
| `$write-all` | 複数章を順に執筆し、進捗を記録 |
| `$review-chapter` | 章原稿の品質、技術正確性、出典、図表、問題形式を確認 |
| `$build-sample-code` | 章のサンプルコードを構築し、静的検証と実環境検証を実施 |
| `$deploy-sample-code` | 検証済みサンプルコードを再デプロイして再確認 |
| `$fix-feedback` | フィードバックファイルに基づいて原稿を修正 |
| `$evaluate-book` | 生成された書籍成果物を読みやすさ、技術的妥当性、証跡、テンプレート準拠で評価 |

## Directory Structure

```text
.
├── AGENTS.md
├── .agents/
│   └── skills/
├── .codex/
│   └── agents/
├── docs/
│   ├── ideas/
│   ├── book-plan.md
│   ├── book-architecture.md
│   ├── writing-guidelines.md
│   ├── glossary.md
│   ├── chapter-specs/
│   ├── figure-list.md
│   ├── repository-structure.md
│   ├── verification-environments.md
│   ├── run-records/
│   └── feedbacks/
├── manuscript/
├── sample-code/
└── .steering/
```

## Verification Principle

本文に掲載する実行可能なコードやコマンドは、概念説明の疑似コードを除き、検証済みである必要があります。

- 実環境が利用可能な場合、静的検証だけで「動作確認済み」と書いてはいけません。
- 実行結果は `docs/run-records/` に記録します。
- 記録には環境名、実行日、ツールバージョン、実行コマンド、結果、ログやスクリーンショットのパス、クリーンアップ結果を含めます。
- シークレット、トークン、完全なOCID、個人情報は記録しません。
- 未検証の例は、本文で疑似コードまたは概念例として明示します。
- 検証コマンドは「何を証明し、何を証明しないか」をrun recordまたは本文で明示します。

詳細は `docs/verification-environments.md` と `docs/run-records/README.md` を参照してください。

## License

MIT
