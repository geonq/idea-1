# Phase-3 prototype — simulated underwriting and trading exposure

Directive §3 Phase 3 asked for a "simulated underwriting and trading exposure
prototype". This is it: the mechanism the dossier argues about, run end to end
on synthetic customers, in pure standard-library Python.

## Run

```
python prototype/credit_sim.py
python -m unittest discover -s prototype -p "test_*.py"
```

`credit_sim.py` prints JSON for four cases: peer price (8.64 %) and ceiling
price (17.28 %), each against an applicant pool with a 20 % 36-month default
assumption and against the dossier's 82 % proxy (E-27). The second pair is the
point.

## What the prototype does

1. **Underwriting.** An `§ 505a`-style affordability gate: the loan payment at
   the offered rate plus existing obligations must stay under 35 % of income
   (`AFFORDABILITY_MAX_DTI`), and a knowledge score under 25 is refused (the
   R11 design). Both thresholds are **assumptions**, not the statute's numbers.
2. **Trading exposure.** The disbursed loan plus the customer's own capital is
   deposited at the broker, levered 5:1 (E-19 for shares/indices), and run
   through 36 monthly blocks of 21 daily GBM steps at 55 % annual volatility
   (R5). The broker closes the account when equity reaches 50 % of initial
   margin — the standardised close-out in E-19.
3. **Repayment and intervention.** Each month the customer defaults with a
   hazard derived from the 36-month default assumption. On default the
   contractual intervention closes the exposure, applies the account equity to
   the loan, and leaves the remainder as a personal claim (full recourse),
   collected at `RESIDUAL_COLLECTION` (40 %, an assumption).
4. **Lender economics.** Fee (0.5 %), interest at the scenario price, losses,
   and the per-approved-customer funded margin.

## What it shows

- At the dossier's 82 % default proxy, **both** lawful prices lose money per
  loan (about −€1.9k at 8.64 %, −€0.9k at 17.28 %). The mechanism does not
  fix the sign; the default rate does.
- At a 20 % pool, the same mechanism is positive at both prices. The sign
  flips somewhere between the two pools (the test suite brackets the crossing
  between 30 % and 70 %), so the product's viability is a statement about the
  pool it can reach, not about the mechanism.
- The affordability gate does **not** lower the realised default rate below the
  applicant pool's: it filters on income and knowledge, not on credit risk.
  Realised default is 21 % from a 20 % pool and 83 % from an 82 % pool.
  The broker's close-out fires in ~96 % of paths within three years at 5:1
  leverage and 55 % volatility. The customer's own capital is gone long before
  the loan is repaid — which is the reason the claim, not the collateral, is
  the lender's real security.

## What it is not

Every number is either quoted from the dossier or labelled `ASSUMPTION` in the
module. It is not calibrated to a real book, it is not a PD or LGD estimate,
and it is not a legal opinion. It exists so that the argument can be inspected
as a running mechanism instead of a paragraph.

## Files

- `credit_sim.py` — model, `--seed`, `--customers`; JSON on stdout.
- `test_credit_sim.py` — the invariants: affordability gate, non-negative
  residual, close-out under stress, seed reproducibility, and the sign
  inversion at the dossier's default proxy.
