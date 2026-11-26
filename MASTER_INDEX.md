# MASTER INDEX

Living index of the research programme. Status: `open` / `running` / `drafted` /
`verified` / `blocked`. Owner = module id (see `BRIEF.md`).

Programme started 2026-11-24. Repository: `D:\Pi\projects\talosv2`.
Browsing: available through `analysis/tools/fetch.mjs` (Node TLS; schannel is broken).
Entry point for readers: `README.md`. Rules for AI assistants: `AGENTS.md`.

**Status rule (D-006).** A module may only be `drafted` when its file exists in
this repository and its content was read here. A module is `self-reviewed only`
when the lead executed it without an independent reviewer.

---

## 0. The five existential questions

| # | Question | Module | File | Status |
|---|---|---|---|---|
| X1 | Can regulated lenders lawfully finance retail trading, and is the loan enforceable at all? | R1/R2/R3 | `research/phase1/R2-…`, `R3-…` | **answered in the negative in the part that matters**: lawful only as a *named regulated activity* (WpIG § 2(3) No 2), and the claim is barred in the default population by § 505d(2) |
| X2 | Is layered leverage survivable by the customer? | R5 | `research/phase1/R5-layered-leverage.md` | **answered: no** (computed, high confidence) |
| X3 | Can repayment failure lawfully trigger exposure reduction/liquidation, and does it improve recovery? | R3 | `research/phase1/R3-repayment-enforcement.md` | **answered: no on both limbs** (§ 498 timing, § 307 control, § 505d claim bar; broker pre-empts) |
| X4 | Would any lender finance this at a payable price? | R4/R19 | `research/phase1/R4-…`, `R19-…` | **answered: no** - 0 of 36 corridor combinations, 0 of 25 funded scenarios, and § 505d(2) prices the claim down |
| X5 | Does an eligible serviceable market exist, or is demand confined to vulnerable borrowers? | R6/R18 | — | **answered: no** - demand is confined to the population R6 excludes |

## 1. Modules

### A. Existence and economics
| Module | Research questions | Depends on | Priority | Status | File |
|---|---|---|---|---|---|
| R1 Economic foundation | Why borrow to trade; underserved need or vulnerability; substitutes; genuine value added | — | P0 | **drafted** | `research/phase1/R1-economic-foundation.md` |
| R2 Regulatory classification (DE) | Which permissions per operating model; capital; combination rules; partner-licence route | R1 | P0 | **drafted, self-reviewed only** | `research/phase1/R2-regulatory-classification.md` |
| R3 Repayment enforcement & liquidation | Who may close; § 498, § 307, § 505d, § 491(2), pledge, insolvency ranking; state machine | R2 | P0 | **drafted, self-reviewed only** | `research/phase1/R3-repayment-enforcement.md` |
| R4 Lender economics & willingness | Cost of risk, capital consumption, usury ceiling, first-loss demands, approval chain | R1, R3 | P0 | **drafted** | `research/phase1/R4-lender-economics.md` |
| R5 Layered leverage mathematics | Rank-2 leverage, close-out thresholds, ruin probability, wrong-way risk, recovery | — | P0 | **drafted** (reproducible) | `research/phase1/R5-layered-leverage.md` |
| R6 Affordability & demand | Can borrowers repay from income; adverse selection; who actually demands this | R1, R5 | P0 | **drafted** (H05 dilemma; conduct rules exclude the demand population) | `research/phase1/R6-affordability-demand.md` |
| R18 Market sizing | TAM/SAM/SOM bottom-up, eligible-customer exclusions | R6, R2 | P1 | **drafted** | `research/phase1/R18-market-sizing.md` |
| R19 Unit economics & 5-year model | Commission arithmetic, CAC, break-even, scenarios | R4, R18 | P1 | **drafted** | `research/phase1/R19-financial-model.md` |

