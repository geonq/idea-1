# CRITICAL HYPOTHESIS REGISTER

Status: `untested` / `supported` / `weakened` / `refuted` / `untestable-yet`.
Confidence: 0–100%. "Consequence if false" must say what dies with the hypothesis.
Last updated 2026-11-24 (lead, after R2/R3; evidence ids refer to `EVIDENCE_REGISTER.md`).

Ordered by existential importance, not by ease of research.

---

## H01 — A regulated lender can lawfully finance retail trading

| Field | Value |
|---|---|
| Status | **split verdict** — lawful as a *named regulated activity*, but not enforceable in the population the product serves |
| Supporting | No EU or German provision prohibits a consumer loan whose purpose is buying financial instruments, **because the law names it instead**: WpIG § 2(3) No 2 — „die Gewährung von Darlehen oder anderen Krediten an andere für die Durchführung von Wertpapierdienstleistungen, sofern das Unternehmen … an diesen Geschäften beteiligt ist" (E-05). It is a licensed activity, and WpIG § 17(1) No 1(c) prices it at € 750 000 of initial capital (E-08). |
| Contradictory | (i) The permission is only available as an add-on to an investment-service permission (WpIG § 15(2), E-06) and cannot share an entity with a KWG lending permission (WpIG § 15(7), E-07). (ii) If the loan is full-recourse, consumer-credit law applies with § 505a and § 505d (E-13, E-14); if it is limited to the pledged account it escapes that regime (BGB § 491(2), E-11) but then the lender only holds the collateral. (iii) The usury ceiling does not move with the risk (R4, pending). |
| Confidence | 80% that the activity is lawful **only** as a licensed `Wertpapierinstitut`; 15% that a major German lender would finance it |
| Validation | R2 (done), R4 + 5 lender discovery interviews (open) |
| Consequence if false | The business cannot exist in its proposed form. Only B2B/alternative models survive. |

## H02 — A regulated lender is commercially willing to finance it

| Field | Value |
|---|---|
| Status | weakened (a-priori) |
| Supporting | Consumer-credit margins are thin and lenders chase yield; a new customer segment is attractive if priced. |
| Contradictory | The lender's cost of risk rises by a multiple, its usury ceiling does not move (BGB § 138, BGH comparison-rate doctrine), its reputational exposure is extreme, and its capital consumption is 75% RWA for unsecured retail. The platform's own collateral cannot fix this because the collateral is worthless exactly when it is needed (see H07, `research/phase1/R5`). |
| Confidence | 10% |
| Validation | R4 model + named candidates + documented refusal reasons (RISK-05) |
| Consequence if false | Revenue line 1 (origination commission) does not exist. |

## H03 — The platform can operate without holding material credit risk

| Field | Value |
|---|---|
| Status | weakened |
| Supporting | Origination-and-assignment structures exist; a lender can take 100% of the loan. |
| Contradictory | Lenders price new, unproven, adverse-selected segments with first-loss, reserve accounts, buyback obligations or minimum-volume guarantees — all of which put credit risk back on the platform. Separation of origination from risk is precisely what the lender will refuse to a first-time counterparty with no track record. |
| Confidence | 25% |
| Validation | S4 (required risk-sharing terms), S15 discovery |
| Consequence if false | The company is a credit institution in substance, needs KWG capital (€5m+) and a full risk function. Capital-light hypothesis dies. |

## H04 — Financial-knowledge assessment improves underwriting decisions

| Field | Value |
|---|---|
| Status | untested, and untestable with public data — no labelled default cohort for this segment exists, and the incumbent variables are strong |
| Supporting | Literacy correlates with financial outcomes in the literature. |
| Contradictory | No evidence that a literacy score adds PD power *after* income, DTI, credit history and account behaviour — the incumbent variables are extremely strong. Literacy tests are also gameable, and a high score may select *overconfident* borrowers (worse PD). The statutory duty already forces the income test (§ 505a) as the binding test; whether a literacy score could lawfully substitute for it at all is open (V-12, unsourced). |
| Confidence | 20% incremental value |
| Validation | Retrospective validation on a lawful dataset; requires a labelled default sample the company does not have |
| Consequence if false | The "proprietary underwriting engine" is a marketing claim; the company has no data moat either (H11). |

