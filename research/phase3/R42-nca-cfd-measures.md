# R42 — National CFD product-intervention measures (V-01, V-03/V-04)

Fetch date for every URL below: 2026-11-25 (system clock; the brief said 2026-11-24). Public sources only. Quotes are verbatim.

## Verdict
- **Germany is now read from the instrument itself** (§ 1, corrected 2026-11-25 by the
  lead: the BaFin Allgemeinverfügung of 23.07.2019 was found and its full Tenor
  read; V-01 is closed). See `R50` and `E-62`/`E-63`.
- The other operative national texts (AMF decision, CySEC measure, AFM measure)
  were **NOT read**. Their amf-france.org, cysec.gov.cy and afm.nl URLs failed
  (list at the end).
- What I did read for those is ESMA's official record of each notification. It is a
  secondary source, but it is ESMA's own text.
- The 74-89 % statistic is verified in ESMA's primary press release (section 3).

## 1. Germany — BaFin (ESMA opinion ESMA35-43-1986, 30 July 2019)
URL: https://www.esma.europa.eu/sites/default/files/library/esma-35-43-1986-esma_opinion_under_article_432_mifir_de_cfd.pdf (HTTP 200, 4 pages)

> "The national measures consist of a permanent restriction on the marketing, distribution or sale of contracts for differences (CFDs) to retail clients in or from Germany."

> "The BaFin notified ESMA that the national measures are the same as ESMA's measures at national level. The national measures are expected to take effect on 1 August 2019."

> "In conclusion, ESMA is of the opinion that: (a) the national measures are justified and proportionate; and (b) it is necessary for the NCAs of other Member States to take product intervention measures that are at least as stringent as ESMA's measures."

- The opinion does **not** itself state 30:1/20:1/10:1/5:1, the 50 % close-out or negative balance protection for Germany. It incorporates ESMA's measures by reference ("the same as ESMA's measures").
- The numbers come from ESMA's 2018 press release (section 5) **and, since
  2026-11-25, from the German Tenor itself**: initial margin 3,33 % / 5 % /
  10 % / 50 % (crypto) / 20 %, account-level close-out below half the initial
  margin, and „unabdingbarer Negativsaldoschutz“ (`R50`, E-62).
- Result: the German terms are **verified in the German text**, not by reference.

**Scope of the German measure, verified in its Tenor 1:** the ban covers
„Differenzgeschäfte (Contracts for Difference)", including rolling-spot FX and
financial spread bets, sold **to retail clients**. A broker's securities margin
loan is a different instrument and is not covered by this Tenor — it falls under
consumer-credit law (§ 505a/§ 505d BGB) instead. The 2019 order replaced the
08.05.2017 order (GZ VBS 7-Wp 5427-2016/0017) and has no sunset; ESMA's 2026
statement calls the national measures permanent.

## 2. France — AMF (ESMA opinion ESMA35-43-1990, 28 June 2019)
URL: https://www.esma.europa.eu/sites/default/files/library/esma-35-43-1990-_esma_opinion_under_article_432_mifir_fr_cfd.pdf (HTTP 200, 5 pages)

> "The national measures consist of a permanent restriction on the marketing, distribution or sale of contracts for differences (CFDs) to retail clients in or from France."

> "The AMF notified ESMA that the national measures are the same as ESMA's measures at national level, except that the national measures would include a definition of virtual currencies. The national measures are expected to take effect on 1 August 2019."

- The notification date was 27 May 2019 (para 3). The measure took effect on the same day as the ESMA expiry, so there was no gap.
- Leverage and close-out terms are not restated. They are the same as ESMA's.

## 3. Cyprus — CySEC (ESMA opinion ESMA35-43-1982, 27 September 2019)
URL: https://www.esma.europa.eu/sites/default/files/library/esma-35-43-1982-_esma_opinion_under_article_432_mifir_cy_cfd.pdf (HTTP 200, 8 pages; first 14,000 of 21,025 characters read)

> "The national measures consist of a permanent restriction on the marketing, distribution or sale of contracts for differences (CFDs) to retail clients in or from Cyprus."

> "CySEC notified ESMA that the national measures are the same as ESMA's measures at national level except that the national measures: (i) do not apply to CFD providers that are credit institutions authorised under Directive 2013/36/EU of the European Parliament and of the Council (7) (credit institutions); (ii) vary the level of protection provided to retail clients that are resident of other Member States in which a product intervention measure relating to CFDs applies; and (iii) include minor amendments to the standard risk warnings."

> "The proposed national measures were notified by CySEC one month after ESMA's measures expired and will take effect two months after that date."

- Expected effect date was 2 October 2019. That leaves a gap of about two months after the 31 July 2019 expiry (para 6, 7).
- CySEC did not repeat the leverage percentages. It diverges on three points: credit institutions are excluded, the level of protection varies by client residence, and the risk warning wording changes.
- Risk-warning change, quoted: "'the vast majority of retail investor accounts'" replaces the specific percentage range.
- The last third of the document (conclusion) was not read.

## 4. Netherlands — AFM
- The ESMA register lists "26 March 2019 — Authority for the Financial Markets of the Netherlands — Opinion on the proposed product intervention measures relating to contracts for differences", ref ESMA-35-43-1780.
- URL: https://www.esma.europa.eu/document/esma-opinion-under-article-432-mifir-afmcfds (HTTP 200). It is only a metadata page with no text.
- The PDF behind it was not fetched. Unverified — blocked: no PDF link was exposed on the page.
- Whether the AFM measure was identical to ESMA's, and its leverage and close-out terms, are therefore **unverified**.
- ESMA's register page confirms that NCAs adopted CFD measures between March 2019 and April 2020. See section 6.

