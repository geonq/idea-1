# R44 — Proxies and register checks (V-06, V-07, V-08, V-26)

Fetch date for every source below: 2026-11-25. Public sources only. No market-size estimates. Figures are quoted from the fetched text; anything else is marked Unverified.

## 1. V-07 — Cost of risk / NPL (aggregate bank data; consumer credit not separable)

Source: EBA Risk Dashboard Q4 2025 (PDF, 47 pages, fetched OK).
URL: https://www.eba.europa.eu/sites/default/files/2026-03/f99324ee-6d5c-451f-9cfa-5b58a908c18d/EBA%20Risk%20Dashboard%20-%20Q4%202025.pdf
Index page: https://www.eba.europa.eu/risk-and-data-analysis/risk-analysis/risk-monitoring/risk-dashboard (latest PDF listed there is Q4 2025; no 2026 quarter was listed on the page when fetched).

**This is a proxy.** The Dashboard has no "consumer credit" segment. Its segments are households (HHs), of which mortgages, NFCs, SMEs and CRE. Consumer credit is only the residual HHs minus mortgages, and the PDF does not publish it.

| Series (EBA name) | Population | Period | Value |
|---|---|---|---|
| "7 - Ratio of non-performing loans and advances (NPL ratio)", weighted average | EU/EEA banks | Dec-25 (202512) | 1.8% (Dec-24: 1.9%) |
| "18 - Cost of Risk" = changes in allowances for credit losses / gross loans subject to impairment, weighted average | EU/EEA banks | Dec-25 | 0.48% (Dec-24: 0.49%; Mar-25: 0.57%) |
| Loans: composition and asset quality, NPL ratio, total loans (Annex table T23) | Germany (DE) | Dec-25 | 1.6% |
| same table, households (HHs) | DE | Dec-25 | 1.7% |
| same table, households (HHs) | EU/EEA | Dec-25 | 2.0% (Sep-25: 2.1%) |
| same table, "of which mortgages" | DE / EU/EEA | Dec-25 | 1.0% / 1.3% |
| same table, NFCs | DE / EU/EEA | Dec-25 | 3.9% / 3.3% |

Verbatim notes from the PDF:
- "Data for Cost of Risk are shown here as a positive value, even though they are commonly expenses."
- Cost of Risk formula as printed: "Numerator: Changes in allowances for credit losses / Denominator: Total gross loans and advances subject to impairment".
- Cost of Risk is a ratio in per cent, so 0.48% equals 48 bps. This is arithmetic on the printed value, not a separately published bps figure.

Not found: the Dashboard has no Germany cost of risk in the text I read, and no consumer-credit NPL series. The Cost of Risk country chart lists DE in the ranking, but the PDF text carries no number for it. Unverified — one check that would settle it: open the Excel annex "Data Annex InteractiveRiskDashboard Q4 2025.xlsx" listed on the index page, and read the Cost of Risk country sheet and the households-ex-mortgage rows. I did not download it.
Unchecked: ECB Statistical Data Warehouse and Deutsche Bundesbank consumer-credit series. I did not query either. Unverified — one check that would settle it: pull the ECB MFI statistics for consumer credit "Kredite für Konsumzwecke" (BSI) and the Bundesbank time series for consumer credit write-downs.

Reading: EU/EEA aggregate cost of risk is about 0.5% of gross loans, and household NPL is about 2% (DE 1.7%). Both are bank-wide proxies and tell us nothing about unsecured consumer credit, which should be higher than either. That direction is my inference and carries no published number here.

## 2. V-08 — Purpose-restricted consumer credit / securities-depot lending, Germany (list only)

Method: I tried the product URL guesses and the sites' own loan hubs. Most product pages did not resolve. The table says exactly what was fetched.

| Lender | URL tried | Result | Purpose-restricted? | Rate quoted |
|---|---|---|---|---|
| comdirect | https://www.comdirect.de/inf/kredit/wertpapierkredit, /inf/kredite/wertpapierkredit, /inf/kredit/depotkredit, /inf/kredite/lombardkredit, /inf/trading/lombardkredit, /inf/kredit | Unverified — blocked: all returned HTTP 404 | Unverified | Unverified |
| Consorsbank | https://www.consorsbank.de/home/trading/lombardkredit, /web/Wertpapierhandel/Wertpapierkredit, /web/Kredit/Wertpapierkredit, /web/Kredit, /home/wertpapierkredit, /web/Wertpapiere/Wertpapierkredit | Unverified — blocked: all returned HTTP 404 | Unverified | Unverified |
| Targobank | https://www.targobank.de/de/kredit/wertpapierkredit.html and /wertpapierkredit; the Kredit hub https://www.targobank.de/de/kredit/ fetched OK (first 2,500 of 15,075 chars) | Product pages 404. The hub menu lists Online-Kredit, Kredit erhöhen, Kredit umschulden, Filialkredit, Privatkredit für Selbstständige; no securities-backed loan in the part I read | Not found in the part read | None |
| Santander | https://www.santander.de/privatkunden/kredit/ and /ratenkredit/ redirected to openbank.de and returned HTTP 404 | Unverified — blocked: HTTP 404 | Unverified | Unverified |
| ING | https://www.ing.de/wertpapiere/wertpapierkredit/ and /lombardkredit/: HTTP 404. https://www.ing.de/kredit/ fetched OK | Product list: Ratenkredit, Autokredit, Wohnkredit, Rahmenkredit. No securities loan listed. https://www.ing.de/wertpapiere/ (first 1,800 chars) shows trading products and no credit line | No securities-backed product seen. Its Ratenkredit is a general loan | Verbatim: "Rechnung bei einem Beispiel-Zinssatz von 7,75%" (30.000 EUR, 120 months, rate 355,94 EUR; 84 months, 460,01 EUR). It is a general instalment loan, not a depot loan |
| IBKR (Ireland entity, German clients) | https://www.interactivebrokers.ie/en/trading/margin-rates.php, fetched OK | A margin loan secured by the account's securities. The page does not state a purpose restriction for margin in the text I read. Not a consumer-credit loan under German law | See next column | EUR, balance 0 ≤ 90,000: "3.988% (BM + 1.5%)"; 90,000 ≤ 900,000: "3.488% (BM + 1%)"; also "A minimum floor of 0.75% will be charged on margin loans. Rates subject to change." Header on https://www.interactivebrokers.ie/en/trading/margin.php: "Competitive borrowing rates as low as USD 4.38%" |

