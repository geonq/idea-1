# OPEN QUESTIONS

Append-only. Ordered by existential importance. Each row says what would answer
it and which module owns it. Nothing here is a finding.

---

## Tier 0 — existential (an answer of "no" ends the concept)

| # | Question | Owner | Why it is existential | How to answer |
|---|---|---|---|---|
| Q1 | Is there *any* reading of "beteiligt" in WpIG § 2(3) No 2 under which a platform that sizes the loan, selects the instrument class and shares the spread is not a `Wertpapierinstitut`? | R2 | If not, the concept requires a € 750k WpIG licence before a single loan exists | E-05 text + BaFin Merkblatt + a qualified German financial-law opinion |
| Q2 | Can a borrower who fails to pay be pursued for the residual at all, given § 505d(2), where the failure is the one the product is designed around? | R3 | If not, the central safety claim is the central legal exposure | V-21 case law; two independent law-firm opinions |
| Q3 | Would any regulated German lender grant purpose-restricted consumer credit for leveraged trading, at a price inside the § 138/§ 291 StGB ceiling, with the collateral R5 shows (≈0.55 × principal)? | R4/R15 | If not, revenue line 1 and the whole credit leg do not exist | 5 documented lender conversations; R4 model |
| Q4 | Is the eligible market (creditworthy **and** active leveraged trader **and** at a broker that does not already lend cheaper) large enough for € 100m in revenue at 0.5%? | R18 | If not, the valuation thesis fails regardless of legality | Bottom-up sizing from verified trader counts (V-03, V-04) |
| Q5 | Does a trading-literacy or competence score add *incremental* default power over income/DTI/account behaviour, on a real labelled sample? | R10 | If not, the "proprietary underwriting engine" is a marketing claim and the moat is empty (H04, H11) | Retrospective study on a lawfully acquired dataset; needs a lender partner to supply it |

## Tier 1 — decides feasibility and structure

| # | Question | Owner | Why | How |
|---|---|---|---|---|
| Q6 | Does a enforcing authority over the customer's account exist in any German retail broker's terms, and at what indemnity? | R16/R3 § 6 | Without it the enforcement mechanism does not exist at all | 3–5 brokers' terms; written confirmations (V-18) |
| Q7 | Does the lender's pledge outrank the broker's set-off and margin claim, and survive the customer's insolvency? | R8/R3 § 6.1 | Determines whether the collateral has any value to the lender | V-19, V-20 |
| Q8 | Can one entity hold both the lending and the brokerage business, or is a two-entity structure with two boards and two capital stacks mandatory? | R2 § 5 | Doubles fixed cost and capital; changes the fundraising plan | E-07 + V-15 |
| Q9 | Does the platform's per-trade payment survive the WpHG § 70 inducement test given that the same firm marketed the loan? | R2/R16 | Removes revenue line 2 and possibly the product's distribution | WpHG § 70 text (fetched) + BaFin practice (V-11) |
| Q10 | Are leveraged trading deficits `Spiel`/`Wette` debts under § 762 BGB, and what follows for a loan that funds them? | R3 § 10 | Would make the loan purpose itself legally hollow | V-16 BGH doctrine |
| Q11 | Can the mechanical (non-discretionary) closure instruction be drafted so that it avoids `Finanzportfolioverwaltung` *and* still differs from the broker's own engine? | R2 § 6 | This is the only version that is both lawful and non-redundant, if it exists at all | Draft clause + law-firm opinion + broker acceptance test |

## Tier 2 — decides economics and go-to-market

