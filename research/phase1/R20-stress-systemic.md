# R20 — Stress testing and systemic risk

Priority P1. Depends on R5, R19. Status: **drafted, self-reviewed only**
(D-004). The wrong-way-risk statement is structural; the correlations inside
`analysis/leverage_mc.py` are the *individual* path, not a portfolio model.

---

## 1. The portfolio, restated

A book of n loans, each secured on one margin account at one broker, in one
asset class, with one order type. Its behaviour under stress is not n
independent draws from R5. It is a single common factor:

| Stress | Mechanism | Effect on this book |
|---|---|---|
| Market falls sharply (e.g. −20 % in days) | broker closes out essentially every leveraged account (E-19: 50 % maintenance) | **all** borrowers' collateral is realised at once; residual debt rises to ≈ 0.7–0.8 L (overshoot beyond maintenance) |
| Volatility spikes / gaps | stop orders fill below the close-out level | LGD moves from 45 % to 65 %+ on the same loan |
| Broker widens spreads / restricts instruments | the same customers cannot restore equity | default correlation → 1 |
| Broker exits the relationship or the product | collateral instructions and close-out cooperation stop | the enforcement mechanism (R3 § 6) is partner-dependent and vanishes (RISK-04) |
| Lender stops origination | fee revenue stops, the defaulted book remains | losses are recognised after revenue ends: a run on a loan book with no deposit franchise |

The right statement is that the **common factor is the market**, and both
default and collateral value load on it with the same sign. That is
wrong-way risk by definition, not a tail event: the product's *normal* state
(R5: 89 % close-out) is the stress state of a classic retail book.

## 2. Loss under stress (arithmetic)

Base case per loan: L = € 15 000, nominal residual at close-out 0.55 L
(C-01), LGD 45 %.

| Scenario | Share defaulting | Mean residual | LGD applied | Expected loss per loan |
|---|---|---|---|---|
| Normal | 37 % (R19 break-even) | 0.55 L | 45 % | € 2 430 |
| Sharp fall | ~100 % | 0.75 L | 75 % | € 8 500 (collateral shortfall, ≈ 0.57 L) |
| Broker withdrawal | ~100 % | enforcement unavailable | → 1 | up to **€ 15 000 (full L)** |

Add creditor-on-creditor: the pledged account is not the lender's property
(V-19). If the broker's set-off or another creditor ranks ahead in insolvency
(V-20), the "collateral" is an unsecured claim. In that state the *entire*
design reverts to an unsecured consumer loan — the very exposure the concept
claimed to avoid.

## 3. Is the exposure systemic?

Order-of-magnitude check: the design volume is € 0.75bn per year (R18 § 1).
Total German household debt is measured in trillions (V-07; not fetched). Even
at several billion of cumulative exposure the book is immaterial to the German
financial system. **Systemic risk: low.** That does not help the concept:

- The supervisor's interest is not scale but **conduct and harm** (R13,
  RISK-07), and conduct findings attach to products irrespective of size.
- The exposure is concentrated in **one counterparty (the broker) and one
  asset class**, so the risk is systemic *for the company*, not for the system.
- § 505d(2) makes the loss distribution legal, not systemic: it does not need
  to be big to be a conduct finding.

## 4. What a stress test would have to model

To defend this product to a lender or a supervisor, the company would need to
show a portfolio model with: a market factor driving both P&L and P(default);
broker conduct modelled as a random variable (close-out speed, slippage,
withdrawal); collateral ranking modelled legally, not statistically; and a
recovery function that respects § 505d(2) (i.e. a large fraction of claims
legally zero). No such model exists, and building it would itself reveal the
answer, because the recovery function's legal input is one of the fatal
findings.

## 5. Verdict

**H13 (wrong-way risk is structural) supported as a first-order finding.**
Stress-testing the concept does not find a survivable state: the normal state
is the stress state, the credit and the collateral are the same bet, and the
enforcement depends on a partner who has every reason to withdraw. The risk
register entry RISK-06 is upgraded from `structural` to **definitional**.

**Confidence:** high on structure; the correlation magnitudes are illustrative
and unverified (`V-03`).
