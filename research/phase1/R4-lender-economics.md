# R4 — Lender economics and willingness to finance

Priority P0. Depends on R1, R3, R5. Status: **drafted, self-reviewed only**
(`DECISION_LOG.md` D-004). Evidence ids refer to `EVIDENCE_REGISTER.md`.

Question: is there a price at which a regulated German lender can lawfully
finance purpose-restricted consumer credit for leveraged retail trading *and*
earn a positive expected margin?

Headline: **No. The lawful price band and the loss-covering price band do not
overlap — for any loss given default in the tested range.** The product has an
empty price window, which is a stronger statement than "the rate is high".

---

## 1. The two price constraints

### 1.1 The lawful ceiling (usury)

BGB § 138(1): „Ein Rechtsgeschäft, das gegen die guten Sitten verstößt, ist
nichtig." § 138(2) defines usury: exploiting distress, inexperience, lack of
judgement or substantial weakness of will to obtain a benefit „die in einem
auffälligen Missverhältnis zu der Leistung stehen" (E-23). § 291 StGB makes the
same conduct a criminal offence with up to three years, and six months to ten
years in a particularly serious case (E-24).

The decisive practice is a **comparison with the market rate**: the courts call
the disproportion manifest at roughly **twice** the value of the performance —
„Ein solches Missverhältnis liegt aber meist vor, wenn der Wert der
Gegenleistung den der Leistung um das Doppelte übersteigt" (de.wikipedia
`Wucher`, `#Voraussetzungen`, cited to BGH practice). That is a secondary
source summarising case law; the binding figure is the case law itself
(**V-05**). Using 2× is therefore conservative in one direction and
optimistic in the other: it is *practice*, and a court may find usury below 2×.

Verified market anchors for the comparison rate (same-day fetch, 2026-09
observation):

| Anchor | Value | Source |
|---|---|---|
| German MFI, new-business annualised agreed rate, loans to households **for consumption** (unsecured) | **8.64 %** | ECB Data Portal `MIR.M.DE.B..A.R.A.2250.EUR.N`, item `A2B` (E-25) |
| German MFI, same, **with collateral** | **5.30 %** | idem, item `A2BC` |
| German MFI, loans to households **for house purchase** | **4.09 %** | idem, item `A2C` |
| Broker margin loan, from | **4.38 %** (uninvested cash 3.38 %) | interactivebrokers.com/en/index.php?f=46385 (E-26) |

The correct peer for an unsecured consumer loan is the **consumption** series,
**8.64 %** — not the house-purchase series. An earlier draft of this module
used 4.09 % and called that "conservative for the lender"; that was **wrong in
direction**: a lower comparison rate *lowers* the lawful ceiling, which makes
the concept look worse, not better (D-014). The corrected ceilings are:

| Comparison | Ceiling ≈ 2 × | Used for |
|---|---|---|
| unsecured consumer credit, 8.64 % | **17.3 % p.a.** | the primary test |
| consumer credit with collateral, 5.30 % | **10.6 % p.a.** | if the pledge is recognised |
| broker margin, 4.38 % | **8.8 % p.a.** | if the peer is the substitute |

Both are carried in `analysis/price_corridor.py`; the conclusion does not
depend on which is chosen (see § 2).

**The 2× rule now has a citation.** BGH 13.03.1990, XI ZR 252/89:
„Der Bundesgerichtshof bejaht ein auffälliges Mißverhältnis … grundsätzlich
erst dann, wenn der Vertragszins rund doppelt so hoch ist wie der Marktzins"
(E-29). Two details in the same excerpt cut further against the concept:
2× is a **Richtwert**, not a safe harbour; and where the excess is **below
~90 %** usury is *regularly denied*. The practical ceiling is therefore
≈ **1.9 × m**, not 2.5 × — at 8.64 % that is ≈ **16.4 %**, against a rate of
**32.5 %** needed at LGD 45 % (≈ 3.8 ×). No BGH or OLG decision on a
securities-backed or speculative-purpose consumer loan was found (E-30, V-05
remains open on purpose-specific case law).