| # | Question | Owner | Why | How |
|---|---|---|---|---|
| Q12 | What is a German lender's actual cost of risk and RWA density for this segment? | R4 | Sets the interest rate and whether the ceiling binds | V-05, V-07 |
| Q13 | What does a WpIG permission cost end-to-end (capital, risk function, audit, reporting, insurance, timeline)? | R2/R19 | The € 750k is a floor, not the cost | V-09, V-10, V-11 |
| Q14 | Does the 0.5% origination fee survive § 655c (fee after disbursement *and* after the revocation window)? | R19 | Revenue timing and cancellation rate | E-12 + measured revocation behaviour |
| Q15 | What is the real CAC through lawful channels, given paid search for consumer credit is € 100–400 and the first fee is € 75? | R26/R19 | Determines whether the company can acquire customers at all | Channel tests; no fabrication until measured |
| Q16 | Would a bank partner accept the platform as an outsourcing provider under § 25b KWG / DORA, and on what audit and exit terms? | R15/R23 | Determines whether M0/M1 is even available | V-14 |
| Q17 | Can the B2B alternative (risk-analytics and loan-integration software sold to banks/brokers) reach € 100m enterprise value? | R28/R29 | The only route that does not require consumer lending | Comparable software multiples; pilot LOIs |

## Tier 3 — jurisdiction and scale

| # | Question | Owner | Why | How |
|---|---|---|---|---|
| Q18 | Which jurisdiction is most institutionally credible *and* most realistic for launch, given DE's prohibitions? | R7 | Determines whether the concept can be rebuilt elsewhere without regulatory arbitrage | R7 16-dimension matrix; not evasion-driven |
| Q19 | Does the German model port to the UK (Consumer Duty, affordability) or NL (inducement ban)? | R7/R15 | Determines whether international scaling is a plan or a slogan | FCA/DNB primary sources |
| Q20 | Can the assessment instrument be made non-gameable and accessible (IRT, adaptive testing, AI assistance) enough for a supervisor to accept it? | R11 | If not, it cannot be part of a credit decision | Psychometric validation plan |

## Resolved since the previous index

| # | Question | Resolution | Where |
|---|---|---|---|
| Q0-a | Does loan brokerage still require a GewO § 34c permit? | No — § 34c(1) No 2 is `weggefallen` | E-09, R2 § 4 |
| Q0-b | Can a § 34f Finanzanlagenvermittler introduce customers to leveraged trading? | No — § 34f is limited to fund units and `Vermögensanlagen` | E-10, R2 § 4 |
| Q0-c | Is there a statutory name for "lending so the customer can trade"? | Yes — WpIG § 2(3) No 2, a `Wertpapiernebendienstleistung` | E-05, R2 § 2.3 |
| Q0-d | Does a single missed instalment permit acceleration? | No — § 498(1) requires 2 successive missed instalments + 10%/5% + 2-week notice + declared acceleration | E-15, R3 § 2 |
| Q0-e | Does liquidation extinguish the residual debt? | The question is moot in the default population: § 505d(2) bars the claim where a proper assessment would have prevented the loan | E-14, R3 § 4 |
| Q0-f | Is there a price at which the loan is both lawful and loss-covering? | **No** — 0 of 36 combinations of LGD (30/45/60 %), benchmark (8.64 / 5.30 / 4.09 / 4.38 %) and ceiling (1.5/2/2.5×); a 2× price fits only LGD ≈ 21 % or below | C-06, R4 § 2 |
| Q0-g | Does the product have a moat from its assessment data? | **No** — no lawful label source, illegal learning path under § 505a, self-referential label under § 505d | R10, R27 |
| Q0-h | Can one legal entity hold the lending and brokerage permissions? | **No** — WpIG § 15(7) forbids the combination; KWG § 32(1) s.2 steps back | E-07, R2 § 5 |

## Status after the module pass (2026-11-24)

**Superseded for Q1, Q2, Q6, Q7, Q9, Q10, Q12, Q13, Q16 and Q18 by the
phase-3 table below** (the statute pass read § 70, § 497a, § 502, § 25b, WpIG
§ 2(3), IFR Art 13 and the EBA/EBA-register proxies). Kept for the record.

