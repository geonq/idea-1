# COMPLIANCE AUDIT — does this deliverable fulfil the brief?

Audit date: 2026-11-24. Question asked by the owner: "are you using the
master prompt to the fullest extent, including the new phase-2 instruction?"
This file answers with the repository as the object of the audit, not from
memory of what was meant to be done: every row was checked against the file
that exists.

**Verdict, plainly: substantially, but not "to the fullest extent".** The
research argument is complete enough to stand behind its three fatal findings
and its no-go conclusion. Five research gaps remain, and each is stated below
with what it would take. Commercial validation and a legal opinion are deferred
by the owner (D-034) and are not counted as gaps: the brief here is research,
not fundraising, and the report says which commercial question is left open
rather than pretending it is answered.

---

## 1. Section-by-section coverage

| Brief section | Status | What exists |
|---|---|---|
| §1 Role and mandate | met | `BRIEF.md`; decision log shows the owner's questions re-routed the work (D-007, D-021, D-028a) |
| §2 Method | met | every material claim carries a source, date, jurisdiction and confidence in the module and `EVIDENCE_REGISTER.md`; no number was populated from memory (matrix rule) |
| §3 Phase 0 | met | launch jurisdiction = DE (D-002); modules R1–R34 allocated; gaps logged in `OPEN_QUESTIONS.md` |
| §3 Phase 3 | met | `prototype/credit_sim.py` + `test_credit_sim.py` + `README.md`: the underwriting gate, 5:1 execution, broker close-out and full-recourse claim run end to end; 9 tests pass. At the dossier's 82 % default proxy both lawful prices lose money per loan |
| §4 Economic foundation | met | `R1` + `analysis/` |
| §5 Competitor intelligence | **partial** | 44 firms in 13 jurisdictions with URLs and confidence (`COMPETITOR_DATABASE.md`, 72 lines); private valuations and funding terms are "not established" — public filings only |
| §6 Regulatory (DE) | met | `R2` (323 lines): licence, capital, 34c/34f, CCD2, deposit business |
| §7 International comparison | **partial** | `R7`, `R7b`, phase-2 `R36` (EU 9 states), `R37` (US), `R38` (offshore + Stake), matrix § 2 with 17 jurisdiction rows (16 researched or partly researched); **CH partly researched (FINMA licence types, E-54), SG/UAE `not researched`**, and no national NCA instrument (BaFin AV, AMF, CySEC) was read — only the ESMA opinions |
| §8 Credit structures | met | `R8`, `R17` |
| §9 Leverage mathematics | met | `R5` (185 lines), `analysis/leverage_mc.py`, `analysis/price_corridor.py` |
| §10 Underwriting engine | met | `R10`; the design is stated, H11 refuted |
| §11 Knowledge assessment | **partial** | `R11` (75 lines): design, item shape, three tiers; **no psychometric validation data** exists, so the predictive claim stays a design claim |
| §12 Quantitative credit model | **partial** | `R12` + `analysis/credit_model.py`; LGD is a cohort proxy, not a measured loss given default for this product |
| §13 Behavioural & harm | met | `R13` (78 lines) |
| §14 Repayment & enforcement | met | `R3` (327 lines); the third-party close-out search answered negatively |
| §15 Lender partnerships | met for research | `R15` (131 lines) + `PARTNER_DATABASE.md` (24 names); commercial validation (LOIs, quotes) is deferred by the owner (D-034), so it is not counted as a gap |
| §16 Broker partnerships | met for research | `R16` (125 lines); three broker documents read; commercial validation (LOI, integration commitment) is deferred by the owner (D-034), so it is not counted as a gap |
| §17 Contractual architecture | met | `R17` (94 lines) |
| §18 Market sizing | **partial** | `R18` (102 lines); direction high, **magnitude unverified** (V-03/V-04) |
| §19 Financial model | met | `R19` (117 lines) negative at every tested point; `analysis/longevity_mc.py` for survival |
| §20 Stress testing | **partial** | `R20` (79 lines); scenarios are modelled, not historic data |
| §21 Technical architecture | met | `R21`, `BUILD_SPEC.md` |
| §22 Ledger & reconciliation | met | `R22` |
| §23 Security & resilience | met | `R23` |
| §24 Data governance | met | `R24` |
| §25 Product journey | met | `R25` (design; no user testing by design at this stage) |
| §26 Distribution | met | `R26` (85 lines) |
| §27 Moat analysis | met | `R27`; H14 refuted |
| §28 Alternative models | met | `R28`; B2B ranked first |
| §29 Fundraising strategy | met | `R29` (128 lines; comps verified with dates and URLs; no term sheets) |
| §30 Founder constraints | met | `R30` (73 lines) |
| §31 MVP & gates | met | `R31`; Gate 0 fails |
| §32 Adversarial review | met | `RED_TEAM_REPORT.md`, `RED_TEAM_REPORT-2.md` |
| §33 Hypothesis register | met | `BUSINESS_HYPOTHESES.md` (20 hypotheses, 8 refuted) |
| §34 Quality loop | met | `DECISION_LOG.md` D-001–D-033 |
| §35 Final deliverables | met | all present (54 required artefacts checked file by file, plus the phase-2 modules and this audit); executive summary added today |
| §36 Initial instruction | met | "do not stop at plausible"; the report states the unwelcome answer and the death gates |

