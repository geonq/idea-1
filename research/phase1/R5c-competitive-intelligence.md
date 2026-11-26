# R5c — Competitive intelligence

**Conclusion.** The competitive set is not an empty field. It contains (a) brokers that finance positions on their own books, (b) banks that lend against assets they custody, and (c) consumer-facing investing platforms that could distribute a partner product. The evidence found does **not** establish a direct German product explicitly marketed as a consumer loan whose proceeds are intended for leveraged trading. That absence is a screening result, not a verified market-wide negative.

## Method and confidence

1. Web search and public-web fetch/search results only; no company or regulator was contacted.
2. Search conducted/access date recorded as 2026-09-02 in the company database. The current live terms, registers, and entity-level permissions were not downloaded for every firm.
3. Each row in `COMPETITOR_DATABASE.md` has a URL, date, confidence, and explicit “not established” where the retrieved source did not resolve the claim.
4. Primary company sources support product existence, but a landing page does not prove legal entity, license, default allocation, or credit underwriting practice.
5. Confidence is therefore high only where a primary page directly states the product or a court/official filing records an event; otherwise medium/low.
6. The table covers **44 companies across 13 jurisdictions**: Germany, UK, Netherlands, France, Sweden, United States, Denmark, Israel, Cyprus, Poland, Switzerland, Lithuania and Bahamas.
7. Counts refer to distinct named firms, not corporate groups or country-specific legal entities. Some firms serve multiple countries and are counted once.

## What the comparative evidence says

### 1. Broker lending is the closest substitute

IBKR's official margin rates page describes tiered margin financing: https://www.interactivebrokers.com/en/trading/margin-rates.php (accessed 2026-09-02; high confidence for product existence; live rate not fixed in this report).

Robinhood's official margin-rate support page gives a worked interest calculation using 5.25%: https://robinhood.com/us/en/support/articles/margin-rates/ (accessed 2026-09-02; high confidence; price changes and is US-specific).

These are the closest functional competitors because the broker combines account, execution, collateral monitoring and close-out. A broker can price lending against a portfolio without building a third-party lender-to-broker enforcement arrangement. Customer residual liability and precise loss allocation depend on each agreement and jurisdiction; do not assume all deficit is absorbed by the broker.

Scalable's public presence now combines banking, brokerage and “Invest & Borrow”: https://de.scalable.capital/ (accessed 2026-09-02; medium confidence). Its own secured-credit offer is a stronger comparator than a generic loan intermediary, but the reviewed landing page does not establish that the customer may use proceeds specifically for leveraged trading or supply the exact rate.

Boursobank publicly advertises a Lombard loan from €101,000 to €2,000,000: https://www.boursobank.com/banque-privee/credit-lombard (accessed 2026-09-02; high confidence for offer range). Its FAQ states eligible financial assets held at Boursobank must be pledged and borrowing can reach 50% of eligible portfolio value: https://www.boursobank.com/aide-en-ligne/banque-privee/credit-lombard/question/qu-est-ce-qu-un-credit-lombard-75053093 (accessed 2026-09-02; high confidence). Rate and permission for leveraged-trading use are not established in this evidence.

Freetrade explicitly says it does not offer margin accounts and has no plan to do so: https://freetrade.io/blog/margin-accounts-what-are-they-and-why-we-wont-be-offering-them (accessed 2026-09-02; high confidence). This is a useful counterexample: consumer platform reach does not imply willingness to take margin-credit risk.

### 2. Many “trading” brands are not credit competitors

CFD and futures products can create leveraged exposure without a consumer cash loan. IG, CMC, XTB and Plus500 are included as adjacent brokerage products, but no separate credit lent to the customer is established by the cited homepages.

Topstep, Apex Trader Funding and MyFundedFutures are fee-based prop/evaluation programmes. They sell access to a trading evaluation/funded-account arrangement; the customer is not shown to borrow a principal balance. Their risks include programme terms, fees and counterparty performance, rather than a household lender's leveraged-portfolio LGD. Public pricing and payout details should be checked before any commercial comparison.

BaaS firms Alpaca and DriveWealth enable partner brokerage access. The existence of brokerage APIs does not establish that they originate customer loans or accept third-party forced liquidation for a separate lender. In the relevant design, these are potential distribution/technical counterparties, not proven sources of credit.

