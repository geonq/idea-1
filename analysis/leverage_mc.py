"""Layered-leverage structural model.

Question: when consumer credit is stacked underneath broker leverage, what is
(a) the effective leverage on the customer's own capital, (b) the probability
that the trading account is exhausted, and (c) what the lender recovers?

Pure stdlib (no numpy in this environment). Deterministic + Monte Carlo.

Model
-----
C    customer own capital deposited in the broker account
L    loan principal, also deposited into the same broker account
A    = C + L  cash in account
m    broker maximum leverage (gross notional / account equity)
N    = m * A   gross notional at inception
beta maintenance-margin ratio: the account is closed out when equity falls to
     beta * (initial margin), where initial margin = N/m = A. beta is the
     maintenance/initial ratio, typical 0.4-0.5. NOTE: the maintenance
     requirement expressed as a fraction of *notional* is beta/m, and that is
     why the close-out return is (beta-1)/m and not beta - 1/m.

Equity path (self-financing, broker financing charged on the account):
    E_t = A + N * R_t - financing_t - commission_t
    R_t = price return since inception

Close-out threshold in return space (derived, no simulation needed):
    A + N*R <= beta*N   =>   R <= (beta - 1)/m
    i.e. an adverse move of only (1-beta)/m wipes out the equity.
    At m=5, beta=0.5 -> -10.0%   At m=20 -> -2.5%   At m=30 -> -1.67%

On close-out the broker satisfies its own claim first; the lender receives
max(0, E_closeout) against L. The lender's remaining claim survives on the
customer personally (recourse), so the model reports BOTH the collateral-side
recovery and the recourse loan book.
"""

import json
import math
import random
import statistics as st

STEPS_PER_YEAR = 252


def closeout_return(m: float, beta: float) -> float:
    """Adverse return that triggers broker close-out."""
    return (beta - 1.0) / m


# ---------------------------------------------------------------- deterministic
def deterministic_table():
    rows = []
    beta = 0.50
    for m in (1, 2, 5, 10, 20, 30):
        for share in (0.0, 0.10, 0.25, 0.50, 1.00):
            # share = C / L  (customer capital as a fraction of borrowed amount)
            if share == 0:
                c, l = 0.0, 1.0
            else:
                c, l = share, 1.0
            a = c + l
            n = m * a
            eff_lev = n / c if c > 0 else float("inf")
            own_loss = (c / n) if c > 0 else None   # return that wipes out C
            rows.append(
                {
                    "broker_leverage_m": m,
                    "C_over_L": share,
                    "account_cash_A": a,
                    "gross_notional_N": n,
                    "effective_leverage_on_own_capital": (
                        round(eff_lev, 2) if eff_lev != float("inf") else None
                    ),
                    "adverse_move_to_closeout_pct": round(100 * closeout_return(m, beta), 3),
                    "adverse_move_to_total_loss_of_own_capital_pct": (
                        round(100 * own_loss, 3) if own_loss else None
                    ),
                    "residual_equity_at_closeout_frac_of_L": round(
                        beta * a / l, 4
                    ),
                }
            )
    return rows


# ------------------------------------------------------------------ monte carlo
def simulate(
    m=5.0,
    c_over_l=0.25,
    sigma=0.55,
    mu=0.0,
    months=12,
    beta=0.50,
    broker_financing_apr=0.065,
    commission_bps_per_side=5.0,
    borrow_rate_for_financing=True,
    n_paths=20000,
    seed=7,
    antithetic=True,
):
    """Return aggregate statistics for one scenario cell.

    c_over_l = C / L. Absolute scale is irrelevant (results are scale free),
    L is set to 1.0 and C = c_over_l.
    """
    rng = random.Random(seed)
    L = 1.0
    C = c_over_l
    A = C + L
    N = m * A
    steps = months * 21
    dt = 1.0 / STEPS_PER_YEAR
    sdt = sigma * math.sqrt(dt)
    drift = (mu - 0.5 * sigma * sigma) * dt

    maintenance_floor = beta * A      # currency amount that triggers close-out
    fin_rate = broker_financing_apr * dt
    # round-trip commission expressed as a fraction of notional, charged once
    comm = (2 * commission_bps_per_side / 10000.0) * N

    def one(z_sign):
        a = A
        r_cum = 0.0
        financing = 0.0
        for _ in range(steps):
            z = rng.gauss(0.0, 1.0) * z_sign
            r_cum += drift + sdt * z
            # broker financing on the borrowed notional, charged on the account
            if borrow_rate_for_financing:
                financing += fin_rate * N
            equity = a + N * r_cum - financing - comm
            if equity <= maintenance_floor:
                return ("closeout", max(0.0, equity), r_cum, financing)
        equity = a + N * r_cum - financing - comm
        return ("survived", max(0.0, equity), r_cum, financing)

    stats = {"closeout": 0, "survived": 0}
    recovery_on_L = []          # lender recovery from the account, as a fraction of L
    shortfall = []
    equity_positive_at_end = 0
    for i in range(n_paths):
        sign = 1.0 if (not antithetic or i % 2 == 0) else -1.0
        kind, equity, r_cum, fin = one(sign)
        stats[kind] += 1
        recovery_on_L.append(min(1.0, equity / L))
        shortfall.append(max(0.0, L - equity))
        if equity > 0:
            equity_positive_at_end += 1

    n = float(n_paths)
    rec = sorted(recovery_on_L)
    return {
        "scenario": {
            "broker_leverage_m": m,
            "C_over_L": c_over_l,
            "sigma_annual": sigma,
            "mu_annual": mu,
            "months": months,
            "beta_maintenance": beta,
            "broker_financing_apr": broker_financing_apr,
            "commission_bps_per_side": commission_bps_per_side,
            "paths": n_paths,
        },
        "p_closeout": round(stats["closeout"] / n, 4),
        "p_any_positive_equity": round(equity_positive_at_end / n, 4),
        "collateral_recovery_frac_of_L": {
            "mean": round(st.mean(recovery_on_L), 4),
            "median": round(rec[len(rec) // 2], 4),
            "p10": round(rec[int(0.10 * n)], 4),
            "p90": round(rec[int(0.90 * n)], 4),
        },
        "mean_shortfall_frac_of_L": round(st.mean(shortfall), 4),
        "p_loan_fully_collateralised": round(
            sum(1 for r in recovery_on_L if r >= 1.0 - 1e-12) / n, 4
        ),
    }


def main():
    out = {
        "concept": "credit-backed leveraged trading - structural leverage model",
        "caveat": (
            "Structural model with assumed parameters, NOT calibrated to any real "
            "book. Purpose: establish the sign and order of magnitude of the "
            "leverage/close-out/recovery relationship, not a forecast."
        ),
        "deterministic": deterministic_table(),
        "monte_carlo": [],
    }

    grid = [
        # (broker leverage, C/L, annual sigma)
        (1.0, 0.25, 0.25),
        (2.0, 0.25, 0.25),
        (5.0, 0.00, 0.55),
        (5.0, 0.10, 0.55),
        (5.0, 0.25, 0.55),
        (5.0, 0.50, 0.55),
        (5.0, 1.00, 0.55),
        (10.0, 0.25, 0.55),
        (20.0, 0.25, 0.55),
        (30.0, 0.25, 0.55),
        (5.0, 0.25, 0.25),
        (5.0, 0.25, 1.00),
        (30.0, 0.00, 1.20),
    ]
    for m, cl, sig in grid:
        out["monte_carlo"].append(
            simulate(m=m, c_over_l=cl, sigma=sig, n_paths=20000)
        )

    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
