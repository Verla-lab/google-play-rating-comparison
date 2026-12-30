![Google Play · US 4.7, DE 4.1](../../assets/overview.svg)

<h1 align="center">Cómo comparar las valoraciones de Google Play por país con Python</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português (BR)](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

Una app tiene 4,7 en EE. UU. y 4,1 en Alemania. Comprueba el identificador de paquete en vez del nombre traducido.

> **Datos ficticios · sin conexión, claves ni servicios de pago**
>
> [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=google-play-rating-comparison&utm_content=repository-readme) solo se menciona como referencia. La herramienta lee JSON local sin acceder al sitio ni a servicios externos.

## Quick Start

```sh
python3 src/export.py --out exports/demo
```

```text
4 rows | report.csv + report.json
```

[Input JSON](../../examples/input.json) → [CSV](../../examples/report.csv) · [JSON](../../examples/report.json)

## Interpretación

| package | US_stars | DE_stars | delta | US_min | DE_min | state |
| --- | --- | --- | --- | --- | --- | --- |
| demo.notes | 4.7 | 4.1 | -0.60 | 1000000 | 1000000 | paired |
| demo.scan | 4.2 | 4.5 | 0.30 | 500000 | 500000 | paired |
| demo.studio | 4.6 | — | — | 10000 | — | missing_DE |
| demo.timer | — | 4 | — | — | 10000 | unrated |

Alemania menos EE. UU. da −0,60 para demo.notes y +0,30 para demo.scan. Revisa la ficha alemana de la primera. No indica una caída temporal.

## Formato de entrada

Usa dos listas locales autorizadas en formato JSON de 2scraper del mismo periodo, dispositivo y alcance. Confirma que ambas estén completas antes de usar el indicador. Compara rating, no rating_raw.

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

missing_DE indica ausencia en la muestra alemana; unrated, una puntuación ausente. Las instalaciones mínimas no son totales por país y no se suman.

## Testing

```sh
python3 -m unittest discover -s tests
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[Formato de entrada → Python](../../src/analysis.py) · [Tests](../../tests/test_analysis.py) · [Support](../../SUPPORT.md)

## Responsible Use

No guardes nombres ni contactos. Elimina las copias después de revisarlas.

[Security](../../SECURITY.md) · [Contributing](../../CONTRIBUTING.md) · [Review](../../REVIEW.md)

## Conclusion

Separa los pares válidos de los registros incompletos. Usa solo campos autorizados. Ante verificación, inicio de sesión, rechazo o límite, detente y consulta al responsable. No envíes datos a [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=google-play-rating-comparison&utm_content=repository-readme).

## Maintainer Note

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
