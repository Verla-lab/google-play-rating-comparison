![Google Play · US 4.7, DE 4.1](../../assets/overview.svg)

<h1 align="center">Python で Google Play のアプリ評価を国別に比較する</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português (BR)](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

米国で4.7、ドイツで4.1のアプリ。翻訳名ではなくパッケージ ID で同じアプリを照合します。

> **架空データ・オフライン・鍵や有料サービスは不要**
>
> [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=google-play-rating-comparison&utm_content=repository-readme)は参考情報です。ローカル JSON のみを読み、サイトや外部サービスに接続しません。

## Quick Start

```sh
python3 src/export.py --out exports/demo
```

```text
4 rows | report.csv + report.json
```

[Input JSON](../../examples/input.json) → [CSV](../../examples/report.csv) · [JSON](../../examples/report.json)

## 結果の読み方

| package | US_stars | DE_stars | delta | US_min | DE_min | state |
| --- | --- | --- | --- | --- | --- | --- |
| demo.notes | 4.7 | 4.1 | -0.60 | 1000000 | 1000000 | paired |
| demo.scan | 4.2 | 4.5 | 0.30 | 500000 | 500000 | paired |
| demo.studio | 4.6 | — | — | 10000 | — | missing_DE |
| demo.timer | — | 4 | — | — | 10000 | unrated |

ドイツから米国を引くと demo.notes は −0.60、demo.scan は +0.30。前者の現地版を確認します。時系列の下落ではありません。

## 入力仕様

日時、端末区分、集計範囲を合わせた許可済みの一覧を使います。2scraper 形式のローカル JSON 配列を2つ用意し、取得完了を確認した場合のみ下のフラグを使います。表示値 rating を比較します。

| JSON | 入力仕様 |
| --- | --- |
| `status` | `complete` → OK · [verification → STOP](../../examples/stopped.json) |
| `records` | 1–5000 · UTF-8 · ≤ 2 MB |
| `markets` | [US](../../examples/US.json) → [DE](../../examples/DE.json) |
| `sku`, `gl` | demo.notes · US / DE |
| `rating` | 1–5 / null |
| `installs_min` | 1000000+ → 1000000 / null |

**2scraper JSON** · `source = play.google.com` · `price_source = listing`

```sh
python3 src/export.py --listings examples/US.json examples/DE.json --markets US DE --confirmed-complete --out exports/check
```

`delta = DE_stars − US_stars`

## FAQ

missing_DE はドイツの標本にないこと、unrated は評価不足です。インストール数の下限を国別の件数として合算しないでください。

## Testing

```sh
python3 -m unittest discover -s tests
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[入力仕様 → Python](../../src/analysis.py) · [Tests](../../tests/test_analysis.py) · [Support](../../SUPPORT.md)

## Responsible Use

氏名や連絡先を保存せず、確認後に作業用ファイルを削除します。

[Security](../../SECURITY.md) · [Contributing](../../CONTRIBUTING.md) · [Review](../../REVIEW.md)

## Conclusion

照合済みの差と欠損を分けて扱います。 許可された必要最小限の項目のみを使います。認証、拒否、制限時は停止して管理者へ。次のサービスへデータを送信しません： [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=google-play-rating-comparison&utm_content=repository-readme)。

## Maintainer Note

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
