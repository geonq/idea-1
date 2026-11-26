# R2 — German regulatory classification of each operating model

Phase 1, module S2 (executed by lead; see `DECISION_LOG.md` D-004 for the
takeover). Sources fetched 2026-11-24, quoted verbatim from
`research/sources/`. Every quote below was read in this repository in this
session; file paths are given so a reviewer can re-check without the internet.

Confidence in the classification table: **high** (the decisive clauses are
statutory text, not doctrine). Confidence in capital quantum, timelines and cost
figures: **low–medium** (not yet sourced; listed as verification tasks).

---

## 1. Conclusion first

**There is no permission-free operating model in this concept.** Every version of
the business falls into one of four regulatory boxes, and each box has a
different price:

| # | Model | Who needs what | Initial capital | Verdict |
|---|---|---|---|---|
| M0 | Pure software sold to a licensed lender and a licensed broker; the platform never concludes, never receives client money, never instructs a closure | Nobody needs a permission for the software. The *partners* carry theirs. | €0 for the platform | **Only lawful structure — and it cannot earn commission on the loan or the trade** (§ 5) |
| M1 | Platform brokers a consumer loan from a partner bank; loan is disbursed to the customer | Platform = `Darlehensvermittler` (BGB §§ 655a–655c) **and, if paid for the brokerage, needs a permit under § 34k GewO** — „Wer gewerbsmäßig gegen eine Vergütung … den Abschluss von Allgemein-Verbraucherdarlehensverträgen nach § 491 Absatz 2 des Bürgerlichen Gesetzbuchs … vermitteln … will (Darlehensvermittler), bedarf … der Erlaubnis der zuständigen Behörde"; § 34k(3) No 3 adds an IHK `Sachkunde` exam (E-41) | **€0 fee, but not €0 permit**: a low-cost GewO permit plus exam for paid brokerage; software-only (M0) needs neither | Lawful, but revenue is the § 655c contingent fee only, and it dies on revocation (§ 3, § 6) |
| M2 | Platform onboards retail customers to a broker and is paid per trade | Platform = `Anlagevermittlung`, **WpIG § 2(2) No 3** | **€ 75 000** (no client money) or **€ 150 000** | *This is the model the founder actually describes;* it is a licensed investment firm |
| M3 | Platform grants the credit (alone or with a partner's balance sheet) **so that the customer can trade**, and/or instructs the broker to close positions | Platform = `Wertpapiernebendienstleistung` WpIG § 2(3) No 2 (securities credit) **and** § 2(2) No 9 (`Finanzportfolioverwaltung`) if it decides closures | **€ 750 000** + IFR own funds | The full-concept model. Two permissions, both required (§ 4–§ 5) |

The founder's concept is M2+M3, not M1. M2 already needs a WpIG licence. The
"credit intermediary" framing (M1) is only available if the platform does **not**
introduce customers to the broker for a per-trade payment and does **not** take
part in the closure decision — which removes both the brokerage commission and
the enforcement mechanism, i.e. two of the four revenue lines and the entire
claimed safety feature.

## 2. The clauses that decide it (verbatim)

### 2.1 Lending is a bank business

`research/sources/https_www_gesetze_im_internet_de_kredwg_1_html.txt`, KWG § 1(1):

> „Kreditinstitute sind Unternehmen, die Bankgeschäfte gewerbsmäßig … betreiben.
> Bankgeschäfte sind … **2. die Gewährung von Gelddarlehen und Akzeptkrediten
> (Kreditgeschäft)**"

`…kredwg_32_html.txt`, KWG § 32(1):

> „Wer im Inland gewerbsmäßig … Bankgeschäfte betreiben oder Finanzdienstleistungen
> erbringen will, bedarf der schriftlichen oder elektronischen Erlaubnis der
> Aufsichtsbehörde"

KWG § 32(1) sentence 2 also contains the precedence rule that matters later:

> „Soweit diese Geschäfte durch eine Erlaubnis nach § 15 des Wertpapierinstitutsgesetzes
> gedeckt sind, tritt dahinter der Erlaubnisvorbehalt nach Satz 1 zurück und gilt das
> Unternehmen nicht als Institut im Sinne dieses Gesetzes" — until the €30bn balance-sheet
> threshold is crossed.

**Reading.** A firm that itself lends to consumers is a `Kreditinstitut` and needs a
full KWG licence, with CRR capital, governance and reporting. A firm covered by a
WpIG § 15 permission is *not* a KWG institute, so a € 750k Wertpapierinstitut is
a genuinely cheaper path than a bank licence — but only if all its business is
covered by the WpIG permission (see § 5).

### 2.2 Brokering securities business is a WpIG service

`…wpig_2_html.txt`, WpIG § 2(1)–(2):

> „(1) Ein Wertpapierinstitut ist ein Unternehmen, das gewerbsmäßig … Wertpapierdienstleistungen
> allein oder zusammen mit Wertpapiernebendienstleistungen … erbringt.
> (2) … **3. die Vermittlung von Geschäften über die Anschaffung und die Veräußerung von
> Finanzinstrumenten (Anlagevermittlung)**, 4. … (Anlageberatung), … **9. die Verwaltung
> einzelner oder mehrerer in Finanzinstrumenten angelegter Vermögen für andere mit
> Entscheidungsspielraum (Finanzportfolioverwaltung)**"

**Reading.** Introducing a retail customer to a broker so that the customer buys or
sells instruments, in exchange for a payment, is `Anlagevermittlung` — a
`Wertpapierdienstleistung`, not a technology service. The "we only provide
software and marketing" reading survives only if no payment is tied to the
introduction (M0).

### 2.3 The exact product the founder proposes is a named regulated activity

`…wpig_2_html.txt`, WpIG § 2(3):

> „(3) Wertpapiernebendienstleistungen im Sinne dieses Gesetzes sind … **2. die Gewährung
> von Darlehen oder anderen Krediten an andere für die Durchführung von
> Wertpapierdienstleistungen, sofern das Unternehmen, das die Kredite oder Darlehen
> gewährt, an diesen Geschäften beteiligt ist**"

This is the MiFID II Annex I Section B(2) "securities credit" limb, written into
German law. Two elements:

1. *purpose*: the loan exists so that the borrower can carry out investment
   services (i.e. trade through a broker);
2. *involvement*: the lender is a party to those transactions.

The founder's design satisfies both by construction: the loan is sized,
purpose-restricted and disbursed for the trading account, and the platform is the
party that arranged both legs. There is no reading of "beteiligt" under which a
platform that selects the instrument class, sets the trading limit and receives a
share of the spread is *not* involved.

`…wpig_15_html.txt`, WpIG § 15(1)–(2), (7):

> „(1) Wer im Inland Wertpapierdienstleistungen … oder die Wertpapiernebendienstleistungen
> des § 2 Absatz 3 Nummer 1, 2 und 4 … erbringen will, ohne die in § 32 Absatz 1 Satz 2 des
> Kreditwesengesetzes bestimmte Schwelle zu überschreiten, bedarf einer schriftlichen
> Erlaubnis der Bundesanstalt
> (2) Eine Erlaubnis für die Wertpapiernebendienstleistungen des § 2 Absatz 3 Nummer 1 oder 2
> … kann nur erteilt werden, wenn die Erlaubnis zur Erbringung mindestens einer
> Wertpapierdienstleistung vorliegt oder gleichzeitig erteilt wird; mit Erlöschen oder
> Aufhebung der Erlaubnis für Wertpapierdienstleistungen erlischt automatisch auch die
> Erlaubnis für die Wertpapiernebendienstleistung
> (7) Eine Erlaubnis nach Absatz 1 … kann nicht mit einer Erlaubnis nach § 32 des
> Kreditwesengesetzes … verbunden werden. Für Wertpapierinstitute tritt die Pflicht der
> Erlaubnis nach § 32 des Kreditwesengesetzes hinter die Erlaubnis nach diesem Gesetz zurück."

**Reading.** Securities credit cannot be licensed on its own. It is an *add-on* to
at least one investment-service permission, and it lapses if that permission
lapses. So M3 is never "one permission"; it is at minimum two, held by the same
entity, under the WpIG prudential regime.

### 2.4 Capital

`…wpig_17_html.txt`, WpIG § 17(1):

> „(1) Das Anfangskapital beträgt **1. 750 000 Euro** für ein Wertpapierinstitut, …
> c) das eine Erlaubnis für … **das Wertpapierkreditgeschäft im Sinne des § 2 Absatz 3
> Nummer 2** … beantragt,
> **2. 75 000 Euro** für ein Wertpapierinstitut, das eine Erlaubnis für das Erbringen der
> Anlagevermittlung, Abschlussvermittlung, Finanzportfolioverwaltung, Anlageberatung oder für
> das Platzierungsgeschäft beantragt und dessen Erlaubnis dahingehend beschränkt ist, dass es
> … kein Eigentum oder keinen Besitz an Kundengeldern oder Kundenwertpapieren haben darf,
> **3. 150 000 Euro** bei anderen Wertpapierinstituten"

