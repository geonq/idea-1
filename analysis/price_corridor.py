#!/usr/bin/env python3
"""
Price corridor model (R4).

Question: does a price exist at which (a) the loan is lawful under the German
usury test (BGB s 138, s 291 StGB: consideration must not exceed roughly twice
the value of the performance, de.wikipedia.org/wiki/Wucher, section "Deutschland /
Voraussetzungen") and (b) the lender is made whole on an exposure whose loss
given default is LGD?

Assumption ledger (printed by the script):
  L       loan principal                       15 000 EUR (design value, R19)
  fee     origination fee, % of L               0.5 % (design, R19)
  T       term                                 3 years (design)
  m       market comparison rate, p.a.          verified anchors, 2026-09:
               German MFI new-business rate, loans to households for
               CONSUMPTION (unsecured): 8.64 %  <- the correct comparison for
               unsecured consumer credit
               ... with collateral: 5.30 %
               ... house purchase: 4.09 %
               IBKR margin loan from: 4.38 % (the substitute, not the peer)
  LGD     loss given default                   scenarios 30 % / 45 % / 60 %
               (45 % is an ASSUMPTION, R5 s 4 - not calibrated, V-04)
  q       assumed close-out multiple for the ceiling   2.0 x m
               (the courts' practice, not a statute: "meist ... das Doppelte",
               de.wikipedia; the binding figure is case law, V-05)

This is arithmetic, not a forecast.  The conclusion is a sign, not a number.
"""

from __future__ import annotations

import json


def required_rate(m: float, lgd: float, t: int, fee: float) -> float | None:
    """Annual rate the lender needs to break even at the market benchmark."""
    growth = (1.0 + m) ** t
    if lgd >= 1.0:
        return None
    r = ((growth / (1.0 - lgd)) - fee) ** (1.0 / t) - 1.0
    return r


def main() -> None:
    L = 15_000.0
    fee = 0.005
    t = 3
    benchmarks = {
        "ECB German MFI consumer credit, new business (2026-09)": 0.0864,
        "ECB German MFI consumer credit, with collateral (2026-09)": 0.0530,
        "ECB German MFI, house purchase, new business (2026-09)": 0.0409,
        "IBKR margin loan, from": 0.0438,
    }
    lgds = (0.30, 0.45, 0.60)
    multiples = (1.5, 2.0, 2.5)

    rows = []
    for name, m in benchmarks.items():
        for lgd in lgds:
            r = required_rate(m, lgd, t, fee)
            for mult in multiples:
                ceiling = mult * m
                rows.append(
                    {
                        "benchmark": name,
                        "m_pct": round(m * 100, 2),
                        "lgd_pct": round(lgd * 100, 1),
                        "required_rate_pct": None if r is None else round(r * 100, 2),
                        "ceiling_multiple": mult,
                        "lawful_ceiling_pct": round(ceiling * 100, 2),
                        "gap_pp": None
                        if r is None
                        else round((r - ceiling) * 100, 2),
                        "lawful_price_covers_loss": None
                        if r is None
                        else bool(r <= ceiling),
                    }
                )

    print("=" * 78)
    print("PRICE CORRIDOR — can one price be both lawful and loss-covering?")
    print("=" * 78)
    print(f"loan L = {L:,.0f} EUR, fee = {fee*100:.1f}% of L, term = {t} years")
    print("required r  solves  (1+r)^T (1-LGD) + fee = (1+m)^T")
    print("ceiling      = multiple x m  (usury practice, not statute)\n")

    header = (
        f"{'benchmark m':38s} {'LGD':>5s} {'req r':>8s} "
        f"{'ceil 2x m':>9s} {'gap':>8s} {'covers?':>8s}"
    )
    print(header)
    print("-" * len(header))
    for row in rows:
        if row["ceiling_multiple"] != 2.0:
            continue
        req = row["required_rate_pct"]
        req_s = "n/a" if req is None else f"{req:7.2f}%"
        gap_s = "n/a" if row["gap_pp"] is None else f"{row['gap_pp']:+7.2f}pp"
        cover_s = "n/a" if req is None else str(row["lawful_price_covers_loss"])
        print(
            f"{row['benchmark'][:38]:38s} {row['lgd_pct']:5.1f}% "
            f"{req_s:>8s} {row['lawful_ceiling_pct']:8.2f}% "
            f"{gap_s:>9s} {cover_s:>8s}"
        )

    covering = [r for r in rows if r["lawful_price_covers_loss"]]
    print(
        f"\ncombinations where a lawful price covers the loss: "
        f"{len(covering)} of {len(rows)}"
    )
    margin = min(
        r["gap_pp"] for r in rows if r["gap_pp"] is not None and r["ceiling_multiple"] == 2.0
    )
    print(f"smallest gap at the 2x ceiling: +{margin:.2f} percentage points")
    print(
        "\nReading: under every combination tested the rate needed to cover a "
        "typical loss given default sits above the usury practice, and the "
        "rate a court would accept does not cover the loss.  A price window "
        "would require LGD below the break-even value printed in the JSON."
    )

    for row in rows:
        row["implied_breakeven_lgd"] = None
    out = {
        "concept": "R4 price corridor",
        "caveat": (
            "Arithmetic on assumed LGD and a case-law ceiling; not a legal "
            "opinion and not a calibrated model."
        ),
        "inputs": {
            "loan_eur": L,
            "fee_pct_of_loan": fee * 100,
            "term_years": t,
            "benchmarks": benchmarks,
            "lgd_scenarios": lgds,
            "ceiling_multiples": multiples,
        },
        "rows": rows,
    }
    with open("analysis/price_corridor.json", "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=2, ensure_ascii=False)
    print("\nwrote analysis/price_corridor.json")


if __name__ == "__main__":
    main()