Result for V-08: I could verify one distributor with a quoted rate (IBKR, margin, EUR tiers above). I could not verify a bank-sold "Wertpapierkredit" at comdirect, Consorsbank, Targobank, Santander or ING. Unverified — one check that would settle it: open each bank's Preis- und Leistungsverzeichnis PDF and search for "Wertpapierkredit" or "Lombardkredit", then read the Sollzins row; or use the site search on the live pages. Search-engine queries (Bing backend) returned unrelated pages, so they gave nothing.

## 3. V-06 — SCHUFA B2B terms and PSD2 / Berlin Group access cost

- SCHUFA Unternehmen page https://www.schufa.de/unternehmen/ fetched OK. It contains no prices. Verbatim: "Mit leistungsstarken Analyse-Tools verarbeiten wir jährlich rund 170 Mio. Anfragen in Echtzeit". The page describes credit, compliance, fraud and identification solutions. Per-query pricing: **Unverified — blocked: https://www.schufa.de/unternehmen/ (page has a contact form via HubSpot and no price list)**. The bank-sector sub-page https://www.schufa.de/unternehmen/branchen/banken/ returned HTTP 404.
- SCHUFA B2B pricing: Unverified — price on request, nothing public. One check that would settle it: a written quote from SCHUFA sales, or SCHUFA's published Entgeltordnung if one exists.
- Berlin Group NextGenPSD2: https://www.berlin-group.org/nextgenpsd2-downloads returned HTTP 404. No access-cost figure was fetched, either for the standard or for any aggregator.
- Unverified — one check that would settle it: read the access-to-account articles of Directive (EU) 2015/2366 on EUR-Lex, and an aggregator's published price list.
- I state no PSD2 fee rule here because I did not read the directive.

## 4. V-26 — BaFin register, WpIG § 15 with Wertpapiernebendienstleistung (Kreditgewährung)

- BaFin database and register pages: https://www.bafin.de/DE/Aufsicht/BankenFinanzdienstleister/Wertpapierinstitute/wertpapierinstitute_node.html, https://www.bafin.de/DE/PublikationenDaten/Datenbanken/datenbanken_node.html, https://www.bafin.de/DE/Aufsicht/Uebersicht/Datenbanken/datenbanken_node.html and https://www.bafin.de/DE/Aufsicht/Unternehmensdatenbank/unternehmensdatenbank_node.html all returned HTTP 404.
- The register search at https://portal.mvp.bafin.de/database/InstInfo/ failed after 4 attempts: "network error: Response does not match the HTTP/1.1 protocol (Invalid header value char)". Unverified — blocked: that URL (protocol error).
- A web search for the WpIG term returned unrelated pages.

**V-26 did not move.** I could not read any entry in the register, so I cannot say whether any German firm holds a § 15 permission with the credit-granting add-on. Unverified — one check that would settle it: run the BaFin Unternehmensdatenbank search in a normal browser, filter on "Wertpapierinstitut" and read the permission text for "Kreditgewährung" in the Wertpapiernebendienstleistungen list (WpIG § 2 Abs. 3 lists it; not fetched here, so also Unverified). Whether a permission exists also affects whether a non-bank can lend against a depot at all, so do not treat V-26 as closed.

## Summary for the platform

All figures above are proxies or Unverified marks; none is a market-size estimate.

| ID | Status |
|---|---|
| V-07 | Partly closed with aggregate proxies: EU/EEA NPL 1.8% and cost of risk 0.48% at Dec-25; DE households NPL 1.7%. No consumer-credit series. |
| V-08 | One verified lender with rates (IBKR margin). Five German banks Unverified. |
| V-06 | SCHUFA pricing and PSD2 access cost Unverified; nothing public found. |
| V-26 | Not moved. Register unreachable. |
