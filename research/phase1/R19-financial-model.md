# R19 — Unit economics and five-year model

Priority P1. Depends on R4, R18. Status: **drafted, self-reviewed only**
(D-004). Arithmetic on stated assumptions; the model file is
`analysis/price_corridor.py` (price) and the tables below (unit economics).

---

## 1. Per-loan arithmetic (design values)

| Item | Value | Basis |
|---|---|---|
| Loan L | € 15 000 | design (R18) |
| Fee | € 75 (0.5 %) | design |
| Term | 36 months | design |
| Lawful rate | 17.3 % p.a. (ceiling 2 × 8.64 %, BGH rule; the ceiling is a band — against the APRC series at 8.91 % the ratio is 1.94×, a 94 % excess, E-67) | R4 § 1.1, E-23/E-24/E-25/E-29/E-67 |
| Full-term interest at the ceiling | € 3 890 (17.3 % p.a., 36 months; exact annuity in `analysis/breakeven_default.py` gives € 4 328) | arithmetic |
| Loss given default | € 6 750 (45 % of L) | assumption, R5 § 4 |
| CAC | € 100–400 | V-05 range, unverified |

**Contribution at origination:** € 75 fee − € 250 CAC ≈ **−€ 175 per loan,
before any credit loss.** The first transaction loses money; that is H09, and
it does not depend on defaults.

**Break-even default rate.** Set expected revenue equal to expected loss:

    fee + I·(1 − d) = LGD·L·d
    75 + 3 890·(1 − d) = 6 750·d
    → d ≈ 37 %

| LGD | Break-even default rate (at the ceiling, I = 3 890) |
|---|---|
| 30 % | ≈ 47 % |
| 45 % | ≈ 37 % |
| 60 % | ≈ 31 % |

So at the ceiling the break-even condition is that **53–69 % of borrowers repay in full** (31–47 % default, LGD 30–60 %). At the peer price it is worse for the concept — ≈ 24 % (LGD 45 %) to 33 % (LGD 30 %) — and at the p = 1 required rate ≈ 57 %; no price inside the lawful band reaches the 75–89 % loss proxy (`analysis/breakeven_default.py`). Against that: 75 % (IE-CBI, 2013–14) and 89 % (FR-AMF, 2009–13) of
retail CFD clients *lost money* (E-27); 89 % of simulated 12-month paths are
closed out by the broker (C-01); and in the default population § 505d(2) bars the *penalty* claims (E-14; the principal claim survives — D-026). The break-even condition is more optimistic than every
verified statistic obtained. **No scenario in the tested range is profitable.**

`analysis/credit_model.py` (R12) replaces this arithmetic with a monthly
cohort and confirms it: **0 of 25 funded scenarios** is non-negative; at the
17.28 % price the maximum loss-covering LGD is **8.44 % gross / 4.51 % funded**;
and the €100m valuation needs **9 185–15 308 loans per year** while still
producing **−€47m to −€66m** at the PD 89 % proxy (C-10). The required 36-month
default rate would have to fall below **45.28 %** just to break even on funded
unit economics at LGD 45 % with no claim bar, before acquisition and overhead.

## 2. What the customer pays versus what the customer gets

| Customer item | Expected value |
|---|---|
| Receives | € 15 000 of credit, removable at any time by the broker (E-19) |
| Pays | interest ≈ € 3 890 if repaid; fee € 75; and the residual debt ≈ 0.55 L ≈ € 8 250 if the account is closed out (C-01) |
| Expected trading benefit | ≤ 0 (zero-sum plus spread, commission and financing) |
| **Expected net** | **negative by roughly the interest + the wiped capital** |

This is the customer-side statement of the same emptiness as R4: the customer
pays a price for credit that, in the state the product is designed for, they
never repay from trading — they repay it from income, after losing the capital
it financed.

## 3. Company model (three scenarios)

Volume: 50 000 loans per year (the R18 volume needed for ≈ € 100m gross
revenue), ticket € 15 000 → € 750m new lending per year.

| Line | Optimistic (d = 20 %, LGD 30 %) | Base (d = 37 %, LGD 45 %) | Stress (d = 60 %, LGD 45 %) |
|---|---|---|---|
| Revenue (fee + collected interest) | € 90m | € 96m | € 70m |
| Expected loss | € 45m | € 122m | € 122m |
| CAC (€ 250 × 50k) | € 12.5m | € 12.5m | € 12.5m |
| Fixed cost (two entities, ops, tech) | € 18m | € 18m | € 18m |
| **Result** | **+€ 14m** | **−€ 56m** | **−€ 82m** |

Only the top-left cell is profitable, and it requires a default rate of 20 %
with LGD 30 % — both better than the verified retail data allow. The base case
loses more than it earns at three times the revenue. The stress case is a
company that has to raise equity every year to pay for losses on its own book.

Five-year cumulative in the base case: **≈ −€ 280m**, plus the equity needed
to satisfy the credit risk capital for € 750m of annual lending. There is no
exit multiple on that.

## 4. Sensitivity the model does *not* rescue

- **Raise the fee**: to € 500 per loan (3.3 % of L) the origination
  contribution turns positive, but the *price* then breaches the usury test
  (R4 § 2: total consideration ≥ 2× market) — the fix moves the problem into
  R2/R4, which is why R19 cannot be solved inside R19.
- **Raise the rate**: same wall at the lawful ceiling (17.3 % is 2 × the
  consumer-credit rate; a rate covering LGD 45 % needs ≈ 32.5 %, i.e. ~3.8 ×) —
  and moving the ceiling to a literal double of the APRC (17.82 %) buys only 1.0 pp
  of LGD (20.8 % → 21.8 %) and 0.8 pp of break-even default rate (C-18) —
  and any rate above
  ~27 % is needed to cover the loss (C-06).
- **Raise the ticket**: to € 75 000 (HNW, R28 Alternative 3) the arithmetic
  improves because L is bigger relative to fixed processing cost — but that
  market requires no consumer loan at all, because the customer can post the
  portfolio and borrow from a private bank at margin rates.
- **Lower CAC**: at € 100 CAC the origination contribution is −€ 25, still
  negative; at € 50 it is +€ 25 and the product is a fee business whose
  profit is a rounding error against the credit loss.

## 5. Verdict

Unit economics are **structurally inverted**: negative at origination (fee vs
CAC), negative in expectation (break-even default 26–46 % vs verified retail
loss rates of 75–89 %), and negative as a company at the volume required for
the revenue target. The three levers that would fix it — price, fee, and
population — are each constrained by a different legal fact (§ 138/§ 291;
§ 655c(1) timing; § 505a). **H08, H10 and H15 are refuted at this module.**

**Confidence:** high on the arithmetic given the assumptions; **the assumptions
(LGD, CAC, d) are unverified** — `V-04`, `V-05`, `V-07` are the tasks that
would convert them into measurement. A model that is unprofitable at every
point of the parameter space obtained from primary sources does not need a
better estimate to be rejected.
