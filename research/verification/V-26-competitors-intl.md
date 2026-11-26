# V-26 — competitor, pricing and international regulator evidence

Access date for sources fetched in this verification: 2026-11-24.
Scope: evidence extraction only; no legal conclusion. Quotes are verbatim in the source language.

## Verdict table

| Question | Verdict | Confidence | Basis / limitation |
|---|---|---|---|
| Does any German firm hold the WpIG § 2(3) No. 2 add-on? | **Not established. No firm verified as holding it; do not report this as zero.** | medium | BaFin's published search instructions describe name-based search, category filters, alphabetic navigation and all-in-category lists, but do not describe an activity-list filter. The portal UI was not machine-queryable here. |
| Does any KWG firm hold equivalent permission? | **Not established.** | low | No reliable activity-level list of KWG-equivalent securities lending permission was obtained. KWG-bank permission to lend generally is not evidence of this distinct securities ancillary service. |
| BaFin annual reports resolve firm-level question? | **No.** | verified | BaFin says its annual report has no information about individual supervised firms and directs searches to the Unternehmensdatenbank. |
| Scalable Credit price | **3.75% p.a. PRIME+ / 4.75% p.a. FREE above €1,000; public page.** | high | Company page, English rendering; exact current page text retrieved. |
| comdirect Wertpapierkredit price | **6.55% p.a. variable (6.71% effective); public page.** | high | comdirect public product page. |
| Consorsbank Wertpapierkredit price | **7.55% p.a. variable (7.77% effective); public page.** | high | Consorsbank public product page. |
| Deutsche Bank/private-bank Lombard price | **Not found as a public Deutsche Bank price.** maxblue page says current rate is found in separate rate information; no exact figure captured. | low | No logged-in quote investigated. |
| UK regulated activity | Article 61 is **regulated mortgage contracts**, not the general securities-purpose loan activity. | verified | Current RAO art. 61 text fetched. FCA PERG corresponding operative guidance not obtained; no inference about CONC made. |
| Netherlands Wft | The official Wettenbank result snippet directly states the investment-purpose-credit activity, but official page fetch was blocked by browser challenge. | medium | Exact text surfaced in search result; underlying page inaccessible to web_fetch. |
| Prop-firm/challenge-fee legality | **Not found in regulator statements.** | low | Searches did not surface a relevant official BaFin/FCA/AFM statement. No inference from provider pages, press or blogs. |

## Register method and findings

| Row | Exact quote (original language) | Source URL | Access date | Confidence |
|---|---|---|---|---|
| BaFin search procedure | „Um nach einzelnen Unternehmen zu suchen, geben Sie bitte den jeweiligen Namen in das Suchfeld ‚Unternehmen‘ ein.“ | https://www.bafin.de/DE/die-bafin/publikationen-daten/datenbanken-uebersichten/unternehmenssuche/unternehmenssuche_node.html | 2026-11-24 | verified |
| BaFin results | „Neben dem Namen und der Anschrift führen die Suchergebnisse auch die einzelnen Erlaubnisse bzw. Tätigkeiten auf.“ | same URL | 2026-11-24 | verified |
| Search without name | „Wenn Sie das Suchfeld ‚Unternehmen‘ frei lassen, erhalten Sie eine Gesamtliste aller in der Datenbank gelisteten Unternehmen bzw. aller Unternehmen einer bestimmten Kategorie.“ | same URL | 2026-11-24 | verified |
| Category field | „Mit dem Auswahlfeld ‚Kategorie‘ können Sie die Suche auf bestimmte Unternehmensarten (z.B. ‚Kreditinstitute‘ oder ‚Lebensversicherer‘) beschränken.“ | same URL | 2026-11-24 | verified |
| BaFin annual report limitation | „Der Jahresbericht enthält keine Informationen zu einzelnen, beaufsichtigten Unternehmen.“ | https://www.bafin.de/DE/die-bafin/publikationen-daten/jahresbericht/jahresbericht_node.html | 2026-11-24 | verified |
| Annual-report alternative | „Dort sehen Sie auch, für welche Tätigkeiten die Bafin dem Unternehmen eine Erlaubnis erteilt hat.“ | same URL | 2026-11-24 | verified |
| BaFin public statement on WpIG | „Sie planen, in Deutschland Wertpapierdienstleistungen zu erbringen? Das geht grundsätzlich nicht ohne Erlaubnis.“ | https://www.bafin.de/DE/unternehmen-maerkte/erlaubnis-registrierung/wertpapierdienstleistungen/wertpapierdienstleistungen_node.html | 2026-11-24 | verified |

