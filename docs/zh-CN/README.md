![Google Play · US 4.7, DE 4.1](../../assets/overview.svg)

<h1 align="center">同一款 App 在不同国家差几分？用 Python 对比 Google Play 评分</h1>

[English](../../README.md) · [简体中文](../../docs/zh-CN/README.md) · [日本語](../../docs/ja/README.md) · [Español](../../docs/es/README.md) · [Português (BR)](../../docs/pt-BR/README.md) · [한국어](../../docs/ko/README.md)

## Introduction

同一款笔记应用，美国商店显示 4.7 分，德国商店只有 4.1 分。做出海运营时，你会先查德语版商店页，还是先确认两条记录是不是同一款应用？应用名称可以翻译，包名才是这次配对的依据。

> **虚构数据 · 本地分析 · 不需要密钥或付费服务**
>
> [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=google-play-rating-comparison&utm_content=repository-readme) 仅作背景说明。工具只读本地 JSON，不请求网站，也不调用验证码服务。

## Quick Start

```sh
python3 src/export.py --out exports/demo
```

```text
4 rows | report.csv + report.json
```

[Input JSON](../../examples/input.json) → [CSV](../../examples/report.csv) · [JSON](../../examples/report.json)

## 如何读结果

| package | US_stars | DE_stars | delta | US_min | DE_min | state |
| --- | --- | --- | --- | --- | --- | --- |
| demo.notes | 4.7 | 4.1 | -0.60 | 1000000 | 1000000 | paired |
| demo.scan | 4.2 | 4.5 | 0.30 | 500000 | 500000 | paired |
| demo.studio | 4.6 | — | — | 10000 | — | missing_DE |
| demo.timer | — | 4 | — | — | 10000 | unrated |

用德国评分减去美国评分，demo.notes 低 0.60 分，demo.scan 高 0.30 分。先把前者列入德语商店页的复核清单，再查看同一时期获准使用的反馈汇总。跨市场差距不是评分随时间下跌，也不能仅凭它判断翻译有问题。

## 输入约定

准备同一时段、同一设备类型、同一榜单范围的两份获准列表。可以直接读符合 2scraper 列表结构的两个本地 JSON 数组，也可以按上面的示例整理输入。先确认两次采集均完整，再使用下方确认参数。这里比较展示评分 rating，不混用精度更高的 rating_raw。

| JSON | 输入约定 |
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

missing_DE 是德国样本里没这条记录，不等于德国下架。unrated 是两边都找到了，但至少一边没评分。两个市场都显示 100 万+ 安装时，不能相加成 200 万次下载：这是安装量下限，并非各国单独统计。

## Testing

```sh
python3 -m unittest discover -s tests
python3 scripts/smoke.py
python3 scripts/check_links.py
```

[输入约定 → Python](../../src/analysis.py) · [Tests](../../tests/test_analysis.py) · [Support](../../SUPPORT.md)

## Responsible Use

不保留姓名、联系方式或个人档案，核对后删除工作副本。

[Security](../../SECURITY.md) · [Contributing](../../CONTRIBUTING.md) · [Review](../../REVIEW.md)

## Conclusion

优先核对已配对的评分差，再单独补查缺失项。 只用有权处理的最少字段。若上游出现验证、登录、拒绝或限流，立即停止并联系数据负责人。不要将数据发送至 [CapSolver](https://www.capsolver.com/?utm_source=github&utm_medium=referral&utm_campaign=google-play-rating-comparison&utm_content=repository-readme)。

## Maintainer Note

Developer sharing CapSolver integration examples.

## License

[MIT](../../LICENSE)
