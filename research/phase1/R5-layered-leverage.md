# R5 — Layered leverage mathematics (Phase 1, existential question X2)

Reproducible: `analysis/leverage_mc.py`, output `analysis/outputs/leverage_mc.json`.
Run: `cd D:\Pi\projects\talosv2; python analysis\leverage_mc.py > analysis\outputs\leverage_mc.json`.
Model: structural, pure stdlib, 20,000 antithetic paths per cell, daily steps.
**Not calibrated to any real book.** The purpose is the sign and order of magnitude
of the relationship, not a forecast.

Confidence in the conclusions: **high** (closed-form inequalities plus simulation
agree; they are properties of compounded leverage, not of a parameter guess).
Uncertainty: parameter values (σ, β, financing rate) are assumptions; the
qualitative conclusions survive any plausible set.

---

## 1. Notation and the two margins that are being confused

| Symbol | Meaning |
|---|---|
| C | customer's own capital in the broker account |
| L | loan principal, deposited into the same broker account |
| A = C + L | cash in the account at inception |
| m | broker maximum leverage = gross notional ÷ account equity |
| N = m·A | gross notional at inception |
| β | maintenance margin as a fraction of *initial* margin (typical 0.4–0.5; **0.5 verified for retail CFDs**: ESMA Decision (EU) 2018/796 para 107 standardises margin close-out at 50% of the initial required margin, `EVIDENCE_REGISTER.md` E-19) |
| r | broker financing rate on the leveraged part (charged on the account) |
| σ | annualised volatility of the traded instrument |

The founder's mental model is that broker margin and bank debt are two layers of
the same thing. They are not:

- **Broker margin** is non-recourse to the account: if the position gap-moves past
  the equity, the broker closes out and, for retail CFD/forex under ESMA and
  MiFID rules, the customer owes nothing further (retail **negative balance
  protection**).
- **Bank debt** is full recourse to the person: liquidation of the trading account
  does not extinguish a single euro of it. The borrower keeps the debt and loses
  the assets.

So the layered structure maximises the *non-recourse* layer (broker margin) and
then fills the equity base beneath it with the only *full-recourse* money in the
structure. That is the worst possible arrangement of the two funding sources, and
it is what the concept proposes.

## 2. Close-out threshold (closed form)

The broker closes the position when equity reaches the maintenance floor:

    A + N·R = β·A          ⇒   R* = (β − 1)/m

At β = 0.5:

| broker leverage m | adverse move that closes the account |
|---|---|
| 2× | −25.0% |
| 5× | **−10.0%** |
| 10× | −5.0% |
| 20× | −2.5% |
| 30× | −1.67% |

A −10% index move is an ordinary month. At 30× it is a Tuesday.

## 3. Effective leverage on the customer's own capital

    leverage on own capital = N / C = m · (1 + L/C)

With the borrower's own capital at 25% of the loan (a plausible design:
borrow €4 for every €1 owned), and broker leverage 5×, the customer is running
**25× on their own money**, i.e. a 4% adverse move in the position destroys 100%
of everything the customer actually owns:

| m | C/L | gross notional per €1 owned | return that wipes out own capital |
|---|---|---|---|
| 5 | 0.10 | 55× | −1.82% |
| 5 | 0.25 | 25× | −4.00% |
| 5 | 1.00 | 10× | −10.0% |
| 10 | 0.25 | 50× | −2.00% |
| 20 | 0.25 | 100× | −1.00% |

The customer does not experience "5× leverage". They experience 25×, and the
difference is the loan.

## 4. The cover theorem — why the collateral is worthless exactly when it is needed

For the trading account to *fully* secure the loan at the moment of close-out:

    residual equity at close-out ≥ L   ⇒   β·(C + L) ≥ L   ⇒   C ≥ L·(1−β)/β

At β = 0.5 this reduces to **C ≥ L**: the customer's own capital must be at least
equal to the borrowed amount for the account to cover the loan at the broker's
close-out. With realistic β and gap overshoot, the required cushion is *higher*,
because the account can jump through the floor within one bar.

Simulated (m = 5, β = 0.5, σ = 55%, 12 months, broker financing charged):

