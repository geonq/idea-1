# PARTNER DATABASE (R15 lenders, R16 brokers)

Status: **shortlist, not pipeline.** No institution was contacted, no term
sheet exists, and no claim below about a named institution's willingness is
evidence. The columns say what to ask and what would disqualify them.

---

## 1. Lender side (R15) — who could hold the loan

The lender must be a KWG-licensed bank or a WpIG-licensed firm with the
lending permission. The decisive requirements are the ones R4/R6/R3/R10 put
on the *product*, and each institution row must be checked against them.

| Candidate type | Named examples to check (not contacted) | Disqualifiers to test first |
|---|---|---|
| Consumer-credit banks (branch/neobank) | DKB, ING-DiBa, Targobank, Santander Consumer, Consorsbank | purpose exclusions in their product terms (leveraged/speculative use); § 505d policy; willingness to take a 0.5× residual |
| Securities-credit providers | comdirect, Consorsbank, and private banks' Lombard desks **[VERIFY]** | whether purpose is *checked* at all; if they lend against securities without a purpose restriction, the concept's lending leg already exists at their rate — a partner, not a customer |
| Credit marketplaces / white-label lenders | auxmoney-type marketplaces, BaaS platforms **[VERIFY]** | § 25b KWG/DORA outsourcing acceptance (V-14); who holds the credit decision |
| Structured-credit / securitisation buyers | not screened | would need a track record, which a start-up has not got |

**The question to ask every lender, in this order** (it is designed to be
received badly early and honestly):

1. "Would you lend to a retail customer whose repayment depends on leveraged
   trading, at a rate at or below twice the market comparison rate?" — if no,
   stop: the price corridor (C-06) is the lender's own answer.
2. "Under § 505d(2), how do you expect to enforce the claim when the failure
   is exactly the insufficiency your assessment should have caught?" — if
   "we don't lend to that population", the product has no population.
3. "Would you take the platform as an outsourcing provider under § 25b KWG /
   DORA, and on what exit terms?" — if no, M0/M1 is closed (Q16).

## 2. Broker side (R16) — who could permit the close-out

The broker must (a) have the customer relationship, (b) be willing to accept a
third-party instruction to close a client's positions, and (c) indemnify the
arrangement. No broker's terms were read in this programme (V-18), so every
row is a hypothesis to be tested with a document request.

| Candidate type | Named examples to check (not contacted) | First test |
|---|---|---|
| German neobrokers | Trade Republic, Scalable Capital, BUX-type — **read 2026-11-24: none grants a third-party close-out; Scalable and comdirect expressly exclude assignment/pledge** (E-31, E-32) | do their terms contain *any* third-party liquidation/pledge right? **Answered: no on the three read**; the one working form is the broker's own captive credit (E-33) |
| International brokers serving DE | IBKR, Saxo, IG-type **[VERIFY]** | same, plus: is the customer's account at the German or the foreign entity? |
| White-label / BaaS brokerage | BaaS providers exposing an API | whether the close-out can be an API-triggered, pre-authorised event |

**The question to ask every broker:** "Will you accept a written, standing
instruction from a third-party lender — mechanical, pre-authorised, no
discretion — to close a named client's positions when a loan covenant
triggers, and will you indemnify the platform?" If the answer is no (the
expected answer), the enforcement mechanism does not exist (RISK-04) and the
loan is unsecured lending at a consumer rate — the concept's own worst case.

## 3. The partner test that decides the concept

A partner conversation is only worth having if the partner is shown the
*quarantined* version of the question, not the deck. The four one-page
briefs to hand out, in order:

1. **The lender brief:** the price corridor (C-06) and the § 505d(2) question.
2. **The broker brief:** the close-out instruction and the pledge/insolvency
   ranking (V-18, V-19, V-20).
3. **The regulator brief:** the permission question (Q1) and the § 15(7)
   two-entity consequence.
4. **The data brief:** the cold-start (R10 § 2) and the lawful basis (R24).

If a partner declines on brief 1 or 2, the concept is closed and the
relationship may still be the seed for R28 #2/#6/#7. That is the only
productive use of a partner meeting at this stage: **the meeting is a
falsification test, not a sales call.**

## 4. What must never be done

- Do not describe the product as "credit for traders" in a partner meeting
  without the price corridor and § 505d on the table — it is the one framing
  that makes a partner's compliance officer end the conversation permanently.
- Do not ask a broker for a "pilot" before its own legal team has seen the
  close-out clause.
- Do not treat a warm intro as a commitment; the register records commitments
  only with a written term.

---

## 5. Extended roster (R15/R16, 2026-11-24) — 24 names, each with a role

