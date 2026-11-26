# R50 — German CFD intervention and paid prop-trading challenges

Scope: `EVIDENCE_REGISTER.md` § C, V-01 and V-24. All web retrievals below were on **2026-11-25** (Windows system date); statuses are HTTP responses returned by the named fetcher, normally after redirects. Public sources only. Quotes retain the source wording; paraphrases and inferences are identified separately.

## V-01 — German operative text located; evidence supports continued application in 2026

**Instrument.** BaFin, [Allgemeinverfügung bezüglich sog. Differenzgeschäfte ("Contracts for Difference / CFD")](https://www.bafin.de/SharedDocs/Veroeffentlichungen/DE/Aufsichtsrecht/Verfuegung/vf_190801_allgvfg_Differenzgeschaefte.html), `web_fetch` **200**. The German notice prints **23.07.2019** and **“Geschäftszeichen: VBS 7-Wp 5427-2018/0057”**. It is the notice containing the operative *Tenor*, not the consultation or the 2020 guidance.

- Basis, reasons B.I: “Die vorliegende Allgemeinverfügung der Bundesanstalt beruht auf Art. 42 Abs. 1 MiFIR.” The notice cites § 41(3)–(4) VwVfG with Art. 42(5) MiFIR for public notice. [WpHG § 15](https://www.gesetze-im-internet.de/wphg/__15.html) (**200**) supplements Art. 42; § 15(1) says BaFin may act “gegenüber jedermann treffen, soweit die Verordnung nicht unmittelbar anwendbar ist.” This statute is not the operative CFD restriction.
- Tenor 1 includes “Rolling-Spot-Forex-Produkte und finanzielle Differenzwetten (Financial Spread Bets).” Tenor 2: “Das Verbot nach Ziffer 1 gilt nicht für CFD, die alle der unter Buchstaben a), b), c), d) und e) genannten Bedingungen erfüllen”. The prohibition is on marketing, distributing or selling to MiFID II retail clients, subject to these cumulative exceptions; it is not a ban on all retail CFDs.
- Tenor 2(a) states initial margin as a percentage of nominal value. The table gives the German text's percentages, not a substituted ESMA leverage table.

| Tenor | Minimum initial margin | Underlying (summary) | Approximate maximum leverage |
|---|---:|---|---:|
| 2(a)(aa) | 3.33% | Pairs of two listed currencies: USD, EUR, JPY, GBP, CAD or CHF | 30:1 |
| 2(a)(bb) | 5% | Listed stock indices, other currency pairs, or gold | 20:1 |
| 2(a)(cc) | 10% | Other commodities or stock indices | 10:1 |
| 2(a)(dd) | 50% | Cryptocurrency | 2:1 |
| 2(a)(ee) | 20% | Shares or other unlisted underlyings | 5:1 |

> Tenor 2(b), trigger: “wenn die Summe der Gelder auf dem CFD-Handelskonto und der unrealisierten Nettogewinne aller offenen CFD in Verbindung mit diesem Konto unter die Hälfte des Gesamtbetrags des Initial-Margin-Schutzes für alle diese offenen CFD fällt.”

> Tenor 2(c), requirement: “CFD mit unabdingbarem Negativsaldoschutz für Kleinanleger.”

Close-out is triggered below **50% of aggregate required initial margin**, at account level, not per position. Negative balance protection caps total CFD liability by funds on that CFD account (Tenor 2(c); reasons B.II.3(c) clarify the account-level limit). Tenor 2(d) limits monetary/non-monetary incentives with specified exceptions; 2(e) requires an annex-compliant risk warning. Annex A.6 specifies an applicable provider loss percentage recalculated every three months over a 12-month window.