| C/L | P(broker closes out) | mean account residual ÷ loan | P(account fully covers loan) |
|---|---|---|---|
| 0.00 | 89.2% | 0.46 | 10.4% |
| 0.10 | 89.2% | 0.50 | 10.5% |
| 0.25 | 89.2% | 0.55 | 10.6% |
| 0.50 | 89.2% | 0.64 | 10.7% |
| 1.00 | 89.2% | 0.82 | 10.8% |

At m = 10 / 20 / 30 with C/L = 0.25 the mean residual falls to 0.42 / 0.26 / 0.19
of the loan, and the probability of full cover falls to 6.0% / 3.9% / 3.2%.

**Consequence 1.** In roughly 9 of 10 paths the account is flat before the loan
is repaid, and the lender recovers about half of its principal from the
collateral. LGD before collection costs is therefore ~45%, on an unsecured retail
exposure with a 75% RWA density. No consumer-credit pricing covers that inside
the German usury ceiling (see `R4`).

**Consequence 2.** If the CRM ("autorised exposure reduction") triggers on a
*missed instalment* rather than on position loss, it arrives late: the broker's
own margin engine has already closed the account. The mechanism is not wrong, it
is redundant — the broker does the liquidation anyway, and does it earlier and
without the platform.

**Consequence 3 (the decisive one).** Making the collateral genuinely cover the
loan requires C ≥ L. But C ≥ L means the loan at most *doubles* the account and
contributes at most half of the equity — a level of gearing every margin-capable
broker already provides for free, at benchmark rates, without recourse and
without a credit check. The only zone in which this product adds something the
broker does not already give is C/L < 1 — precisely the zone in which the
collateral covers only ~half the loan. **The product is either redundant or
harmful; there is no parameter region where it is both novel and safe.**

## 5. What the lender actually holds

Even in the favourable reading where the loan is secured by a perfected pledge
over the account:

| Component | Value at 12 months (m = 5, C/L = 0.25) |
|---|---|
| Principal outstanding (amortising) | ~0.65·L |
| Collateral value at close-out | ~0.55·L |
| Shortfall carried on the person | ~0.10–0.45·L |
| Collection cost | 5–15% of the shortfall |

So the loan is, in economic substance, a **partially secured consumer loan to a
person who is simultaneously running 25× leverage** — the single most adverse
selection the German consumer-credit market can construct.

## 6. Wrong-way risk is not a tail risk here

The asset that secures the loan is the position the borrower is losing money on.
Borrower PD and collateral value are negatively correlated by construction. In a
−20% market the borrower is both more likely to default and less able to cover
the default. The whole-loan correlation between default and collateral value is
not a stress assumption; it is the definition of the product.

## 7. What would have to be true for the mechanism to work

1. Broker close-out must not pre-empt the loan (requires the loan to be repaid
   from income, i.e. the trading is not the repayment source — see `R6`).
2. The pledge must survive the borrower's insolvency and outrank the broker's own
   claim on the account (`R3`, `R8`).
3. The platform must have a lawful right to instruct closure (`R2`, `R3`).
4. Market conditions must allow the positions to be closed at the maintenance
   level (`R20` — outages, gaps and halts break this exactly when it matters).

Each is achievable only in part. Together they cannot be achieved.

## 9. Cross-reference to the legal limbs

This module is the arithmetic. The legal counterpart is `research/phase1/R3-repayment-enforcement.md`:
§ 498 BGB makes the acceleration the mechanism presupposes later than the broker's
close-out; § 307 BGB exposes the closure clause to content control; § 505d(2) BGB bars
the residual claim in exactly the population where the mechanism is supposed to work.
The two analyses reach the same conclusion (the mechanism recovers nothing) from
independent premises, which is why H07 is refuted rather than weakened.

## 10. Open questions raised

- What maintenance-margin fraction do German retail brokers actually apply per
  instrument class, and what are the documented gap cases? `[VERIFY — broker
  terms]`
- Do any German brokers enforce negative balance protection beyond the statutory
  retail CFD/forex scope (i.e. for margin equity/derivative positions)? `[VERIFY]`
  (V-01, V-02)
- What is the maintenance-margin fraction and close-out practice for the *futures*
  and *margin-equity* instruments this product would actually finance? The 50%
  figure above is verified for retail CFDs only, not for exchange-traded futures. `[VERIFY]`
- Empirical distribution of retail account depletion: is there a published study
  with account-level survivorship data, rather than survey data? `[VERIFY]`
