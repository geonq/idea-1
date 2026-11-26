# R51 — Offshore (Cayman) as the lender: what the statutes actually say

Scope: test the owner's hypothesis that the highest chance lies offshore (Cayman). Public
statutes and supervisory guidance only. Legality, not morality. Fetched 2026-11-25.

## 1. The verified Cayman finding (this one is real, and it favours the owner)

Cayman Islands, Banks and Trust Companies Act (2025 Revision), **§ 2 definitions**:

> "banking business" means the business of **receiving** (other than from a bank or trust
> company) and **holding** on current, savings, deposit or other similar account money which
> is repayable by cheque or order and may be invested by way of advances to customers or
> otherwise;

> § 5(1): No "banking business" may be transacted from within the Islands, whether or not
> such business is carried on in the Islands, except by a person who is in possession of a
> valid licence granted by the Authority.

Reading: the regulated act is **taking repayable money**, not lending. A Cayman company
that only **lends its own or borrowed capital** and never holds repayable customer money
is outside the definition of "banking business" and therefore outside the CIMA licence
requirement. That is the offshore advantage the owner intuited, and it is verified text,
not folklore.

Consequence: a Cayman lender needs no lending licence, no €5m, no €750k, no IFR, no
§ 25b outsourcing regime. On the Cayman side, the lending company is simply a company.

## 2. The wall is not the domicile, it is the marketing direction

BaFin, *Merkblatt zur Erlaubnispflicht von grenzüberschreitend betriebenen Geschäften*
(1 April 2005, amended 11 March 2019), on § 32(1) KWG:

> Von einem "Betreiben von Bankgeschäften ... im Inland" gehe ich dabei nicht nur dann aus,
> wenn der Erbringer der Dienstleistung seinen Sitz oder gewöhnlichen Aufenthalt im Inland
> hat, sondern auch dann, wenn der Erbringer ... seinen Sitz ... im Ausland hat und sich
> **im Inland zielgerichtet an den Markt wendet**, um gegenüber Unternehmen und/oder
> Personen, die ihren Sitz oder gewöhnlichen Aufenthalt im Inland haben, **wiederholt und
> geschäftsmäßig** Bankgeschäfte ... anzubieten.

> Anbieter aus **Nicht-EWR-Staaten**, die Bank- und Finanzdienstleistungsprodukte in
> Deutschland zielgerichtet vertreiben wollen, müssen deshalb ... ein **Tochterunternehmen**
> (§ 32 Abs. 1 in Verbindung mit § 33 Abs. 1 Satz 1 Nr. 6 KWG) oder eine **Zweigstelle**
> (§ 53 KWG) in Deutschland gründen.

> Keine Einschränkung besteht für die sog. **passive Dienstleistungsfreiheit**, d.h. das
> Recht der im Inland ansässigen Personen und Unternehmen, **aus eigener Initiative**
> Dienstleistungen eines ausländischen Anbieters nachzufragen. Geschäfte, die aufgrund der
> Initiative des Kunden zustande gekommen sind, führen damit nicht zur Erlaubnispflicht.

Reading: the Cayman lender may serve German customers only in the **passive** mode — the
customer comes on his own initiative. The moment the app markets to Germans (German UX,
ads, support, onboarding funnel), that is "zielgerichtet ... wiederholt und geschäftsmäßig",
and the Cayman entity needs a German subsidiary or branch — i.e. the licence, with the
€5m. The app is, by construction, the targeting.

So: Cayman removes the *Cayman* licence, not the *German* one, and only for as long as
there is no German marketing.

## 3. Where offshore actually wins (and it is not the consumer front end)

1. **Funding vehicle.** A Cayman SPV (or segregated portfolio company) issues notes, buys
   receivables from a licensed originator, funds the book at market rates. The SPV is a
   pure purchaser of claims: no Cayman banking licence (it takes no repayable deposits),
   and § 1(1) KWG's list does not include buying receivables — but see the § 1(1) Nr. 7
   trap below.
2. **Holding/equity.** Cayman holdco above the German operating company: no Cayman
   licence; German tax and PE questions, not supervisory ones.
3. **Lending where you do not target.** Customers who arrive on their own initiative, or
   customers in jurisdictions that permit offshore lending, or B2B/wholesale lending.
4. **The consumer front end is the one place offshore does not help**, because that is
   where the targeting lives.

## 4. The § 1(1) Nr. 7 KWG trap, again

KWG § 1(1) Nr. 7 makes it a Bankgeschäft to enter "die Verpflichtung, zuvor veräußerte
Darlehensforderungen vor Fälligkeit zurückzuerwerben". A funding structure in which the
German entity promises to buy loans back before maturity from the Cayman SPV therefore
re-imports the licence requirement into the German entity. A clean forward flow without a
repurchase commitment does not.

## 5. If the target market is not Germany

- **US consumers:** the Cayman entity is still a non-bank lender; US state lending licences
  attach to lending into each state (California CFL: $25,000 net worth, $25,000 bond,
  ~$475–500 fees), and 12 U.S.C. § 85's exportation privilege belongs to national banks,
  not to a Cayman company. Partner-bank or state licences remain the route.
- **Non-regulated or lightly regulated markets:** the Cayman lender is genuinely the
  cheapest legal wrapper, and that is where the owner's instinct is strongest.

## 6. The structure that combines everything

- German operating company: the app, tied agent of a licensed broker (WpIG § 3(2)) for the
  trading side; loan intermediary (permit-free, § 34c(1) Nr. 2 GewO is "weggefallen") for
  the credit side.
- Licensed broker-bank: originates the margin loans against the depot (the collateral that
  makes LGD small) and holds the German permission.
- Cayman SPV: buys the receivables, funds them with notes; no Cayman licence because it
  takes no repayable deposits; no German licence because it does not market and does not
  originate.
- This is legal, and it is the only version in which the words "offshore" and "consumer
  app" both survive.

## 7. Still unverified

- Whether BaFin treats a German-language app with no German advertising as "zielgerichtet"
  (the Merkblatt's criteria suggest it does).
- The Cayman "Money Lenders" regime, if any, for lending inside Cayman itself — not
  relevant to non-resident borrowers.
- Tax: Cayman SPV + German PE/transfer pricing (§ 1 AStG), and interest withholding.
