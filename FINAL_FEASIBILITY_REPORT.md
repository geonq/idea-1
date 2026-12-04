# FINAL FEASIBILITY REPORT

*Credit-backed leveraged trading infrastructure — falsification programme*

Programme: 2026-11-24, `repo root`. Modules R1–R34 as indexed in
`MASTER_INDEX.md`. Evidence: `EVIDENCE_REGISTER.md` (55 evidence rows + 17
computed facts + 26 verification tasks). Decisions: `DECISION_LOG.md`.
Method: primary texts fetched and quoted; no number in this report is quoted
from memory.

**Version 1.1 (2026-11-24).** Added the phase-2 executive summary below, the
jurisdiction addendum (§ 10) and the longevity addendum (§ 11). Germany remains
the launch-jurisdiction case; phase 2 (R39, R40; D-028a–D-031) tested the
international alternatives and ten-year survival.

---

## 0. Executive summary (phase 2)

1. **The concept as briefed is not feasible and not investable** (phase 1).
2. **International testing strengthens the negative, it does not soften it.** No
   tested jurisdiction lets a third party lend consumer credit into a leveraged
   trading account with a surviving residual debt and a third-party close-out.
   The US permits the loan but caps it at 50 % of the margin stock's value; the
   EU permits it only as an investment firm's or credit institution's own credit,
   at € 750 000 of initial capital for own-account dealing (KWG § 33(1) No 1 c)) or
   € 5 million for a CRR credit institution (§ 33(1) No 1 d)), with retail CFD
   leverage capped; every
   offshore licence is a dealing licence. The only retail-legal form is the
   licensed firm's own margin account (R40).
3. **Ten-year business survival is a financing question, not a product
   question.** In a 2,000-path model, the vendor form survives ten years in
   **17 %** of paths (15–23 % across scenarios); the median dying path runs out
   of cash at **month 21**, before the month-14 seed gate (one paying lender,
   €1m ARR, open venture market) is met. Churn and fund-raising shocks move the
   survival rate, cash exhaustion sets the date (R39). The lender form loses money
   at the lawful peer price at every screening level (§ 11).
4. **The Stake comparator corrects the premise, not the product.** Stake is an
   Australian ASIC-licensed group (AFSL 548196) with DriveWealth custody and a
   NAB client-money trust, refusing non-residents — a licensed onshore
   intermediary, not an offshore workaround (R38, D-030).
5. **The one surviving commercial route is the pivot the phase-1 report already
   identified**: sell the software and assessment to a licensed firm or broker
   for a fixed fee, and do not take the consumer loan, the commission on it or
   the default-triggered liquidation. Phase 2 found no jurisdiction where the
   opposite is lawful or prices above the loss.

---

## 1. The answer

**The concept, as described in the brief, is not feasible and not investable.**
Not because it is difficult, and not because it is early. Because independently
verified facts remove its load-bearing parts — a structural set on licence and
enforcement, a statutory set on the claim, and a price arithmetic that fails on
its own — and because the customers who demand it are the customers the rules
forbid serving (finding 5).

| Load-bearing part | What the law says | Consequence |
|---|---|---|
| "We are not a regulated lender — we are a credit intermediary" | Lending for securities trading is `Wertpapiernebendienstleistung` — WpIG § 2(3) No 2, **add-on only** (E-05, E-06); and the GewO route for loan brokerage no longer exists (§ 34c(1) No 2 *weggefallen*; § 34f excludes shares/derivatives, E-09, E-10) | a **€ 750 000** WpIG permission (E-08) and an IFR capital stack exist before the first loan; broker-style mediation of the trade is `Anlagevermittlung` (E-03) |
| "The lender recovers by liquidating the trade" | the first lawful acceleration needs 2 successive missed instalments + 10 %/5 % of nominal + declared 2-week notice (BGB § 498, E-15); the stricter/discretionary clause is a § 307 unfair-term candidate (E-16); the broker's own close-out happens first (E-19); **and no German retail broker read grants a third party a close-out right — two expressly exclude assignment/pledge (E-31, E-32, C-08)** | the mechanism is either **duplicative** of the broker, **void**, or **captive-only**: the one working form is the broker-bank lending against its own depot (E-33), and even it must threaten realisation one month ahead |
| "The credit-risk assessment protects the lender" | where a proper assessment would have prevented the loan, the lender **cannot assert claims for breach** (BGB § 505d(2), E-14/E-72); credit may be granted only if performance is likely (§ 505a(1), E-13); **the check must rest on income and expenses, not on a literacy score (§ 505b(2), E-71)**; **binding exchange derivatives cannot be attacked as gambling (§ 99 WpHG, E-73), but the post-loss loan is a separate claim (§ 488(1) BGB, E-74)**; and the record of that defence actually being litigated is thin, so the objection stands rather than dissolves (E-30) | penalty and default-interest claims are **barred in exactly the population the product exists for**; the principal claim survives but cannot be enforced without a third-party close-out |