## H05 — Customers can repay independently of trading profits

| Field | Value |
|---|---|
| Status | **refuted as a joint proposition** (logical dilemma, not empirical) |
| Reasoning | If the borrower can service the loan from income, the loan is not needed for trading and is dominated by broker margin (cheaper, non-recourse) → no demand. If the borrower cannot service it from income, the loan fails the statutory creditworthiness test → not lendable. There is no third case. |
| Confidence | 85% that the dilemma is exhaustive for a rational, informed borrower |
| Consequence if false | Only if a large population pays above-market rates for full-recourse debt while free non-recourse margin exists — i.e. only via marketing-induced demand, which is the harm case. |

## H06 — Brokerage integration permits legally authorised risk intervention

| Field | Value |
|---|---|
| Status | weakened |
| Supporting | Institutional brokers expose position and margin APIs and support introducing-broker arrangements. |
| Contradictory | Retail brokerage contracts do not give a third party the right to close a client's positions. Where such a right is granted **and exercised with discretion** it is `Finanzportfolioverwaltung` — WpIG § 2(2) No 9, „die Verwaltung … für andere **mit Entscheidungsspielraum**" (E-04), i.e. another permission and a conduct conflict (R3 § 7). The mechanical version (pre-authorised, objectively defined, no choice) avoids that classification but is what the broker's own margin engine already does (R5 § 4). No broker evidence yet (V-18). |
| Confidence | 15% that a broker will accept the instruction; 70% that the discretionary form is a regulated portfolio-management service |
| Validation | R16/V-18: read broker terms, ask 5 brokers for written confirmation |
| Consequence if false | The enforcement mechanism does not exist; the loan is a plain unsecured consumer loan. |

## H07 — Repayment-triggered liquidation improves lender recoveries

| Field | Value |
|---|---|
| Status | **refuted (quantitative)** |
| Evidence | Three independent grounds. (1) Computed: at broker leverage 5× with own capital = 25% of the loan, the broker closes on a −10% move; 89% of 12-month paths close out; mean residual 0.55 of the loan; 10.6% of paths fully cover it. (2) Legal: acceleration requires 2 successive missed instalments + 10%/5% of nominal + a 2-week declared notice (BGB § 498, E-15), by which time the account is long flat; the clause that would authorise the closure is exposed to § 307 content control (E-16); and where a proper creditworthiness assessment would have prevented the loan, § 505d(2) bars the lender's claim altogether (E-14). (3) **Contractual (2026-11-24): the right does not exist for a third party** — broker terms read prohibit the proxy and exclude assignment/pledge of the account claims (Scalable AGB 6.3, 15.2; comdirect AGB 20.5; E-31, E-32); IG accepts instructions only from the customer's own authorised agent and may refuse them (E-35); and the one realisation right found is the broker's own captive credit, which must threaten realisation one month ahead (E-33). |
| Confidence | 80% quantitative (structural model, assumed parameters — sign robust); **high** on the legal limb (quoted statute); **high** on the contractual limb (three documents, all withholding the right) |
| Consequence if false | Nothing — the mechanism is the company's central claimed safety feature; without its value, the sole remaining rationale is credit access. |

## H08 — The commission structure is legally permissible

| Field | Value |
|---|---|
| Status | weakened |
| Supporting | Credit-intermediary commissions are normal and lawful if disclosed. |
| Contradictory | A per-trade brokerage commission on a customer whose debt the same company helped create is a textbook conflict: the intermediary earns more the more the customer trades and the more the customer loses. MiFID II Art 24(9) / § 70 WpHG allow inducements only if they enhance service quality and do not impair best execution; a volume-linked payment to an intermediary that also markets credit is hard to defend. German credit-intermediary law (BGB §§ 655a–655c) also caps and regulates intermediary remuneration. |
| Confidence | 30% permissible as designed |
| Validation | S2 (inducement test + § 655c cap) |
| Consequence if false | Revenue model must switch to flat fees / SaaS; the upside shrinks to B2B software economics. |

