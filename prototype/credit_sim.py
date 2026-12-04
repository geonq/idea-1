"""Phase 3 prototype: simulated underwriting and trading exposure.

Purpose: run the proposed mechanism end to end on synthetic customers, so that
the claims about affordability, knowledge scoring, margin close-out and residual
debt can be seen operating together instead of being argued in prose.

This is a simulation, not evidence. Every parameter below is either quoted from
the dossier (R12/R19/E-19/E-25) or labelled ASSUMPTION. Nothing here is
calibrated to a real book, and no output may be read as a PD or an LGD.

Run:
    python prototype/credit_sim.py             # metrics for the base scenario
    python prototype/credit_sim.py --seed 11    # a different sample
"""

import argparse
import json
import math
import random

# ---- dossier parameters (do not change without changing the source) ----------
LOAN = 15_000.0          # R12/R19 design loan
MONTHS = 36               # R12
ORIGINATION_FEE = 0.005   # C-05
COMPARISON_RATE = 0.0864  # E-25 effective annual comparison rate
PRICE_CEILING_2X = 2 * COMPARISON_RATE   # E-25/E-29 ceiling used in R19
MAX_BROKER_LEVERAGE = 5.0  # E-19: 5:1 shares/indices, 30:1 FX, 2:1 crypto
MAINTENANCE_BETA = 0.50    # R5 assumption, close-out at half of initial margin
DAYS_PER_MONTH = 21
SIGMA_SHARES = 0.55        # R5 base scenario

# ---- ASSUMPTIONS (labelled; replace with measured values when they exist) ---
AFFORDABILITY_MAX_DTI = 0.35   # total debt service <= 35 % of net income
INCOME_RANGE = (1_400.0, 4_500.0)
OBLIGATION_RANGE = (0.0, 700.0)
BASE_PD36 = 0.20               # ASSUMPTION: applicant pool, not the R12 anchors
KNOWLEDGE_EFFECT = 0.0         # 0 = H11 as refuted: competence does not predict
RESIDUAL_COLLECTION = 0.40     # ASSUMPTION: share of residual debt later paid
LOSS_SHOCK_SIGMA = 0.0         # extra hazard on a leveraged account in drawdown
DOSSIER_PD36 = 0.82            # E-27 proxy: the default rate the dossier assumes


def annuity_payment(rate, principal, months):
    """Constant monthly payment; rate is an effective annual rate."""
    if principal <= 0:
        return 0.0
    i = (1 + rate) ** (1 / 12) - 1
    if i == 0.0:
        return principal / months
    return principal * i / (1 - (1 + i) ** -months)


def approve(customer, rate):
    """The § 505a-style affordability gate plus the knowledge gate."""
    payment = annuity_payment(rate, LOAN, MONTHS)
    dti = (customer["obligations"] + payment) / customer["income"]
    if dti > AFFORDABILITY_MAX_DTI:
        return False, dti
    if customer["knowledge"] < 25:      # R11 tier C: refused under the design
        return False, dti
    return True, dti


def monthly_hazard(pd36):
    return 1 - (1 - pd36) ** (1 / MONTHS)


def simulate_customer(customer, rate, sigma, rng, pd36=BASE_PD36):
    """One approved customer, one path. Returns the lender's cash flows."""
    loan = LOAN
    fee = ORIGINATION_FEE * loan
    a = loan + customer["capital"]          # account cash
    notional = MAX_BROKER_LEVERAGE * a
    floor = MAINTENANCE_BETA * a
    payment = annuity_payment(rate, loan, MONTHS)

    # knowledge enters as a hazard multiplier, exactly as R11 claims it would;
    # with KNOWLEDGE_EFFECT = 0 the score has no predictive power (H11 refuted)
    edge = (70 - customer["knowledge"]) / 70.0
    hazard = monthly_hazard(pd36) * (1 + KNOWLEDGE_EFFECT * edge)
    hazard = min(1.0, max(0.0, hazard))

    drift = -0.5 * sigma * sigma / 252.0
    sdt = sigma / math.sqrt(252.0)
    accumulated = 0.0
    defaulted = closed_out = False
    recovered_from_account = 0.0
    interest = 0.0
    for month in range(MONTHS):
        # trading: 21 daily steps; close-out when equity falls to the floor
        if not closed_out and not defaulted:
            for _ in range(DAYS_PER_MONTH):
                accumulated += drift + sdt * rng.gauss(0.0, 1.0)
                equity = a + notional * accumulated
                if equity <= floor:
                    closed_out = True
                    recovered_from_account = max(0.0, equity)
                    break
        interest += rate / 12.0 * loan * (1 - month / MONTHS)

        if not defaulted and rng.random() < hazard:
            defaulted = True
            if not closed_out:
                # the contractual intervention: close the exposure
                equity = a + notional * accumulated
                recovered_from_account = max(0.0, min(a, equity))
                closed_out = True

    if not defaulted:
        # repaid, whether or not the broker closed the position earlier;
        # a close-out alone is not a default and creates no lender loss
        return {
            "fee": fee, "interest": interest, "loss": 0.0,
            "defaulted": False, "closed_out": closed_out, "residual": 0.0,
        }

    # full recourse: the loan survives the close-out; recovered account
    # equity first, the remainder is a claim collected at RESIDUAL_COLLECTION
    outstanding = loan + interest - recovered_from_account
    outstanding = max(0.0, outstanding)
    loss = outstanding * (1 - RESIDUAL_COLLECTION)
    return {
        "fee": fee, "interest": interest, "loss": loss,
        "defaulted": defaulted, "closed_out": closed_out, "residual": outstanding,
    }