### B. Product, credit and data
| Module | Research questions | Depends on | Priority | Status | File |
|---|---|---|---|---|---|
| R7 Jurisdiction comparison | DE vs 13 others on 16 dimensions | R2 | P1 | **drafted** — DE verified, R36 EU (8 states), R37 US, R38 offshore + AU, R41 SG/UAE, R40 cross-regime verdict; CH unverified | `REGULATORY_MATRIX.md` |
| R8 Credit structures | Who owns capital, who bears which risk, enforceability, insolvency | R2, R3 | P1 | **drafted** | `research/phase1/R8-credit-structures.md` |
| R10 Underwriting engine | Does trading competence add incremental PD power? | R6 | P1 | **drafted** | `research/phase1/R10-underwriting-engine.md` |
| R11 Knowledge assessment | Psychometrics, IRT, validity, cheating, independence from § 505a | R10 | P2 | **drafted** | `research/phase1/R11-knowledge-assessment.md` |
| R12 Quantitative credit modelling | PD/LGD/EAD under market-dependent collateral, cold start, validation | R10 | P2 | **drafted** (cohort model, 25 funded scenarios) | `research/phase1/R12-quantitative-credit-model.md`, `analysis/credit_model.py` |
| R7b UK/NL comparison | Is the activity regulated there, and what does it change vs DE? | R2 | P1 | **drafted** | `research/phase1/R7b-uk-nl-comparison.md` |
| R13 Behavioural finance & harm | Borrowed-money trading behaviour, safeguards and their cost | R5 | P1 | **drafted** | `research/phase1/R13-behavioural-harm.md` |
| R24 Data acquisition & governance | SCHUFA, open banking, consent, retention, derived-data rights | R2 | P2 | **drafted** (§ 505b bans special-category and social-network data) | `research/phase1/R24-data-governance.md` |

### C. Institutions and contracts
| Module | Research questions | Depends on | Priority | Status | File |
|---|---|---|---|---|---|
| R15 Lender partnership strategy | Which institutions could finance it; approval chain; risk-sharing demands | R4 | P1 | **drafted** | `research/phase1/R15-lender-partnerships.md` |
| R16 Brokerage partnership strategy | IB/white-label/BaaS; does any broker expose third-party close-out? | R2, R3 | P1 | **drafted** | `research/phase1/R16-broker-partnerships.md` |
| R17 Contractual architecture | Party map, collateral perfection, outsourcing, unenforceable terms | R2, R3, R8 | P2 | **drafted** | `research/phase1/R17-contractual-architecture.md` |
| R5c Competitive intelligence | 44 firms / 13 jurisdictions incl. failures | R1 | P1 | **drafted** | `research/phase1/R5c-competitive-intelligence.md`, `COMPETITOR_DATABASE.md` | — |

### D. Build and control
| Module | Research questions | Depends on | Priority | Status | File |
|---|---|---|---|---|---|
| R21 Technical architecture | Modular platform, ledger, integrations, language | R2 | P2 | **drafted** | `research/phase1/R21-technical-architecture.md` |
| R22 Financial ledger & reconciliation | Authoritative source per value, duplicates, partial fills | R21 | P2 | **drafted** | `research/phase1/R22-ledger-reconciliation.md` |
| R23 Security & resilience | Zero trust, close-out safeguards, DORA, erroneous-liquidation remediation | R21 | P2 | **drafted** (DORA Reg. 2025/301 timelines verified) | `research/phase1/R23-security-resilience.md` |
| R25 Product design & journey | 16-step journey, anti-gamification, separate debt/equity displays | R6 | P2 | **drafted** | `research/phase1/R25-product-journey.md` |
| R26 Distribution | Channels, advertising restrictions, adverse selection by channel, B2B-first | R6 | P2 | **drafted** | `research/phase1/R26-distribution.md` |

### E. Strategy and survival
| Module | Research questions | Depends on | Priority | Status | File |
|---|---|---|---|---|---|
| R20 Stress testing & systemic risk | Crashes, wrong-way risk, correlated defaults, partner withdrawal | R5, R19 | P1 | **drafted** | `research/phase1/R20-stress-systemic.md` |
| R27 Moat & defensibility | Each candidate moat; can partners bypass? | R5c, R4 | P2 | **drafted** (H14 refuted) | `research/phase1/R27-moat.md` |
| R28 Alternative business models | 13 alternatives ranked | R1–R4 | P1 | **drafted** (B2B ranked first) | `research/phase1/R28-alternative-models.md` |
| R29 Fundraising | Comparable rounds, per-stage evidence, €100m/€1bn pathways | R19, R28 | P2 | **drafted** (3 verified comps: Taktile $54m, Zest AI $200m, Hawk AI $17m; valuations not disclosed) | `research/phase1/R29-fundraising.md` |
| R30 Founder execution constraints | Solo founder, no licence, no network: what is independently doable | all | P1 | **drafted** | `research/phase1/R30-founder-constraints.md` |
| R31 MVP & validation | Phase 0–7 gates; 30/90/180/365-day roadmap | R2, R4 | P1 | **drafted**; **Gate 0 fails** | `research/phase1/R31-mvp-validation.md` |
| R32 Red team | Attempt destruction; classify each objection | all | P0 | **drafted** (two passes; corrections in D-026/D-028) | `RED_TEAM_REPORT.md`, `RED_TEAM_REPORT-2.md` |
| R33 Hypothesis register | H01–H20 with evidence, confidence, consequences | all | P0 | **drafted** (every row now carries its best evidence; H04/H10 untested with reasons, H15 narrowed, H16 statute-answered) | `BUSINESS_HYPOTHESES.md` |
| R34 Research quality loop | Self-critique, contradictions, next highest-value task | all | continuous | running | `DECISION_LOG.md` |