**Exact search path:** BaFin website → Die BaFin → Publikationen & Daten → Datenbanken & Übersichten → Unternehmensdatenbank → external `portal.mvp.bafin.de/database/InstInfo/`. BaFin help says search by company name; leave name blank for all firms or select category, then inspect each firm's listed permissions/activities. It does **not** state that this is an activity-first search. To settle zero-vs-any requires reviewing the complete returned list or an export/API and classifying each activity entry; not completed here.

## Advertised securities-backed loan prices

| Product | Exact quote (original language) | URL | Access date | Confidence / access |
|---|---|---|---|---|
| Scalable Capital Credit | “Variable borrowing rate (above €1,000): 3.75% p.a. in PRIME+ 4.75% p.a. in FREE” | https://de.scalable.capital/en/credit | 2026-11-24 | high; public, no login |
| Scalable Capital Credit (headline) | “Credit for trading or withdrawals, from 3.75% p.a. (variable).” | https://de.scalable.capital/en/credit | 2026-11-24 | high; public, no login |
| comdirect | „Veränderlicher Sollzinssatz 6,55 % p. a. (6,71 % eff. Jahreszins)“ | https://www.comdirect.de/kredit/wertpapierkredit.html | 2026-11-24 | high; public, no login |
| comdirect purpose | „Im Gegensatz zu einigen anderen Banken können Sie den Kredit nicht nur für den Kauf neuer Wertpapiere einsetzen, sondern auch für viele individuelle Wünsche.“ | https://www.comdirect.de/kredit/wertpapierkredit.html | 2026-11-24 | high; public, no login |
| Consorsbank | „variabler Zinssatz – aktuell 7,55 % p. a. (effektiv 7,77 % p. a.)“ | https://www.consorsbank.de/web/Finanzieren/Wertpapierkredit | 2026-11-24 | high; public, no login |
| Consorsbank example | „Sie nehmen Ihren eingeräumten Wertpapierkredit von 10.000 Euro komplett in Anspruch. Dann zahlen Sie bei einem veränderlichen Sollzinssatz von aktuell 7,55 % p. a. (effektiver Jahreszins 7,77 % p. a.) und quartalsweiser Abrechnung der Zinsen einen Zinsbetrag von 188,75 Euro pro Quartal.“ | same URL | 2026-11-24 | high; public, no login |
| Deutsche Bank / maxblue | „Der Zinssatz ist variabel und kann sich ändern. Den aktuell gültigen Zinssatz finden Sie hier.“ | https://www.maxblue.de/wertpapierhandel/handeln/depotkredit.html | 2026-11-24 | high for wording; price not found |
| Deutsche Bank / maxblue current amount | **Not found** in the retrieved page text. | https://www.maxblue.de/wertpapierhandel/handeln/depotkredit.html | 2026-11-24 | low; linked rate document/login path not verified |

## International regulator / operative text

