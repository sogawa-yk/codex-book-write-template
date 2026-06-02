# Chapter 01 Spec: 最小のログ集計CLI

## Purpose

Pythonで入力ファイルを読み、条件に合うログを集計するCLIを作る。

## Reader Outcomes

- `argparse` で引数を受け取れる。
- ログ行を分解してルートとステータスコードを取り出せる。
- 実行結果を見てCLIの挙動を説明できる。

## Section Plan

| Section | Purpose | Target pages | Required artifacts |
|---|---|---:|---|
| 1.1 | CLIの目的を説明する | 2 | 図1.1 |
| 1.2 | 実装を読む | 5 | リスト1.1 |
| 1.3 | 実行して結果を確認する | 4 | run record |
| 1.4 | まとめと確認問題 | 1 | quiz |

## Code And Command Examples

| Listing | Source path | Purpose | Verification |
|---|---|---|---|
| リスト1.1 | sample-code/ch01/log_summary.py | ログ集計CLI本体 | py_compile and runtime execution |

## Real-Environment Verification

- Required: yes
- Environment: local-python
- Commands or scenario: run the CLI with `--status 500`
- Expected evidence: output counts `/api/orders` as 2 and `/api/users` as 1
- Cleanup: none
