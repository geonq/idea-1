# DECISION LOG

Append-only. Each entry: date, decision, reason, what it changes, who owns it.

---

## D-001 (2026-11-24, lead) — Programme framed as falsification, not validation

Decision: the research programme's objective is stated as *discovering whether a
defensible business can be constructed from the concept*, not proving the founder's
hypothesis. Consequence: every module must record contradictory evidence and every
hypothesis carries "consequence if false".

## D-002 (2026-11-24, lead) — Evidence discipline

Decision: no claim enters the registers as fact without a primary source fetched
into `research/sources/` and quoted. `[VERIFY]`/`[UNVERIFIED]` labels are not
cosmetic: an unverified item may not be used in a partner, investor or founder
conversation as fact.

## D-003 (2026-11-24, lead) — Leverage modelled structurally, not fitted

Decision: `analysis/leverage_mc.py` is a structural model with stated, uncalibrated
parameters. Reason: the sign and order of magnitude of compounded leverage are
properties of the arithmetic, not of a parameter estimate; fitting requires real
account data the company does not have (V-03, V-04). Consequence: R5's
conclusions are labelled high confidence *as structure*, not as forecast.

## D-004 (2026-11-24, lead) — Lead takes over modules S1, S2, S3

Decision: because no subagent slots were available, the lead executed S1
(`EVIDENCE_REGISTER.md`), S2 (`research/phase1/R2-regulatory-classification.md`,
`REGULATORY_MATRIX.md`) and S3 (`research/phase1/R3-repayment-enforcement.md`)
directly. Reason: R2 and R3 are the two P0 modules on which every other module
depends, and their decisive sources were already on disk. Consequence: when
subagents are available, S1/S2/S3 re-verify independently — the lead is not a
valid independent reviewer of its own modules, so these three files are marked
`self-reviewed only` until an independent pass happens.

## D-005 (2026-11-24, lead) — Two-entity structure adopted as planning assumption

Decision: planning assumes a KWG-licensed lender entity plus a WpIG-licensed
securities/brokerage entity, because WpIG § 15(7) forbids combining the two
permissions in one entity (E-07). Reason: verified statute. Consequence: the
capital plan must carry at least € 750 000 WpIG initial capital *plus* bank
capital, not one of them (R2 § 5). Status: assumption until V-15 is resolved.

## D-006 (2026-11-24, lead) — Correction of the master index

Decision: `MASTER_INDEX.md` previously recorded R3, R4, R6, R19 and R32 as
"drafted" while no such file existed in the repository. Statuses are corrected to
match the filesystem; a status may only be promoted when the file exists and its
content was read in this repository. Reason: an index that overstates progress is
an evidence failure of the same kind as an invented citation.

## D-007 (2026-11-24, lead) — H07 refuted on two independent grounds

Decision: H07 ("repayment-triggered liquidation improves lender recovery") is
recorded as refuted, not weakened. Ground 1: the broker's own margin engine closes
the account first (R5 § 4, 89% of paths). Ground 2: the residual claim on which
the mechanism depends is barred in the default population by BGB § 505d(2), and the
liquidation clause itself is exposed to § 307 (R3 § 4–5). Reason: two independent
failures; a mechanism that has no right and no claim cannot improve recovery.

## D-008 (2026-11-24, lead) — § 505d promoted to a first-order finding

Decision: BGB § 505d is treated as a first-order structural finding, not a legal
detail. Reason: it inverts the product's central safety claim — the lender's
recovery is unenforceable in the state the mechanism exists for — and it is
independent of any unverified assumption. Consequence: RISK-02 and RISK-03 in
`RISK_REGISTER.md`, and it must be answered in `FINAL_FEASIBILITY_REPORT.md`
before any partnership conversation.

## D-009 (2026-11-24, lead) — The empty price corridor is the programme's central economic finding (numbers amended by D-014)

Decision: `FINAL_FEASIBILITY_REPORT.md` states that no price is both lawful
and loss-covering (C-06: 0 of 36 combinations, minimum gap +4.96 pp, break-even
LGD ≈ 21 %). Reason: the arithmetic is on quoted anchors (E-23, E-24, E-25,
E-26, E-29) and does not depend on the unverified LGD beyond the tested range
30–60 %. Consequence: RISK-05 is upgraded from `fatal` to `fatal, computed`;
the concept's economic case cannot be argued on price.

## D-010 (2026-11-24, lead) — Recommendation: publish, and pivot to B2B analytics

