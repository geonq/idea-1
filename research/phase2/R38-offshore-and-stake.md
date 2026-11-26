# R38 — Stake's real structure, and what an offshore licence can and cannot buy

Access date for every URL: **2026-11-24**. Confidence: `verified` = primary page fetched this session and the quoted text appears; `high` = primary, partly read; `medium` = adviser/aggregator page; `unverified` = not established, next step given.
Local anchors: § 15(7) WpIG / KWG § 32(1) split (E-07, `R2 §5`, FINAL_FEASIBILITY_REPORT § 4).

## 0. Conclusions

1. **Stake is not an offshore structure.** It is an Australian ASIC-licensed group (AFSL 548196) using a US broker-dealer (DriveWealth LLC) for US stocks. No offshore entity appears on any Stake legal page read. It is a *regulated-onshore-plus-outsourced-custody* model, i.e. the opposite of the "offshore" idea.
2. **Stake does not lend.** The FSG lists dealing/arranging, no credit. Its own T&Cs refuse non-residents: "We reserve the right not to open accounts for residents outside of Australia." So Stake is evidence for *cross-border distribution through licensed partners*, not for "customer location doesn't matter".
3. The offshore CFD-broker jurisdictions (Seychelles, Vanuatu) license **dealing**; none of the five gives right to solicit EU/UK/AU retail. SVG says it **does not license forex brokerage at all**.
4. Offshore does **not** solve: the German consumer-credit and § 32 KWG permission requirements, which attach to the *German customer's location*, not the lender's domicile (§ 32(1) KWG: "im Inland").

## A. Stake, verified

Not to be confused with stake.com / stake.eu / stake.us (online casino; separate business, search results mix them). Relevant brand: hellostake.com (stake.com.au redirects to `hellostake.com/au`).

### A1. Entity and licence stack

| Layer | Entity | Number | Source / confidence |
|---|---|---|---|
| Operating company (trading as Stake) | Stakeshop Pty Ltd | ACN 610 105 505; Authorised Rep No. 1241398 | FSG, verified |
| **AFS licensee** | **Stakeshop AFSL Pty Ltd** | **AFSL 548196**; ACN 653 777 336 | FSG, verified |
| Australian broker (ASX) | FinClear Execution Ltd | AFSL 246842 | FSG, verified |
| Clearing/CHESS | FinClear Services Pty Ltd | AFSL 338364 | FSG, verified |
| US broker-dealer / custodian | **DriveWealth LLC** | SEC 8-69161; FINRA CRD 165429 | FSG, verified |
| Payments / wallet | Airwallex Pty Ltd | AFSL 487221 | FSG, verified |
| Stake Super | Stake SMSF Pty Ltd | ACN 648 283 532 (no advice licence) | FSG, verified |
| Fund (Accumulate) | issued by K2 Asset Management Ltd | AFSL 244 393 | FSG, verified |

Verbatim licence line (FSG, `https://hellostake.com/au/legal/financial-services-guide`): "Stakeshop Pty Ltd ( Stake , us , our ) is an Authorised Representative (Authorised Representative No. 1241398) of Stakeshop AFSL Pty Ltd which holds Australian Financial Services Licence number 548196." Same line in `/au/legal/disclaimers`. Licensee definition in `/uk/legal/terms-conditions`: "Licensee means Stakeshop AFSL Pty Ltd who holds Australian Financial Services Licence number 548196."

Verbatim US line (FSG): "Stake Wall St is a service by which Stake, as agent and introducing broker of the customer, arranges for the execution and clearing of US securities orders by its Service Provider, DriveWealth LLC ( DriveWealth ), a US broker-dealer regulated by the … SEC (No. 8-69161) and … FINRA (CRD no. 165429). We have entered into a Carrying Agreement with DriveWealth, as a result of which you will have a fully disclosed account with DriveWealth in your name". DriveWealth "provides execution …, clearance, settlement, custody and cashiering services". Uninvested USD is swept "into an omnibus bank deposit account at Citibank" (FDIC cover to US$250,000). **DriveWealth confirmed. Stake has no US entity of its own** (none named on any page read).

Client money (FSG): AUD cash held "on trust in a client monies account at an [ADI]" by Stakeshop AFSL Pty Ltd; T&Cs name NAB (and JP Morgan for Super omnibus accounts). Verified.

