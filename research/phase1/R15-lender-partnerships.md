# R15 — Lender partnership strategy

Priority P1. Depends on R2 (M0/M1), R4 (price corridor), R3 (enforcement), R10 (cold start).
Status: **drafted, self-reviewed only.** Evidence ids refer to `EVIDENCE_REGISTER.md`.
Labels: **[V]** = fetched 2026-11-24 and quoted; **[A]** = assumption (R19-style), not evidence.

Question: for a German bank/Sparkasse that already holds the customer and the securities
deposit, what does the approval chain look like, what would it demand, and which institution
types are reachable at all?

Headline: **A bank can lawfully say yes only to a product it already sells (Wertpapierkredit at
3.75–7.55 %, E-37–E-39). The platform's reachable role is the outsourcing vendor / M0 software
(R2), not the lender's product owner.** The credit committee's answer to the founder's concept
is predicted by the price corridor (C-09), not by the approval process.

---

## 1. Approval chain inside a German institution

| Step | Who | What the text says | Status |
|---|---|---|---|
| 1 New-product decision | Market-independent unit | MaRisk AT 8.1 Tz. 3: „Bei der Entscheidung, ob es sich um Geschäftsaktivitäten in neuen Produkten oder auf neuen Märkten handelt, ist ein vom Markt bzw. vom Handel unabhängiger Bereich einzubinden." | **[V]** |
| 2 Concept + test phase | Product owner with Risikocontrolling, Compliance, Revision | AT 8.1 Tz. 5: „…sind auch die Risikocontrolling-Funktion, die Compliance-Funktion und die Interne Revision zu beteiligen." Tz. 4: for credit „kann je nach Komplexität auch eine Testphase Grundlage des Konzeptes sein" | **[V]** |
| 3 Management approval | Geschäftsleiter (Vorstand) | Tz. 6: „Das Konzept und die Aufnahme der laufenden Geschäftstätigkeit sind von den zuständigen Geschäftsleitern zu genehmigen"; delegable with clear rules | **[V]** |
| 4 Credit votes (per loan) | Markt + Marktfolge | BTO 1.1 Tz. 2: „zwei zustimmende Voten der Bereiche Markt und Marktfolge"; Marktfolge cannot be outvoted | **[V]** |
| 5 Legal review | independent of market | BTO Tz. 6: „Wesentliche Rechtsrisiken sind grundsätzlich in einer vom Markt und Handel unabhängigen Stelle (z. B. der Rechtsabteilung) zu überprüfen." | **[V]** |
| 6 Supervisory board / Verwaltungsrat | Aufsichtsorgan | Only through strategy/risk reporting (AT 3.2); no product-specific rule read | [A] |
| 7 Sparkassen-specific | Sparkassenverband / Haftungsverbund, Sparkassengesetz, Verbund-service providers (Finanz Informatik) | not fetched; the Verbund usually supplies the IT and the credit scoring | [A], **Unverified:** one Sparkasse outsourcing/product policy |

Source (all [V] rows): MaRisk Rundschreiben 06/2026 (BA), Stand 30.06.2026,
`bundesbank.de/resource/blob/825336/…/2026-06-30-rundschreiben-data.pdf`, pp. 32–43,
accessed 2026-11-24, confidence verified (law as written; **practice not evidenced**).

Reading: five internal functions can each veto. The product must therefore survive Compliance
(§ 505d anytime-termination, § 505a affordability, R3) and Risk (R4) before the Vorstand sees it.
A start-up has no lever on steps 1–5 other than evidence.

## 2. Which notification applies