## 2. The phase-2 instruction (jurisdictions, longevity, nuances, subagents)

| Asked | Delivered | Where |
|---|---|---|
| Move beyond Germany, keep DE as a standpoint | DE kept as launch jurisdiction; 13 states compared | `R7`, `R7b`, matrix § 2, `R36`, `R40` |
| EU alternatives | 9 states compared on licence, price and leverage | `R36` (77 lines) |
| US with an LLC | Reg U analysis: an LLC may lend, to 50 % LTV; FINRA/Reg T margin; FR G-1; CSO is not a licence | `R37` (114 lines) |
| Offshore, the way Stake does it | Stake is an AFSL group + DriveWealth custody + NAB trust; offshore licences are dealing licences (SC, VU, SVG, BZ) | `R38` (112 lines), `E-49`–`E-51` |
| "Hypothetical business longevity" | 2,000-path model: vendor form 17 % ten-year survival (15–23 % across scenarios), median dying path exhausted at month 21, before the month-14 seed gate; lender form loses at a lawful price | `R39` (130 lines), `analysis/longevity_mc.py`, FINAL § 11 |
| Subagents used freely and reliably | 5 child threads in this phase, each with file/line evidence, plus the earlier V-18/V-21/V-26 threads | thread reports, § 9 of the final report |

## 3. Five research gaps, honestly (two items deferred by the owner, D-034)

1. **Verification backlog: 15 of 26 V tasks are closed** (V-01, V-03, V-09, V-10,
   V-12, V-13, V-14, V-15, V-17, V-18, V-19, V-20, V-22, V-23, V-25); **10 are
   partial** (V-02, V-04, V-05, V-07, V-08, V-11, V-16, V-21, V-24, V-26) and
   **1 has no source-based answer** (V-06). Two “partial” labels are fact patterns,
   not missing sources: V-16 lacks a judgment on a broker-linked post-loss loan and
   V-22 lacks an appellate ruling on a product-inherent breach
   (`EVIDENCE_REGISTER.md` § C). The follow-up pass added: WpHG § 70 in full
   (E-52); ESMA's own measure terms and the 74-89 % loss range (E-56); the
   ESMA Art 42 opinions recording what BaFin, AMF and CySEC notified (E-57);
   § 497a, § 502(3), § 505d and § 762 BGB (E-58); and KWG § 25b and
   § 33(1) — €750k for own-account trading, €5m for a CRR bank (E-59).
   An independent review correctly rejected the earlier claim that § 70 bans a
   volume-linked payment as such. Broker margin is priced (E-55: IBKR EUR
   3.988 % to EUR 90k, comdirect 6.55 %, Consors 7.55 %) — a quarter to a third
   of the concept's required 24–31 %. Still open and material: BaFin practice on
   § 70 and § 70(6), the BaFin Allgemeinverfügung text, § 505d(2) practice
   (V-21), SCHUFA cost (V-06), and the broker agreements behind V-02.
   Effect: confidence labels, not the verdict — the verdict rests on quoted
   statute (E-13, E-14, E-15, E-16).