Those three are not trade-offs. Each one alone is sufficient. Together they
make the concept an **empty set**: a licensed consumer loan whose only
collateral is a position the broker deletes, and whose **default-interest and
penalty claims** are statutorily barred in the state the product is designed to
reach — the principal having to be enforced without a third-party close-out.

## 2. The decisive arithmetic

Even if every legal objection were answered, the product has no price:

| LGD (loss given default) | Rate needed to cover the loss | Lawful ceiling ≈ 2 × 8.64 % | Gap |
|---|---|---|---|
| 30 % | 22.2 % | 17.3 % | +5.0 pp |
| 45 % | 32.5 % | 17.3 % | +15.2 pp |
| 60 % | 47.4 % | 17.3 % | +30.1 pp |

(Comparison rate: German MFI new-business rate for **unsecured consumer
credit**, 8.64 %, 2026-09 — E-25; usury practice ≈ 2× market, now with a
citation: BGH 13.03.1990, XI ZR 252/89 — E-23, E-24, E-29; model
`analysis/price_corridor.py`, **0 of 36** combinations work, smallest
gap +4.96 pp.) **The ceiling is a band, not a line** (E-67): the same ECB
series published as an APRC reads 8.91 % for 2026-09 (provisional), so the
corridor's top price of 17.28 % is 2.00× the agreed rate and 1.94× the APRC —
a ~94 % excess, inside the 90–100 % band the BGH treats as not regularly
usurious. Raising the top of the corridor therefore does not open the window: at
17.82 % (a literal double of the APRC) the loss-covering LGD rises from 20.8 %
to 21.8 %, and the break-even default rate at LGD 45 % from 39.7 % to 40.5 %
(`analysis/price_corridor.py`, `analysis/breakeven_default.py`, C-18). That
identity is the **p = 1 stress bound** (the price that
survives an LGD loss on *every* loan); the operative test is the break-even
**default rate** at a lawful price — ≈ 24 % at the peer rate and ≈ 37 % at
the ceiling (R19), against a verified loss proxy of 75–89 % (E-27). The
corridor is empty on the operative test too; the identity overstates the
required price (C-12 note in R4 § 2). The price window is empty because the loss-covering rate needs
an LGD of about **21 % or less** to fit under a 2× price — and about **8.4 %**
under the monthly cohort model (C-10) — while the observed loss given default in
retail leveraged trading is 75–89 % (E-27). A rate at the ceiling does not cover
the loss; a rate that covers the loss is usurious (or criminal, § 291 StGB). The
corridor is empty on the *comparable product* too: portfolio-secured credit is
sold at 3.75–7.55 % (E-37–E-39), i.e. a 7.5–15.1 % ceiling against an
18.5–47.4 % requirement (C-09). Choosing a lower comparison rate makes the
germ wider, never narrower.

And the company cannot be saved by volume: the € 100m revenue target requires
≈ 50 000 loans/year, at which point the expected credit loss (0.45 × € 15 000
× 50 000 after defaults) exceeds revenue **at every point in the tested
parameter space**. The business loses more money the more it grows (R19).

## 3. Five findings, in order of strength

1. **The activity is a regulated securities-credit business, not an
   intermediary (verified statute).** WpIG § 2(3) No 2 names "lending so the
   borrower can carry out investment services, where the lender is involved in
   those transactions". A € 750 000 permission, an IFR own-funds
   requirement, and a conduct regime follow (E-05, E-06, E-08). The cheapest
   lawful way in is therefore **not “be a broker”**: a paid consumer-loan broker
   needs a § 34k GewO permit **and an IHK exam** (E-41) — cheap, but not free,
   and gated by a personal exam. **Only the pure software route (M0) needs no
   permission at all** (C-11).