Evidence key: **F** = page fetched 2026-11-24 (URL given); **E** = in EVIDENCE_REGISTER;
**N** = named from category knowledge, *not fetched, no claim about terms or willingness*.
Nobody listed was contacted. "Role" is the only role the entry could play; it is not an offer.

| # | Name | Side | Role it could play | Evidence | Disqualifier / first test |
|---|---|---|---|---|---|
| 1 | Scalable Capital Bank GmbH | broker + lender | benchmark & competitor: captive credit 3.75 %/4.75 %; possible M0 customer for margin-risk tooling | E-31, E-37; F `de.scalable.capital/broker/kredit` (footer: BaFin-supervised bank) | AGB bar assignment/pledge; earns the interest itself |
| 2 | comdirect (Commerzbank) | broker + lender | benchmark: Wertpapierkredit 6.55 %; M0 customer | E-32, E-38 | AGB 20.5 bars pledge |
| 3 | Consorsbank (BNP Paribas) | broker + lender | benchmark 7.55 %; M0 customer | E-39 | same |
| 4 | Trade Republic | broker | candidate for V-18b terms read; no third-party close-out expected | N (traderepublic.com/de-de loads; credit page 404) | terms not read |
| 5 | Interactive Brokers (LLC / Ireland) | broker | margin benchmark 4.38 %; IB/advisor programme untested | E-26; programme page not obtained (404/410) | V-16a |
| 6 | Saxo Bank | broker | IB/white-label candidate | N | terms not read |
| 7 | Baader Bank | broker-bank / BaaS | white-label broker bank; "Partner für Trading & Banking" | F `baaderbank.de` | contract terms unseen |
| 8 | Upvest | BaaS brokerage | TOL/BYOL brokerage rails; platform could ride the RTO route only with a licence/Haftungsdach | F `upvest.co/operating-models` | no third-party instruction described; V-16b |
| 9 | lemon.markets | BaaS brokerage | API broker for a start-up product | F `lemon.markets/de-de` | terms unseen |
| 10 | Solaris | BaaS bank | **white-label consumer lending** (M1): lender of record, "Risk-Sharing-Modell", platform as Kreditvermittler | F `solarisgroup.com/de/services/consumer-lending/` | will it lend against a securities account? V-new3 |
| 11 | DKB | retail bank | retail bank with broker leg; purpose exclusion test | N | product terms not fetched (404 on guessed URL) |
| 12 | ING Deutschland | retail bank | same | N | idem |
| 13 | Targobank | consumer-credit bank | lender for M1 test | N | purpose clauses |
| 14 | Santander Consumer Bank | consumer-credit bank | lender for M1 test | N | idem |
| 15 | A Sparkasse (one, chosen by region) | savings bank | outsourcing client for analytics on its existing Wertpapierkredit book | N; MaRisk AT 8.1/AT 9 F (`bundesbank.de` MaRisk 30.06.2026) | Verbund IT/scoring; Sparkasse URL 404 |
| 16 | A Landesbank (e.g. the Sparkassen's central bank) | Landesbank | holds Wertpapierkredit & Verbund services; escalation route for Sparkasse pilots | N | not screened |
| 17 | Volksbank/Genossenschaftsbank via DZ Bank | cooperative | analogue of #15 | N | not screened |
| 18 | A private bank with Lombard desk | private bank | M0 pilot with HNW cohort | N | Lombard has no purpose test → rate arbitrage |
| 19 | auxmoney | marketplace | distribution rail (R28 #6) | N | needs bank partner; no securities product |
| 20 | BaFin (Unternehmensdatenbank) | regulator | verifies each partner's permissions (E-40) | E-40 | method only |
| 21 | EBA / Bundesbank MaRisk text | rule-maker | defines what a bank's committee will demand | F MaRisk 06/2026 BA; EBA loan-origination page opened, text unread | n/a |
| 22 | Allfunds / Tradegate / Deutsche Bank / BNP | market infrastructure | named as lemon.markets partners (F) — not partners of this project | F `lemon.markets/de-de` | no relation |
| 23 | Finanz Informatik (Sparkassen IT) | Verbund IT | gatekeeper for any Sparkasse integration | N, [A] | not researched |
| 24 | A Haftungsdach (tied-agent umbrella) firm | licensed umbrella | liability umbrella for an RTO route (Upvest names its own "partner network") | F `upvest.co/operating-models` | tied agent serves one firm only (R2) |

**Verdict by role** (details R15 § 4, R16 § 2): the only route that needs no new licence is
**M0 software to a licensed lender/broker** (#1–3, #7, #10, #15–18 as customers); the only
lender-side channel with a €0 permit is **Darlehensvermittler via a BaaS bank** (#10, M1) — its
lender-of-record willingness is untested. No entry has been shown to offer a third-party close-out
(C-08).