### 3. Funding, licence, and credit claims need entity-level verification

Funding information is sparse and company financing was not independently audited. Public status (alive/failure) is not equivalent to a current license or solvency opinion.

Where the table says the company lends, it distinguishes a broker's margin debit or bank's secured loan from the proposed independent consumer-credit intermediary. Similar economic exposure does not make legal products identical.

Where price is “not established,” the next step is to capture dated official tariff and agreement pages, including default interest, maintenance margin, liquidation sequence, and residual-debt terms. A marketing rate alone is not sufficient.

### 4. Failures: informative but not one-to-one

**BlockFi** is the closest credit-model failure reviewed. Reuters reported the crypto lender filed for Chapter 11 on 2022-11-28: https://www.reuters.com/markets/us/crypto-lender-blockfi-files-bankruptcy-2022-11-28/ (accessed 2026-09-02; medium confidence). The company's public site is not the primary proof of bankruptcy. The failure is relevant because lending and collateral values can be exposed to the same trading/market shock, and liquidity/counterparty links can amplify it. It does not prove that regulated German securities-backed loans fail for identical reasons. The bankruptcy docket and final distribution report are needed to quantify who ultimately bore losses.

**Celsius Network** filed Chapter 11 on 2022-07-13, as recorded on the case administrator's docket: https://cases.stretto.com/celsius (accessed 2026-09-02; high confidence). A US bankruptcy court opinion found that contractual terms made assets in Earn accounts estate property: https://www.nysb.uscourts.gov/sites/default/files/opinions/312902_1822_opinion.pdf (accessed 2026-09-02; high confidence). Celsius illustrates insolvency and customer-asset recovery risk in a lending/yield ecosystem. It is not a German retail securities loan and should not be presented as a direct failure of the proposed exact structure.

**BUX** is a weaker but useful commercial analogue, not a failed lender. Reuters described it as loss-making when ABN AMRO announced the acquisition: https://www.reuters.com/markets/deals/abn-amro-buys-loss-making-online-brokerage-bux-2023-12-14/ (accessed 2026-09-02; medium confidence). It demonstrates acquisition dependence/weak standalone economics, not the failure of portfolio-backed credit. Do not classify an acquired operating business as insolvent.

**FTX** is included as a failed exchange with connected trading exposure, but not as a comparable consumer lender. Its relationship to the concept is only a warning about concentration, related-party exposure and customer recovery; a detailed case-causation claim is outside this screen.

### 5. Who already owns the customer relationship?

Broker/bank customer-relationship owners include Trade Republic, Scalable Capital, comdirect, Consorsbank, DEGIRO, Avanza, Nordnet, Robinhood, IBKR, Webull, Boursobank and Saxo. Consumer financial platforms include Freetrade, InvestEngine, Nutmeg, Moneybox, N26, ING, DKB, Monzo and Revolut.

These firms possess the onboarding, custody, execution or broader banking relationship. A new intermediary would therefore most plausibly sell B2B software, risk operations, servicing or compliant distribution to institutions that already own the customer, rather than compete for the same customer acquisition from scratch.

This answers the “who would buy?” question only at the strategic level. No evidence establishes that any named firm wants to add this product. A BaaS/white-label arrangement does not itself remove licensing obligations: who markets, advises, arranges, underwrites, services and owns the decision must be established in the actual contract and by entity-specific regulatory review.

**Could they add credit without a licence?** A bank may make a lending decision and hold the loan while outsourcing limited functions under the applicable framework; that does not mean the platform itself can independently originate or arrange the credit without authorization. A regulated broker can potentially lend on its own margin book within its permissions. No “license-free” route is established by this market scan. Any claim that a particular company may add this exact product without permission is **unverified**; the settling check is a written entity/permissions analysis against the live product flow and contract.

## Three closest competitors and observed prices

| Comparator | Why closest | Price evidence | Remaining uncertainty |
|---|---|---|---|
| Interactive Brokers | Direct broker margin credit to fund positions | Tiered official margin pricing: https://www.interactivebrokers.com/en/trading/margin-rates.php | Live rate and German entity schedule were not captured; verify current page and client agreement |
| Robinhood | Retail brokerage with direct margin lending | 5.25% example calculation: https://robinhood.com/us/en/support/articles/margin-rates/ | Rate is variable and US-specific; verify current schedule before quoting as live price |
| Boursobank / BoursoBank | Bank lends against pledged investment assets held with the bank | Loan range €101,000–€2m: https://www.boursobank.com/banque-privee/credit-lombard; FAQ says up to 50% LTV at the link above | Current rate, permitted use and close-out/right of recourse were not captured |

