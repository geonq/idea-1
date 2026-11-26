# R16 — Brokerage partnership strategy

Priority P1. Depends on R2 (M0–M3), R3 § 6 (broker terms), R15, V-18/V-19.
Status: **drafted, self-reviewed only.** Evidence ids refer to `EVIDENCE_REGISTER.md`.
Labels: **[V]** fetched 2026-11-24 and quoted/read; **[A]** assumption (R19-style), not evidence.

Question: what would a German broker/neobroker have to offer — white-label lending, BaaS, IB
(introducing broker) or referral — who bears the credit risk in each, does any broker expose a
third-party close-out, and which route can the founder reach **without a licence**?

Headline: **No broker read exposes a third-party close-out (C-08, 3 of 3 documents). Two of the
three expressly bar assignment/pledge (E-31, E-32). The only working liquidation right belongs to
the broker's own bank (captive credit, E-33/E-37). The one route open without a licence is
M0 software (R2): a tool sold to a licensed lender/broker, with no commission on the loan or the
trade.** Everything else is a licensed activity or needs a broker that has said no.

---

## 1. What exists on the broker side — verified facts

| Fact | Source (accessed 2026-11-24) | Conf. |
|---|---|---|
| Scalable AGB 6.3: „Eine weitergehende Stellvertretung der Kundin oder des Kunden durch eine oder einen Bevollmächtigten ist grundsätzlich ausgeschlossen." 15.2: no assignment/pledge of non-money claims | E-31, `de.scalable.capital/terms-and-conditions` | verified |
| comdirect AGB 20.5: „Die Abtretung und/oder Verpfändung der Ansprüche … gegen comdirect … sind ausgeschlossen … insbesondere … Kredite und Wertpapiere." | E-32, `comdirect.de/cms/docs/cori6762.pdf` | verified |
| Scalable is itself a bank: page footer „Scalable Capital Bank GmbH … Zuständige Aufsicht: BaFin, Deutsche Bundesbank" | `de.scalable.capital/broker/kredit` (redirected to login page, footer read) | verified (identity); the term-level reading of Scalable's credit is E-37 |
| Securities-backed loans are sold by the broker-banks themselves: Scalable 3.75 % / 4.75 %, comdirect 6.55 %, Consorsbank 7.55 % | E-37, E-38, E-39 | verified as displayed |
| Insolvency: client securities protected (§ 84(4) WpHG); cash at a bank-broker is only a deposit claim; open derivatives netted, client an unsecured creditor (§ 104 InsO) | E-36 | verified (statute) |
| **Upvest** (BaaS brokerage, Germany): „Take-our-licence (TOL)" — customer holds contract with partner **and** Upvest; partner holds only order reception/transmission or a liability umbrella; „Upvest holds the licences to execute orders … and safekeep securities". „Bring-your-own-licence (BYOL)" — partner is bank/investment firm with all licences; Upvest sub-custodian/executing broker in omnibus accounts | `upvest.co/operating-models` | verified (marketing page; contract terms not seen) |
| Upvest: „40+ clients", „Fully regulated … authorised across Europe and the UK by Bafin and the FCA" | `upvest.co`, `upvest.co/licences` | verified (self-description) |
| **lemon.markets** offers a securities API for products "ohne die zugrunde liegende Infrastruktur"; partners listed include Tradegate, Deutsche Bank, BNP, Allfunds | `lemon.markets/de-de` | verified (marketing) |
| **Baader Bank**: „Partner für Trading & Banking" on a platform that unites trading and banking | `baaderbank.de` | verified (marketing) |
| IBKR margin loans from 4.38 % (cash 3.38 %) | E-26 | verified |
| IBKR **introducing-broker / white-branding programme terms** | not obtained: `introducing-brokers` pages returned 404/410 on 2026-11-24 | **Unverified:** open IBKR Broker/Advisor partner page via site search, read the "introducing broker" liability clause |
| Third-party close-out in **any BaaS broker** (Upvest, lemon.markets, Baader) | no terms read | **Unverified**, answer is an assumption: no (see § 3) |

## 2. The four routes compared

| Route | What the founder does | Licence needed (R2) | Who bears credit risk | Who holds the close-out | Reach without licence? |
|---|---|---|---|---|---|
| **Referral** (lead to broker, fixed fee) | sends customers to a broker | A payment tied to introducing for orders = `Anlagevermittlung`, WpIG § 2(2) No 3 (R2, high) — a flat, non-contingent fee for pure advertising is arguable [A] | broker/broker-bank (its own captive credit) | the broker | **Grey zone** — safe only as non-transaction-linked advertising [A, verify with BaFin] |
| **IB (introducing broker)** | holds customer relationship, executes via broker | WpIG licence €75k–150k (M2) or tied-agent under a Haftungsdach (R2: tied agent serves **one** firm) | broker; loan, if any, still a bank's | the carrying broker; customers' terms bar third-party instructions (E-31) | **No** |
| **White-label lending** (bank lends under platform brand; Solaris-type, R15) | origination + brand | Darlehensvermittler BGB §§ 655a–c (M1), **§ 34k GewO permit + IHK exam** (E-41); § 655c fee only after disbursement and revocation | the BaaS bank | **nobody** — broker not part of the contract | **Yes, for the lending leg** — but the loan has no enforcement against the account (C-08) |
| **BaaS brokerage** (Upvest TOL/BYOL; lemon.markets) | customer front end; sometimes RTO licence | TOL: RTO licence or Haftungsdach; BYOL: you need a bank/investment-firm licence | broker (market) / partner (if it lends) | Upvest executes, but only on the end-user's order; a third-party standing instruction is **not described** | **No**, and still no close-out right |
| **M0 software** (R2) | sells underwriting/monitoring tool to a licensed lender and/or broker | none for the software; partners carry theirs | the licensed lender | n/a — platform never instructs | **Yes — the only one** |

