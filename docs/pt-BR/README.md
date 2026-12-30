![Google Play · US 4.7, DE 4.1](../../assets/overview.svg)

<h1 align="center">Como comparar notas de apps no Google Play por país com Python</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português (BR)](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

Um aplicativo tem nota 4,7 nos EUA e 4,1 na Alemanha. Confira o identificador do pacote, não o nome traduzido.

> **Dados fictícios · uso local, sem chave ou serviço pago**
>
> [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=google-play-rating-comparison&utm_content=repository-readme) é apenas uma referência. A ferramenta lê JSON local, sem acessar o site ou serviços externos.

## Quick Start

```sh
python3 src/export.py --out exports/demo
```

```text
4 rows | report.csv + report.json
```

[Input JSON](../../examples/input.json) → [CSV](../../examples/report.csv) · [JSON](../../examples/report.json)

## Como ler o resultado

| package | US_stars | DE_stars | delta | US_min | DE_min | state |
| --- | --- | --- | --- | --- | --- | --- |
| demo.notes | 4.7 | 4.1 | -0.60 | 1000000 | 1000000 | paired |
| demo.scan | 4.2 | 4.5 | 0.30 | 500000 | 500000 | paired |
| demo.studio | 4.6 | — | — | 10000 | — | missing_DE |
| demo.timer | — | 4 | — | — | 10000 | unrated |

Alemanha menos EUA resulta em −0,60 para demo.notes e +0,30 para demo.scan. Revise a página alemã do primeiro. Não é uma queda ao longo do tempo.

## Formato de entrada

Use duas listas locais autorizadas em JSON no formato do 2scraper, do mesmo período, dispositivo e escopo. Confirme a coleta completa antes de usar a opção abaixo. Compare rating e não rating_raw.

| JSON | Formato de entrada |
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

missing_DE indica ausência na amostra alemã; unrated indica falta de nota. Não some as faixas mínimas de instalações como se fossem totais por país.

## Testing

```sh
python3 -m unittest discover -s tests
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[Formato de entrada → Python](../../src/analysis.py) · [Tests](../../tests/test_analysis.py) · [Support](../../SUPPORT.md)

## Responsible Use

Não guarde nomes nem contatos. Exclua as cópias após a revisão.

[Security](../../SECURITY.md) · [Contributing](../../CONTRIBUTING.md) · [Review](../../REVIEW.md)

## Conclusion

Separe pares válidos e dados ausentes. Use apenas campos autorizados. Pare se houver verificação, login, recusa ou limite e consulte o responsável. Não envie dados para [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=google-play-rating-comparison&utm_content=repository-readme).

## Maintainer Note

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