**And there is a closer benchmark than general consumer credit.** Banks and
brokers already sell *portfolio-secured* credit: Scalable 3.75–4.75 %,
comdirect 6.55 % (6.71 % effective), Consorsbank 7.55 % (7.77 % effective)
(E-37–E-39). If a court takes the rate for the *comparable product* rather
than the unsecured consumer-credit series, the ceiling becomes
2 × 6.55 % ≈ **13.1 %** (and 2 × 4.75 % ≈ 9.5 % against Scalable). The
required rate at LGD 30–60 % is 18.5–47.4 %: **every comparable benchmark
leaves the corridor empty** (C-09). The comparison rate choice therefore moves
the size of the gap, never its sign — the only lever that could move the sign
is the ceiling multiple (V-05), not the market rate.

### 1.2 The loss-covering floor (lender must be made whole)

A lender is made whole when

    (1 + r)^T · (1 − LGD) + fee ≥ (1 + m)^T

where r is the annual rate, T the term, m the market funding/benchmark rate
and LGD the loss given default. Rearranged, the required rate is
`r = ((1+m)^T / (1 − LGD) − fee)^(1/T) − 1`.

**LGD = 45 % is an assumption, not a measurement** (R5 § 4; V-04 open,
RISK-06). The result is therefore tested across LGD 30 % / 45 % / 60 %.

## 2. The computation (`analysis/price_corridor.py`, reproducible)

Design values: L = € 15 000, fee 0.5 % of L (€ 75), T = 3 years, ceiling
multiple 2×.

| Benchmark m | LGD | Rate needed to cover the loss | Lawful ceiling | Gap |
|---|---|---|---|---|
| consumer credit 8.64 % | 30 % | 22.24 % | 17.28 % | **+4.96 pp** |
| consumer credit 8.64 % | 45 % | 32.50 % | 17.28 % | **+15.22 pp** |
| consumer credit 8.64 % | 60 % | 47.37 % | 17.28 % | **+30.09 pp** |
| with collateral 5.30 % | 30 % | 18.48 % | 10.60 % | **+7.88 pp** |
| house purchase 4.09 % | 30 % | 17.11 % | 8.18 % | **+8.93 pp** |
| IBKR margin 4.38 % | 30 % | 17.44 % | 8.76 % | **+8.68 pp** |

Across **0 of 36** benchmark × LGD × ceiling-multiple combinations does a
lawful price cover the loss. The smallest gap is **+4.96 pp** — at the peer
rate a court would use (8.64 %), which is also the *lowest* gap in the table:
choosing the broker or house-purchase rate makes the concept look **worse**,
not better. Solving the same equation for the loss given default gives the
break-even: a 2× price covers the loss only if **LGD ≈ 21 % or less**, i.e.
prime unsecured consumer-credit risk. Nothing about a position that the broker
liquidates first, in the population § 505a excludes, supports a 21 % LGD; the
observed retail-leveraged loss rates are 75–89 % (E-27). The corridor is
empty because the gap does not close: the loss-covering rate is 1.3–4.4× the
lawful ceiling in the tested range, and no fee, term or benchmark choice
reverses the sign (the fee is 0.5 % of principal — it moves the required
rate by a fraction of a point).

Note on the model (D-026): this identity is the **p = 1 stress bound**
(the price that survives an LGD loss on *every* loan). The operative test
is the break-even **default rate** at a lawful price: 24.4 % at the peer
rate and 39.7 % at the ceiling (LGD 45 %; 32.8 % / 49.9 % at LGD 30 %)
— `analysis/breakeven_default.py`. Against a 75–89 % loss proxy the
corridor is empty on the operative test as well; the identity overstates
the required price, it does not decide the verdict.

Sensitivity built into the model: multiples 1.5 / 2.0 / 2.5 and LGD 30 / 45 /
60 %; the closest combination in the whole grid (1.5×, LGD 30 %, consumer
credit 8.64 %) still leaves a gap. At 2.5× the ceiling is 21.6 %, which just
touches a required rate near 22 % — that is the *edge* of the corridor, and it
rests entirely on the 2.5× practice multiple, which no statute grants (**V-05**).