## H09 — Customer acquisition is economically sustainable

| Field | Value |
|---|---|
| Status | **refuted (arithmetic)** |
| Evidence | 0.5% of a €15,000 loan = €75 one-off. German paid-search CAC for consumer credit is in the €100–400 range. Even at the optimistic end the first transaction is loss-making, and the only lawful channels (education, partnerships) shift the margin to the partner. |
| Confidence | 85% |
| Consequence if false | — |

## H10 — A sufficiently large eligible customer market exists

| Field | Value |
|---|---|
| Status | untested, bounded both ways |
| Supporting (size) | The loss population is large: ESMA, 27 Mar 2018 — “74-89% of retail accounts typically lose money”, average losses €1,600–€29,000 (E-56). German consumer credit is a live market (MFI series A2B, 8.64% new business, E-25).
| Contradictory | The *eligible* set is the intersection of (a) creditworthy, (b) active leveraged trader, (c) at a broker that does not already offer cheaper margin — and broker margin is priced at ≈3.5–7.6 % (E-55, E-38, E-39), a quarter to a third of the corridor, so (c) excludes almost everyone. Each filter is small and the intersection is likely <1% of retail traders, which makes the €100m revenue target arithmetically implausible at a 0.5% fee. |
| Confidence | 15% that SAM supports €100m revenue at that fee |
| Validation | R18 bottom-up sizing from supervisory/industry datasets (needs verified broker and regulator numbers) |

## H11 — Proprietary data creates defensibility

| Field | Value |
|---|---|
| Status | weakened |
| Contradictory | The company has no repayment data at launch (cold start); the lender owns the loan performance data; the broker owns the trading data; neither will hand over the joined dataset that would constitute the moat. Derived-data rights are constrained by GDPR purpose limitation. |
| Confidence | 20% |

## H12 — Consumer-protection requirements are compatible with profitability

| Field | Value |
|---|---|
| Status | weakened (structural tension) |
| Contradictory | Every protection that makes the product defensible (exposure caps, affordability re-assessment, no credit increases after losses, cooling-off) reduces the volume that the fee model depends on. The profitable customer is the high-turnover customer; the safe customer pays €75 of fees. |
| Confidence | 25% |

## H13 — The product remains viable during severe market downturns

| Field | Value |
|---|---|
| Status | refuted (wrong-way risk is definitional, not tail) |
| Evidence | Borrower PD and collateral value move together by construction: the asset that secures the loan is the position the borrower is losing money on. In a −20% market the borrower is both more likely to default and less able to cover it. This is not a tail scenario, it is the normal failure mode. |
| Confidence | 90% |

## H14 — Institutional partners cannot easily bypass the platform

| Field | Value |
|---|---|
| Status | weakened |
| Contradictory | A bank that has learned to underwrite this segment needs no intermediary; a broker with a margin book already owns the relationship and can originate through the broker's own bank. The platform's only unique asset would be the assessment IP, which is replicable. |
| Confidence | 20% |

## H15 — The business can scale internationally

| Field | Value |
|---|---|
| Status | untested, narrowed by phase 2 — the *licence* does not port, only the software does |
| Contradictory | Each jurisdiction re-licenses the activity, re-prices the credit risk and applies its own leverage and inducement rules; the German model would not port to the UK (FCA consumer-duty + affordability), the Netherlands (12 % price cap and inducement ban), the US (Reg U caps purpose credit secured by margin stock at 50 % of its value) or Singapore/ADGM (a lender licence with unproven access to German retail clients) — R36–R41. The only portable layer is the underwriting software, which is the B2B pivot (R40, R28). |
| Confidence | 30% |

