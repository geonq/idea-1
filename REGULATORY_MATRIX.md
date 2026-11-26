# REGULATORY MATRIX

Owner: module S2 (executed by lead, `DECISION_LOG.md` D-004). One row per
jurisdiction, one column per dimension. Germany is populated from fetched
primary sources; the phase-2 rows are populated from the verified modules R36
(EU), R37 (US) and R38 (offshore). An empty or `unverified` cell is a research
task, not a judgement about that country.

Confidence: DE = verified text (see `EVIDENCE_REGISTER.md` § A). Phase-2 rows =
the confidence in R36–R38. Nothing is populated from memory.

---

## 1. Germany (launch jurisdiction) — verified skeleton

| Dimension | Finding | Evidence |
|---|---|---|
| Consumer lending permission | `Kreditgeschäft` is a Bankgeschäft; KWG § 32(1) permission required | E-01 |
| Securities-credit activity | `Wertpapiernebendienstleistung` under WpIG § 2(3) No 2; requires a WpIG § 15 permission *and* at least one investment-service permission | E-05, E-06 |
| Brokerage introduction for payment | `Anlagevermittlung`, WpIG § 2(2) No 3 (KWG § 1(1a) No 1 if not a Wertpapierinstitut) | E-03, E-22 |
| Discretionary closure of client positions | `Finanzportfolioverwaltung`, WpIG § 2(2) No 9 ("mit Entscheidungsspielraum") | E-04 |
| Initial capital | € 750k (securities credit); € 75k (broker/advice/PM without client money); € 150k other; bank capital per CRR for the lending entity | E-08 |
| Combination of permissions | WpIG and KWG permissions cannot be held by the same entity; WpIG takes precedence below €30bn | E-07, E-02 |
| Loan brokerage permit | none required — GewO § 34c(1) No 2 `weggefallen`; § 34f does not cover shares/CFDs/futures | E-09, E-10 |
| Loan-broker duties | information duties as a lender, text form, voidness on non-compliance, fee only after disbursement and after the revocation window | E-12 |
| Creditworthiness | thorough assessment on income and expenses, in the consumer's interest, to prevent over-indebtedness; credit only if performance likely (§ 505a; CCD2 Art. 18) | E-13 |
| Sanction for a defective assessment | interest cut to Pfandbrief/market benchmark, anytime termination without compensation, **no claim for breach where a proper assessment would have prevented the loan** | E-14 |
| Acceleration on default | 2 successive missed instalments + 10%/5% of nominal + 2-week notice with declaration; settlement conversation and § 497a forbearance to be offered | E-15 |
| AGB control | unfair-disadvantage control strikes terms departing from essential statutory principles or restricting essential rights | E-16 |
| Early repayment | compensation capped at 1 % / 0.5 % **of the prepaid amount** (BGB § 502(3)); § 497a(1) requires a referral to debt counselling and (2), „sofern angebracht“, an „angemessene Nachsicht“ before a Zwangsvollstreckungsverfahren | E-58, E-17 |
| Retail margin availability | broker Wertpapierkredit is available and priced: IBKR EUR 3.988 % to EUR 90k (benchmark + 1.5 %, moves daily), comdirect 6.55 %, Consorsbank 7.55 % — far under the concept's required 24–31 % | E-55, E-38, E-39 |
| Gambling debt | no obligation arises from game or wager; extends to an acknowledgement | E-18 (open question V-16) |
| Retail leverage / close-out | Standardised close-out at 50% of initial margin and mandatory negative balance protection; the German power is WpHG § 15 (MiFIR Art 42) and the **operative BaFin Allgemeinverfügung of 23.07.2019 was located and read in full** (3.33–50 % initial margin, account-level 50 % close-out, „unabdingbarer Negativsaldoschutz“, permanent since 1 Aug 2019) | E-19, E-53, E-62, E-63; V-01 |
| Consumer credit regime boundary | full-recourse loans are in the consumer-credit regime; loans whose liability is limited to a pledged thing are **outside** it | E-11 |
| Inducements | WpHG § 70: a per-trade fee is a Zuwendung; § 70(1) allows it only if designed to improve quality (proof on the firm) and disclosed pre-trade, in exact amount afterwards, annually; § 70(6) s. 3 forbids making an advantage to another investment firm depend on execution-payment volume. The statute does not ban a volume link as such | E-52; V-11 |