2. **Singapore and the UAE are now read** (`R41`, E-61): the SFA Second
   Schedule lists „product financing“ and ADGM's FSMR „Providing Credit“, so a
   lender licence exists in both — but neither source gives permission to serve
   German retail clients, the CMS capital and the moneylender interest cap are
   unread, and the DFSA/CBUAE registers returned 403. Switzerland is partly
   researched (FINMA licence types, E-54) but its cantonal consumer-credit regime
   (KKG) was not fetched. Closing these is a fetch task, not a new argument.
3. **National CFD instruments are now read for Germany**: the 2019 BaFin Tenor
   in full (3.33–50 % initial margin, 50 % close-out, mandatory negative balance
   protection, permanent; E-62, E-63) — which also shows its perimeter is CFDs,
   not securities margin loans. The AMF decision, CySEC decree and AFM besluit
   were not found on the authority sites; they stay verified by ESMA reference
   only.
4. **Commercial evidence from partners is out of scope for this phase**
   (owner, D-034): no LOIs, lender quotes or broker term sheets were sought.
   What the research does answer is the legal question — may a broker close a
   third party's position? — and the answer is no on the 3 documents read
   (E-31, E-32, C-08). Whether a firm *would sign* is a later commercial
   question; the arithmetic does not depend on it.
5. **No measured loss data for this product**: LGD, CAC, ACV and churn are
   assumptions; the 17 % longevity figure is therefore a financing assumption
   (R39 § 5). Closing needs paid data (EBA panels, broker disclosures) or a
   pilot.
6. **No psychometric validation** (R11): the assessment is design, not a
   validated instrument; no IRB or lab data.
7. **No legal opinion** — deferred by the owner for this research phase
   (D-034). Everything legal is research on quoted text; no BaFin or ECB
   pre-application discussion and no licence budget from a firm. The report
   labels every legal conclusion as research, not advice.

## 4. What this pass changed

- `REGULATORY_MATRIX.md`: § 2 went from 13 `not researched` rows to **17
  jurisdiction rows**, of which 16 carry evidence (DE verified; NL, FR, IE, MT,
  CY, LU, LT, EE as ESMA opinions; UK, US, AU/Stake, SC, VU, SVG, BZ from the
  national sources; CH partial; SG and ADGM from `R41`, E-61), and no SG/UAE
  row is `not researched` any more. The third-party close-out column was
  relabelled to what the evidence actually says (unverified outside three German
  brokers).
- `FINAL_FEASIBILITY_REPORT.md`: added § 0 executive summary, § 10
  jurisdiction addendum and § 11 longevity addendum; corrected the German and
  EU permission cells and the close-rate figure after independent review.
- `prototype/`: new phase-3 simulation, its nine tests and its README.
- `MASTER_INDEX.md`: R6 status, module counts, verification count, risk
  count and the phase-2 rows corrected against the files.
- `COMPLIANCE_AUDIT.md` (this file).
- Verification pass: `EVIDENCE_REGISTER.md` E-52 (WpHG § 70), E-53 (WpHG
  § 15), E-54 (FINMA licence types) and E-55 (IBKR margin rates);
  `research/verification/V-11-inducements-and-cfd-basis.md`; V-11, V-02 and
  V-25 downgraded from “closed” to partial after review, V-01 narrowed, CH row
  added to the matrix.

## 5. The answer to the owner's question

The brief was executed as research and as a falsification programme, and the
repair loop was applied: the report was corrected twice after adversarial
review and once after the phase-2 modules. Where the brief demanded evidence
this desk cannot produce (partner commitments, measured loss data, a legal
opinion, two remaining jurisdictions), the report says so rather than
filling the space.

So: **not "to the fullest extent" in the sense of investment-grade
certainty** — that is not reachable by reading, and two of the five research
gaps need paid or non-public access, one a scope decision, and two are fetch
tasks this desk can run. **To the fullest extent that the brief's own
method allows**: yes, with those five limits recorded here and in the module
notes, two jurisdictions (SG, UAE) still marked `not researched`, and the
phase-3 prototype runnable but not calibrated.