**Reading.** The cheapest lawful form of the founder's *brokerage* leg is
€ 75 000 (restricted: no client money). The moment the platform itself grants
the securities loan, the floor becomes **€ 750 000**, plus IFR own funds
(K-factor requirement, fixed-overhead requirement), plus a risk function, plus
the governance of an investment firm. On top of that, a second entity holding a
KWG licence is required for any *general* consumer lending (§ 5).

## 3. Model matrix in detail

| Element | M0 software | M1 loan broker | M2 introduce-to-broker | M3 full concept |
|---|---|---|---|---|
| Grants credit | no (partner bank) | no (partner bank) | no | yes, or jointly |
| Paid per introduction to broker | no | no | **yes → WpIG § 2(2) No 3** | yes |
| Purpose-restricted to trading | partner's product | partner's product | — | **yes → WpIG § 2(3) No 2** |
| Instructs/decides closure | no | no | no | **yes → WpIG § 2(2) No 9** |
| Own permission | none | none (GewO § 34c(1) No 2 weggefallen) | WpIG § 15 | WpIG § 15 ×2 + KWG § 32 |
| Capital | € 0 | € 0 | € 75k / € 150k | € 750k + own funds; separate bank entity |
| Consumer-credit duties | lender's | **platform's own** (§ 655a(2): "wie ein Darlehensgeber") | no | platform's own |
| Revenue available | licence fee only | § 655c fee, contingent | inducement-limited commission | all four lines |
| Consumer outcome | unknown, no control | neutral | neutral-to-harmful | harmful by construction (R5) |

