![Google Play · US 4.7, DE 4.1](assets/overview.svg)

# Google Play: compare app ratings by country

[English](README.md) · [简体中文](docs/zh-CN/README.md) · [日本語](docs/ja/README.md) · [Español](docs/es/README.md) · [Português (BR)](docs/pt-BR/README.md) · [한국어](docs/ko/README.md)

## Introduction

Your app shows 4.7 in the US and 4.1 in Germany. Is that a market gap or did a localized title match the wrong app? Pair listings by Android package ID before comparing the scores.

> **Synthetic data · offline analysis · no key or paid service**
>
> [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=google-play-rating-comparison&utm_content=repository-readme) is mentioned for context only. This tool reads local JSON; it neither fetches pages nor calls a solver.

## Quick Start

Run from the repository root with Python 3.12. The example uses only the standard library and writes to a new directory. No network access is needed.

```sh
python3 src/export.py --out exports/demo
```

```text
4 rows | report.csv + report.json
```

[Input JSON](examples/input.json) → [CSV](examples/report.csv) · [JSON](examples/report.json)

## Read the result

| package | US_stars | DE_stars | delta | US_min | DE_min | state |
| --- | --- | --- | --- | --- | --- | --- |
| demo.notes | 4.7 | 4.1 | -0.60 | 1000000 | 1000000 | paired |
| demo.scan | 4.2 | 4.5 | 0.30 | 500000 | 500000 | paired |
| demo.studio | 4.6 | — | — | 10000 | — | missing_DE |
| demo.timer | — | 4 | — | — | 10000 | unrated |

Germany minus US gives −0.60 stars for demo.notes and +0.30 for demo.scan. Review the localized store page for the first app. This is a cross-market gap, not a drop over time or proof of a translation problem.

## Input contract

Use two authorized local JSON arrays shaped like 2scraper listing exports. Match the date, device class and listing scope. Confirm both captures are complete before using the flag below. Alternatively, supply the normalized input. Keep only the displayed rating, not rating_raw.

| JSON | Input contract |
| --- | --- |
| `status` | `complete` → OK · [verification → STOP](examples/stopped.json) |
| `records` | 1–5000 · UTF-8 · ≤ 2 MB |
| `markets` | [US](examples/US.json) → [DE](examples/DE.json) |
| `sku`, `gl` | demo.notes · US / DE |
| `rating` | 1–5 / null |
| `installs_min` | 1000000+ → 1000000 / null |

**2scraper JSON** · `source = play.google.com` · `price_source = listing`

```sh
python3 src/export.py --listings examples/US.json examples/DE.json --markets US DE --confirmed-complete --out exports/check
```

`delta = DE_stars − US_stars`

## FAQ

missing_DE means absent from the supplied German sample; unrated means both rows exist but a score is missing. The installation bucket is a lower bound, not a country-specific download total. Never add the two columns.

## Testing

```sh
python3 -m unittest discover -s tests
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[Input contract → Python](src/analysis.py) · [Tests](tests/test_analysis.py) · [Support](SUPPORT.md)

## Responsible Use

Do not retain names, contacts or personal records. Delete working copies after review.

[Security](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Review](REVIEW.md)

## Conclusion

Compare paired rows first. Check unmatched packages separately. Use only authorized, minimized files. Stop on a challenge, sign-in, denied access or rate limit and ask the data owner. Do not send data to [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=google-play-rating-comparison&utm_content=repository-readme).

## Maintainer Note

Developer sharing CapSolver integration examples.

## License

[MIT](LICENSE)