| # | Status now | What would move it |
|---|---|---|
| Q1 | open — the permission question; expected answer: yes, it is a Wertpapierinstitut | paid legal opinion + BaFin Merkblatt (V-11) |
| Q2 | open on *frequency*, negative on the text | V-21 (BGH/OLG case law) |
| Q3 | **answered in the negative on the price**: no lawful price covers the loss at LGD 30–60 %; a lender partner is still unmeasured | V-25 (margin availability), V-23 (consumer-credit rates) |
| Q4 | answered structurally: the binding demand is the harm population | V-03, V-04, V-25 |
| Q5 | open | a labelled dataset and a lender partner (R10 § 4) |
| Q6/Q7 | open | V-18, V-19, V-20 |
| Q9 | open — WpHG § 70 fetched but not analysed | V-11 (full fetch + analysis) |
| Q10 | open — § 762 doctrine unfetched | V-16 |
| Q11 | open — no lawful draft identified | draft + law-firm opinion + broker acceptance test |
| Q12/Q13 | partially answered by evidence: 8.64 %/5.30 %/4.38 % anchors; capital floor € 750k | V-07, V-10 |
| Q14–Q20 | open | see the module files |

## Status after the phase-3 statute pass (2026-11-25)

| # | Status now | What would move it |
|---|---|---|
| Q1 | answered by the statute: the add-on exists only where the loan is granted „für die Durchführung von Wertpapierdienstleistungen“, in which the lending firm is involved (WpIG § 2(3) No 2, V-15); a standalone loan permission is the KWG route, which a WpIG firm cannot hold (E-07) | a BaFin Merkblatt on the boundary |
| Q2 | negative on the text: § 505d(2) bars the claim where a proper assessment would have prevented the loan, and § 497a(2) adds an „angemessene Nachsicht“ step before any enforcement (E-14, E-58) | BGH/OLG case law (V-21) |
| Q6 | **closed negative**: three broker contracts read, no third-party close-out right; the discretionary version is `Finanzportfolioverwaltung` (V-18, E-04) | the remaining ~15 German brokers (unlikely to differ) |
| Q7 | partly: perfection is excluded by the brokers’ own terms (§ 399 BGB + AGB 6.3/15.2 and 20.5, E-31, E-32); client **securities** survive the broker’s insolvency (§ 84(4) WpHG) but open derivatives do not (InsO § 104(2),(5)) (V-19, V-20) | § 1209 priority rule, one broker’s custody terms |
| Q9 | answered on the text: § 70(1) allows a per-trade fee only on a quality proof and disclosure; § 70(6) s. 3 forbids making an advantage to **another EU investment firm** depend on execution-payment volume (E-52, V-11) | BaFin practice on § 70 |
| Q10 | partly: § 762(1),(2) — a gaming debt creates no obligation, acknowledgement included (E-18); the BGH classification of leveraged trading deficits is unfetched (V-16) | one BGH judgment on margin/derivative losses |
| Q12 | partly: EBA Q4 2025 EU/EEA NPL 1.8 %, Cost of Risk 0.48 %, DE households 1.7 % — bank-wide proxies, no consumer-credit series (E-60, V-07) | a consumer-credit cost-of-risk series |
| Q13 | partly: KWG § 33(1) c) €750k own-account / d) €5m CRR bank (E-59); IFR Art 13(1) fixed-overhead requirement „mindestens ein Viertel der fixen Gemeinkosten des Vorjahres“ (V-09, V-10) | Directive (EU) 2019/2034 Art 9 (the €750k) and IFR Art 15(2) coefficients |
| Q16 | answered on the statute: § 25b(1) register, (2) management responsibility, (3) written agreement + exit + a domestic service-of-documents agent **only for a material outsourcing to a third-country provider**, (4a) direct BaFin action (E-59, V-14) | DORA Arts 28–30 |
| Q18 | answered: SG SFA “product financing” and ADGM FSMR “Providing Credit” are lender licences, unlike the offshore dealing licences; neither source shows permission to serve German retail clients (E-61, R41) | MAS licensing guidelines; FSRA COBS |
| Q19 | answered negatively: each regime re-licenses, re-prices and re-leverages (US Reg U 50 % LTV, NL 12 % cap, SG/ADGM unproven access) — only the software ports (R36–R41, R40) | — |