Decision: the programme's output is (a) this dossier and (b) the ranked
alternative list in `R28`, with B2B risk-analytics (R28 #2) and WpIG RegTech
(R28 #7) as the only two viable businesses. Reason: every consumer-facing
variant fails on a verified statute, the empty price corridor, or the empty
eligible market. Consequence: the founder is offered three options in
`FINAL_FEASIBILITY_REPORT.md` § 6; option C (pursue the licensed product) is
allowed only through the R31 gates, which the programme predicts will fail.

## D-011 (2026-11-24, lead) — § 505d frequency is the main residual uncertainty

Decision: the red team's strongest objection (that § 505d(2) is rarely
litigated) is recorded in `RED_TEAM_REPORT.md` § 1 as the programme's main
residual uncertainty, and V-21 is promoted to the single highest-value fetch.
Reason: every fatal legal finding except this one is a quoted text; the one
that rests on application frequency must be labelled, not hidden. Consequence:
the final report's § 5 gives § 505d(2) `verified (text)` but the *verdict*
`high, not certain`.

## D-012 (2026-11-24, lead) — The absence of direct competitors is evidence against the concept

Decision: `COMPETITOR_DATABASE.md` § 3 treats the empty market as evidence
that the product is either unlawful/unenforceable or uneconomic, not as
first-mover advantage. Reason: the combination is a loan plus a brokerage
account, both decades old, and a WpIG add-on permission exists for it; the
absence is explained by the same three statutes the programme verified.

## D-013 (2026-11-24, lead) — Scope closed: no further modules until V-21/V-18/V-09 are run

Decision: the research programme is complete at the level of argument; the
remaining work is verification, not research (V-18, V-19, V-21, V-23, V-25,
V-26). Reason: adding modules now would restate conclusions whose decisive
inputs are unverified, which is the failure mode D-002 forbids. Consequence:
`MASTER_INDEX.md` marks the programme `argument complete, verification open`.

## D-014 (2026-11-24, lead) — Correction: the comparison rate was wrong, and the direction of the caveat was wrong too

The earlier drafts used the German house-purchase rate (4.09 %) as the
comparison for an unsecured consumer loan and called the result "conservative
for the lender". That was wrong twice: the correct peer is the ECB MIR
**consumption** series (8.64 %, item `A2B`), and a lower comparison rate
makes the concept look *worse*, not better — so the old caveat was also
backwards. Corrected: ceilings 17.3 % (unsecured, 2×) and 10.6 % (with
collateral); the corridor is still empty — **0 of 36**, smallest gap +4.96 pp,
break-even LGD ≈ 21 %. Consequence: R4 § 1.1–2, R1, R18, R19, R31, the risk
register, the evidence register and the final report were all re-stated. The
conclusion survives the correction; the margin is thinner and now stated
honestly.

## D-015 (2026-11-24, lead) — The 2× usury rule now has a citation, and it is a soft ceiling

BGH 13.03.1990, XI ZR 252/89 (E-29) gives the rule in the Court's own words
(„rund doppelt so hoch wie der Marktzins") and shows 2× to be a **Richtwert**;
an excess below ~90 % is regularly *not* usurious. Practical ceiling ≈ 1.9 × 8.64 %
≈ 16.4 %, against 32.5 % needed at LGD 45 %. Consequence: V-05 is narrowed to
two questions (is there purpose-specific case law; is the 12-point alternative
from LG Erfurt a real line), and the programme may now cite the Court rather
than a practice summary.

## D-016 (2026-11-24, lead) — V-21 attempted, record thin, objection stands

The first V-21 pass (child thread, E-30) found 40 decisions citing § 505d, one
with it as its subject, none on speculative-purpose credit; the § 505d(2) text
is unchanged by the 20.11.2026 amendment. Decision: report the record as
**thin**, not as absent and not as supportive — the red team's objection is
unanswered, and the final report's verdict remains *high, not certain*.
Consequence: V-21 stays the first-ranked verification task (a full-text
BGH/OLG search for „505d" + „Spekulation"/„Wertpapier"), and the residual
uncertainty is named in `FINAL_FEASIBILITY_REPORT.md` § 5 and § 7.

## D-017 (2026-11-24, lead) — The enforcement mechanism does not exist for a third party (V-18 verified)

Three German broker documents were read in full (Scalable Capital, comdirect,
IG Europe). Each one withholds a third-party close-out right, and two exclude
it expressly (assignment/pledge of non-money claims; comdirect excludes *all*
account claims). Since a pledge cannot be created where assignment is excluded
(BGB §§ 1274(2), 399, E-33), the platform cannot acquire a realisation right
over a customer's depot. The only working realisation right found belongs to
Scalable **as lender** — the broker itself — and it must threaten realisation
a month ahead (E-33). Decision: R3 § 6 changes from research plan to finding;
RISK-03 is upgraded to `verified, third-party route blocked`; a new RISK-20
(`captive only`) records that the product exists commercially as a bank
product, which also strengthens the substitution argument in R1 § 3.
Consequence: the close-out safety claim is dead independently of the law, and
for the founder, being the broker (a bank) is the only route — i.e. RISK-08,
not a mitigation.

## D-018 (2026-11-24, lead) — Re-verification policy after the child reports

Decision: any child-produced verdict is accepted into the registers only after
(a) the quoted clause is present in the child's file, (b) the URL and access
date are present, and (c) the claim is restated in the parent's own words with
a confidence. Two child files now meet this bar (`V-21-...md`,
`V-18-broker-pledge.md`) and both were used to change a finding — not merely
filed.

## D-019 (2026-11-24, lead) — Programme closed for this pass

The argument, the verification that could be done from publicly available
texts, and the registers are complete. What remains is *not* research but
procurement: law-firm opinions (Q1/Q2), a lender term sheet (Q3), broker terms
beyond the three read (V-18 residual) and measured market data (V-03/V-04).
`MASTER_INDEX.md` § 5 carries the status of every module.

## D-020 (2026-11-24, lead) — Cohort credit model adopted (R12)

`analysis/credit_model.py` replaces the single-period identity with a monthly
cohort: 25 funded scenarios, 0 non-negative; max loss-covering LGD 8.44 % gross /
4.51 % funded at the 17.28 % price; €100m back-solve needs 9 185–15 308 loans
per year at 3–5× revenue and still yields −€47m to −€66m at the PD 89 % proxy.
The `price_corridor.py` identity is the **upper bound** (more generous); the
two are reconciled in R4 § 2.

## D-021 (2026-11-24, lead) — Competitor prices strengthen the verdict

Portfolio-secured credit is already sold by banks and brokers: Scalable
3.75/4.75 %, comdirect 6.55 % (6.71 % eff.), Consorsbank 7.55 % (7.77 % eff.)
(E-37–E-39). The comparable-product ceiling is therefore 7.5–15.1 %, against
an 18.5–47.4 % requirement (C-09) — the corridor is empty on the *identical*
product too. The lending capacity the concept wants to add is not missing from
the market; it is priced at a fraction of what the concept needs.

## D-022 (2026-11-24, lead) — Model routing corrected; my own error

The owner's designations resolve as `openai/gpt-6-luna`,
`openai/gpt-6.2-sol` and `claude-code-account-*/claude-sonnet-5.5`. A probe
failed only because I passed "gpt 6 luna max" (spaces and a suffix); both
`gpt-6-luna` and `gpt-6.2-sol` start fine. Lesson recorded: keep the exact
ids from the error text, never normalise them.

## D-023 (2026-11-24, lead) — D-019 was premature, and the brief is not closed

D-019 declared the programme complete. That was true of the *argument* and false
of the *directive*: the master directive asks for 14 disciplines, international
comparison, a quantified credit model, competitor and partner databases, a
valuation, and a per-phase deliverable set. Modules R7b, R8, R12, R15–R17,
R21–R26, R29 and BUILD_SPEC's compliance architecture are now being filled in
(this pass: R12 and R7b). A module is not complete because its conclusion is
sound; it is complete when its evidence and its build are.

## D-029 (2026-11-24, lead) — The US answer: a 50 % loan-to-value, not an actor restriction

R37 found that Regulation U does not reserve purpose credit to banks: an LLC may
lend against margin stock up to **50 % of its value** (12 CFR 221.3(a)(1),
221.7(a)); FR G-1 registration applies above the thresholds, and CSO
registration is not a lender licence (TX Fin. Code 393.001(3)). What the LLC
cannot do is exceed the LTV or escape the state usury and CSO rules, and the
carrying broker's Reg T 50 % initial / FINRA 4210 25 % maintenance still
governs the position. So the US answer is a **size cap, not an actor ban** — and
the clean route is the carrying broker's own margin credit with the platform paid a
fixed software fee, which replaces the default-triggered close-out and the
origination commission. (E-46, R37 § 5)

## D-031 (2026-11-24, lead) — The jurisdiction answer: a licensed margin account, everywhere

Three jurisdiction answers now agree with the German one. R36 (EU) found no member
state where the brief's structure — third-party loan, platform-controlled close-out,
surviving residual debt — is lawful for retail. What is lawful is an **own-money
margin account run by a licensed firm**: a MiFID investment firm or credit
institution extending credit it is involved in (CCD2 Art 2(2)(e)), passported only
with the service (MiFID Art 34(1)), at EUR 150k–750k initial capital (IFD Art
9) — and retail CFD forms are permanently capped (AFM margins 3.33/5/10 %; NL cap
12 %, FR 8.56 % above EUR 6 000).

R37 (US) found the same: an LLC may lend, but only to 50 % of the stock's value,
with arranging on the same terms — i.e. exactly the broker's margin account.
R38 (offshore) found only *dealing* licences: Seychelles US$100k paid-up capital
with possible exclusion of client assets; St Vincent licenses no forex at all and
tells companies to licence where their clients are. And the Stake reference is a
licensed onshore intermediary (AFSL 548196) with outsourced custody
(DriveWealth), refusing non-residents — not an offshore structure.

**So the answer to "which jurisdiction" is: none of them changes the product; all
of them name the same institution.** The product can only be a licensed margin
account, an own-money broker position, provided by a regulated firm, with the
broker's own close-out. Every route that pretends to be a consumer loan is either
unlicensed (Germany), capped below the lawful price (EU), a dealing licence that
cannot take the customer (offshore), or priced so that it loses money (R39). That
is not a legal opinion; it is what the texts say, and it is the strongest
argument in the dossier for the pivot the strategy already accepted.
## D-030 (2026-11-24, lead) — Offshore: a licence, not the customer

R38 verified that Stake is **not** an offshore structure: the licensee is
Stakeshop AFSL Pty Ltd (AFSL 548196), custody is outsourced to DriveWealth
LLC (a US broker-dealer), client money is on trust at NAB — and Stake refuses
non-Australian residents (E-49). The offshore licences that appear in the CFD
industry are *dealing* licences: Seychelles requires US$100k paid-up capital
and may condition holding client assets; St Vincent does not license forex at
all and tells its registered companies to licence where their clients live
(E-50).

Consequence: the "Stake way" the owner pointed to is the licensed
intermediary plus outsourced licensed infrastructure (R2/R16), not an offshore
workaround. An offshore entity can own the software and even the broker for
non-EU residents; it cannot take a German customer without the § 32 KWG
permission, because the statute attaches to the customer's location. The
offshore question is therefore answered by the same pivot: the customer must
be served by a licensed party, and the only firm that can be that party at a
price that works is the broker.
## D-028 (2026-11-24, lead) — The data ban and the conduct ban, both verified

R24 found the data limit in the statute: § 505b(2) S.2 forbids special-category
data (GDPR Art. 9(1)) for a general consumer loan, § 505b(3) S.1 forbids
social-network data, and **consent does not cure either** (E-44). The
trading-literacy score can only be an additional factor; it cannot replace the
income/expense test.

R25/R26 found the stronger point: WpHG § 63(1) (honest, professional,
best-interest) read with § 505a(1) S.2 (loan only if performance is likely)
means the R6 demand population — the customer who needs the loan because the
position is otherwise unfundable — is the population the rules **forbid**
serving (E-45, C-13). That is the demand finding, now stated by the rules
themselves rather than inferred from loss data.

Also corrected upstream: § 505a(4) does not exist (documentation duty is
§ 505b(4)); the Textform rule is § 655b(1), § 655b(2) is the nullity rule;
conduct rules for investment firms sit in WpHG §§ 63, 70, not in the WpIG
provisions we had cited.
## D-027 (2026-11-24, lead) — The architecture keeps control with the broker/ledger, and DORA has deadlines

R21–R23 settled the build direction: the platform is read-only on the brokerage side,
prices and collateral stay with the broker, debt with the lender. Giving the platform
authority to close positions is the build-stopper (V-18 § 5), and it is now
excluded from the architecture rather than "handled by contract".

DORA: Delegated Regulation (EU) 2025/301, Art. 5 (verified, EUR-Lex) — initial
notification within 4 hours of major classification and no later than 24 hours after
awareness; intermediate report within 72 hours; final within one month. Cited in
R23 § 6.

`BUILD_SPEC` [BUILD] — the initial-build contract — is closed when R21–R26 exist;
the evidence for it is the completed module set, not a promise. Record citation
corrected: the documentation duty is BGB § 505b(4), not § 505a(4) (which does not
exist — § 505a ends at (3)).
## D-026 (2026-11-24, lead) — The claim finding is narrowed, and the bar is German

The second red-team pass attacked the § 505d(2) reading, and the statute text
backs the attack: it bars „Ansprüche wegen Pflichtverletzung" — default
interest, damages, default costs — **not the principal claim**. Finding 2 now
says the claim is *impaired*, not annihilated. It also found that the price
corridor's identity is a *p = 1* stress bound, so the operative test is the
break-even default rate (R19: ≈ 37 % at the ceiling); the verdict is
unchanged. FINAL § 1–3 corrected.

R7b then produced the international answer: the UK has **no** equivalent of
§ 505d(2) (a CONC breach gives damages, not a bar — E-42), and NL has an
affordability duty (Wft 4:34, 2006 text — E-43). The German bar is therefore
a German peculiarity: a UK/NL lender structure can escape *that* finding, not
the price problem, which is arithmetic rather than statutory. The German
tracker product is the worst place to build this.
## D-025 (2026-11-24, lead) — Our own licence-free route was wrong (§ 34k GewO)

R2's M1 row said a paid loan broker needs no GewO permit, inferring that from
§ 34c(1) No 2 being repealed. The statute says otherwise: „Wer gewerbsmäßig
gegen eine Vergütung … den Abschluss von Allgemein-Verbraucherdarlehensverträgen
nach § 491 Absatz 2 des Bürgerlichen Gesetzbuchs … vermitteln … will
(Darlehensvermittler), bedarf … der Erlaubnis der zuständigen Behörde", and
§ 34k(3) No 3 adds an IHK `Sachkunde` exam (E-41, fetched). Consequence:
**the cheapest lawful route is not "be a broker" but "sell software"** (M0). Any
paid brokerage of the consumer loan needs the § 34k permit — cheap, but not
free, and gated by a personal exam. R2, R8, R15 and R16 are corrected; C-11
records it.

Still unverified: § 34k(4) exemptions (text not read) and whether a lender-paid
intermediary falls inside § 655b/§ 655c.

## D-024 (2026-11-24, lead) — Model ids matter less than the checks

The owner's complaint was right on the process and on the depth, not only on the
model names. Any model may be used only for work that is then *checked*: the
dossier's claims are checked by fetches, re-derivations and child reviews; the
next pass adds the international, quantitative and compliance modules that the
brief demanded and the dossier skipped.

## D-032 (2026-11-24, lead) — Verification pass after the owner's completeness challenge

The owner asked whether the brief is met "to the fullest extent". The audit
(`COMPLIANCE_AUDIT.md`) answered honestly: substantially, with seven gaps. This
decision records what the follow-up pass closed and what it could not.

**What the pass produced — and what review then corrected.**
- V-11: WpHG § 70 read in full (E-52). A per-trade fee is a `Zuwendung` under
  § 70(1) and is allowed only with a quality proof (burden on the firm) and
  full disclosure; § 70(6) s. 3 forbids making an advantage to another
  investment firm depend on execution-payment volume, and § 70(7) exempts fees
  necessary to enable the service. The earlier statement that § 70 bans a
  volume-linked payment as such was wrong, and the row is **partial**: BaFin
  practice on § 70 and § 70(6) is not fetched.
- V-02: the margin page warns “Losses may exceed the value of your original
  investment”, which is consistent with full recourse, and NBP is the
  CFD-specific retail measure (E-19). The loan and pledge contract was not
  read, so the row is **partial**, not closed. (E-55)
- V-25: broker margin is priced: IBKR EUR 3.988 % to EUR 90k (the table read
  3.999 % hours earlier — it moves with the benchmark), comdirect 6.55 %,
  Consors 7.55 % — a quarter to a third of the 24–31 % the concept needs.
  (E-55, E-38, E-39)

**Narrowed, still open.** V-01: WpHG § 15 applies MiFIR Art 42, but the
German Allgemeinverfügung itself was not located — the BaFin paths tried
returned 404. (E-53)

**New.** The Swiss row: FINMA banking, securities-firm and FinTech licences
fetched (E-54); the cantonal consumer-credit regime and the statutory deposit
thresholds were not.

**Could not close.** BaFin's practice pages, the German margin price list of
Saxo, EUR-Lex's consolidated CRR (empty response), the Fedlex text (needs
JavaScript) and DFSA/MAS pages (403/404). Those remain `not researched`, not
guessed.

**Effect on the verdict.** None. It strengthens finding 2: the creditworthy
customer already borrows at ≈4 %, so the population the concept needs — those
who cannot fund a position at the broker's own rate — is the population the
statute excludes. `FINAL_FEASIBILITY_REPORT.md` § 10 and the matrix § 1 say so.

## D-033 (2026-11-24, lead) — Phase 3: the mechanism runs, and the pool decides its sign

`prototype/credit_sim.py` implements the brief's phase-3 prototype: the
affordability gate, a 5:1 position at 55 % annual volatility with the broker's
50 %-equity close-out, default with full recourse, and the lender's per-loan
economics. Decisions taken and why:

- **Default is the only source of loss.** A broker close-out alone is not a
  default; the loan continues. The first version booked a loss on every
  close-out and produced an impossible mean residual (€41k on a €15k loan); the
  test suite now fixes the invariant that residual stays within twice the loan.
- **Both pools are run.** The 20 % assumption shows the mechanism working; the
  dossier's 82 % proxy (E-27) shows the sign inverting (−€1.9k/loan at 8.64 %,
  −€0.9k at 17.28 %). The crossing sits between 30 % and 70 % default, and the
  test suite fails if it moves outside that band.
- **The gate is not a risk model.** Realised default tracked the pool (21 % from
  20 %, 83 % from 82 %): § 505a-style affordability filters income and
  knowledge, not creditworthiness. That is the quantitative form of finding 2.

Nine tests pass (`python -m unittest discover -s prototype -p "test_*.py"`).
The prototype does not change the verdict; it makes § 2 inspectable as a running
mechanism. `FINAL_FEASIBILITY_REPORT.md` § 11 and `COMPLIANCE_AUDIT.md` § 3
reference it.

## D-034 (2026-11-24, owner) — Research-only scope: no partner commitments, no legal opinion

The owner narrowed phase 3-4: "no partner commitments or legal opinion yet,
this is purely research." Consequences recorded across the files:

- `COMPLIANCE_AUDIT.md` § 2: § 15 and § 16 are **met for research**; commercial
  validation is deferred and not counted as a gap. § 3 now counts five research
  gaps, and the two deferred items are named as deferred, not missing.
- The commercial question ("would a lender or broker sign?") stays open in the
  report and is not answered by research. The legal question ("may a broker
  close a third party's position?") is research and is answered negatively on
  the documents read (E-31, E-32, C-08).
- What remains is research work this desk can run alone (the verification
  backlog, SG/UAE, the national NCA instruments) plus two items that need paid
  or non-public access (court databases, BaFin practice, SCHUFA pricing) and a
  founder decision on which 3-5 distributors to target for V-08.

## D-035 (2026-11-25, lead) — Audit round on the phase-3 edit set: ten findings, ten fixes

An independent reviewer (gpt-6.2-sol) audited the six files edited in the phase-3
statute pass and returned ten material discrepancies. All ten are fixed here, and
each fix names the source that moves it.

1. **WpIG § 2(3) Nr. 2 was misquoted.** The quote belongs to Nr. 4
   (Devisengeschäfte); Nr. 2 reads „für die Durchführung von
   Wertpapierdienstleistungen, sofern das Unternehmen, das die Kredite oder
   Darlehen gewährt, an diesen Geschäften beteiligt ist" (R43 § 3). Corrected in
   FINAL § 12.3, R46 V-15, register V-15 and OPEN Q1.
2. **§ 497a was reported as a mandatory referral plus forbearance.** (1) is the
   referral, (2) applies „sofern angebracht", (4) excuses repeat offers outside
   justified cases, and all of it precedes a Zwangsvollstreckungsverfahren — not
   the acceleration notice. Rewritten in FINAL § 12.1, R46 V-17, register V-17,
   matrix row and OPEN Q2.
3. **§ 502(3) was reported as a share of the outstanding balance.** The statute
   says „1 Prozent des vorzeitig zurückgezahlten Betrags" (prepaid amount).
   Corrected in FINAL § 12.2, R46 V-22, register V-22, matrix row and OPEN Q13.
4. **The inducement text was overstated.** E-52 puts the volume-link ban on
   advantages to **another EU investment firm**; there is no blanket ban on
   volume-linked payments. Corrected in R46 V-11, register V-11, matrix row and
   OPEN Q9. The IFR Art 13(1) fixed-overhead quote is now German and carries
   „mindestens" (R43 § 4).
5. **The § 25b(3) Satz 4 process agent was stated unconditionally.** It applies
   only to a **material** outsourcing whose provider sits in a third country.
   Corrected in FINAL § 12.4, R46 V-14, register V-14, matrix row and OPEN Q16.
6. **The verification counts were wrong.** The register has 26 V-rows; classified
   by their own text they are **9 closed, 11 partial (V-21 attempted on one
   off-point decision), 6 without a source-based answer**, and the V-08 and V-23
   summaries were mislabelled (V-08 is the IBKR distributor page, V-23 the
   Bundesbank A2B series). Corrected in the register and OPEN_QUESTIONS.
7. **The matrix close-out column read as broker-only.** R41 leaves the third-party
   close-out Unverified; the corrected cell says so.
8. **FINAL § 12 called the broker rate a funding cost and 8.64 % “statutory”.**
   Both are wrong: 3.988 % is the borrower price, and 8.64 % is the Bundesbank
   MFI new-business consumer-credit rate (E-25), not a statutory rate.
9. **OPEN rows cited the wrong register ids** (E-33 for a pledge exclusion that
   E-31/E-32 establish; V-08 for E-61; missing E-46/E-51/E-61). Fixed.
10. **H04 treated V-12 as settled; H15 called Reg U a blanket LTV cap; H16's 10 %
    was presented as if calibrated.** All three now say what the source says: V-12
    open, Reg U caps purpose credit secured by margin stock at 50 % of its value,
    and the 10 % is a subjective estimate with no design sample.

Also fixed in this round: the duplicate E-54 row (two Swiss entries, one id), the
executive-summary claim that every dying path dies at the seed gate (the model
kills on cash exhaustion at a median month 21), and the § 497a/§ 502 cross-references
in OPEN_QUESTIONS.md's phase-2 table, which is now marked superseded.
Regenerate: python analysis/longevity_mc.py prints base 17 %, median death 21.

## D-036 (2026-11-25, lead) — The German CFD order is found, and it closes the deficit door

The BaFin Allgemeinverfügung of 23.07.2019 (GZ VBS 7-Wp 5427-2018/0057) was
located and read in full (f_190801_allgvfg_Differenzgeschaefte.html, HTTP 200),
which closes V-01 and changes one argument:

- **It is permanent and it replaced the 2017 order.** Tenor 3 makes it effective
  when ESMA Decision (EU) 2019/679 expired (1 August 2019), the Tenor has no
  sunset, and ESMA's February 2026 statement calls the national measures
  "permanent". The 2017 order the earlier drafts cited (GZ VBS 7-Wp
  5427-2016/0017) is superseded.
- **German retail CFDs now carry negative balance protection by order.** Tenor 2(c)
  requires „unabdingbarem Negativsaldoschutz" for retail clients, together with
  3.33–50 % initial margin by underlying and account-level close-out below half
  the required margin (E-62). A deficit on those instruments cannot arise, so the
  harm the concept would finance is closed in the one market it would sell into.
- **But the Tenor covers CFDs only.** Its Tenor 1 names „Differenzgeschäfte"
  including rolling-spot FX and financial spread bets, sold to retail clients; a
  broker securities margin loan is not such an instrument. The concept therefore
  escapes the product-intervention perimeter and lands squarely under § 505a/§ 505d
  BGB — which is where the negative verdict already rests.

Also closed this round: V-24 narrowed by statute (E-64, E-65) — § 762(1) creates no
obligation from a Spiel/Wette and a paid stake is not recoverable on that ground;
WpHG § 99 withholds the defence only for financial forward/derivative claims with
a qualifying commercial counterparty; WpIG § 15(3)-(5) makes even Eigengeschäft
permission-dependent. No BaFin position and no German decision on equivalent terms
were found, so V-24 stays partial. Evidence register: E-62–E-65; tasks 10 closed,
11 partial, 5 open.

## D-037 (2026-11-25, lead) — Four contracts read, and the ceiling is a band

Three children closed or narrowed the contractual tasks; I re-read the decisive
pages myself where it mattered.

- **V-02 answered for the contracts read (E-66).** IBIE Customer Agreement
  (form 4750, 2 Nov 2026, 82 pages) § 4.A.vi: "Unless otherwise required by
  Applicable Law, the Client shall be liable and will promptly pay IBIE for any
  deficiencies in the Client's account that arise from such liquidation or remain
  after such liquidation." § 4.B.i pledges all client assets to IBIE, adds a
  general lien and a right of use, and the client agrees not to "create or agree to
  assign or transfer, any of the margin transferred to us". Consorsbank says the
  drawn amount "muss in jedem Fall vollständig zurückgezahlt werden"; comdirect's
  individual Wertpapierkredit agreement and Consorsbank's § 2(3) terms are
  login-only. So it is recourse by contract, not by statute.
- **V-19 closed (E-68).** § 1209 BGB ranks a pledge by "die Zeit der Bestellung";
  the route is contractually excluded, a pledge that never arises cannot be ranked,
  and § 1209 does not rank set-off at all.
- **V-13 closed (E-69).** The tied-agent exemption in WpIG § 3(2) covers only
  "die Anlagevermittlung, die Anlageberatung oder das Platzierungsgeschäft" — not
  the securities-credit add-on and not a loan referral.
- **V-26 narrowed (E-70).** The BaFin register rendered 660 institute records;
  IG Europe shows ancillary permissions without lending, Scalable Capital's lending
  permission ended 9 September 2025, and no retail-facing active holder was
  confirmed. Screening the 660 records is what remains.
- **The usury ceiling is a band, not a line (E-67, C-18).** The ECB publishes the
  same series as an APRC: 8.91 % for 2026-09 (provisional), 8.99 % 2026-08,
  8.53 % 2026-07. E-25's 8.64 % is the annualised agreed rate for the same
  month, so nothing moved. Against the APRC, 17.28 % is a 94 % excess — inside
  the 90–100 % band the BGH treats as not regularly usurious. Raising the ceiling
  to a literal double (17.82 %) buys 1.0 pp of LGD (20.8 % → 21.8 %) and 0.8 pp
  of break-even default rate (39.7 % → 40.5 %), so the empty corridor is not an
  artefact of the price point chosen. FINAL § 2 and R19 now say so with C-18.

Register: 70 evidence rows, 18 computed facts, 26 tasks — 12 closed, 11 partial,
3 without a source-based answer.

## D-038 (2026-11-25, lead) - Case law, the income test, and one index anomaly

Two more children reported; I re-checked each citation.

- **V-12 closed (E-71, E-72).** 505b(2) BGB requires "einschlaegige und genaue
  Informationen zu Einkommen, Ausgaben sowie anderen finanziellen und
  wirtschaftlichen Umstaenden"; (3) permits "Abfrage bei einer Datenbank, aber
  nicht aus sozialen Netzwerken" and demands verification. 505d(1)-(2) cost the
  rate and the breach claim where the check was defective; (3) lifts it only on
  intent or gross negligence by the borrower. A literacy score is at most a
  supplementary input; CCD2 Art 18 is the transposing directive (paragraph
  numbering unverified, the German text binds).
- **V-16 partly answered (E-73, E-74).** LG Muenchen I, 08.09.2023,
  35 O 12827/22, Rn 86 (claim dismissed): "Aus 764 BGB a.F. folgt kein
  Spielcharakter fuer die hier gegenstaendlichen Geschaefte"; "Den verbindlichen
  Finanztermingeschaeften kann ein moeglicher Spielcharakter gerade nicht
  entgegengehalten werden, 99 WpHG." A separate loan rests on 488(1) BGB. Open:
  no appellate judgment on a broker-linked post-loss loan.
- **Index anomaly flagged, not hidden.** dejure.org indexes the judgment as
  LG Muenchen I and the Open Legal Data wrapper as Muenchen II for the same file
  number; R47 cites the judgment with both labels rather than picking silently.

Register: 74 evidence rows, 18 computed facts, 26 tasks - 13 closed, 12 partial,
1 open (V-06). RISK-10 reduced from "possibly fatal" to low-medium.

## D-039 (2026-11-25, lead) - the last child, and the bar that swallows itself

R51 (IFR amounts, § 505d application) was the last item open. I verified the parts
that now carry the dossier.

- **V-10 closed (E-76).** WpIG 17(1) Nr. 1 c): "750 000 Euro" for a firm
  applying for the Wertpapierkreditgeschaeft; Nr. 2: "75 000 Euro" for a firm
  limited to Anlagevermittlung, Abschlussvermittlung, Finanzportfolioverwaltung,
  Anlageberatung or Platzierungsgeschaeft whose permission excludes holding client
  money or securities; Nr. 3: "150 000 Euro" otherwise. 15(2) requires an
  existing or simultaneous investment-services permission. So adding the loan
  moves a broker from 75k to 750k of capital - a 10x gate, not a licence line
  item.
- **V-22 closed for the loan (E-77, E-75, E-58).** 505d(1) Satz 3: "ein Anspruch
  auf eine Vorfälligkeitsentschädigung besteht nicht"; (1) Satz 1 Nr. 1-2 reduce
  the rate; (2) bars claims where the breach caused the loss; (3) lifts that on
  intent or gross negligence. The merits cases cut the other way: OLG Köln
  20.01.2022, 12 U 101/21, Rn. 31-34 - the borrower gave "keinerlei Angaben zu
  dem bestehenden Sparkassenkredit", so "greift zu seinen Lasten 505d Abs. 3 BGB
  ein", and the 16,333.05 EUR claim was upheld; Rn. 36-40 give the lender a
  discretion under Art 8(1) Directive 2008/48 and no SCHUFA duty (EuGH C-449/13).
  OLG Oldenburg 8 U 78/24 is the same pattern. **No reported merits judgment
  bars a lender, and the bar is only as strong as the borrower's honesty.**
- Honest residual: V-22's text is verified; its application to a product-inherent
  breach (no concealment) is not. That limitation is now in FINAL 12.2 and
  RISK-10 rather than an open verification task, because the missing item is a
  fact pattern, not a missing source.

Register: 76 evidence rows, 18 computed facts, 26 tasks - **15 closed, 10 partial,
1 open (V-06)**. Written through EVIDENCE_REGISTER, FINAL 12.2-12.3, R46, R47,
COMPLIANCE_AUDIT, MASTER_INDEX, D-037..D-039.
