![Google Play · US 4.7, DE 4.1](../../assets/overview.svg)

<h1 align="center">Python으로 Google Play 앱 평점을 국가별로 비교하기</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português (BR)](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

같은 앱이 미국에서는 4.7점, 독일에서는 4.1점입니다. 번역된 이름 대신 패키지 ID로 같은 앱인지 확인하세요.

> **가상 데이터 · 오프라인 · 키와 유료 서비스 불필요**
>
> [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=google-play-rating-comparison&utm_content=repository-readme)는 참고용입니다. 로컬 JSON만 읽고 사이트나 외부 서비스에 연결하지 않습니다.

## Quick Start

```sh
python3 src/export.py --out exports/demo
```

```text
4 rows | report.csv + report.json
```

[Input JSON](../../examples/input.json) → [CSV](../../examples/report.csv) · [JSON](../../examples/report.json)

## 결과 해석

| package | US_stars | DE_stars | delta | US_min | DE_min | state |
| --- | --- | --- | --- | --- | --- | --- |
| demo.notes | 4.7 | 4.1 | -0.60 | 1000000 | 1000000 | paired |
| demo.scan | 4.2 | 4.5 | 0.30 | 500000 | 500000 | paired |
| demo.studio | 4.6 | — | — | 10000 | — | missing_DE |
| demo.timer | — | 4 | — | — | 10000 | unrated |

독일에서 미국 평점을 빼면 demo.notes는 −0.60점, demo.scan은 +0.30점입니다. 첫 앱의 독일어 페이지를 점검하세요. 시간에 따른 하락이 아닙니다.

## 입력 형식

같은 시점, 기기 유형 및 범위의 허가된 2scraper 형식 로컬 JSON 목록 두 개를 사용하세요. 둘 다 완전한지 확인한 후에만 아래 옵션을 사용합니다. rating_raw가 아닌 표시 평점 rating을 비교합니다.

| JSON | 입력 형식 |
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

missing_DE는 독일 표본에 없다는 뜻이고 unrated는 평점이 없다는 뜻입니다. 설치 수 하한을 국가별 다운로드 수로 보고 더하면 안 됩니다.

## Testing

```sh
python3 -m unittest discover -s tests
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[입력 형식 → Python](../../src/analysis.py) · [Tests](../../tests/test_analysis.py) · [Support](../../SUPPORT.md)

## Responsible Use

이름과 연락처를 저장하지 말고 검토 후 작업 사본을 삭제하세요.

[Security](../../SECURITY.md) · [Contributing](../../CONTRIBUTING.md) · [Review](../../REVIEW.md)

## Conclusion

대응되는 앱과 누락된 앱을 구분하세요. 허가된 최소 항목만 사용하세요. 인증, 로그인, 거부, 제한이 발생하면 중단하고 담당자에게 문의하세요. 다음 서비스에 데이터를 보내지 마세요: [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=google-play-rating-comparison&utm_content=repository-readme).

## Maintainer Note

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