### F. Jurisdictions and longevity (phase 2)
| Module | Research questions | Depends on | Priority | Status | File |
|---|---|---|---|---|---|
| R36 EU alternatives | Licence taxonomy, usury caps, CFD leverage limits, passporting across 8–10 member states | R2, R7 | P0 | **drafted** (no retail-legal state found; own-money margin only) | `research/phase2/R36-eu-alternatives.md` |
| R37 USA (LLC) | LLC stack, state lending vs CSO, bank partnership/true lender, Reg U/Reg T, broker-dealer | R2, R8, R15 | P0 | **drafted** (Reg U 50 % LTV verified; the route is a margin account) | `research/phase2/R37-usa-llc.md` |
| R38 Offshore & Stake | Stake's verified entity stack; offshore licences; what they may and may not do; enforcement nuances | R2, R16 | P0 | **drafted** (Stake is onshore-licensed; offshore deals only) | `research/phase2/R38-offshore-and-stake.md` |
| R40 Jurisdiction verdict | One grid: lend / realise / price per route, all four rows verified | R36–R39 | P0 | **complete** (licensed margin account in every regime) | `research/phase2/R40-jurisdiction-verdict.md` |
| R39 Business longevity | 10-year survival model of the vendor vs lender form; kill switches; what the model cannot say | R19, R29, R31 | P0 | **drafted** (17 % base survival; seed gate at month 14 decisive) | `research/phase2/R39-business-longevity.md`, `analysis/longevity_mc.py` |

## 2. Dependency spine

    R5 (leverage maths) ─┬─> R6 (affordability) ─> R18 (market) ─> R19 ─> R29
                         └─> R4 (lender economics) ─> R15 ─> R31
    R2 (classification) ─┬─> R3 (enforcement law) ─> R8 ─> R17
                         ├─> R7 (jurisdictions)
                         └─> R16 (brokers) ─> R21/R23
    R1 ──> R5c ──> R27 ──> R28 ──> R29

## 3. Verification backlog

Every `[VERIFY]` item is indexed in `EVIDENCE_REGISTER.md` § C (V-01 … V-26).
Nothing may be presented to the founder, an investor or a partner as fact while its
verification task is open.

## 4. Next highest-value tasks (R34 ranking)

| Rank | Task | Why now | Module |
|---|---|---|---|
| 1 | V-21: find BGH/OLG case law applying § 505d(2) | The only fatal finding that rests on application frequency rather than quoted text | R3/R4 |
| 2 | V-18/V-19/V-20: broker close-out terms and pledge ranking | Decide whether the enforcement mechanism exists at all | R3/R16/R8 |
| 3 | V-25: German retail margin price list, fetched and dated | Decides whether the "access" need is real (R1 § 3) | R1/R18 |
| 4 | V-26: BaFin register query for the WpIG add-on permission | Decides whether direct competitors exist | R5c |
| 5 | V-05/V-23: usury practice and the consumer-credit rate series | Converts the empty price corridor from `high` to `very high` | R4 |

## 5. Status of record (2026-11-24, after the module pass)

The programme's **argument is complete**; **verification is open** (D-013).
(Amended by D-023: the *argument* is complete, the *brief* is not - see
§ 7a for the still-open module breadth.)
Every module below exists as a file in this repository and was read here.

