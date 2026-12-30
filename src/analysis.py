"""Compare displayed store ratings for two markets, never merge counts."""

import re
from decimal import Decimal

FIELDS = {"sku", "gl", "rating", "installs_min"}


def project(rows):
    if not isinstance(rows, list) or not 1 <= len(rows) <= 5000:
        raise ValueError
    picked = []
    for r in rows:
        if (
            not isinstance(r, dict)
            or r.get("source") != "play.google.com"
            or r.get("price_source") != "listing"
            or "status" in r
        ):
            raise ValueError("not an approved listing")
        picked.append({k: r[k] for k in FIELDS})
    return picked


def analyze(data):
    if set(data) != {"status", "records", "markets"}:
        raise ValueError
    markets = data["markets"]
    if (
        not isinstance(markets, list)
        or len(markets) != 2
        or not all(isinstance(m, str) and re.fullmatch("[A-Z]{2}", m) for m in markets)
        or markets[0] == markets[1]
    ):
        raise ValueError("choose two different markets")
    left, right = markets
    apps = {}
    for row in data["records"]:
        if set(row) != FIELDS:
            raise ValueError
        package, market, score, installs = (
            row["sku"],
            row["gl"],
            row["rating"],
            row["installs_min"],
        )
        if (
            not isinstance(package, str)
            or len(package) > 200
            or not re.fullmatch(
                r"[a-zA-Z][a-zA-Z0-9_]*(?:\.[a-zA-Z][a-zA-Z0-9_]*)+", package
            )
            or market not in markets
        ):
            raise ValueError("bad package or market")
        if score is not None and (
            type(score) not in (int, float)
            or not 1 <= score <= 5
            or Decimal(str(score)).as_tuple().exponent < -2
        ):
            raise ValueError("expected displayed score")
        if installs is not None and (
            type(installs) is not int or not 0 <= installs <= 10**12
        ):
            raise ValueError
        pair = apps.setdefault(package, {})
        if pair.setdefault(market, (score, installs)) != (score, installs):
            raise ValueError("conflicting store records")
    report = []
    for package, pair in sorted(apps.items()):
        a, ia = pair.get(left, (None, None))
        b, ib = pair.get(right, (None, None))
        delta = None
        if len(pair) < 2:
            state = "missing_" + (right if left in pair else left)
        elif a is None or b is None:
            state = "unrated"
        else:
            state = "paired"
            delta = f"{Decimal(str(b)) - Decimal(str(a)):.2f}"
        report.append(
            {
                "package": package,
                left + "_stars": a,
                right + "_stars": b,
                "delta": delta,
                left + "_min": ia,
                right + "_min": ib,
                "state": state,
            }
        )
    return report
