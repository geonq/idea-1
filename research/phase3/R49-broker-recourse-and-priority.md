# R49 — Broker recourse, the consumer-rate benchmark, and pledge priority

Public-source verification for [EVIDENCE_REGISTER.md § C](../../EVIDENCE_REGISTER.md): V-02, V-05 and V-19.
**Fetch date for every external URL below: 2026-11-25.** PDF line wraps and discretionary hyphens are joined in quotations.

| Task | Verdict |
| --- | --- |
| V-02 | IBKR Ireland expressly claims the post-liquidation deficit, subject to law. Consorsbank's product conditions and risk disclosure support recourse. comdirect's published repayment terms support recourse, but its individual credit agreement remains unread. |
| V-05 | Latest ECB German consumer-loan APRC: **8.91% (September 2026, provisional)**. At 17.28%, the literal double is not reached, but the excess is within the BGH's 90–100% band. No margin-specific legal ceiling verified. |
| V-19 | § 1209 ranks valid pledges by creation time. An effectively excluded claim pledge never arises and cannot defeat set-off. Do not infer either that every exclusion is effective or that set-off itself ranks under § 1209. |

## V-02 — Liability remaining after liquidation

### Interactive Brokers Ireland Limited (IBIE)

[IBIE Client Agreements](https://www.interactivebrokers.ie/en/accounts/forms-and-disclosures-client-agreements.php), rendered in a browser, links directly to the [Customer Agreement PDF, form 4750, 2 November 2026](https://ndcdyn.interactivebrokers.com/Universal/servlet/Registration_v2.formSampleView?formdb=4750) (HTTP 200, 82 pages).
The previously guessed `/en/general/about/customer-agreements.php` paths on [Ireland](https://www.interactivebrokers.ie/en/general/about/customer-agreements.php) and [US](https://www.interactivebrokers.com/en/general/about/customer-agreements.php) each returned HTTP 404; neither blocks the linked IBIE form.

**§ 4.A.vi, “Liquidation of Positions and Offsetting Transactions,” PDF p. 23** (liquidation triggers start on p. 22):
> Unless otherwise required by Applicable Law, the Client shall be liable and will promptly pay IBIE for any deficiencies in the Client's account that arise from such liquidation or remain after such liquidation.

**Reading:** Yes under the ordinary IBIE margin clause; liquidation is not a liability cap. Do not extend that answer to protected products: the same PDF, Schedule 1 § 8(b)(i), p. 46, preserves retail CFD negative-balance protection under the applicable measure; Schedule 4 § 1(a)–(b), p. 57, excludes qualifying additional-payment obligations for German-domiciled retail futures clients.

### comdirect (Commerzbank AG)

The old [service URL](https://www.comdirect.de/cms/service/wertpapierkredit.html) returned HTTP 404. The [live Wertpapierkredit page](https://www.comdirect.de/kredit/wertpapierkredit.html) returned HTTP 200 and says the contract is supplied in the customer's PostBox after review. Its [application link](https://www.comdirect.de/tx/index.jsp?ziel=wertpapierkredit) ended at a login page (HTTP 200, not a public PDF or an HTTP 403).
The [public forms index](https://www.comdirect.de/hilfe-service/formulare-wichtige-verbraucherinformationen.html) links the [November 2026 general terms](https://www.comdirect.de/cms/docs/cori6762.pdf) and [general consumer-credit information](https://www.comdirect.de/cms/docs/cori12361.pdf), both HTTP 200; neither is the individual Wertpapierkredit agreement.

**Contractual fallback: general terms, A.I § 19.6, p. 7** (“Abwicklung nach einer Kündigung”):
> Im Falle einer Kündigung ohne Kündigungsfrist wird die Bank dem Kunden für die Abwicklung (insbesondere für die Rückzahlung eines Kredites) eine angemessene Frist einräumen, soweit nicht eine sofortige Erledigung erforderlich ist (zum Beispiel bei der Kündigung des Scheckvertrages die Rückgabe der Scheckvordrucke).

**Reading:** The consumer-credit PDF expressly includes this Wertpapierkredit under “Rückzahlungsvarianten,” p. 5, and describes repayment of outstanding drawings plus accrued interest after termination and acceleration. It also describes collateral realisation on default (p. 6, “Zahlungsverzug/Sicherheitenverwertung”). This and [§ 488(1) BGB](https://www.gesetze-im-internet.de/bgb/__488.html) support recovery of the unpaid remainder, not a verified express post-sale deficiency clause.
**Unverified —** read the repayment and collateral-realisation provisions in the actual comdirect Wertpapierkredit agreement supplied via PostBox.

### Consorsbank (BNP Paribas S.A. Niederlassung Deutschland)

The [official AGB index](https://www.consorsbank.de/web/Service/AGB?icid=FOO-15) links the [AGB and consumer information PDF in force on the fetch date](https://www.consorsbank.de/content/dam/de-cb/b2c/content/pdf/transversal/agb/CW.80.001_402-OL_AGB-NK-inkl.-Verbraucherinfo.pdf) (HTTP 200, cover says effective 1 June 2026; index says valid through 15 December 2026).

**Contractual product conditions B.IV § 2(2), p. 41** (“Wertpapierkredit als eingeräumte Überziehung”):
> Zudem kann der Erlös aus einem Verkauf deutlich geschmälert werden, wenn der Kunde die Papiere in einem Börsentief verkaufen muss, sodass der erlöste Betrag deutlich geringer als die in Anspruch genommene Überziehung sein kann.

**Reading:** The clause acknowledges a sale shortfall, but does not itself order payment. The official [Wertpapierkredit page](https://www.consorsbank.de/web/Finanzieren/Wertpapierkredit), “Rechtliche Hinweise / Risikohinweise zum Wertpapierkredit,” expressly says after describing termination and sale: “Der in Anspruch genommene Kreditbetrag inklusive angefallener Zinsen muss in jedem Fall vollständig zurückgezahlt werden.” This is an explicit product disclosure, not the individual agreement.
The PDF refers to additional individual terms at B.IV § 2(3); the [application link](https://www.consorsbank.de/web/Mein-Konto-und-Depot/Depot/Wertpapierkredit) returns a login page (HTTP 200). **Unverified —** read the individual agreement referred to in § 2(3) for an express contractual residual-debt sentence.

## V-05 — Current proxy and the BGH comparison

**Official observation:** [ECB MIR API, September 2026 onward](https://data-api.ecb.europa.eu/service/data/MIR/M.DE.B.A2B.A.C.A.2250.EUR.N?startPeriod=2026-09&format=csvdata) (HTTP 200) returned September as its only/latest row. Verbatim CSV fields `TIME_PERIOD,OBS_VALUE,OBS_STATUS`: `2026-09,8.91,P`.
Series **`MIR.M.DE.B.A2B.A.C.A.2250.EUR.N`**, 8.91% p.a. APRC, Germany, household/NPISH new euro consumer lending. The [ECB series page](https://data.ecb.europa.eu/data/datasets/MIR/MIR.M.DE.B.A2B.A.C.A.2250.EUR.N) reports an update on 2 November 2026.
The API's coverage expressly excludes revolving loans, overdrafts, and convenience and extended credit-card debt. It pools loan sizes; it is neither a small-ticket cut nor a securities-backed margin rate.

**BGH, 13 March 1990, XI ZR 252/89, BGHZ 110, 336–342**, [public reproduction, reasons II.1, para. 16](https://www.anwalt24.de/urteile/bgh/1990-03-13/xi-zr-252_89) (browser HTTP 200; static fetch HTTP 403):
> Wichtigste Bewertungsgrundlage ist dabei ein Vergleich des effektiven Vertragszinses mit dem marktüblichen Effektivzins

**Para. 18, excerpts:**
> Der Bundesgerichtshof bejaht ein auffälliges Mißverhältnis zwischen Leistung und Gegenleistung grundsätzlich erst dann, wenn der Vertragszins rund doppelt so hoch ist wie der Marktzins

> Da es sich bei der Überschreitung um 100% nicht um eine starre Grenze, sondern nur um einen Richtwert handelt, ist die Anwendung des § 138 Abs. 1 BGB auch noch zu billigen, wenn die relative Zinsdifferenz zwischen 90% und 100% liegt und die von der Bank festgelegten sonstigen Kreditbedingungen die Belastung des Kreditnehmers ins Untragbare steigern

**Official headnote as reproduced there** (see also para. 23):
> Bei der Prüfung des auffälligen Mißverhältnisses zwischen Leistung und Gegenleistung beim Ratenkreditvertrag kommt einem absoluten Zinsunterschied von 12 Prozentpunkten zwischen Vertrags- und Marktzins eine ähnliche Richtwertfunktion zu wie einem relativen Unterschied von rund 100 %.

**Application:** Compare effective rates for comparable loans at contract formation (para. 14 records the market rate at contract formation; paras. 16–18 compare effective instalment rates). Relative excess = `(contract APR / comparable market APR − 1) × 100%`; absolute difference = contract APR minus market APR in percentage points.
Assuming 17.28% is an effective annual rate: `2 × 8.91% = 17.82%`; `17.28 / 8.91 ≈ 1.9394×`; excess **93.94%**, absolute spread **8.37 pp**. Thus it is 0.54 pp below literal double and below 12 pp on this proxy, but inside the 90–100% band: no safe harbour or finding of usury follows.
The 17.28% modeled rate equals twice 8.64%, not twice the latest 8.91% observation (see `EVIDENCE_REGISTER.md:98`, C-14).
**Unverified —** obtain a contract-date effective-rate benchmark matched to the proposed margin credit's size, security, draw structure and borrower risk before using § 138 BGB as a pricing constraint.
**Unverified —** read a ruling applying XI ZR 252/89 to a comparable securities-backed margin facility before treating its instalment-loan benchmarks as dispositive there.

## V-19 — Creation, rank and set-off are distinct

[§ 1209 BGB, Rang des Pfandrechts](https://www.gesetze-im-internet.de/bgb/__1209.html), full text:
> Für den Rang des Pfandrechts ist die Zeit der Bestellung auch dann maßgebend, wenn es für eine künftige oder eine bedingte Forderung bestellt ist.

[§ 1274(2) BGB](https://www.gesetze-im-internet.de/bgb/__1274.html), full subsection:
> Soweit ein Recht nicht übertragbar ist, kann ein Pfandrecht an dem Recht nicht bestellt werden.

[§ 399 BGB](https://www.gesetze-im-internet.de/bgb/__399.html), full text:
> Eine Forderung kann nicht abgetreten werden, wenn die Leistung an einen anderen als den ursprünglichen Gläubiger nicht ohne Veränderung ihres Inhalts erfolgen kann oder wenn die Abtretung durch Vereinbarung mit dem Schuldner ausgeschlossen ist.

[§ 1273(2) BGB](https://www.gesetze-im-internet.de/bgb/__1273.html) applies the movable-pledge rules correspondingly to rights, subject to its stated exceptions (not § 1209). [§ 1280 BGB](https://www.gesetze-im-internet.de/bgb/__1280.html) adds notice to the debtor for a claim transferable by assignment agreement; notice does not cure non-transferability.

**E-31 —** [Scalable Capital Kundendokumente, November 2026, B § 15.2, p. 41](https://de.scalable.capital/cockpit/api/pdf/legal-document/terms-and-conditions?branch=GERMANY&version=20261120&diff=false):
> Die Kundin oder der Kunde darf Ansprüche, die nicht auf Geld gerichtet sind, gegen Scalable Capital aus der Geschäftsverbindung nicht an Dritte abtreten, verpfänden oder anderweitig übertragen.

**E-32 —** [comdirect November 2026 terms, B.I Trading § 20.5, p. 14](https://www.comdirect.de/cms/docs/cori6762.pdf#page=14), not A.I § 20.5 (deposit protection):
> Die Abtretung und/oder Verpfändung der Ansprüche des/der Inhaber(s) von Konten und Depots gegen comdirect aus der Geschäftsbeziehung sind ausgeschlossen. Das Abtretungsverbot gilt für sämtliche Ansprüche, insbesondere für solche im Hinblick auf Kontoguthaben, Kredite und Wertpapiere.

**Creation:** If the relevant claim is effectively non-transferable, the lender cannot create a pledge of that claim under §§ 399 and 1274(2). There is then no lender security interest in that claim to prevail over a valid set-off. E-31 is limited to non-money claims; E-32 is broader on its face but is an exclusion concerning claims against comdirect, not by itself a determination of proprietary rights in underlying securities.
**Validity caveat:** [§ 308 no. 9(a) BGB](https://www.gesetze-im-internet.de/bgb/__308.html) bars standard-form assignment exclusions for money claims within its scope, with an express exception for payment-services framework claims; no. 9(b) addresses other rights by an interests test. [Art. 229 § 60 EGBGB](https://www.gesetze-im-internet.de/bgbeg/art_229__60.html) preserves the earlier rule for relationships formed before 1 October 2021. **Unverified —** assess the exclusion for the exact claim and customer contract under applicable AGB control, including any separate pledge ban.

**Rank:** Yes, an earlier valid pledge ranks ahead of a later valid pledge over the same asset or right (§ 1209, and § 1273(2) for rights). This can include an earlier broker pledge (compare comdirect A.I § 14.1–2, p. 6), even if its secured debt is future or conditional. The relevant date is creation of the pledge, not signing of the later loan or maturity of the debt.
**Set-off:** [§ 387 BGB](https://www.gesetze-im-internet.de/bgb/__387.html) addresses mutual claims; [§ 406 BGB](https://www.gesetze-im-internet.de/bgb/__406.html) shows that even assignment does not automatically defeat a debtor's set-off. Neither an earlier nor a later pledge date answers the set-off question by itself. Do not treat a broker's lien and its set-off as the same right.
**Negotiated route, not in standard terms:** The broker would have to agree to lift the effective exclusion, permit creation of the security, and address its own pledge and set-off separately (e.g. release/subordination and a set-off waiver for that collateral). **Unverified —** obtain and review a signed broker–client–lender agreement covering the specific collateral and both broker rights.