Scope of the licence (what Stake is authorised to do, FSG): the list is truncated in the fetch; the one line captured is "deal in a financial product by arranging for another person to issue, apply for, acquire, vary or dispose of non-cash payment products". Full authorisation list: **Unverified**; check = ASIC Connect AFSL 548196 "authorisations" (ASIC register returned HTTP 403 Cloudflare to the fetch tool, so the ASIC lookup itself was **not reachable**). No credit, margin lending or CFD line appeared in any extract; Stake offers no margin product on these pages (DriveWealth margin disclosure is linked, product status not checked).

### A2. Offshore entity? Non-Australian clients?

| Question | Finding | Evidence | Confidence |
|---|---|---|---|
| Offshore entity (BVI/Cayman/Seychelles etc.) | **Not established.** None named in FSG, AU/UK/NZ T&Cs, disclaimers | Searches of all pages for Cayman/BVI/Seychelles/Ltda returned nothing | verified (absence on pages read); full group chart **unverified** — check ASIC/ACN extracts + Stake funding announcements |
| Non-AU residents (AU service) | Refused: "We reserve the right not to open accounts for residents outside of Australia. If applicable, we may require you to confirm that we did not solicit, induce or market our services to you." Individual T&Cs also list "(b) be a resident of Australia" | `/uk/legal/terms-conditions`, `/au/legal/terms-conditions-individual` | verified |
| New Zealand | Same Australian company registered as an overseas company (NZ company no. 7467296), FSP774414, "a full licence issued by the Financial Markets Authority to provide a financial advice service" | `/nz/legal/financial-services-guide`, `/nz/legal/terms-conditions` | verified |
| UK | Was served; **closed**: "Stake UK is closing down. As of 15th November, 2024, all eligible Stake UK accounts … transferred to Freetrade." UK-entity name and FCA number **not established** (a MIFIDPRU 8 disclosure PDF exists but its text did not extract) | `hellostake.com/uk`; CNBC 2024-10-01 (Stake "decided to focus primarily on its Australia and New Zealand operations") | verified (closure); entity unverified |
| Brazil / other | `stake.com.br` fetch failed; web search returned only casino results | — | **unverified** |

Lesson: Stake went *licensed* in every country it served (ASIC, FMA, FCA) and withdrew from the UK when the business case failed; it never used an offshore licence to reach retail customers. Gap: the owner's "reference" is a licensed, domestically-supervised broker.

## B. Offshore licensing: what it permits and what the customer's location decides

### B1. Jurisdiction table (retail CFD/forex brokerage focus)

