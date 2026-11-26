"""Longevity model: 10-year survival of the two forms of the concept.

Form A "vendor": software/pricing sold to licensed lenders and brokers (the
viable form). Form B "lender": a licensed consumer lender in a permissive
jurisdiction (the hypothetical form).

The model is deliberately small and fully inspectable. Every parameter is an
assumption, labelled as such in R39. Reproduce:

    python analysis/longevity_mc.py
"""
import json
import random
import statistics

MONTHS = 120
NOTE_A = 15_000.0
LGD = 0.45
PATH = "analysis/outputs/longevity_mc.json"


def run_vendor(rng, market_open=0.55, churn=0.10, shock=0.04):
    """Software sold to licensed institutions. Funding is traction-contingent."""
    cash = 150_000.0
    burn = 9_000.0
    reps = 1
    logos = 0
    acv = 130_000.0
    rounds = {14: (0.0, 1, 1.0e6), 32: (1.0e6, 4, 3.0e6),
              56: (5.0e6, 10, 10.0e6), 80: (15.0e6, 20, 25.0e6)}
    for m in range(1, MONTHS + 1):
        # one salesperson closes 1.8 logos/year once there is a product
        rate = min(0.9, 0.03 + 0.12 * reps)
        new = 0
        for _ in range(8):
            if rng.random() < rate:
                new += 1
            else:
                break
        logos = max(0, int(logos * (1 - churn / 12))) + new
        arr = logos * acv
        cash += arr / 12 - burn
        if arr / max(reps, 1) > 150_000:
            reps += 1
            burn += 2_500
        if m in rounds:
            need_arr, need_logos, size = rounds[m]
            if arr >= need_arr and logos >= need_logos and rng.random() < market_open:
                cash += size
        if rng.random() < shock / 12:
            logos = int(logos * 0.70)
        if cash < 0:
            return False, m, logos * acv

    return True, MONTHS, logos * acv


def lender_margin(accept, price=0.0864, observed_default=0.82):
    """The lender form: screening is the only lever, and it cannot fix the sign."""
    d = max(0.02, observed_default - 0.55 * accept)
    i = price / 12
    pmt = NOTE_A * i / (1 - (1 + i) ** -36)
    interest = pmt * 36 - NOTE_A
    return d, 0.005 * NOTE_A + interest * (1 - d) - LGD * NOTE_A * d


def sweep():
    rng = random.Random(7)
    out = {"vendor": {}, "lender": {}}
    scenarios = {
        "base": dict(market_open=0.55, churn=0.10, shock=0.04),
        "market shut": dict(market_open=0.35, churn=0.10, shock=0.04),
        "market open": dict(market_open=0.75, churn=0.10, shock=0.04),
        "churn 20 %": dict(market_open=0.55, churn=0.20, shock=0.04),
        "shock 8 %": dict(market_open=0.55, churn=0.10, shock=0.08),
    }
    for name, kw in scenarios.items():
        runs = [run_vendor(rng, **kw) for _ in range(2000)]
        alive = sum(1 for ok, _, _ in runs if ok)
        deaths = [m for ok, m, _ in runs if not ok]
        arrs = [a for ok, _, a in runs if ok]
        out["vendor"][name] = {
            "survival_120m": round(alive / len(runs), 3),
            "median_death_month": int(statistics.median(deaths)) if deaths else None,
            "median_arr_120m": int(statistics.median(arrs)) if arrs else 0,
        }
    for name, accept in (("peer, screen 0 %", 0.0), ("peer, screen 30 %", 0.30),
                          ("peer, screen 60 %", 0.60), ("peer, screen 90 %", 0.90),
                          ("ceiling, screen 0 %", 0.0), ("ceiling, screen 30 %", 0.30),
                          ("ceiling, screen 60 %", 0.60), ("ceiling, screen 90 %", 0.90)):
        price = 0.0864 if name.startswith("peer") else 0.1728
        d, margin = lender_margin(accept, price)
        fixed = 60_000.0
        out["lender"][name] = {
            "accepted_default_rate": round(d, 3),
            "margin_per_loan": round(margin, 2),
            "loans_per_month_to_cover_60k_fixed": round(fixed / margin, 1) if margin > 0 else None,
        }
    return out


if __name__ == "__main__":
    result = sweep()
    with open(PATH, "w") as fh:
        json.dump(result, fh, indent=2)
    print(json.dumps(result, indent=2))