**Effective date, not issue date.** Tenor 3 starts “Das Verbot wird mit dem Zeitpunkt des Ablaufs der Wirkung des Beschlusses (EU) 2018/796 vom 22.05.2018” and names the three renewals ending with (EU) 2019/679. ESMA’s [31 July 2019 non-renewal notice](https://www.esma.europa.eu/press-news/esma-news/esma-ceases-renewal-product-intervention-measures-relating-contracts) (**200**) says “the currently applicable measures in ESMA Decision (EU) 2019/679 will automatically expire at the end of the day on 31 July 2019.” The German restriction therefore took effect **1 August 2019**. Tenor 4 deals separately with deemed notification.

**Not identical in every respect.** [ESMA35-43-1986](https://www.esma.europa.eu/sites/default/files/library/esma-35-43-1986-esma_opinion_under_article_432_mifir_de_cfd.pdf) (**200**), para. 7: “The BaFin notified ESMA that the national measures are the same as ESMA’s measures at national level.” BaFin’s own reasons B.IV identify two exceptions: the ESMA prohibition on participating in circumvention and the reduced-character risk-warning exception. Use the German Tenor/annex, not the notification shorthand, for German terms.

### 2026 status

- The German Tenor contains no sunset. ESMA35-43-1986 para. 4 calls the German measure “a permanent restriction on the marketing, distribution or sale of contracts for differences (CFDs) to retail clients in or from Germany.” The [ESMA product-intervention index](https://www.esma.europa.eu/investor-corner/product-intervention) (**200**) still lists the German CFD opinion separately from the later German futures and turbo opinions.
- BaFin’s [implementation guidance](https://www.bafin.de/SharedDocs/Veroeffentlichungen/DE/Auslegungsentscheidung/WA/ae_200901_Leitlinien_CFD_Allgeminvfg.html) (**200**, dated 01.09.2020, marked updated 19.02.2024): “Die Bundesanstalt überprüft laufend CFD-Angebote auf dem nationalen Markt auf ihre Vereinbarkeit mit den Bestimmungen der oben genannten CFD-Allgemeinverfügung.”
- [ESMA35-243228190-8024](https://www.esma.europa.eu/sites/default/files/2026-02/ESMA35-243228190-8024_-_Public_statement_on_derivatives_in_scope_of_the_CFD_product_intervention_measures.pdf) (**200**, 24 February 2026, p. 1) says the EU temporary measures “were subsequently replaced by permanent national product intervention measures mirroring the ESMA temporary measures.” The [accompanying press release](https://www.esma.europa.eu/press-news/esma-news/esma-reminds-firms-their-obligations-under-cfd-product-intervention-measures) (**200**) calls them “the existing national product intervention measures on CFDs adopted by national competent authorities.” This is 2026 evidence of continued national application, not a Germany-specific reissue.
- The [2025 BaFin annual report, consumer protection chapter](https://www.bafin.de/DE/die-bafin/publikationen-daten/jahresbericht/jahresbericht-2025/schlaglichter-praxis/verbraucherschutz/verbraucherschutz_node.html) (**200**) discusses a different intervention (turbos), not an extension or lifting of the 2019 CFD measure. The 2026 search and revocation search below surfaced no German lifting or replacement.
- **Conclusion:** the original German measure was permanent from the outset; the sources support treating it as still applicable in November 2026, not as needing renewal. **Unverified — obtain written confirmation from BaFin WA 35 that the 2019 Tenor has not been amended, suspended or revoked as of 2026-11-25** (no Germany-specific 2026 status certification was read).

### V-01 retrieval log

For the search rows, **A** = `https://www.bafin.de/SiteGlobals/Forms/Suche/Expertensuche/Expertensuche_Formular.html?documentType_=Basepage+News+Publication&templateQueryString=`. Append the exact suffix below.

| URL or exact suffix | Observed response |
|---|---|
| `https://www.bafin.de` | `web_fetch` 200 final `/DE/home_node.html`; its links exposed the live advanced-search form |
| A + `CFD` | `web_fetch` 200, 116 results; linked the German instrument; Node 403 |
| A + `Produktintervention` | `web_fetch` 200, 38 results; Node 403 |
| A + `Allgemeinverf%C3%BCgung` | `web_fetch` 200, 355 results; Node 403 |
| A + `CFD+Allgemeinverf%C3%BCgung` | `web_fetch` 200; instrument, guidelines and separate futures measure surfaced |
| A + `CFD&zeitraum=zeitraum_thisYear` | `web_fetch` 200; four results, none a CFD lifting notice |
| `https://www.bafin.de/SiteGlobals/Forms/Suche/Servicesuche_Formular.html?nn=7846622&resourceId=7846538&input_=7846622&pageLocale=de&templateQueryString=CFD` | `web_fetch` 404 |
| `https://www.bafin.de/SiteGlobals/Forms/Suche/Servicesuche_Formular.html?templateQueryString=Produktintervention` | `web_fetch` 404 |
| `https://www.bafin.de/SiteGlobals/Forms/Suche/Servicesuche_Formular.html?templateQueryString=Allgemeinverf%C3%BCgung` | `web_fetch` 404 |
| `https://www.bundesanzeiger.de/pub/de/search?query=CFD` | Redirect to `/pub/error?0`, final `web_fetch` 200, not results |
| `https://www.bundesanzeiger.de/pub/de/search?query=Allgemeinverf%C3%BCgung%20CFD` | Redirect to `/pub/error?1`, final `web_fetch` 200, not results |
| `https://www.bundesanzeiger.de/pub/de/suche-amtlicher-teil` | `web_fetch` 200 at `?2`, Node 200 at `?0`; form with Bekanntmachungen category, no results obtained |
| `https://www.bafin.de/SharedDocs/Veroeffentlichungen/DE/Aufsichtsrecht/Verfuegung/vf_190723_allgvfg_CFD.html` | guessed path, `web_fetch` 404 |
| `https://www.bafin.de/SharedDocs/Veroeffentlichungen/DE/Aufsichtsrecht/Verfuegung/vf_190723_allgvfg_cfd.html` | guessed path, `web_fetch` 404 |
| German `vf_190801_allgvfg_Differenzgeschaefte.html` and WpHG § 15 (links above) | `web_fetch` 200 for each; Node returned 403 for the German order, whose Tenor was read via `web_fetch` |
| [DDG revocation search](https://html.duckduckgo.com/html/?q=BaFin+2026+%22CFD-Allgemeinverf%C3%BCgung%22+aufgehoben) and [BaFin perpetual-futures search](https://html.duckduckgo.com/html/?q=site%3Abafin.de+%22perpetual+futures%22+CFD+2026) | `web_fetch` 200 each; old guidance coverage / no results, respectively |

The official BaFin notice itself resolves the publication-text gap. The Bundesanzeiger responses are access results, not evidence of nonpublication.

## V-24 — statutory boundary narrowed; classification of the challenge and fee unresolved

### Sources and consequences

- [WpIG § 2(2)](https://www.gesetze-im-internet.de/wpig/__2.html) (**200**) lists, inter alia, “die Vermittlung von Geschäften über die Anschaffung und die Veräußerung von Finanzinstrumenten (Anlagevermittlung)” (no. 3) and “Anschaffen oder Veräußern von Finanzinstrumenten für eigene Rechnung als Dienstleistung für andere” (no. 10(c)). No. 10 also covers market-making, systematic internalisation and specified HFT. [WpHG § 2](https://www.gesetze-im-internet.de/wphg/__2.html) (**200**) has its services list in **(8)**, not (2); (2) defines money-market instruments. Its (8) distinguishes own-account transactions “die keine Dienstleistung für andere im Sinne des Satzes 1 Nr. 2 darstellt (Eigengeschäft)”. [WpIG § 15(3)–(5)](https://www.gesetze-im-internet.de/wpig/__15.html) (**200**) makes even *Eigengeschäft* subject to permission in specified cases; own funds do not by themselves create a licence exemption.
- [GewO § 34f(1)](https://www.gesetze-im-internet.de/gewo/__34f.html) (**200**) covers “Anlagevermittlung” or “Anlageberatung” within the stated exceptions for open/closed fund units or shares and “Vermögensanlagen im Sinne des § 1 Absatz 2 des Vermögensanlagengesetzes”. It is not a general CFD, trading or challenge permit.
- [FTMO’s public product description](https://ftmo.com/de/how-it-works/) (Node **200**) says: “Sie handeln weiterhin mit simuliertem Kapital, verdienen aber nun einen Anteil an Ihren simulierten Gewinnen.” For its 2-Step product it says: “Erhalten Sie eine Rückerstattung von 100 % Ihrer anfänglichen Gebühr bei Ihrer ersten Belohnungsauszahlung.” This shows how one provider describes the model, not what legally binds it or how it funds the payout. **Unverified — read the executed evaluation and payout terms for the product being assessed.**
- Distinguish the two legs. Selling access to a simulation is not itself executing real trades for the firm’s own account, and simulated orders alone do not show brokerage, execution or portfolio management for a client. Separate live trades for the firm's own risk can be own-account activity. The real cash-payout contract still needs analysis on its terms: a cash-settled claim tied to market-price differences could itself raise a financial-instrument question even if the provider never executes the simulated trades (WpIG § 2(5), (8); WpHG § 2(3), (4)). A performance reward based on simulated P&L is not, by that label alone, a derivative or investment service.
- [Belgian FSMA warning](https://www.fsma.be/en/warnings/fsma-warns-consumers-against-shadow-investment-game) (**200**, 07.03.2024): “The consumer never makes any actual trades. He or she plays on a demo account with the prop trading firm.” It describes a variant where the firm may copy trades and pay a commission if a copied trade profits. Its “shadow investment game” wording is not BaFin’s position, a German court’s classification, or evidence that every provider copies trades.

### The fee under BGB § 762

[BGB § 762(1)](https://www.gesetze-im-internet.de/bgb/__762.html) (**200**):
> “Durch Spiel oder durch Wette wird eine Verbindlichkeit nicht begründet. Das auf Grund des Spieles oder der Wette Geleistete kann nicht deshalb zurückgefordert werden, weil eine Verbindlichkeit nicht bestanden hat.”

- If the fee is a stake owed **by reason of** a *Spiel/Wette*, § 762(1) does not create an enforceable fee debt; the same issue applies to a payout owed only by reason of the game or wager. An already-paid stake is **not** recoverable merely because the obligation never arose. § 762(2) extends this to, among other things, a later acknowledgment of a losing party’s game or betting debt. The bar in (1) sentence 2 does not decide other grounds for recovery.
- If the fee instead buys a genuinely separate simulator or evaluation service, § 762 does not automatically make that price unenforceable or refundable. The actual fee/payout terms and the role of skill versus market movements matter; neither “fee” nor “profit share” settles the classification. [GlüStV 2021 § 3(1)](https://www.gesetze-bayern.de/Content/Document/StVGlueStV2021-3) (**200**) separately addresses a fee for a chance to win where the result “ganz oder überwiegend vom Zufall abhängt”; that public-law test is not a ruling on the civil-law classification of this challenge.
- [WpHG § 99](https://www.gesetze-im-internet.de/wphg/__99.html) (**200**) says for qualifying financial forward/derivative claims with a qualifying commercial counterparty, “kann der Einwand des § 762 des Bürgerlichen Gesetzbuchs nicht erhoben werden.” It expressly includes § 2(3) derivatives, which include financial CFDs. Do not apply this exception to a paid simulator without first establishing that the claim is from such a transaction.

### Search record and remaining checks

| Search or checked source | Outcome |
|---|---|
| A + `Prop-Trading`, `Prop%20Firms`, `Challenge%20Fees`, `Trading-Challenges` | `web_fetch` 200 for each (broad result facets); Node 403 for each; Node also 403 for A + `BaFinJournal` and `Jahresbericht` |
| A + `%22Prop+Trading%22+OR+%22Challenge+Fees%22+OR+%22Trading-Challenges%22+OR+FTMO` | `web_fetch` 200; “Keine Treffer” |
| [BaFin-domain phrase search](https://html.duckduckgo.com/html/?q=site%3Abafin.de+%22prop+trading%22+OR+%22challenge+fees%22+OR+%22trading-challenges%22); [BaFinJournal query](https://html.duckduckgo.com/html/?q=site%3Abafin.de+BaFinJournal+Prop-Trading+Challenge) | `web_fetch` 200 each; no exact phrase hit / no relevant journal article surfaced in inspected hits. [Journal compendium lead](https://www.bafin.de/SharedDocs/Veroeffentlichungen/DE/Fachartikel/2024/fa_bj_2407_bafinjournal_kompakt.html) 404. Annual report consumer chapter linked above (200) gives no challenge position. |
| [Challenge judgment search](https://html.duckduckgo.com/html/?q=%22Prop+Trading%22+%22Challenge%22+Urteil+Gl%C3%BCcksspiel+Deutschland); [fee + § 762 search](https://html.duckduckgo.com/html/?q=Prop-Trading+Challenge+Geb%C3%BChr+Urteil+Gl%C3%BCcksspiel+%C2%A7+762); [dejure § 762 index, first page](https://dejure.org/dienste/lex/BGB/762/1.html) | `web_fetch` 200 each; no on-point German decision located. Node 200 for dejure; its page identifies 501 decisions across 11 pages, and the inspected first page has no FTMO/challenge/prop-trading match. |

**Unverified — request BaFin’s written WpIG perimeter assessment of the actual evaluation and payout terms.** The public searches did not establish a BaFin position.

**Unverified — obtain a German court decision applying § 762 to materially equivalent challenge terms.** The statutes establish the consequences if the fee is a stake, not that this fee is one or that it must be returned. No German legality clearance follows from the sources read.
