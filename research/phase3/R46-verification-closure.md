# R46 — Verification closure sweep (phase 3, 2026-11-25)

Purpose: close or narrow every verification task that phase 3 touched, with the
statute text quoted from the primary source and one named check for what stays
open. Nothing here is legal advice.

| Task | Status after R41–R45 | What is now quoted | What still needs a source |
|---|---|---|---|
| V-01 | **closed** (2026-11-25) | the 2019 Allgemeinverfügung was found and read in full (GZ VBS 7-Wp 5427-2018/0057): Tenor 1 bans CFDs, rolling-spot FX and spread bets to retail clients; Tenor 2 sets 3.33–50 % initial margin, account-level close-out below half the margin, and mandatory negative balance protection; no sunset — E-62, E-63, R50 | written BaFin confirmation that the Tenor was not amended, suspended or revoked before 2026 |
| V-02 | open | ESMA NBP is CFD-specific and "on a per account basis" (E-56); the broker clauses (IBKR, comdirect, Consors) were unreachable | one broker's margin-agreement recourse clause |
| V-05 | partly | BGH XI ZR 252/89: disproportion "erst dann, wenn der Vertragszins rund doppelt so hoch ist wie der Marktzins"; extension to margin loans unverified (E-59) | current BGH line on securities-backed credit |
| V-07 / V-08 | partly, with proxies | EBA Risk Dashboard Q4 2025: EU/EEA NPL 1.8 %, Cost of Risk 0.48 %, DE households 1.7 %; IBKR EUR margin 3.988 % to 90k, 3.488 % to 900k, floor 0.75 % (E-60) | a consumer-credit-specific cost-of-risk series; whether IBKR's loan is purpose-restricted |
| V-09 | **closed** | KWG § 33(1) No 1 c) €750 000 (own-account FDLI), No 1 d) "mindestens 5 Millionen Euro" (CRR institution); CRR Art 12 deleted, the €5m is Directive 2013/36/EU Art 12(1) | — |
| V-10 | partly | IFR Art 13(1) fixed-overhead requirement "mindestens ein Viertel der fixen Gemeinkosten des Vorjahres" (E-59) | the €750k in Directive (EU) 2019/2034 Art 9; IFR Art 15(2) coefficients |
| V-11 | partly | WpHG § 70(1): a per-trade fee "nur dann" with a quality proof and disclosure; § 70(6) sentence 3 forbids making an advantage to **another EU investment firm** depend on the volume of execution payments (E-52) | BaFin Merkblatt on § 70 |
| V-12 | **closed (2026-11-25)** | § 505b(2) and (3) BGB: the check rests on “einschlägige und genaue Informationen zu Einkommen, Ausgaben sowie anderen finanziellen und wirtschaftlichen Umständen”, from internal or external sources, including databases but not social networks, and must be verified against “unabhängig nachprüfbare Unterlagen” — no substitution permitted; § 505d(1)–(2) prices the breach, § 505d(3) lifts it only on intent or gross negligence | whether BaFin guidance lets a score be a supplementary input — no such guidance read |
| V-13 | not answered | WpIG §§ 2(3)/(4) contain no tied-agent concept (E-59) | WpIG § 3 and the WpHG definition |
| V-14 | **closed for the statute** | § 25b(1) Satz 4 Auslagerungsregister; (2) management responsibility stays; (3) Satz 3 written agreement with instruction and cancellation rights; (3) Satz 4 domestic service-of-documents agent only for a **material** outsourcing to a third-country provider; (4a) direct BaFin action against the provider (E-59) | DORA Arts 28–30 text |
| V-15 | **closed** | WpIG § 2(3) No 2: the securities-loan add-on exists only where the loan is granted "für die Durchführung von Wertpapierdienstleistungen", in which the firm takes part; § 2(4) has no loan item (E-59, R43 § 3) | — |
| V-17 | **closed** | § 497a(1) referral to debt-counselling services; (2) the lender must, "sofern angebracht", exercise "angemessene Nachsicht" before initiating a Zwangsvollstreckungsverfahren; (4) no repeat duty outside justified cases (E-58, R45 § 2) | — |
| V-22 | **closed for the loan** | § 502(3) caps the Vorfälligkeitsentschädigung at 1 % of the **prepaid amount** (0.5 % if 12 months or fewer remain) and at the interest due to the agreed end (E-58); § 505d(1) Satz 3 gives “ein Anspruch auf eine Vorfälligkeitsentschädigung besteht nicht” where the check was defective (E-77); OLG Köln 12 U 101/21, Rn. 31–34 applied § 505d(3) against a borrower who disclosed nothing and upheld the claim (E-75) | whether an appellate court bars a lender for a product-inherent breach with no concealment — a fact pattern, not a missing source |
| V-26 | **closed in part, verified** | BaFin register rendered HTTP 200 with 660 institute records; IG Europe shows ancillary permissions without lending, Scalable’s lending permission ended 9 September 2025 (E-70) | screen the 660 records for an active § 2(3) Nr. 2 holder and a live loan offer |

## What this changes in the report

1. **Capital sentence corrected.** The phase-2 executive summary said
   "€150k–750k of initial capital". KWG § 33(1) gives €750 000 for a
   Finanzdienstleistungsinstitut dealing on own account and €5 million for a
   CRR-Kreditinstitut. Both sentences in the report and the EU matrix row now
   read that.
2. **The German enforcement path gains a preliminary step, not a licence.**
   § 497a(1) requires a referral to debt-counselling services and (2) an
   „angemessene Nachsicht“ before a Zwangsvollstreckungsverfahren — and only
   „sofern angebracht“. R3's acceleration timeline is therefore conditional on
   that step, not automatic.
3. **The Vorfälligkeitsentschädigung is capped, not free.** § 502(3) caps it
   at 1 %/0.5 % of the **prepaid amount**; the report's "early repayment" matrix
   row now says so. § 502(2) Nr. 2 and § 505d(1) Satz 3 also zero it where the
   disclosures or the creditworthiness check failed.
4. **The WpIG add-on is not a standalone lending permission.** § 2(3) No 2 ties
   it to an underlying securities service „für die Durchführung“ of which the firm
   takes part, which confirms the report's "add-on only" line.
5. **A material third-country outsourcing needs a process agent; that is not a
   general lender condition.** § 25b(3) Satz 4 applies only to a **material**
   outsourcing whose provider sits outside the EU; (1) Satz 4 is the register,
   (2) the board's responsibility, (4a) direct BaFin action.
6. **Two jurisdictions do have a lender licence — neither proves access to
   German retail.** Singapore's SFA Second Schedule lists "product financing"
   and ADGM's FSMR lists "Providing Credit", unlike the offshore dealing
   licences in E-50. Nothing read gives either permission to serve German
   consumers, and the CMS capital, moneylender interest cap and DFSA
   categories are unread (E-61, R41).