def draw_customer(rng):
    return {
        "income": rng.uniform(*INCOME_RANGE),
        "obligations": rng.uniform(*OBLIGATION_RANGE),
        "capital": rng.choice((0.10, 0.25, 0.50)) * LOAN,
        "knowledge": rng.uniform(0, 100),
    }


def run(rate, sigma, n, seed, pd36=BASE_PD36):
    rng = random.Random(seed)
    approved = declined = 0
    defaults = closeouts = 0
    fee = interest = loss = residual = 0.0
    for _ in range(n):
        customer = draw_customer(rng)
        ok, _dti = approve(customer, rate)
        if not ok:
            declined += 1
            continue
        approved += 1
        result = simulate_customer(customer, rate, sigma, rng, pd36)
        fee += result["fee"]
        interest += result["interest"]
        loss += result["loss"]
        residual += result["residual"]
        defaults += result["defaulted"]
        closeouts += result["closed_out"]
    return {
        "scenario": {"price": round(rate, 4), "pd36": pd36, "sigma": sigma, "customers": n,
                     "seed": seed, "leverage": MAX_BROKER_LEVERAGE,
                     "knowledge_effect": KNOWLEDGE_EFFECT,
                     "residual_collection": RESIDUAL_COLLECTION},
        "approval_rate": round(approved / n, 4),
        "default_rate_of_approved": round(defaults / approved, 4) if approved else None,
        "closeout_rate_of_approved": round(closeouts / approved, 4) if approved else None,
        "revenue_per_approved": round((fee + interest) / approved, 2) if approved else None,
        "loss_per_approved": round(loss / approved, 2) if approved else None,
        "mean_residual_per_default": (
            round(residual / defaults, 2) if defaults else None
        ),
        "funded_margin_per_approved": (
            round((fee + interest - loss) / approved, 2) if approved else None
        ),
    }


def self_check():
    assert annuity_payment(0.0, 1000, 12) > 0
    poor = {"income": 1500, "obligations": 600, "capital": 0, "knowledge": 80}
    assert approve(poor, PRICE_CEILING_2X)[0] is False
    lucky = {"income": 4500, "obligations": 0, "capital": 0.25 * LOAN,
             "knowledge": 90}
    assert approve(lucky, PRICE_CEILING_2X)[0] is True
    no_skill = {"income": 4500, "obligations": 0, "capital": 0.25 * LOAN,
                "knowledge": 10}
    assert approve(no_skill, PRICE_CEILING_2X)[0] is False
    result = simulate_customer(lucky, PRICE_CEILING_2X, 1.5, random.Random(1))
    assert result["loss"] >= 0 and result["residual"] >= 0
    a = run(PRICE_CEILING_2X, SIGMA_SHARES, 200, 7)
    b = run(PRICE_CEILING_2X, SIGMA_SHARES, 200, 7)
    assert a == b, "seed must make the run reproducible"
    c = run(PRICE_CEILING_2X, SIGMA_SHARES, 200, 8)
    assert a != c, "different seeds must not collapse to one sample"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--customers", type=int, default=2000)
    args = parser.parse_args()
    self_check()
    out = {"concept": "the platform phase-3 prototype", "kind": "simulation",
           "assumptions": "prototype constants are labelled ASSUMPTION in the module",
           "scenarios": []}
    for rate in (COMPARISON_RATE, PRICE_CEILING_2X):
        for pd36 in (BASE_PD36, DOSSIER_PD36):
            out["scenarios"].append(
                run(rate, SIGMA_SHARES, args.customers, args.seed, pd36=pd36)
            )
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
