# R39 — Business longevity: can either form survive ten years?

Status: drafted, 2026-11-24. Owner: lead. Reproduce:
`python analysis/longevity_mc.py` (2 000 paths per scenario, fixed seed 7).

**Definition.** Longevity is not feasibility. Feasibility asks whether the
business may legally exist and be priced. Longevity asks whether, *if* it exists,
it is still alive in year 10. Germany is saved as the negative feasibility
case; this module models the two forms the owner asked about: the **vendor**
(software sold to licensed lenders and brokers) and the **lender** (a licensed
consumer lender in a permissive jurisdiction).

## 1. The model, and everything in it that is an assumption

| Parameter | Value | Basis |
|---|---|---|
| Pre-seed cash | €150 000 | assumption |
| Monthly burn | €9 000, +€2 500 per sales hire | assumption |
| ACV per logo | €130 000 | assumption; €150k is the Taktile-class price point |
| Close rate per rep | 1.8 logos/year once a product exists | assumption, calibrated to early B2B fintech, **not measured**; the code implements it as a monthly 15 % attempt with a stop after the first miss, so the effective rate is ≈2.1/year |
| Churn | 10 %/yr | assumption |
| Seed at month 14 | needs 1 paying logo, €1m, market p = 55 % | assumption |
| A at m32 / B at m56 / C at m80 | needs €1m / €5m / €15m ARR | assumption |
| Shock (regime change, partner loss) | 4 %/yr, −30 % logos | assumption |
| Lender: applicants | 300–800/month, growing | assumption |
| Lender: observed default | 82 % (E-27 midpoint) | verified proxy |
| Lender: LGD | 45 % | assumption, R5 § 4 |
| Lender: pricing | 8.64 % peer vs 17.28 % ceiling | verified anchors, C-06/C-09 |
| Lender: fixed cost | €60 000/month | assumption |

## 2. Vendor: what the model says

| Scenario | Survival to month 120 | Median death month | Median ARR at 120 |
|---|---|---|---|
| Base | **17 %** | 21 | €29.8m |
| Market shut (p 0.35) | 15 % | 21 | €32.4m |
| Market open (p 0.75) | **23 %** | 21 | €25.2m |
| Churn 20 % | 19 % | 21 | €22.6m |
| Shock 8 %/yr | 19 % | 21 | €28.2m |

**The finding is not the 17 %.** It is the flat median death month: **21 in
every scenario.** Paths die when cash runs out at month 17–21, usually before
the month-14 seed conditions (one paying logo, €1m ARR, open market) are met.
Churn and shocks reduce ARR before month 14 as well, but they do not move the
median, because cash exhaustion dominates. By month 14 the company must have one paying lender and a market
that is open; without both, cash runs out at month 17–21 and the subsequent
scenarios never get to matter. A vendor that passes the gate has a €25–32m ARR
business in year 10 in this model; a vendor that does not pass it never reaches
the variables we were worried about.

**What this means for longevity.** Ten-year survival in the vendor form is
dominated by *one* financing event, not by the quality of the product. The
company's longevity is therefore a function of (a) how fast a paying institution
can be closed (the 1.8 logos/year assumption) and (b) whether the venture
market is open at month 14 (the 0.35–0.75 shock). The model cannot make either
true; it can only say that both are required.

## 3. Lender: what the model says

| Price | Screening | Accepted default | Margin per loan | Loans/month to cover €60k fixed |
|---|---|---|---|---|
| Peer 8.64 % | 0 % | 82 % | −€5 085 | never |
| Peer 8.64 % | 30 % | 65.5 % | −€3 628 | never |
| Peer 8.64 % | 60 % | 49 % | −€2 171 | never |
| Peer 8.64 % | 90 % | 32.5 % | −€714 | never |
| Ceiling 17.28 % | 0 % | 82 % | −€4 681 | never |
| Ceiling 17.28 % | 30 % | 65.5 % | −€2 853 | never |
| Ceiling 17.28 % | 60 % | 49 % | −€1 025 | never |
| Ceiling 17.28 % | 90 % | 32.5 % | +€803 | **74.8** |

**At the lawful peer price the lender form loses money at every screening
level.** Screening cannot fix the sign: even rejecting 90 % of applicants
leaves an accepted default rate of 32.5 %, above the 24.4 % break-even rate
(C-14). At the ceiling price it becomes marginally profitable — **and then it
must reject 90 % of the demand population and write 75 loans a month just to
cover €60k of fixed cost.** At 10 % acceptance that is 750 applicants a
month, or €13.5m of originations a year on a €15k note. That is not the mass
market the concept was designed for; it is a small elite product, and the 90 %
screening assumption is **unverified** — nothing in the dossier measures a
screen that good.

**The nuance the owner asked for:** jurisdiction does not change this table.
The table is arithmetic on the price and the default rate. Moving the entity to
Malta, Delaware or the Seychelles changes the *licence* and the *permitted
price band*; it does not change the fact that a population defaulting at
65–90 % destroys a 8.64–17.28 % asset. Jurisdiction shopping can move the
ceiling (a permissive regime may allow a higher rate) — that is the only lever
it has here, and § 4 prices it.

## 4. The one lever jurisdiction actually buys

If a permissive regime allows a price of *p* with no claim bar, the break-even
default rate is `d = (fee + I)/(LGD·L + I)` (C-14). At LGD 45 %:

| Price p.a. | Total interest | Break-even default | Margin at 65.5 % default |
|---|---|---|---|
| 8.64 % | €2 082 | 24.4 % | −€3 628 |
| 17.28 % | €4 328 | 39.7 % | −€2 853 |
| 25 % | €6 556 | 49.8 % | −€2 114 |
| 35 % | €9 533 | 59.0 % | −€1 094 |
| 50 % | €14 388 | 68.4 % | **+€560** |

Even at a **50 % annual rate** the lender form only becomes profitable at a
65.5 % default rate, and its break-even default rate is 68.4 %; the verified loss
proxy is 75–89 %. No lawful price reaches it.
That is the arithmetic behind "offshore does not solve it": offshore can buy a
*licence*, not a *default rate*.

## 5. Five longevity drivers, and which are verified

| Driver | Vendor form | Lender form | Evidence status |
|---|---|---|---|
| Capital cycle | Decisive (seed gate at month 14) | Decisive (equity < 0 in year 1–2) | model, assumptions |
| ARR durability | Churn 10 %/yr assumed | Negative margin, no ARR | **unverified** |
| Regulatory durability | Licence portability matters (MiFID vs national) | The claim bar and the usury cap | R2/R3/R7b verified in DE/UK/NL |
| Distribution | 1.8 logos/year per rep assumed | 90 % rejection required at the ceiling | **unverified** |
| Partner/key-person | Partner withdrawal = −30 % logos | Broker = the only working close-out (C-08) | R16/V-18 verified |

## 6. What would change this model

- A measured close rate and ACV for the first ten lenders (the seed gate is the
  binding variable; this is the cheapest experiment in the whole dossier).
- A measured churn and a measured CAC; today both are assumptions.
- Evidence that a 90 % screen is achievable at a lender (would settle the
  ceiling case).
- The actual permitted price band in the chosen jurisdiction (R36/R37/R38).

**Verdict.** Longevity is plausible only in the vendor form, and only if the
seed is raised by month 14 — the model cannot make that true. The lender form
is arithmetically fragile at every lawful price, and jurisdiction shopping
cannot change the arithmetic, only the price band. The 50 %-rate row above is
the test of any offshore pitch that claims otherwise.