2. **The claim is impaired, not annihilated (verified statute, narrowed after
   adversarial review).** BGB § 505d(2) (E-14) bars „Ansprüche wegen
   Pflichtverletzung" — default interest, damages and default-cost claims —
   where a proper creditworthiness assessment would have prevented the loan.
   The **principal claim survives in principle**, so the lender keeps an
   unsecured principal, not nothing. § 505d(1) cuts interest and gives the
   borrower anytime termination; § 307 controls the clauses (E-13). Confidence:
   high on the text, **medium on the scope** — no judgment read settles whether
   „Pflichtverletzung" reaches the repayment claim (V-21). The finding still
   supports the verdict: any value in the claim that depends on default
   interest or penalty is destroyed in exactly the population the product
   targets (finding 3).
3. **The enforcement mechanism does not exist for a third party (verified in 3 of 3
   documents).** § 498's timing (E-15) and § 307's control (E-16) leave only a
   mechanical form; the broker's own close-out already pre-empts it (E-19); and
   the broker contracts read prohibit the proxy and the pledge a lender would
   need (E-31, E-32, C-08). The only realisation right found belongs to the
   broker itself as captive lender — and it must announce it a month ahead
   (E-33). A platform cannot rent this; it would have to *be* the broker.
4. **The price corridor is empty (computed from quoted anchors).** 0 of 36
   combinations of benchmark, LGD and ceiling multiple produce a lawful,
   loss-covering price (C-06). The minimum gap is +4.96 pp, and the break-even
   LGD is ≈ 21 % against observed loss rates of 75–89 %. The identity is the
   p = 1 stress bound; in its break-even-default-rate form the same verdict
   holds — ≈ 24 % at the peer price, ≈ 37 % at the ceiling (LGD 45 %, `analysis/breakeven_default.py`).
5. **The only binding demand is the population the statute excludes
   (structural).** Broker margin at ~4.0 % (IBKR, E-55) already serves the creditworthy
   leveraged customer; the customers who cannot fund a position are the ones
   § 505a says must not be lent to (R1 § 3, R6 § 3). The larger the market,
   the more it is harm (R13). The conduct rules make this explicit: § 505a(1)
   S.2 requires repayment to be likely, and WpHG § 63(1) requires conduct in
   the customer's best interest (E-45) — the demand population is the one the
   rules forbid serving (C-13).

## 4. What is true, and insufficient

- The activity **does** exist as a lawful regulated activity — that is the
  problem, not the opportunity: the law names it because firms do it.
- A licence **is** purchasable. It is not purchasable *and* compatible with a
  venture-scale, capital-light plan (§ 15(7) forbids holding the lending and
  brokerage permissions in one entity, E-07; RISK-09).
- There **is** a real business in the surrounding expertise — risk analytics,
  permission mapping, product-governance evidence for brokers and lenders
  (R28 § 2). It is smaller, slower and defensible, and it monetises compliance
  rather than harm.

## 5. Confidence

| Conclusion | Confidence | Why |
|---|---|---|
| Activity is a WpIG securities-credit service | **verified (text)** | quoted § 2(3) No 2, § 15 |
| § 505d(2) bars the claim where the assessment was defective | **verified (text)** | quoted § 505d(2) |
| The mechanism as designed is void or duplicative | **high** | § 498, § 307 quoted; broker close-out verified in ESMA decision |
| No lawful, loss-covering price at LGD 30–60 % | **high (computed)** | 0/36 identity, 0/25 funded cohort; four market benchmarks, all empty (C-06, C-09, C-10) |
| Eligible market near zero | **medium-high (structural)** | follows from broker margin + § 505a; sizes unmeasured (**V-03/V-04**) |
| Unit economics inverted | **high (arithmetic)** | break-even default 26–46 % vs 75–89 % verified loss rates |
| A specific broker will accept third-party close-out | **refuted for 3 of 3 documents read** | E-31 (Scalable), E-32 (comdirect), E-35 (IG) prohibit or withhold it; market-wide residual low |
| The realisation mechanism can be executed before the loss grows | **refuted for the only working form** | captive lender must threaten one month's notice (E-33) — it is not a same-day engineered close-out |
| The usury ceiling is 2× the market rate | **verified as BGH practice (excerpt)** | BGH 13.03.1990, XI ZR 252/89 (E-29); 2× a Richtwert, <90 % excess regularly not usurious |
| § 505d(2) is applied in practice | **thin record** | 40 citing decisions, 1 on subject, none on this purpose (E-30) |

## 6. Three options for the owner

**A. Stop the concept and publish the dossier.** Cost: nothing further.
Output: this report and the registers — a defensible negative result, which is
worth more than a deck that will be destroyed in a partner's compliance
review. Recommended if the objective was truth.