## H16 — Liquidation authority does not itself require an investment-firm licence

| Field | Value |
|---|---|
| Status | **answered by the statute, and the answer does not help**: the discretionary form needs a WpIG permission |
| Note | If the platform exercises discretion over *whether* and *what* to close, it is `Finanzportfolioverwaltung` — WpIG § 2(2) No 9, „die Verwaltung … für andere **mit Entscheidungsspielraum**“ (E-04); if it merely transmits a client pre-authorised, objectively-defined instruction, it may be order transmission. The distinction still decides whether the company needs a WpIG licence and a full prudential regime. |
| Confidence | ~10%, as a subjective estimate with no calibration (no labelled design sample): that the mechanical design is lawful, valuable and not the broker's own margin engine. The pre-authorised, non-discretionary design has near-zero value (H07), and the discretionary one is a regulated service with a conduct conflict (R3 § 7). Neither R41–R45 nor any case law or BaFin statement found bears on it (V-11 is about inducements, not this). |

## H17 — Borrowed money changes trading behaviour toward destruction

| Field | Value |
|---|---|
| Status | supported (literature direction), unquantified |
| Supporting | House-money/loss-chasing literature and the leverage–ruin mathematics both point the same way; the debt also adds a fixed monthly obligation that forces liquidation of positions to meet instalments. |
| Confidence | 70% direction, low magnitude precision |

## H18 — The concept is genuinely novel

| Field | Value |
|---|---|
| Status | refuted (nearest products exist) |
| Note | German direct banks have long offered `Wertpapierkredit` (securities-backed loan paid into the depot), and every margin-capable broker lends against the account at benchmark-linked rates with negative balance protection. The founder's structure is the *weaker* combination: full-recourse, higher-rate, layered on top of margin. Novelty must therefore be shown, not assumed. |
| Confidence | 75% |
| Validation | R5c competitor database with product terms (open) |

## H19 — The residual debt survives liquidation and is collectable

| Field | Value |
|---|---|
| Status | **refuted (statute)** |
| Evidence | BGB § 505d(2): „Kann der Darlehensnehmer Pflichten … nicht vertragsgemäß erfüllen, so kann der Darlehensgeber **keine Ansprüche wegen Pflichtverletzung geltend machen**, wenn die Pflichtverletzung auf einem Umstand beruht, der bei ordnungsgemäßer Kreditwürdigkeitsprüfung dazu geführt hätte, dass der Darlehensvertrag nicht hätte geschlossen werden dürfen" (E-14). § 505d(1) additionally cuts interest to a Pfandbrief benchmark and gives the borrower an anytime termination right without compensation. The exception (borrower intent/gross negligence, § 505d(3)) does not fit a mass-market, app-onboarded population. |
| Confidence | high (quoted statute); the *frequency* with which courts find the assessment defective is unverified (V-21) |
| Consequence if false | If courts rarely apply § 505d(2), the lender keeps a claim — but then the product's own marketing (credit access for customers who cannot fund the position themselves) is evidence *against* the lender in every individual case. The hypothesis cannot be rescued by arguing the assessment was proper while arguing the customer needed the leverage. |

## H20 — One legal entity can hold both the lending and the brokerage business

| Field | Value |
|---|---|
| Status | **refuted (statute)** |
| Evidence | WpIG § 15(7): „Eine Erlaubnis nach Absatz 1 … kann **nicht mit einer Erlaubnis nach § 32 des Kreditwesengesetzes** … verbunden werden"; KWG § 32(1) s. 2: where a WpIG permission covers the business, the KWG reservation steps back and the firm is not a KWG institute (E-07, E-02). |
| Confidence | high |
| Consequence if false | — |
| Consequence if true | Two licensed entities (or one plus a fully outsourced partner bank), two capital stacks, two governance and risk functions, intra-group servicing and data flows that become regulated outsourcing (RISK-09). |