### 3.1 The loan-broker duties are not trivial

`…bgb_655a_html.txt`, BGB § 655a(2):

> „Der Darlehensvermittler ist gegenüber dem Verbraucher zusätzlich **wie ein
> Darlehensgeber gemäß § 491a** verpflichtet."

`…bgb_655b_html.txt`, § 655b(1)–(2):

> „(1) Der Darlehensvermittlungsvertrag mit einem Verbraucher bedarf der Textform. Der
> Vertrag darf nicht mit dem Antrag auf Hingabe des Darlehens … verbunden werden. …
> (2) Ein Darlehensvermittlungsvertrag …, der den Anforderungen des Absatzes 1 Satz 1 und 2
> nicht genügt oder vor dessen Abschluss die Pflichten aus Artikel 247 § 13 Absatz 2,
> § 13b Absatz 1 sowie § 18 … nicht erfüllt worden sind, **ist nichtig**."

`…bgb_655c_html.txt`, § 655c:

> „Der Verbraucher ist zur Zahlung der Vergütung … nur verpflichtet, wenn infolge der
> Vermittlung … das Darlehen an den Verbraucher geleistet wird und **ein Widerruf des
> Verbrauchers nach § 355 nicht mehr möglich ist**."

**Reading.** The intermediary contract is form-sensitive to the point of nullity,
and the fee only crystallises after disbursement *and* after the revocation
window. A 0.5% origination commission is therefore a contingent receivable with
a cancellation option held by the customer — in a product whose customers are by
definition the ones most likely to reverse course. This alone breaks the
unit-economics assumption in `R19` (revenue recognised at disbursement is not
revenue).

## 4. Why the cheap route (GewO) is closed

`…gewo_34c_html.txt`, GewO § 34c(1):

> „(1) Wer gewerbsmäßig 1. den Abschluss von Verträgen über Grundstücke, … vermitteln … will,
> **2. (weggefallen)**, 3. Bauvorhaben …"

`…gewo_34f_html.txt`, GewO § 34f(1):

> „(1) Wer **im Umfang der Bereichsausnahmen des § 2 Absatz 6 Satz 1 Nummer 8 des
> Kreditwesengesetzes** oder des § 3 Absatz 1 Satz 1 Nummer 11 des Wertpapierinstitutsgesetzes
> gewerbsmäßig zu 1. Anteilen oder Aktien an … Investmentvermögen, … 2. Anteilen oder Aktien
> an … geschlossenen Investmentvermögen, 3. Vermögensanlagen im Sinne des § 1 Absatz 2 des
> Vermögensanlagengesetzes **Anlagevermittlung … erbringen will (Finanzanlagenvermittler),
> bedarf der Erlaubnis der zuständigen Behörde**"

**Reading.** Two corrections to the founder's implied assumption that loan
brokerage and securities brokerage can be done on a trade-registration:

1. `Darlehensvermittlung` was removed from § 34c GewO (No 2 *weggefallen*). There
   is no trade permit for consumer-loan brokerage at all — the duties are civil
   (BGB §§ 655a–655c) and the supervision, if any, is of the *lender*.
2. § 34f GewO covers only the `Bereichsausnahmen` asset classes — fund units and
   `Vermögensanlagen`. Leveraged trading in shares, indices, futures or CFDs is
   not in that list. So an IHK-registered `Finanzanlagenvermittler` **cannot**
   lawfully introduce customers for the trading this product finances.

The only remaining IHK-adjacent route is `§ 34c GewO` real-estate brokerage,
which is irrelevant. **The GewO option does not exist for this concept.**

## 5. Multiple classifications: the non-combination rule forces an entity split

KWG § 1(1) + § 32(1) and WpIG § 15(7) together mean a single legal entity cannot
hold both a German banking licence and a WpIG investment-firm licence. The
concept needs both:

- a **lender** (general consumer credit = `Kreditgeschäft`, KWG § 1(1) No 2), and
- a **securities-credit / brokerage / closure** entity (WpIG).

Therefore the minimal lawful structure is **two licensed entities** (or one
licensed entity plus a fully outsourced partner bank), which:

| Consequence | Effect |
|---|---|
| Capital | € 750k (WpIG) + bank capital (CRR Art. 12/13, [VERIFY § 33 KWG]) |
| Governance | two boards, two risk functions, two audit relationships, two compliance officers |
| Intra-group arrangements | loan participations, servicing and data flows become regulated outsourcing (§ 25b KWG / WpIG § 24 ff., DORA) |
| Consolidated supervision | the holding becomes a `Finanzholding`/mixed financial holding if it controls both [VERIFY WpIG § 22 ff.] |
| Passporting | the WpIG firm can passport MiFID services; the loan stays German-law and German-consumer-protection bound |

This is the structural answer to H03 (capital-light): "capital-light" is
achievable only by giving up the origination commission (M0/M1), and giving that
up removes the reason the product exists as a *company* rather than as a feature.

## 6. The enforcement mechanism is itself a permission

The founder's `CRM` (authorised exposure reduction) asks the broker to reduce or
close positions after repayment failure. Whether that is a *service to the
client* or the exercise of a *creditor's remedy* is the hinge:

| Design | Classification | Consequence |
|---|---|---|
| Broker's own margin engine closes automatically at the maintenance level; platform only observes | no platform service | the mechanism is redundant (R5 § 4, Consequence 2) |
| Client pre-authorises an objectively defined, automatic instruction ("if instalment unpaid > 2 weeks, reduce gross exposure to 1× equity"); platform transmits without choice | arguable `Abschlussvermittlung`/order transmission, no discretion | thin, but avoids `Finanzportfolioverwaltung` — **evidence needed** [VERIFY] |
| Platform decides *whether* and *what* to close, with any discretion over timing or selection | `Finanzportfolioverwaltung`, WpIG § 2(2) No 9 ("mit Entscheidungsspielraum") | WpIG permission; the lender becomes a portfolio manager of the borrower's account; the conflict in R3 § 7 becomes a conduct breach |
| Platform instructs the broker in its own name as creditor | third-party instruction a retail broker has no contractual basis to accept [VERIFY broker terms] | mechanism does not exist |

Note the asymmetry: the version that is legally cleanest (automatic,
pre-authorised, mechanical) is also the version with the least commercial
differentiation, because the broker's margin engine already does exactly that.

## 7. Consumer-credit overlay applies to every model except M0

`…32023L2225…txt`, CCD2 Art. 18:

> „(1) … the creditor carry out a thorough assessment of the consumer's creditworthiness. That
> assessment shall be carried out **in the interest of the consumer, to prevent irresponsible
> lending practices and over-indebtedness** …
> (3) The assessment … shall be carried out on the basis of relevant and accurate information on
> the consumer's **income and expenses** … That information shall not include special categories
> of data referred to in Article 9(1) of Regulation (EU) 2016/679
> (6) … the creditor only makes the credit available … where the result of the creditworthiness
> assessment indicates that the obligations … are **likely to be met**"

`…bgb_505a_html.txt`, BGB § 505a(1):

> „Der Darlehensgeber hat vor dem Abschluss eines Verbraucherdarlehensvertrags die
> Kreditwürdigkeit des Darlehensnehmers **eingehend** zu prüfen. Der Darlehensgeber darf den
> Verbraucherdarlehensvertrag nur abschließen, wenn aus der Kreditwürdigkeitsprüfung hervorgeht,
> dass es **wahrscheinlich** ist, dass der Darlehensnehmer seinen Verpflichtungen … vertragsgemäß
> nachkommen wird."