**B. Pivot to the B2B route (R28 #2/#7).** 30–90 days to a design-partner
conversation; no licence; the research is the product. This is the only route
whose first customer exists today.

**C. Pursue the licensed consumer-credit product anyway.** Requires, before
the first euro: a legal opinion on Q1/Q2 (€ 15–40k), a licensed entity
(€ 750k + capital), a lender partner at a rate inside the ceiling on
collateral that covers the loan, a broker that grants a third-party close-out
right (**none found**: the only working form is the broker's own captive credit,
E-33), and an underwriting process that meets § 505a without being
self-referential. Each is a specific, honest gate (**R31** Phase 1–3). The
programme's prediction is that gates 1.1, 1.2 and 1.4 will answer no; if they
answer yes, the dossier should be revisited, not deleted.

## 7. What would change the verdict

1. A written opinion that a single entity may hold both permissions (or that
   the platform is not `beteiligt` within § 2(3) No 2) — **Q1**.
2. A written opinion that § 505d(2) does not apply to a documented,
   income-and-expenditure-assessed loan with a signed risk statement, and that
   it is not applied ex officio — **Q2, V-21**.
3. A lender term sheet inside the lawful ceiling with collateral ≥ the loan —
   **Q3, R4 § 2**.
4. A broker contract that grants a third-party realisation right (E-31, E-32 and
   E-35 all withhold it) — **Q6, V-18**.
5. Measured German data showing a creditworthy, informed, leveraged
   population that brokers refuse, defaulting below ~30 % — **Q4, Q5**.

Any one of these, on its own, reopens a module. None is impossible; each is
purchasable or measurable. That is the difference between a falsification and
an opinion.

## 8. The one-paragraph answer to the brief

The concept is a full-recourse consumer loan whose security is a leveraged
position the broker liquidates first, whose recovery right the consumer-credit
statute bars in exactly the default state it is designed for, and whose price
window is empty: covering the loss requires 22–47 % when the lawful ceiling is
about 17 % (twice the 8.64 % German consumer-credit rate), and a rate the
courts accept does not cover the loss. Its security cannot be enforced by
anyone except the broker itself: no German retail brokerage contract read lets
a third party close the position, and the one working form — the broker
lending against its own depot — must announce realisation a month ahead. Its
marginal customer is the person the affordability duty exists to protect, and its
promised moat — the assessment engine — cannot be built lawfully because the
label belongs to the broker and the learning would have to happen on
customers the statute says must not be lent to. The lawful, profitable
business that survives this analysis is software and compliance capability
sold to the banks and brokers who already hold the permissions, not a consumer
credit product that rents them.

## 9. Reproducibility

| Artefact | Command / file |
|---|---|
| Leverage and close-out model | `python analysis/leverage_mc.py` → `analysis/outputs/leverage_mc.json` |
| Cohort credit model | `python analysis/credit_model.py` → `research/phase1/R12-quantitative-credit-model.md` |
| Price corridor | `python analysis/price_corridor.py` → `analysis/price_corridor.json` |
| Break-even default rate | `python analysis/breakeven_default.py` (values in C-14) |
| Evidence | `research/sources/` (fetched texts, URL and status in header) |
| Verification backlog | `EVIDENCE_REGISTER.md` § C (V-01 … V-26) |
| Adversarial review | `RED_TEAM_REPORT.md`, `RED_TEAM_REPORT-2.md` |
| Child verification (V-11) | `research/verification/V-11-inducements-and-cfd-basis.md` |
| Child verification (V-21, V-05) | `research/verification/V-21-case-law-and-usury.md` |
| Child verification (V-18, V-19, V-20) | `research/verification/V-18-broker-pledge.md` |
| Child verification (V-26, competitor/international) | `research/verification/V-26-competitors-intl.md` |
| Phase-2 routes | `research/phase2/R36-eu-alternatives.md` … `R40-jurisdiction-verdict.md` |
| Longevity model | `python analysis/longevity_mc.py` -> `research/phase2/R39-business-longevity.md` |
| Phase-3 prototype | `python prototype/credit_sim.py`; tests: `python -m unittest discover -s prototype -p "test_*.py"` (9 pass) |
| Coverage audit | `COMPLIANCE_AUDIT.md` |

*Limitations, stated plainly: the legal analysis is research, not a legal
opinion; LGD, CAC, demand and market sizes are unverified; three brokers'
documents were read (V-18) but no lender's pricing was; no BaFin practice was
sourced. Every conclusion
above that rests on those parameters is marked at the confidence in § 5, and
the three fatal findings rest on quoted statute, which does not depend on
them.*

## 10. Jurisdiction addendum (phase 2, 2026-11-24)

The grid is `REGULATORY_MATRIX.md` § 2 and `research/phase2/R40-jurisdiction-verdict.md`;
this section repeats only the decisive line.

| Route | May the platform lend? | May it realise the collateral? | Price band |
|---|---|---|---|
| Germany | No — lending needs KWG § 32 (E-08); securities credit needs WpIG § 15 plus an investment-service permission (E-05/E-06). § 34c GewO is brokerage, not this loan (E-09) | Only the broker's clearing (§ 290 BGB) | 8.64 % peer, 17.28 % ceiling |
| United States | Yes, by an LLC, **but only to 50 % of the margin stock's value** (E-46) | Only the broker's own close-out (V-18) | Must fit the 50 % LTV |
| EU | Only as an investment firm's or credit institution's own credit, involved in the transaction (E-51) | Only the broker's own close-out (V-18) | €750k initial capital for own-account dealing / €5m for a CRR bank (KWG § 33(1), E-59); price caps NL 12 %, FR 8.56 % > €6k; separate CFD leverage caps (E-19) |
| Offshore | A dealing licence only (E-50) | Only the broker's close-out | No permitted band for German clients |

**Result.** In every tested regime the only retail-legal form is a licensed
firm's own-money margin account with the broker's own close-out. That is the
substitute the phase-1 report identified, not a jurisdiction in which the
briefed structure becomes lawful. The Stake reference is itself the onshore
case (AFSL 548196, DriveWealth custody, E-49).

## 11. Longevity addendum (phase 2, 2026-11-24)

Reproduce with `python analysis/longevity_mc.py`; detail in
`research/phase2/R39-business-longevity.md`.

| Form | Ten-year survival | What decides it |
|---|---|---|
| Vendor (software/licence fees) | **17 %** of paths (15–23 % across scenarios) | One paying lender and an open venture market by month 14 |
| Lender (own book) | no survival simulation | The sweep shows a positive per-loan margin only by refusing ~90 % of a population with 82 % default (then under €1k/loan, before €60k/month fixed cost); the price corridor (C-14) is the decisive constraint |

The vendor form's median death month is 21 in every scenario — that is when
cash runs out, usually before the month-14 seed conditions (one paying logo,
€1m ARR, open market) have been met; churn and shocks act earlier too, but
cash exhaustion dominates. So the survival rate is a financing assumption
(close-rate parameter 1.8 logos/year, implemented as a monthly 15 % attempt
with a stop after the first miss, ≈2.1/year effective; ACV €130k, burn
€9k/month, 55 % seed market), not a measured product outcome.

**The same arithmetic, running.** `prototype/credit_sim.py` (phase 3) executes
the mechanism: an affordability gate, a 5:1 position at 55 % volatility with
the broker's 50 %-equity close-out, full-recourse default handling and the
lender's per-loan economics. It inverts consistently with the corridor: at a
20 % 36-month default pool it is positive at both lawful prices, at the
dossier's 82 % proxy it loses ≈€1.9k per loan at 8.64 % and ≈€0.9k at 17.28 %.
The affordability gate filters income and knowledge, not credit risk — realised
default tracked the pool (21 % from 20 %, 83 % from 82 %). So the product's
sign is a statement about the applicant pool it can reach, which is what § 2
and § 3 already say from the statute.

---

## 12. Statute addendum (phase 3, 2026-11-25)

Detail: `research/phase3/R42`–`R50`. All six items below come from the
statute or the instrument text, not an opinion, and none of them changes the
verdict.

1. **The German enforcement path gains a preliminary step, and it is not an
   automatic right.** BGB § 497a(1) obliges the lender to refer a consumer
   borrower in payment difficulty to debt-counselling services; § 497a(2) requires
   that the lender, „sofern angebracht“, exercise „angemessene Nachsicht“ before
   it initiates a Zwangsvollstreckungsverfahren; (4) excuses repeat offers except
   in justified cases. The R3 acceleration timeline therefore carries an
   appropriateness test before the foreclosure stage (V-17, R45 § 2, E-58).
2. **Early termination is capped, not free.** § 502(3) caps the
   Vorfälligkeitsentschädigung at 1 % of the **prepaid amount** (0.5 % if the
   period between early and agreed repayment is 12 months or less) and at the
   Sollzinsen that would have been paid until the agreed end. It is zero where
   the creditworthiness check was breached (§ 505d(1) Satz 3) or the disclosures
   are insufficient (§ 502(2) Nr. 2) (V-22, R45 § 3). The merits, however, run the
   other way on the reported facts: in OLG Köln, Beschluss 20.01.2022, 12 U 101/21,
   Rn. 34, the borrower’s failure to disclose an existing Sparkassen loan meant
   „greift zu seinen Lasten § 505d Abs. 3 BGB ein“ (facts 31–34), and in OLG
   Oldenburg, 11.09.2024, 8 U 78/24, III.1/III.3 the same exception defeated
   the bar; both courts enforced the loan. No reported merits judgment bars a
   lender *for* a breach (E-75, E-30).
3. **The WpIG securities-credit add-on is not a standalone lender licence.**
   § 2(3) Nr. 2 permits the loan only as a Nebenleistung „für die Durchführung
   von Wertpapierdienstleistungen, sofern das Unternehmen, das die Kredite oder
   Darlehen gewährt, an diesen Geschäften beteiligt ist“; § 2(4) has no loan item
   (V-15, R43 § 3). **The add-on also moves the firm into a different
   capital tier**: § 17(1) Nr. 1 c) WpIG sets the Anfangskapital at **750 000
   Euro** for an institute applying for Wertpapierkreditgeschäft, against
   **75 000 Euro** under § 17(1) Nr. 2 for a firm limited to Anlagevermittlung,
   Anlageberatung or Platzierungsgeschäft whose permission excludes holding
   client funds or securities (E-76: 10×). § 15(2) additionally requires an
   existing or simultaneous investment-services permission. This confirms, from
   the statute, why the “credit intermediary” row fails — a broker-bank cannot
   add the loan above its current capital.