**Reconciliation with the cohort model (`analysis/credit_model.py`, R12).**
The identity above assumes interest accrues for the full term on a declining
balance; the cohort model stops revenue when the broker closes the account,
which is the realistic case. It gives a maximum loss-covering LGD of **8.44 %
gross / 4.51 % funded** at the 17.28 % price (C-10) — an order of magnitude
below the R5 assumption of 45 %. The identity is therefore the *upper bound*
and it is the more generous of the two; the conclusion is unchanged and the
realistic number is worse.

## 3. What the lender sees besides price

| Requirement | Value | Status |
|---|---|---|
| Capital consumption | retail unsecured exposure; CRR standardised 75 % risk weight (Art. 123 CRR) | **[VERIFY] V-07** — not fetched |
| Cost of capital | 10 % p.a. on the capital consumed (assumption) | unverified |
| Human underwriting cost | manual or model review per file; § 505a forbids delegation of the assessment to the customer (E-13) | structural |
| Servicing | collection in a population where the claim may be barred (E-14) | structural |
| Reputational | financing leveraged trading; supervisory and press exposure (RISK-07, RISK-16) | structural |

Even if the price corridor were wide, a lender must also want the *purpose*.
That is R4's second question and it is answered negatively by the substitution
available to the customer: broker margin at ~4.4 % with no new counterparty, no
consumer-credit duties and instant liquidity (E-26). A lender asking 27 % to
cover loss cannot compete with a broker at 4.4 %; a lender asking 8 % cannot
cover the loss. This is not a marketing problem; it is the same empty corridor
seen from the demand side.

## 4. The price trilemma (statement)

Of the three properties only two can hold:

1. **Lawful** — priced at or below roughly double the market comparison rate.
2. **Whole** — expected revenue covers expected loss at the observed collateral
   (R5: mean residual 0.55 L at close-out, LGD ≈ 45 %; E-19, C-01).
3. **Served** — the customer population the product can actually reach is the
   population whose accounts the broker closes out first (89 % of paths).

The concept as designed claims all three. (1) and (2) are mutually exclusive
in the tested range (§ 2). (2) and (3) are mutually exclusive by the wrong-way
risk structure (R5 § 6): the collateral value and the probability of default
move together, because both are driven by the same market move. (1) and (3) can
be reconciled only by a price below cost — the current design collects € 75 per
loan, against a CAC of € 100–400 (H09, H15).

**Consequence if false:** if a lender existed who priced at 27 % and a court
accepted it, the product would be a subprime full-recourse loan at 27 % to
customers trading at 25× — which is a consumer-protection violation under a
different statute and a conduct case. There is no reading in which the numbers
become benign.

## 5. What would change this conclusion

| Change | Effect | Plausibility |
|---|---|---|
| LGD falls below ~8 % (full cover at close-out, C ≥ L) | Then the loan is redundant with broker margin (R5 § 4, Consequence 3) — the corridor opens but the product disappears | structurally excluded |
| Ceiling is 3–4× rather than 2× (better case law) | Ceiling 26–35 %: covers LGD ≤ 45 % only at ~32.5 %, and still requires a court to bless a 3–4× rate for this purpose — no case law found (**V-05**) | **V-05 must be run first**; this is the only path that keeps a product |
| Lender accepts negative expected margin as marketing spend | Not a business; and § 505d(2) bars only its default-interest and damages claims; the principal claim survives | — |
| Loan is limited to the pledged account (BGB § 491(2) No 1) | Outside consumer-credit law (E-11) and the usury test still applies to the *rate*; but the lender then has no claim beyond the collateral and the product is a margin loan with a fee — R28 Alternative 3 | viable only as a *different product* |

## 6. Open questions raised

- **V-05 (now blocking):** exact usury practice — which multiple, which
  comparison rate, any BGH decision on a securities-backed consumer loan. Until
  it is run, this module's ceiling is `practice, secondary source`.
- **V-07:** CRR risk weight and the lender's actual cost of capital.
- **V-08:** which German institutions distribute consumer credit *without*
  object restrictions at all — i.e. whether a partner exists before the price
  question is asked.