Scalable is also a very close integrated broker-bank competitor, but this search did not establish a dated current rate. Its price is therefore not fabricated or inferred.

## Implications for the concept

1. The market is not devoid of financing; it is dominated by broker margin and bank portfolio credit.
2. The key differentiator claimed by the concept—an outside lender's control over liquidation—is not shown as a normal feature in any reviewed public offer.
3. Integrated firms own the data and operating controls that make collateral lending workable. The intermediary would need an institutional partner with customer access and the authority to act, reducing its bargaining power and defensibility.
4. Broker margin is a hard substitute for customers eligible to borrow: the broker already holds assets, reprices collateral and can close positions. The separate credit intermediary adds friction and another counterparty.
5. Bank Lombard credit may be relevant for wealthy borrowers, but it does not establish mass-market demand at the concept's proposed economics.
6. Prop firms are not credit providers; they should be used to map audience overlap, not counted as lenders.
7. Crypto-lender failures are stress analogues, not proof of identical legal or economic failure. Their transferable warning is wrong-way collateral/liquidity risk and customer-recovery uncertainty.
8. BUX's acquisition is a commercial-economics signal only. It is neither an insolvency nor evidence of credit loss.
9. The database contains living incumbents, adjacent models and failures; it does not conclude “blue ocean.”
10. The closest decision test is to obtain written, current terms from a German broker-bank and a German consumer lender covering purpose, pricing, permitted leverage, liquidation triggers, residual liability and data sharing.
11. Ask a prospective institutional buyer whether its own balance sheet and permissions support the product. A “white-label” label is not an answer to who bears default loss.
12. If an incumbent can offer margin or captive securities credit at a lower total cost, the stand-alone lender/intermediary needs a non-replicable advantage beyond a user interface.
13. If the partner refuses third-party liquidation authority, the proposed enforcement mechanism is absent. If it lends itself, the concept's unique role must be separately justified.
14. If credit is provided to a customer rejected by broker margin controls, the comparator changes from ordinary brokerage to higher-risk unsecured consumer lending; the database alone does not show this can be priced profitably.
15. No source reviewed establishes that a named incumbent would buy a credit-risk or forced-close-out API. Treat all candidate buyer demand as unverified.

## Verification gaps and next checks

- **Unverified: current Scalable, comdirect, Consorsbank, Avanza, Nordnet and DEGIRO loan schedules.** Settle by reading their dated official tariff, loan agreement and collateral eligibility list.
- **Unverified: firm-level German permission for each proposed integrated product.** Settle with BaFin/competent authority register extract for the exact contracting entity and permission scope.
- **Unverified: current IBKR and Robinhood exact rates.** Settle by capturing dated official rate table for account jurisdiction, balance tier and currency.
- **Unverified: Bank Lombard use-of-proceeds terms and default waterfall.** Settle by retrieving full contract, not product marketing page.
- **Unverified: direct German consumer loan specifically for leveraged trading.** Settle with structured search of BaFin registers, broker terms and lender product disclosures; this screen cannot establish nonexistence.
- **Unverified: actual demand from white-label buyers.** Settle only with documented partner interviews or written expressions of interest; no outreach was made.
- **Unverified: BlockFi/Celsius ultimate loss allocation and causal breakdown.** Settle with plan/distribution reports and final court findings; this report uses filing and court-record facts only.
- **Unverified: topstep/Apex/MyFundedFutures full fee and payout economics.** Settle with dated rulebooks and terms; their inclusion is category mapping, not an investment recommendation.

## Bottom line

The strongest observed competitors already control both customer and collateral, and either lend directly or offer broker leverage. The concept would most plausibly sell institutional software/services to those incumbents, not replace them as the customer-facing brand. No reviewed evidence establishes a partner-ready, license-free route, a direct competitor's purpose-specific leveraged consumer loan, or institutional willingness to accept third-party liquidation. Those are live diligence questions, not validated advantages.