## 2. Other jurisdictions — phase-1 blank, phase-2 populated

The 13 rows below were `not researched` after phase 1. The phase-2 modules
(R36 EU, R37 US, R38 offshore) populated them from primary texts; the
`unverified` cells remain research tasks.

| Jurisdiction | Retail lender permission | Price cap (verified) | Leverage / CFD rule | Realisation via broker? | Confidence |
|---|---|---|---|---|---|
| **Netherlands** | Wft art. 2:60(1) AFM credit licence; banks exempt (2:61(1)(c)) — verified 2006 text, R7b | **12 %** (4 % + 8 points, from 1 Jan 2026) — Rijksoverheid/VFN, R36 | AFM CFD decree 18 Apr 2019 Art 2: 3.33 % / 5 % / 10 % margins, permanent | Broker's own close-out only (V-18); a creditor-triggered close-out was not found | high (price); medium (2026 Wft text) |
| **France** | Credit institution or société de financement; investment firm (AMF) — not fetched | **8.56 %** all-in for loans > EUR 6 000; 23.60 % ≤ 3 000; 15.76 % 3 000–6 000; TEG includes fees — Banque de France Q4 2026, verified | AMF permanent CFD restriction; advertising ban unverified | Broker's own close-out only (V-18); a creditor-triggered close-out was not found | high (usury thresholds); low (lender perimeter) |
| **Ireland** | Credit institution (CBI); non-banks under the Consumer Credit Act 1995 — authorisation unverified | No mainstream cap found (only high-cost-credit 48 %); unverified | CBI notified a **permanent** CFD restriction per ESMA — verified opinion | Broker's own close-out only (V-18); a creditor-triggered close-out was not found | medium |
| **Malta** | Banking Act / Financial Institutions Act licence (MFSA); credit intermediaries need MFSA admission from 20 Nov 2026 | None found; e-Justice 8 % is a legal rate, not a cap — unverified | MFSA permanent restriction per ESMA — verified opinion | Broker's own close-out only (V-18); a creditor-triggered close-out was not found | medium |
| **Cyprus** | Credit institution (CBC); non-bank lender licence **unverified** | Charging above the CBC reference rate (11.62 % at 30 Jan 2026) is criminal usury; institutions exempt — partial | CySEC permanent restriction per ESMA; credit-institution carve-out to test — verified opinion | Broker's own close-out only (V-18); a creditor-triggered close-out was not found | medium |
| **Luxembourg** | CSSF; new consumer-credit law adopted 17 Nov 2026 transposing CCD2 (bill 8708) — partial | None found — unverified | CSSF permanent restriction per ESMA — verified opinion | Broker's own close-out only (V-18); a creditor-triggered close-out was not found | low |
| **Lithuania** | Consumer Credit Law XI-1253, new wording from 20 Nov 2026 (Bank of Lithuania page blocked) — partial | 40 % + 0.04 %/day presumptively unreasonable; total-cost test — partial | LB permanent restriction per ESMA — verified opinion | Broker's own close-out only (V-18); a creditor-triggered close-out was not found | medium |
| **Estonia** | Finantsinspektsioon licenses creditors and credit intermediaries — verified list | § 406² cap unverified (Riigi Teataja returned empty) | FSA permanent restriction per ESMA — verified opinion | Broker's own close-out only (V-18); a creditor-triggered close-out was not found | low |
| **United Kingdom** | FCA: no credit permission found for stake-style brokerage; the UK consumer-credit regime is separate — not fetched | Consumer Duty fair value — not quantified | No leverage rule read; FCA enforcement against firms using a UK licence as a badge (2026-09-25) — enforcement, not a leverage cap | Broker's own close-out only (V-18); a creditor-triggered close-out was not found | medium |
| **United States** | **Reg U does not reserve purpose credit to banks**: an LLC may lend up to 50 % of margin-stock value (12 CFR 221.3(a)(1), 221.7(a)); FR G-1 registration above thresholds; CSO registration is not a lender licence (TX Fin. Code 393.001(3)) | 50 % LTV; no federal price cap; state usury caps and CSO rules. The LTV limits size, not price | Reg T 50 % initial, FINRA 4210 25 % maintenance (LLC BD: Interactive Brokers LLC, CRD 36418) | Broker's own close-out only (V-18) | high |
| **Australia (Stake)** | **Stakeshop AFSL Pty Ltd, AFSL 548196**; AR 1241398; non-residents refused; UK business closed 15 Nov 2024 | No credit product (FSG lists dealing/arranging only) | ASIC product intervention on CFDs; the licence is dealing, not lending | DriveWealth LLC (SEC 8-69161) custody; the broker's margin | high (verified pages) |
| **Seychelles** | FSA Securities Dealer (US$100k paid-up capital; may condition holding client assets) — verified FSA guideline | Licence scope: dealing only; no lending class found — unverified | n/a (no CFD-specific text read) | Broker's own close-out only (V-18); a creditor-triggered close-out was not found | medium |
| **Vanuatu** | VFSC Financial Dealers Licence, classes A–D — adviser source, medium | No fixed share-capital figure in the Act read | n/a | Broker's own close-out only (V-18); a creditor-triggered close-out was not found | low |
| **St Vincent & Grenadines** | **No forex licence at all**; registered companies told to licence where clients are (FSA, 2 Feb 2026) — verified | n/a | n/a | Broker's own close-out only (V-18); a creditor-triggered close-out was not found | high |
| **Belize** | FSC Securities Industry Act 2021 registration (trading as principal/agent; custody) and FSCA lending activities — fees verified, capital not found | n/a | n/a | Broker's own close-out only (V-18); a creditor-triggered close-out was not found | medium |
| **Switzerland** | FINMA banking licence for own-account financing refinanced with banks; FinIA securities-firm licence for dealing/market-making/derivatives; FinTech licence for deposits up to CHF 100m; sandbox CHF 1m — E-54 | cantonal consumer-credit cap not fetched | FINMA/Swiss rules not fetched | Broker's own close-out only (V-18); a creditor-triggered close-out was not found | medium (FINMA page) |
| **Singapore** | **SFA Second Schedule lists “product financing” as a regulated activity (e), defined as “providing any credit facility, advance or loan to facilitate (directly or indirectly) … the purchase of specified products listed or to be listed on an organised market”, “whether or not the specified products are pledged as security”; a CMS licence is required (SFA s. 86(1)-(3), “such minimum financial and other requirements as the Authority may prescribe”). Moneylenders Act s. 3 presumes a lender unless “excluded”, which covers persons “regulated by the Authority under any other written law” — to the extent authorised to lend.** A lender licence therefore exists (R41). German-consumer access, CMS capital, fees and the moneylender interest cap (s. 36) are **unverified** | Moneylenders Act s. 36 not read — unverified | No retail leverage rule read | No third-party close-out right verified; the one finding (V-18) covers three German brokers only | medium (licence exists); low (serve German retail) |
| **UAE (ADGM / DIFC)** | **ADGM FSMR 2015 Sch 1 para 48: “Entering into a Credit Facility with a person in his capacity as a Borrower or potential Borrower is a specified kind of activity”** (Chapter 7 Credit; also para 50 “Arranging Credit”) — verified (R41). DFSA GEN categories **blocked (403)**; CBUAE blocked (403). Whether an ADGM licensee may lend to retail clients abroad sits in FSRA COBS, unread | none read — unverified | none read — unverified | Broker's own close-out only (V-18) | low (activity exists); German retail access unproven | — |