| Trigger | Notification to BaFin | Evidence |
|---|---|---|
| **New credit product** | **None found.** AT 8.1 is an internal process; the § 24(1) KWG list (Nr. 1–20) read contains no "new product" item. A Sparkasse launching a Wertpapierkredit variant notifies nobody in advance | `gesetze-im-internet.de/kredwg/__24.html`, accessed 2026-11-24; **[V]** for Nr. 1–20 except Nr. 14 text truncated; confidence high |
| **Material outsourcing (wesentliche Auslagerung)** | § 24(1) Nr. 19 KWG: the institute must notify „die Absicht einer wesentlichen Auslagerung und deren Vollzug sowie wesentliche Änderungen und schwerwiegende Vorfälle" **unverzüglich** | same URL, **[V]**, high |
| Outsourcing contract content | § 25b(3) KWG: written agreement incl. Weisungs- und Kündigungsrechte, BaFin audit and information rights; MaRisk AT 9 Tz. 7 lists 14 mandatory clauses (a–n) for material outsourcing | `…/kredwg/__25b.html` **[V]**; MaRisk AT 9 **[V]** |
| Outsourcing register | § 25b(1) KWG: Auslagerungsregister for **all** outsourcings, material or not | **[V]** |
| ICT service (software, hosting) | MaRisk AT 9 Tz. 1: ICT services under DORA Art. 3 Nr. 21 / Art. 28–30 „fallen nicht in den Anwendungsbereich des AT 9" — they go through the DORA third-party regime instead | **[V]**; DORA text itself not read here — **Unverified:** DORA Art. 28(3) register of information and Art. 28(2) notification wording |
| Not outsourcing | „einmaliger oder gelegentlicher Fremdbezug"; services a bank could not itself provide (AT 9 Tz. 1) | **[V]** |

Consequence for the platform: credit assessment, servicing or monitoring done *for* the bank
are likely **material outsourcing** (risk analysis, Tz. 2) → a BaFin notification by the bank,
a 14-point contract, exit strategy (Tz. 6), audit rights for a start-up with no audit history.
Pure software licensed as a tool is a DORA ICT service. Which category applies is the bank's
own risk analysis — **the platform cannot know in advance** [A].

Also: AT 9 Tz. 4 allows outsourcing only to a firm "nach dem Recht seines Sitzlandes zur Ausübung
der ausgelagerten Aktivitäten … befugt" — a platform that *brokers loans* needs the § 34i/BGB
§ 655a position (M1, R2), not nothing.

## 3. What the bank would demand (term sheet)

Everything in this table is **[A]** — no German bank's actual term sheet was obtained (V-new:
ask one Sparkasse credit-risk officer under NDA). The items follow from the verified process above and
from EBA loan-origination guidelines (page fetched, text not read: `eba.europa.eu/…/guidelines-loan-origination-and-monitoring`, 2026-11-24, **Unverified**).

| Demand | Why (derived) | Founder can meet it? |
|---|---|---|
| KPI history: PD by cohort, roll rates, cure rates, vintage curves | Marktfolge needs a rating basis (BTO 1.4 Risikoklassifizierung) | **No** — no book exists (§ 6) |
| Capital / own funds of platform | outsourcing exit capacity; AT 9 Tz. 4 "no Empty Shell" | Seed round only |
| Loss guarantee or first-loss tranche (e.g. 5–15 % of the book) | the bank has no default data and will price its own tail [A, R19-style] | Only if funded; first-loss of 10 % on a €5m pilot = €500k |
| Hard purpose and collateral rules | pledge/§ 505d(2) positions (R3) | Possible only on a broker that allows pledge (C-08: none of three) |
| Pricing ≤ 2 × comparison rate | BGH XI ZR 252/89 (E-29); product must clear 8.64 % × ~1.9 | Cannot clear loss-covering price (C-09) |
| DORA/BaFin-grade controls | Art. 28–30 DORA; AT 9 Tz. 7 | Costly; BUILD_SPEC R23 |

## 4. Plausible first partners — and structurally impossible ones