| Module | File | Status |
|---|---|---|
| R1 Economic foundation | `research/phase1/R1-economic-foundation.md` | drafted, self-reviewed |
| R2 Regulatory classification | `research/phase1/R2-regulatory-classification.md` | drafted, self-reviewed |
| R3 Repayment enforcement | `research/phase1/R3-repayment-enforcement.md` | drafted; **§ 6 now a finding: no third-party close-out** |
| R4 Lender economics | `research/phase1/R4-lender-economics.md` | drafted, self-reviewed; **empty price corridor computed** |
| R5 Leverage mathematics | `research/phase1/R5-layered-leverage.md` + `analysis/` | drafted, reproducible |
| R6 Affordability & demand | `research/phase1/R6-affordability-demand.md` | drafted, self-reviewed |
| R7 Jurisdictions | `research/phase1/R7-jurisdiction.md` + `REGULATORY_MATRIX.md` | drafted; DE verified, UK/NL in R7b; 15 states populated (R36–R38, R41: SG and ADGM have lender licences, neither for German retail); CH not researched |
| Phase-2 modules | `research/phase2/R36…R40` | EU, US, offshore, longevity and jurisdiction verdict; R39/R40 verified against quoted texts |
| Phase-3 statutes | `research/phase3/R41…R50` | SG/UAE lender licences (R41), BaFin CFD measure found and read (R42/R50), statutory gaps: KWG § 33, § 25b, WpIG § 2(3)/§ 3(2), IFR (R43), EBA proxies and IBKR price (R44), partner doctrine (R45), closure sweep (R46), tied agents and register (R48), broker recourse and § 1209 priority (R49) |
| Audit | `COMPLIANCE_AUDIT.md` | honest coverage map of the brief, with what is not done |
| R10 Underwriting engine | `research/phase1/R10-underwriting-engine.md` | drafted, self-reviewed; **H11 refuted** |
| R11 Knowledge assessment | `research/phase1/R11-knowledge-assessment.md` | drafted, self-reviewed |
| R12 Quantitative credit model | `research/phase1/R12-quantitative-credit-model.md` + `analysis/credit_model.py` | drafted, reproducible (cohort proxy, not measured LGD) |
| R13 Behavioural & harm | `research/phase1/R13-behavioural-harm.md` | drafted, self-reviewed |
| R18 Market sizing | `research/phase1/R18-market-sizing.md` | drafted; direction high, magnitude unverified |
| R19 Unit economics | `research/phase1/R19-financial-model.md` | drafted, self-reviewed; **negative at every tested point** |
| R20 Stress & systemic | `research/phase1/R20-stress-systemic.md` | drafted, self-reviewed |
| R27 Moat | `research/phase1/R27-moat.md` | drafted, self-reviewed; **H14 refuted** |
| R28 Alternatives | `research/phase1/R28-alternative-models.md` | drafted, self-reviewed; **B2B ranked first** |
| R29 Fundraising | `research/phase1/R29-fundraising.md` | drafted, self-reviewed |
| R30 Founder constraints | `research/phase1/R30-founder-constraints.md` | drafted, self-reviewed |
| R31 MVP & gates | `research/phase1/R31-mvp-validation.md` | drafted, self-reviewed; **Gate 0 fails** |
| R5c Competitors | `COMPETITOR_DATABASE.md` | drafted; 44 firms in 13 jurisdictions with URLs, dates and confidence |
| R15/R16 Partners | `PARTNER_DATABASE.md` | shortlist, no commitments |
| R8/R17/R21–R26 Build | `BUILD_SPEC.md` | design, not evidence |
| R32 Red team | `RED_TEAM_REPORT.md` | drafted; strongest objection recorded |
| R33 Hypothesis register | `BUSINESS_HYPOTHESES.md` | drafted (H01–H20, each with its best evidence) |
| Phase-3 prototype | `prototype/talos_sim.py` + `test_talos_sim.py` + `README.md` | runs; 9 tests pass; sign inverts at the dossier's default proxy |
| R34 Quality loop | `DECISION_LOG.md` | running (D-001–D-035) |
| Verification (children) | `research/verification/V-21-case-law-and-usury.md`, `...V-18-broker-pledge.md`, `...V-26-competitors-intl.md`; `research/phase3/R43–R51` | 26 tasks: 15 closed, 10 partial, 1 without a source-based answer (register § C, 2026-11-25) |
| Final report | `FINAL_FEASIBILITY_REPORT.md` | complete, corrected after red team #2 (D-026–D-028); phase-2 addenda § 10–11 (D-029–D-031); phase-3 prototype § 11 (D-033); statute addendum § 12 and audit fixes (D-035) |
| Evidence | `EVIDENCE_REGISTER.md` | 76 evidence rows (E-01–E-76), 18 computed facts (C-01–C-18), 26 verification tasks (V-01–V-26) |
| Risks | `RISK_REGISTER.md` | 22 risks, 6 fatal, one shared cause |