## 5. ESMA's own measure terms (the Germany/France/Cyprus text points back to these)
URL: https://www.esma.europa.eu/sites/default/files/library/esma71-98-128_press_release_product_intervention.pdf (HTTP 200); the same text is at https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors (HTTP 200, 27/03/2018).

> "1. Leverage limits on the opening of a position by a retail client from 30:1 to 2:1, which vary according to the volatility of the underlying:  30:1 for major currency pairs;  20:1 for non-major currency pairs, gold and major indices;  10:1 for commodities other than gold and non-major equity indices;  5:1 for individual equities and other reference values;  2:1 for cryptocurrencies;"

> "2. A margin close out rule on a per account basis. This will standardise the percentage of margin (at 50% of minimum required margin) at which providers are required to close out one or more retail client's open CFDs;"

> "3. Negative balance protection on a per account basis. This will provide an overall guaranteed limit on retail client losses;"

- Note: the quoted text is a press release of agreed measures, not the legal Decision (EU) 2018/796.
- Note: the 2:1 crypto tier appears here. The brief listed only 30/20/10/5.

## 6. Retail-loss statistic (V-03/V-04) — VERIFIED
Source: ESMA press release, 27 March 2018 (URLs in section 5, both HTTP 200).

> "NCAs' analyses on CFD trading across different EU jurisdictions shows that 74-89% of retail accounts typically lose money on their investments, with average losses per client ranging from €1,600 to €29,000."

- This is the 2018 NCA-derived range quoted by ESMA. It is not an ESMA-computed figure, and it is not current for 2026.
- The same release says the standardised risk warning should include "the percentage of losses on a CFD provider's retail investor accounts" (a per-provider figure).

ESMA's register summary (https://www.esma.europa.eu/investor-corner/product-intervention, HTTP 200):

> "Accordingly, between March 2019 and April 2020 NCAs adopted product intervention measures in their jurisdictions to prohibit the marketing, distribution or sale of binary options to retail investors; and to restrict the marketing, distribution or sale of CFDs to retail investors."

> "Those product intervention measures by NCAs replaced ESMA's prior temporary measures and ensured the continued protection of retail investors."

## 7. Still unverified, and what would settle it
| Item | Document that settles it |
|---|---|
| ~~BaFin Allgemeinverfügung text~~ — **closed 2026-11-25**: read in full at `vf_190801_allgvfg_Differenzgeschaefte.html` (HTTP 200; `R50`, E-62) | n/a |
| Whether BaFin amended, suspended or revoked the 2019 Tenor before 2026 | A written statement from BaFin WA 35, or a Bundesanzeiger Bekanntmachung of a later order |
| AMF decision text | The AMF decision published on the AMF site, or the French Journal Officiel. |
| CySEC measure text and its leverage tiers | The CySEC Directive or decision, and the CySEC Circular of 18 July 2019 that ESMA footnotes. |
| AFM measure and terms | ESMA-35-43-1780 PDF, or the AFM Besluit (Staatscourant). |
| Whether the national measures are still in force in 2026 | Current NCA pages. Not checked. |
| Any 2025-26 update of the loss statistic | A current ESMA or NCA statement. The ESMA Spain/CNMV 2023 opinion is a lead. |

Related ESMA register entries seen but not read: BaFin turbos opinion (24 Nov 2025) and CNMV CFD opinion (11 July 2023).

## 8. Failed or blocked URLs (HTTP status)
- https://www.bafin.de/SharedDocs/Veroeffentlichungen/DE/Verfuegung/vf_190322_allgemeinverfuegung_cfd.html — 404. This URL was guessed, not found by search.
- https://www.bafin.de/SharedDocs/Veroeffentlichungen/DE/Meldung/2021/meldung_210323_Allgemeinverfuegung_CFD.html — 404. Also guessed.
- https://www.bafin.de/DE/Aufsicht/BoersenMaerkte/Produktintervention/produktintervention_node.html — redirected to https://www.bafin.de/DE/unternehmen-maerkte/aufsicht/aufsicht_node (200). Generic supervision menu with no CFD content.
- https://www.amf-france.org/en/news-publications/news-releases/amf-news-releases/amf-restricts-marketing-cfds — 404.
- https://www.cysec.gov.cy/en-GB/public-info/product-intervention/ — 410 Gone.
- https://www.afm.nl/en/sector/actueel/2019/mrt/cfds-binaire-opties — returned 200 but the body was the AFM 404 page.
- https://www.esma.europa.eu/sites/default/files/library/esma35-43-1000_qa_on_cfd_product_intervention_measures.pdf — 404.
- https://www.esma.europa.eu/press-news/esma-news/esma-renews-restriction-cfds-sold-retail-clients-0 — 200 but no article body (navigation only).
- Web search (Bing backend) for "BaFin Allgemeinverfügung CFD" returned only bafin.de home pages, with no usable hits.
- Note: every guessed national-authority URL failed. The bafin.de Allgemeinverfügung page was never located. A next attempt should use the bafin.de search or a Bundesanzeiger lookup.