| Type | Example | Verdict | Evidence |
|---|---|---|---|
| Direct brokers with own bank licence | Scalable Capital (Scalable Credit **3.75 %/4.75 %**), comdirect (**6.55 %**), Consorsbank (**7.55 %**) | **Partner of the substitute, not of the concept**: the securities-backed loan already exists at a lower price, with the broker's own bank as lender; AGB exclude assignment/pledge (E-31, E-32) | E-37–E-39 **[V]**; E-31/E-32 **[V]** |
| Sparkasse/Landesbank with Wertpapierkredit | existence by category | **Possible as outsourcing client** for M0 software (underwriting analytics, monitoring); **not** as buyer of the concept | existence of Wertpapierkredit at DE banks: E-38/E-39 **[V]**, specific Sparkasse terms **not fetched** (sparkasse.de URL returned 404 on 2026-11-24) |
| Private bank with Lombard desk | category | Plausible for a **pilot of M0** with high-net-worth cohort; Lombard loans have no purpose test, so the product is a rate/UX arbitrage | assumption |
| Retail bank with a broker partner | DKB-type | possible *only* if the broker allows a third-party close-out → C-08 says no on 3 terms | E-31/32 **[V]** |
| BaaS lending provider (white-label) | **Solaris**: „White-Label-Lösung", „Initiale Unterzeichnungs- und Bonitätsprozess kann von Ihnen oder von uns durchgeführt werden", „Risk-Sharing-Modell"; partner types include „Kreditvermittler" | The **one lender-side channel a start-up can reach without own permission**: consumer-loan API with the BaaS bank as lender, platform as Darlehensvermittler (M1). Purpose-restricted loan to trade is a product Solaris has not advertised | `solarisgroup.com/de/services/consumer-lending/`, 2026-11-24 **[V]**, high for the page; willingness **unverified** |
| BaaS brokerage with bank | **Upvest** BYOL/TOL models (above) | Broker side, see R16; lender side none | R16 |
| Credit marketplaces | auxmoney-type | would need securitisation capacity; not screened | not fetched |
| **Structurally impossible** | (a) a bank whose Verbund IT forbids a third-party credit decision (assumption); (b) any institution that must ask the **Aufsichtsorgan** to bless a first-of-its-kind retail leveraged product; (c) institutions bound by Sparkassen-/Genossen-Verbund product catalogues | no source — flagged [A] | [A] |

## 5. Which routes are closed by law, not by taste

* A bank cannot give the platform the **credit decision** (Leitungsaufgabe; AT 9 Tz. 4: the
  Geschäftsleitung's tasks cannot be outsourced). Platform = input, not decider.
* A bank cannot rely on the platform's **close-out right** unless the broker grants it (C-08).
* The bank bears the credit risk by law; whatever the platform guarantees is a contract between
  platform and bank, and a guarantee from a thin start-up is worth its capital.

## 6. Cold-start reality

Banks see no default history. A rational credit committee will ask for, in order:
1. **Vintage data**: at least 12–24 months of originations with 90+ dpd, by score band, from a
   *comparable* population. [A: 24 months is the common convention in retail credit; no source fetched.]
2. **Out-of-sample proof** of the score: Gini/AUC on a holdout; the R10 § 2 cold-start wall
   means the data cannot lawfully be collected without a lender (R24 lawful basis).
3. **Customer-level affordability evidence** (§ 505a): income, Schufa, PSD2 statements.
4. **Loss-absorbing capacity**: capital or first-loss money behind the platform.
5. **Broker data rights**: positions/margin events feed — C-08 says brokers expose none.

**Milestone that makes the first conversation real** [A]: a written, signed **letter of intent from
one broker** to allow (i) read-only position feed and (ii) pre-authorised mechanical reduction
instruction — plus **a funded pilot of ~€1m** under an existing lender's licence with 100–300
customers, run as M0/M1, that produces 12 months of cohort data. Neither exists; the first is
the C-08 falsifier, the second needs money the founder has not shown (R30).

Fallback milestone with no broker: **a Sparkasse proof-of-concept as outsourcing client** for
affordability analytics on *existing* Wertpapierkredit customers (their data, their risk). Cost:
months of AT 8.1/AT 9 process; benefit: real default history *of their book*, no new licence.

## 7. Three questions the credit committee asks first

1. "At what price does this product earn its loss — and is that price within twice the market
   comparison rate?" (C-09: needs 18.5–47.4 % against a 7.5–15.1 % ceiling on the identical product and 17.3 % at the peer rate; the answer is no.)
2. "What do we recover when the customer's position is closed and the debt survives?"
   (R3: no third-party close-out right; broker cash is only a deposit claim, E-36.)
3. "Who stands behind the first 10 % of losses, and on what track record?" (cold start: none.)

## 8. Next verification steps

| Id | Check | Method |
|---|---|---|
| V-new1 | Does a Sparkasse's Wertpapierkredit exclude speculative use? | fetch one Sparkasse's Sonderbedingungen |
| V-new2 | DORA Art. 28 notification duty wording | fetch EUR-Lex 32022R2554 |
| V-new3 | Solaris: would it lend against a securities account? | one written enquiry (falsification meeting, PARTNER_DATABASE § 3) |
| V-new4 | BaFin: any notification on new products? | confirm with MaRisk-Kommentar / BaFin FAQ |