Instruction: never populate a cell from memory. The cells above quote the
phase-2 modules; anything marked `unverified` stays unverified in the final
report.

**Basis note (after phase-3 sourcing, 2026-11-25).** Cells marked “verified
opinion” rest on ESMA opinions and NCA notifications of national measures; the
German cell now rests on the instrument itself. The **BaFin
Allgemeinverfügung of 23.07.2019 (GZ VBS 7-Wp 5427-2018/0057) was read in
full** (E-62, R50): Tenor 1 bans marketing, distribution and sale of CFDs —
including rolling-spot FX and financial spread bets — to retail clients; Tenor 2
allows them only with initial margin of 3.33 % / 5 % / 10 % / 50 % / 20 % by
underlying, account-level close-out below half the required margin, and
„unabdingbarem Negativsaldoschutz“; it took effect 1 August 2019, replaced the
08.05.2017 order, and carries no sunset (ESMA in 2026 calls the national
measures permanent, E-63). Its perimeter is **CFDs only**, so a broker securities
margin loan is outside it. For the other states, what the ESMA record verifies
(E-56, E-57) is “30:1 for major currency pairs; 20:1 for
non-major currency pairs, gold and major indices; 10:1 for commodities other
than gold and non-major equity indices; 5:1 for individual equities and other
reference values; 2:1 for cryptocurrencies”, a margin close-out “at 50% of
minimum required margin” on a per-account basis, and negative balance
protection per account; and that BaFin and the AMF notified measures “the same as
ESMA's measures” effective 1 August 2019, while CySEC was two months late and
diverges on credit institutions, client residence and the risk-warning wording.
The **AMF decision, CySEC decree and AFM besluit themselves were not read**;
ESMA's register confirms NCAs adopted measures between March 2019 and April 2020.
R36 records that several
member states' measures were notified over *proposals*, that the current Dutch
Wft text (2026) could not be verified, and that the Lithuanian thresholds are
conjunctive. The “realisation” column now says only that the broker's own
close-out is in the contracts read (V-18); no jurisdiction was shown to let a
*creditor* close positions. R37 § 5: the US 50 % LTV limits size, not price.
R38: the UK enforcement action is not a leverage cap, Stake's margin terms were
not checked, and Seychelles/Vanuatu/SVG/Belize dealing licences are not lender
permissions (Belize separately licenses lending).