## 3. Does any broker expose a third-party close-out? (answer for C-08)

* **No** in the three German retail broker documents read (C-08, verified for 3, low for the market).
* Structural reasons, from the verified texts:
  * Scalable 6.3 bars representation by a proxy "grundsätzlich"; 15.2 bars assignment/pledge of
    the non-money claims (E-31). comdirect 20.5 bars assignment *and pledge* of account, loan and
    securities claims (E-32). A third-party "reduce exposure" instruction rests on a pledge or
    proxy; both are excluded in the text.
  * Cash at the broker-bank is only a deposit claim (E-36), so a platform cannot hold security
    over it without the bank's cooperation.
  * The only close-out the broker does exercise is for **its own** captive credit (Scalable
    Credit, comdirect/Consorsbank Wertpapierkredit): collateral and credit sit in one bank (E-33).
    That is the working form of the concept — and the broker-bank collects the interest.
* A broker's lawful alternative is an **account pledge** granted to a third-party lender and
  acknowledged by the broker (Verpfändungsanzeige). Assumption: a German broker's AGB bar it as a
  rule (2 of 3 do); a BaaS-fronted broker may allow it in a bespoke deal **[A]**.
* A mechanical, pre-authorised, no-discretion instruction (R2 matrix) may avoid
  Finanzportfolioverwaltung, but it still needs a broker contract that accepts it, and it rests
  on the broker's operational willingness, not a statute.

## 4. Who bears the credit risk — summary

| Structure | Credit-risk bearer | Source |
|---|---|---|
| Broker-bank captive loan (E-37–E-39) | the broker's own bank | verified as displayed |
| Platform-brokered consumer loan (M1) | the lending bank (KWG, BGB § 491) | R8, R2 |
| White-label via BaaS bank (Solaris "Risk-Sharing-Modell") | bank, with optional sharing of interest income by agreement | `solarisgroup.com/de/services/consumer-lending/` **[V]** |
| Platform guarantee / first loss | the platform (balance sheet = seed capital) | [A] |
| IB referral | nobody — no credit | n/a |

## 5. Compare with what banks already sell

| Offer | Rate | Collateral/enforcement | vs concept |
|---|---|---|---|
| Scalable Credit | 3.75 % (PRIME+) / 4.75 % (FREE) | own-bank pledge on securities | cheaper, no third party (E-37) |
| comdirect Wertpapierkredit | 6.55 % (6.71 % eff.) | own-bank pledge | cheaper than the 17–47 % the concept needs (E-38, C-09) |
| Consorsbank Wertpapierkredit | 7.55 % (7.77 % eff.) | own-bank pledge | idem (E-39) |
| IBKR margin | from 4.38 % | broker's own margin close-out | substitute (E-26) |
| Concept: consumer loan + third-party broker close-out | 18.5–47.4 % required (C-09) | none enforceable (C-08) | dominated at every price |

So a broker has **no commercial reason** to open its account to a third-party lender: it earns
more by lending itself; the customer who cannot get Scalable Credit is the one it declines (R6 § 3,
adverse selection).

## 6. Route the founder can actually reach without a licence

**M0 — software sold to a licensed lender or broker, no commission on the loan or the trade (R2 § 5).**
Concretely, one of: (a) affordability/risk-monitoring analytics for a bank's *existing*
Wertpapierkredit book (R15 § 6 fallback); (b) a margin-risk/explainer module for a broker's own
captive credit; (c) a Darlehensvermittler channel through a BaaS bank (M1, § 34k GewO permit and exam) *without*
the broker leg. All three avoid the permission question (Q1) and none needs a third-party
close-out. They earn software fees, not the 0.5 % origination commission of the concept — the
trade-off the R19 model prices.

## 7. Broker brief — questions to ask in order

1. "Does your Kundenvereinbarung allow a third-party lender to hold a notified pledge on a
   customer account?" (E-32 says comdirect: no.)
2. "May a lender give you a standing, rule-based instruction to reduce gross exposure to 1× equity
   after a covenant breach, and what is your indemnity?" (expected no; RISK-04.)
3. "Do you offer your own Wertpapierkredit, and would you refer customers who fail its test?"
   (answers whether referral = adverse selection.)
4. "Would you give a read-only position/margin feed to a lender's outsourcing vendor?" (data brief; needed for R15 § 6.)

## 8. Cold-start link

Without a broker's position feed there is no default history that links the loan to trading
behaviour (R10 § 2). The only data source with no new licence is the lender's **existing**
securities-credit customers (R15 § 6). A first broker conversation becomes real when the broker
signs (a) a written read-only feed and (b) a pledge acknowledgement template for a named pilot
cohort of ≤ 300 customers [A: size derived from R15 milestone; no source].

## 9. Next verification steps

| Id | Check | Method |
|---|---|---|
| V-18b | 5 further German brokers (Trade Republic, Consorsbank, DKB, ING, Baader) | read Verpfändung/Abtretung clauses in AGB; extend C-08 |
| V-16a | IBKR introducing-broker / Haftungsdach terms | open the partner programme page; read liability clause |
| V-16b | Upvest TOL/BYOL: pledge or third-party instruction in contract | request the partner agreement (NDA) |
| V-16c | Is a flat-fee referral `Anlagevermittlung`? | BaFin Merkblatt on Anlagevermittlung; written BaFin enquiry |