| Jurisdiction / regulator | Licence | Scope and capital (published) | Source | Conf. |
|---|---|---|---|---|
| **Seychelles** FSA | Securities Dealer (Securities Act 2007) | Must have "a minimum paid-up capital of US$ 100,000", ≥2 natural-person directors, ≥1 licensed representative, insurance (s.73), "physical place of business within the jurisdiction". Fees US$3,000 application, US$2,500 annual licence. FSA may condition "Specifying whether or not the Securities Dealer may hold client's assets". Tax: "1.5% applicable on the assessable (gross)" if substantial-activity test met (middle/back office in Seychelles). Processing standard 30 working days. | FSA Securities Dealer Guidelines v. 5 Mar 2026 (`actseychelles.com/wp-content/uploads/2026/08/Securities-Dealer-Application-Guidelines.pdf`) | verified |
| **Vanuatu** VFSC | Financial Dealers Licence (Cap 70), classes A–D | Security deposit VT 5,000,000 and annual fee VT 500,000 reported by adviser; "No fixed figure in the Act" for share capital (hard-currency paid-up capital + six months' capex expected). Class B/C/D only for holders of lower classes (Amendment Act 5 of 2024). A further 2026 amendment (No. 32 of 2026) is on the VFSC site but the PDF is scanned and unread. | `buckinghamcapitalconsulting.com/vanuatu-securities-dealer-licence`; `acpadvisory.com/vanuatus-…`; `vfsc.vu/financial-dealers-license-fdl/` | medium |
| **St Vincent & Grenadines** FSA | **None for forex** | "the Authority does NOT issue licences for Forex trading or brokerage activities in this jurisdiction … does NOT regulate or license Business Companies (BCs) or Limited Liability Companies (LLCs) engaged in Forex trading or brokerage. … any BC or LLC … that conducts Forex trading or brokerage activities MUST obtain the appropriate licence or authorisation from the jurisdiction(s) in which its clients are located." (2 Feb 2026) | `fsasvg.com/warning-notice-horizoncfds/` | verified |
| **Belize** FSC (named "IFSC" in older material; now Financial Services Commission) | Securities Industry Act 2021: registration categories incl. "Trading in Securities as Principal" / "as Agent" / "Providing Custodial Services"; FSC Act licences list lending and money-broking types | Fees (Securities Industry Regs 2023): trading as principal BZ$3,000 application, BZ$30,000 registration and renewal; custody BZ$3,000. **Capital: not found** on pages read. | `belizefsc.org.bz/securities-fees/`, `/types-of-licenses/` | verified (fees); capital unverified |
| **Samoa** (SIFA) | not established | `sifa.ws` returned HTTP 403 (Cloudflare); search returned only tourism pages | — | **unverified** — check SIFA licence-type list via browser |

Most-used for CFD brokers: **Seychelles FSA Securities Dealer** (US$100,000 paid-up capital, FSA primary text), with Vanuatu the main low-cost alternative; an aggregator register lists Seychelles/Vanuatu entities beside ASIC/FCA/CySEC licences for the same brands (`forex.eu.com/regulators/vfsc/`, medium).

### B2. The location rule (the point of the whole file)

| Authority | Rule | Source | Conf. |
|---|---|---|---|
| EU/MiFID II | Third-country firm needs authorisation to serve EU clients except at the client's "own exclusive initiative": "Where a third-country firm solicits clients or potential clients in the Union or promotes or advertises investment services … it should not be deemed as a service provided at the own exclusive initiative" (Recital 600 text in `research/sources/https_eur_lex_europa_eu_eli_dir_2014_65_oj.txt` l.600; Art. 42 at l.1758) | EUR-Lex 2014/65 | verified |
| Germany | "Wer im Inland gewerbsmäßig … Bankgeschäfte betreiben oder Finanzdienstleistungen erbringen will, bedarf der … Erlaubnis" | KWG § 32(1), `research/sources/…kredwg_32_html.txt` l.10 | verified |
| St Vincent | Own regulator tells registered entities to get licences where clients live (quote above) | fsasvg.com | verified |
| Stake's own disclaimer | "not intended to be an inducement, offer or solicitation to anyone in any jurisdiction in which Stake is not regulated" | FSG | verified |
| ESMA retail CFD measures (apply to EU-authorised providers only) | leverage limits, per-account margin close-out, negative balance protection, incentive ban, risk warning | ESMA press release page (`esma.europa.eu/press-news/esma-news/esma-adopts-final-product-intervention-measures-cfds-and-binary-options`; list captured via search snippet, page grep empty) | medium |

Enforcement toolbox observed: **FCA** closed or is closing 24 CFD firms that used a UK licence "as a badge to make linked overseas companies look more trustworthy" (press release 2026-09-25, verified) and publishes a Warning List (page 403 to the tool; existence per search result, not read). **ASIC** removed "more than 19,400 online scams" in FY26 incl. fake websites and ads (26-195MR, verified; this is scam takedown, **not** specifically licensed-offshore-broker blocking — ASIC's broker-blocking statistics not found). **BaFin** warning-list/payment-blocking page: URL 404, not read — **unverified**. App-store removal and PSP-blocking powers: **unverified** (check: BaFin § 37 KWG ordering of cessation of unauthorised business; Apple/Google policy pages).

## C. Can an offshore entity lend, custody, take EU clients, raise VC?

### C1. Lending
- **Seychelles:** no money-lending licence page found; search failed twice. The Securities Dealer licence covers dealing in securities only. **Unverified** that any lending licence exists; check FSA licence-type list.
- **Vanuatu:** FDL covers dealers; no lending class in the sources read. **Unverified.**
- **SVG:** FSA lists "Domestic Non-Bank Financial Institutions, Credit Unions, Money Services Businesses" (menu, verified) — domestic, not cross-border retail credit.
- **Belize:** FSC types-of-licences page lists lending-type activities (e.g. "Mortgage Lending", finance leasing, "Money Broking: Organising money lenders and borrowers"); this is a **licence-able activity**, but read against a German consumer it does not displace BGB §§ 491 ff. / KWG § 32 (consumer-protection and permission law attach to the borrower's location).
- **Security:** a loan to a German retail client would be secured only by what the offshore lender can enforce — the broker position (margin) — and a residual personal claim enforceable only through German courts/Mahnverfahren against a German resident, i.e. in a regime where the lender has no permission. Contract-law consequence of an unauthorised lender (voidness, § 134 BGB) was not researched here — **unverified** (see R3/R17).
- Net: an offshore *lender* gains no licence to the German customer; the offshore *broker* is the licensed (in-name) counterparty only for non-EU residents.

### C2. Banking and PSP access (what is known)
No primary source found: searches for offshore-broker payment-processing cost returned irrelevant results. **Unverified**: acquirer/PSP acceptance, rolling reserves and fees for offshore CFD merchants. Evidence-based inference only: Stake itself uses Airwallex (AFSL) and a NAB client-money trust account; an offshore broker would have to find equivalents without an ASIC/FCA/EU licence. Check: ask two EU acquirers/EMI providers for high-risk MCC 6211 onboarding terms; BIC/Wise/Airwallex acceptable-use policy pages.

### C3. Tax and founder residency
- Germany **AStG § 8(5)**: "Eine niedrige Besteuerung liegt vor, wenn … Ertragsteuern von weniger als 15 Prozent" (`gesetze-im-internet.de/astg/__8.html`, verified). Seychelles's **1.5% gross** rate (FSA guideline) is far below 15%. A German-resident founder controlling a Seychelles dealer is therefore a Hinzurechnungsbesteuerung (CFC) candidate, §§ 7 ff. AStG; the exact consequence and the active-income exemption (§ 8(1)) not analysed — **unverified**; check with a German tax advisor.
- Place of effective management: if the founder runs it from Germany, German tax residence of the "offshore" company is arguable (AO § 10) — not checked in sources this session.
- Substance cost: Seychelles requires a physical office and local middle/back-office staff (FSA guideline § 16.2, verified) for the 1.5% rate.

### C4. VC diligence of an offshore holdco
No primary source read (no investor guidance fetched). **Unverified.** Facts that can be derived from sources above: (a) SVG warns that its companies are *not* licensed for forex; (b) FCA's 2026 release describes regulators treating offshore sister companies as a consumer-protection concern; (c) both facts raise the diligence burden. Check: ask 3 Tier-1 fintech funds for their standard diligence on non-EU/EEA holdcos.

### C5. The nuance table

| Licence | Can it lend retail? | Can it custody? | Can it take EU clients? | Can it raise VC? |
|---|---|---|---|---|
| Seychelles FSA Securities Dealer | no lending licence found (unverified) | only if FSA does not exclude it: "Specifying whether or not the Securities Dealer may hold client's assets" (verified) | **No** — no MiFID authorisation; only reverse-solicitation | not researched (unverified) |
| Vanuatu VFSC FDL | not found | not stated in sources read | **No** — "do not authorise services to EU residents" (aggregator, medium) | not researched |
| SVG FSA | no (no forex licence at all) | n/a | **No** — own regulator says licence where clients are | not researched |
| Belize FSC (SIA 2021 + FSCA) | lending is a licensable FSCA activity; not usable on Germans | "Providing Custodial Services" registration exists (BZ$3,000) | **No** (same EU rule) | not researched |
| Samoa | unverified | unverified | **No** (same EU rule) | unverified |
| Stake AFSL 548196 (for contrast) | no | Delegated to DriveWealth/FinClear/NAB trust | AU residents only | Stake is VC-backed (not checked here; check Crunchbase/newsroom) |

## D. Verdict for the project

- Offshore **cannot** replace the German Erlaubnis (§ 32(1) KWG; WpIG), as the licensing and consumer-credit hooks key on where the customer is.
- The Stake model transplanted to Germany = **licensed partner stack** (like R16): the intermediary uses a licensed broker (their DriveWealth) and licensed lender (their NAB-client-money/AFSL equivalent), not an offshore licence.
- Open items (next verification): ASIC AFSL 548196 authorisations; Stake UK entity/FCA number; SIFA licence list; Seychelles/Vanuatu lending licences; PSP terms; VC diligence guidance; BaFin warning/payment-block powers.