**Reading for classification.** The statutory test is *income and expenses* and
the *prospect of meeting the obligations* — not "trading competence". A trading
literacy score is not one of the permitted assessment bases, and it cannot
substitute for the income test. It may at most be an additional, lawfully
acquired, non-special-category input (R10/R11), and § 505d makes the consequence
of getting the statutory test wrong severe (R3 § 4).

## 8. Outsourcing / partner-licence route: what it does and does not buy

| Claim | Reality |
|---|---|
| "We operate under the bank's licence" | The bank must hold the licence and bear the credit risk and the consumer-credit duties; the platform becomes its outsourcing provider, subject to the bank's outsourcing and DORA obligations, with audit and exit rights the platform must fund [VERIFY § 25b KWG, WpIG § 24 ff., DORA Arts. 28–30] |
| "The broker's licence covers the closure authority" | A broker's licence covers *its* services to *its* client. It does not authorise a third party to exercise discretion over the client's positions, and it does not create a creditor's right to the account. See R3 § 6. |
| "Tied-agent registration is enough" | Tied-agent status (WpHG § 2(2) No 2 / WpIG) makes the platform an extension of *one* firm and transfers liability to it. A tied agent cannot serve as a neutral matcher of many lenders and many brokers, and cannot hold the enforcement right itself. [VERIFY current WpHG/WpIG tied-agent provisions] |

## 9. Confidence, contradiction and what would change this

| Claim | Confidence | Evidence class |
|---|---|---|
| Lending consumer credit requires KWG § 32 | **verified** | statute, quoted |
| Introducing customers to a broker for money is `Anlagevermittlung` | **high** | statute + ordinary reading; supervisory practice [VERIFY] |
| Securities-purpose lending is WpIG § 2(3) No 2 | **high** | statute text matches the product's mechanism |
| € 750k / € 75k / € 150k thresholds | **verified** | WpIG § 17 |
| No § 34c/§ 34f route for this concept | **verified** | § 34c(1) No 2 weggefallen; § 34f scope limited |
| Bank + WpIG licences cannot be combined in one entity | **verified** | WpIG § 15(7), KWG § 32(1) s. 2 |
| Discretionary closure = `Finanzportfolioverwaltung` | **medium** | wording ("mit Entscheidungsspielraum") supports it; no case law or BaFin statement sourced |
| BaFin would refuse the WpIG permission on suitability/product-governance grounds | **unverified** | needs BaFin practice sources (`[VERIFY]` V-12) |

**What would change the conclusion.** Only one thing: evidence that no payment
is tied to the introduction *and* no control over closure is retained (M0). That
is a different company — a software vendor to banks and brokers — and it is
scored separately in R28.

## 10. Verification tasks opened

| ID | Task | Why it matters | Source to obtain |
|---|---|---|---|
| V-09 | CRR Art. 12/13 + KWG § 33 initial capital for a new German credit institution | sizes the bank leg | EUR-Lex 575/2013; KWG § 33 |
| V-10 | IFR own-funds requirement for a € 750k Wertpapierinstitut (K-factor, FOR) | true capital, not just the floor | Reg. (EU) 2019/2033 Arts. 11–13, 15 |
| V-11 | BaFin practice on WpIG permissions combined with consumer-credit distribution and on inducements inside loan-funded brokerage | permission feasibility | BaFin Merkblätter; WpHG § 70 text (fetched, see R3/EVIDENCE) |
| V-12 | Whether BaFin treats a trading-literacy score as an inadmissible substitute for the § 505a income test | kills or saves R10/R11 | BaFin guidance, BGH case law |
| V-13 | WpHG/WpIG tied-agent provisions as currently in force | decides whether a partner-licence shell can work | WpHG § 2(2) No 2, WpIG § 2(2)/§ 15 |
| V-14 | § 25b KWG / DORA outsourcing conditions a bank would impose on this platform | partner economics | KWG § 25b; DORA Arts. 28–30 |
| V-15 | Whether a `Wertpapierinstitut` may hold a consumer-credit exposure at all without a KWG licence, if the credit is granted *for* investment services only | resolves WpIG-vs-KWG for the lender leg | BaFin practice, WpIG § 2(3) No 2 commentary |

Until V-15 is resolved, the two-entity structure in § 5 must be treated as the
**planning assumption**, not a fact.