4. **A bank's outsourcing term is not a formality.** § 25b(1) Satz 4 requires an
   Auslagerungsregister covering material and non-material outsourcing; (2) keeps
   responsibility with the management board; (3) requires a written agreement with
   instruction and cancellation rights; (3) Satz 4 adds a domestic
   service-of-documents agent only for a **material** outsourcing whose provider
   sits in a third country; (4a) lets BaFin act against the provider directly.
   Those are the terms a lender partner would impose on the platform (V-14, R43 § 1).
5. **Two jurisdictions do have a lender licence — neither proves access to
   German retail.** Singapore's SFA Second Schedule lists "product financing"
   and ADGM's FSMR lists "Providing Credit", unlike the offshore dealing
   licences in E-50. Nothing read gives either permission to serve German
   consumers, and the CMS capital, moneylender interest cap and DFSA
   categories are unread (E-61, R41).
6. **The German CFD intervention is permanent, and its perimeter is the one the
   concept does not need.** The BaFin Allgemeinverfügung of 23 July 2019 (GZ VBS
   7-Wp 5427-2018/0057) bans marketing, distribution and sale of CFDs,
   rolling-spot FX and financial spread bets **to retail clients**; it allows them
   only with minimum initial margin of 3.33 % (major FX pairs), 5 % (listed
   indices, gold), 10 % (other commodities), 20 % (shares) or 50 % (crypto), with
   account-level close-out below half the required margin and „unabdingbarem
   Negativsaldoschutz“ (E-62, R50). It has no sunset and ESMA calls the national
   measures permanent (E-63). Two consequences, both from the text: the client's
   loss on a German retail CFD is capped, so the deficit the concept would finance
   cannot arise there; and the Tenor covers CFDs only, so a broker securities
   margin loan is outside it — which leaves the consumer-credit assessment
   (§ 505a/§ 505d) as the gate the product still has to pass.

**Two numbers that replace guesses.** The EBA Risk Dashboard Q4 2025 gives
EU/EEA NPL 1.8 % and Cost of Risk 0.48 % (DE households 1.7 %); it has no
consumer-credit series, so these are bank-wide proxies, not the unsecured-retail
cost of risk (V-07). IBKR Ireland prices EUR margin credit at benchmark +
1.5 % to €90k and + 1 % to €900k with a 0.75 % floor — a distributor that
exists, on a margin loan with no stated purpose restriction (V-08). Neither
number moves the price corridor: the Bundesbank MFI new-business consumer-credit
rate (A2B) of 8.64 % (E-25) and 17.28 % (twice that rate, the corridor's upper
assumption) both sit far above the broker's own borrower rate: IBKR's 3.99 %
(2.49 % benchmark + 1.5 %) and 3.49 % (+ 1 %), comdirect 6.55 %, Consors
7.55 % — the same asymmetry the report already describes.