| Regulator / provision | Exact quote (original language) | URL | Access date | Confidence |
|---|---|---|---|---|
| UK RAO art. 61(1) | “Entering into a regulated mortgage contract as lender is a specified kind of activity.” | https://www.legislation.gov.uk/uksi/2001/544/article/61?view=plain | 2026-11-24 | verified |
| UK RAO art. 61(3)(a)(i) | “the contract is one under which a person (‘the lender’) provides credit to an individual or to trustees (‘the borrower’);” | same URL | 2026-11-24 | verified |
| UK RAO art. 61(3)(a)(ii) | “the contract provides for the obligation of the borrower to repay to be secured by a mortgage on land” | same URL | 2026-11-24 | verified |
| UK limitation | Article 61 text fetched is specifically headed “Regulated mortgage contracts”; it is not text making ordinary credit for securities transactions a regulated activity. | same URL | 2026-11-24 | verified (text only) |
| FCA PERG / CONC | **Not found:** the direct FCA handbook paths attempted returned 404; no operative PERG/CONC paragraph quote verified. | https://www.fca.org.uk/handbook/PERG/2/6 | 2026-11-24 | unverified |
| Netherlands Wft art. 1:1 definition / investment-purpose lending | Search-result exact text: „het verstrekken van kredieten of leningen aan een belegger om deze in staat te stellen een transactie in financiële instrumenten te verrichten, bij welke transactie de onderneming die het krediet of de lening verstrekt, als partij optreedt;“ | https://wetten.overheid.nl/BWBR0020368/2025-07-24/0 | 2026-11-24 | medium; official text shown in search snippet, fetch blocked |
| Netherlands Wft page access | Fetch returned browser-verification page (“Even geduld - Wettenbank”), not provision text. | same URL | 2026-11-24 | verified access failure |

## Prop firm / challenge-fee legality — regulator statements only

| Regulator search result | Exact quote (original language) | URL | Access date | Confidence |
|---|---|---|---|---|
| BaFin on prop firms / challenge fee / § 762 BGB | **Not found.** Searches for BaFin statements on prop firms, challenge fees and gambling-law treatment did not locate an official regulator statement. | https://www.bafin.de/ | 2026-11-24 | low |
| AFM on prop firms / challenge fee | **Not found.** The attempted AFM prop-trading path returned its official 404 page, not a substantive statement. | https://www.afm.nl/nl-nl/sector/actueel/2023/juni/prop-trading | 2026-11-24 | low |
| FCA on prop firms / challenge fee | **Not found.** FCA searches did not produce an official statement specifically deciding the regulatory status of challenge fees. | https://www.fca.org.uk/ | 2026-11-24 | low |
| § 762 BGB regulator position | **Not found.** No regulator statement was identified saying § 762 BGB decides prop-firm challenge-fee legality. | https://www.bafin.de/ | 2026-11-24 | low |

## Gaps / exact checks needed

1. **Germany permission holder list:** BaFin says the database can show permissions per firm, not that it supports activity filtering. Search-path documented above. Exhaustively enumerate the WpIG category list in `portal.mvp.bafin.de/database/InstInfo/` and inspect every permissions/activity record for `Wertpapiernebendienstleistung` / securities-credit lending; separately enumerate KWG firms and test the specifically equivalent activity. No zero-firm conclusion until completed.
2. **Register cross-border scope:** BaFin notes EEA firms may appear as notified/passported firms rather than German-authorised firms. The database's complete list and notification entries were not exported/classified.
3. **Scalable domestic-language pricing:** retrieved official public page is the English `/en/credit` page; German equivalent page was not found. Verify German page and date-sensitive tariff before relying on rate.
4. **Deutsche Bank:** follow maxblue's “hier” link/current-rate document and determine whether public or requires login; retrieve its dated price if accessible.
5. **UK:** fetch current FCA PERG on article 25A / credit and CONC applicability, and verify whether RAO article 60B or another provision applies. Article 61 alone is a mortgage provision and does not answer this model's status.
6. **Netherlands:** re-fetch Wft art. 1:1 from an accessible official text endpoint and capture the operative version/date; current evidence is the official search-result snippet only.
7. **Challenge fees:** no regulator statement located. Search regulator enforcement/consumer notices specifically for FTMO, retail prop trading, simulated accounts and paid evaluation/challenge fees; record only official regulator output.

## Research background read (not new evidence)

- `BRIEF.md`: mandates primary-source quotes and distinguishes statutory text from supervisory practice.
- `EVIDENCE_REGISTER.md`: V-26 asks whether any German firm holds WpIG § 2(3) No. 2 permission; V-24 concerns prop-firm legality.
- `COMPETITOR_DATABASE.md`: prior status explicitly says inventory, not intelligence; competitor claims remain unverified.
- `research/phase1/R18-market-sizing.md`: market-size figures are bounds, not fetched German account-level market data.
- `PARTNER_DATABASE.md`: named lenders are candidates only; no institutional willingness verified.