## 3. What the matrix decides

Two comparative conclusions survive all of the research:

1. **Germany's binding constraint is not the licence, it is § 505d(2) and § 307.**
   A € 750k WpIG licence is expensive but purchasable. A statutory bar on the
   claim in the default population is not purchasable anywhere. Relocating does
   not remove it unless the destination's consumer-credit law treats a defective
   affordability assessment as harmless — which is the definition of regulatory
   arbitrage the brief forbids (RISK-13).
2. **The only structurally cheaper jurisdiction is one that (a) has no
   full-recourse consumer-credit claim doctrine equivalent to § 505d and (b)
   permits lending against leveraged positions.** No such jurisdiction was found:
   the US permits the lending but caps it at 50 % LTV, the EU permits it only as
   the firm's own credit at € 150k–750k of capital with CFD leverage capped,
   and every offshore licence is a dealing licence. Where the claim doctrine is
   absent, the licence, the price cap or the CFD rule replaces it. So a
   "structurally cheaper jurisdiction" is not a destination, it is the margin
   account the concept was trying to escape (R40).

## 4. What is still open

- Switzerland: FINMA licence types were fetched (E-54); the cantonal consumer-credit regime (KKG) and any retail leverage measure were not.
- Singapore and the UAE: no page fetched.
- Deep dimensions for the 13 EU/EEA states (tax, capital, insurer, enforcement
  practice): only the price, licence and CFD lines above were verified.
- The national NCA instruments behind the ESMA opinions (CySEC, BaFin, AMF,
  AFM): the ESMA opinions and the measure terms are read (E-56, E-57), the
  national instruments were not found on the authority sites (404/403/410).
- V-01 (German CFD implementation instrument: terms verified by reference, text
  not located) and V-11 (WpHG § 70; statute analysed, BaFin practice not
  fetched) remain open or partial in `EVIDENCE_REGISTER.md` § C.
