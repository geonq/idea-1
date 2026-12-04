# R26 — Distribution

Status: research module, accessed 2026-11-24. Inputs: `BUILD_SPEC.md` R26, R2, R6 § 3, R15, R16, R24, R25. Statute copies are in `research/sources/` (HTTP 200 headers). Confidence per claim.

## 0. Conclusion

1. **Every channel that reaches retail needs one of two licences, and the cheapest channel is the adverse-selection channel.** Lawful channels are (a) the lender's own app/web, (b) a licensed broker's app, (c) a licensed intermediary. Unlicensed paid affiliate/finfluencer/comparison distribution is not a safe channel (§ 3). Confidence: high on licence logic (R2), medium on affiliate unlawfulness in Germany (no German source read).
2. **B2B-first (sell tooling/evidence/servicing to lenders and brokers) is the only route whose licence burden is lighter than B2C** — and it is the same route R15/R8 reach independently: platform as lender's outsourcing vendor. It does not escape the problem: the lender's product is still the product (§ 5).
3. **Adverse selection by channel**: R6 § 3 shows demand that *binds* comes from customers who are not creditworthy under § 505a and trade ≥ 5×. Evidence for the loss population (R6 § 2, via ESMA Decision (EU) 2018/796 recitals, E-27): French retail CFD investors „more than 89 % lost money"; Irish „75 %". Any low-friction channel reaches that population first. Confidence: verified (as quoted in R6; underlying decision text in `research/sources/…dec_2018_796_oj.txt`); the *channel* inference is analysis.

## 1. Licence implications by channel

| Channel | Who contacts the customer | Licence needed (from fetched texts / R2) | Constraint | Adverse-selection exposure |
|---|---|---|---|---|
| Lender's own app/website | the lender | lender: KWG/CRR credit institution (R2); platform tooling only | lender's § 505a is binding; platform's role invisible | medium: customers who already bank with it |
| Partner broker's app (in-app offer) | the broker (as referrer) | broker: WpIG/KWG permit; if paid per loan, broker is acting as Darlehensvermittler (§ 655a(1): „gegen eine vom Verbraucher oder einem Dritten zu leistende Vergütung … zu vermitteln") — permit under GewO § 34k per R2 [§ 34k not re-fetched here: **verify**] | WpHG § 70(1) inducement ban for payments from third parties „die nicht Kunden dieser Dienstleistung sind", unless quality-enhancing and disclosed | **highest**: the broker's accounts are the population that hits risk limits first (R6 § 3) |
| Platform as own B2C brand | the platform | § 655a intermediary (+ § 34k per R2); if it also takes broker commission: WpIG Anlagevermittlung (§ 2(2) Nr. 3; § 17 initial capital 75 000 EUR if no custody — from fetched § 17) | the platform bears the § 655a(2) lender-like information duties; § 655b(1) separate intermediation contract; § 655c fee timing | high: whoever clicks an ad |
| Credit broker/comparison portals | portal | portal is itself a Darlehensvermittler if paid per completed loan | CCD2 Art. 7(1): ads „fair, clear and not misleading" | high |
| Finfluencer/affiliate | third party paid per lead | affiliate engages in promotion; ESMA DP ¶ 66-70 reports Portugal, Spain, Italy, Poland restrict paid client recruitment to authorised firms/tied agents; ¶ 64: firms "remain responsible" for affiliates' communications; fn 42: whether commissions are unauthorised inducements "would need to be assessed on a case-by-case basis" | **no German source read** → unverified for DE | very high |
| B2B licence/white-label to lenders/brokers | the partner | none for the platform if it only supplies software and does not intermediate or receive success fees (R2 M0); a success-based fee flips it to § 655a | R2 § 7: "software and marketing" reading survives only if no payment is tied to introduction | partner decides; platform loses control of selection |

Tied agents: R2 § 8 records that a tied agent serves **one** firm; WpHG/WpIG tied-agent text **not fetched** (V-13 open) → do not count it as a channel.

## 2. Advertising restrictions (what text supports)

| Rule | Text | Confidence |
|---|---|---|
| Information and marketing to clients of a Wertpapierdienstleistungsunternehmen | WpHG § 63(6): „Alle Informationen … einschließlich Marketingmitteilungen, müssen redlich und eindeutig sein und dürfen nicht irreführend sein. Marketingmitteilungen müssen eindeutig als solche erkennbar sein." | verified |
| Credit advertising generally | CCD2 Art. 7(1): "fair, clear and not misleading … Wording … that may create false expectations … regarding the availability or the cost of credit … shall be prohibited" | verified text; transposition **unverified** |
| Mandatory warning | Art. 8(1): "Caution! Borrowing money costs money" | verified text; transposition unverified |
| Prohibited claims | Art. 7(7)(a),(c): credit must not be advertised as improving the consumer's financial situation or as "a substitute for savings"; optional (8)(a): ease/speed | verified |
| Leverage/loss disclosure | BUILD_SPEC says advertising "must state the leverage and the loss evidence". **No fetched text imposes that for this product**; ESMA CFD intervention (Decision 2018/796) concerns CFDs | design rule, not law |
| No paid search without licence (H15 in BUILD_SPEC) | **no source fetched**; marked [UNVERIFIED]. The licence inference is from § 655a/§ 34k, not from an advertising rule | low |

Design stance: no return claims, no "up to x leverage" headline, loss rate stated where the exposure is offered, cost table before CTA, ads not targeted by trading-activity profile (see R24: broker data cannot be an input anyway).

## 3. Channel and customer-selection mechanics

* Customers who are creditworthy and informed use broker margin at "from 4.38 %" (R16, E-26) or broker-bank securities loans at 3.75–7.55 % (R16 table) — cheaper than the concept's 18.5–47.4 % requirement (R16, C-09). So price-sensitive, creditworthy customers drop out of every channel; what remains is convenience demand and the group the statute says should not be lent to (R6 § 3).
* A channel with cheap CAC (broker app) is the channel with the worst mix; a channel with a good mix (lender's own existing customers) has low volume. R18/R19 CAC assumptions (€ 250) are **unverified (H15)**.
* Counter-evidence sought: no fetched source shows a channel where mix is good *and* volume is high. Absence is not proof; settle with a controlled pilot split by channel (R31).

## 4. B2C vs B2B-first

| | B2C | B2B-first |
|---|---|---|
| Licence | § 655a(+§ 34k per R2) [+ WpIG if broker revenue]; fully liable for lender-like information duties § 655a(2) | none if pure software/servicing (R2 M0) |
| Revenue | 0.5 % fee, contingent on § 655c timing | licence/servicing fee; success-based fee triggers § 655a |
| Risk | conduct risk lands on the platform | lender keeps the § 505a duty and § 505d consequences |
| Evidence needed | the lender's appetite for the product — R15: no lender found who offers purpose-restricted credit for leveraged trading | same |
| Weak point | channel adverse selection | selling a tool to lenders who then refuse the product (R15) |

## 5. What this means

B2B-first reduces the platform's licence burden but not the product risk: the lender's loss on the 75–89 % loss population is the same, and a lender with a § 505d exposure will price or refuse accordingly (R4, R15). Distribution does not create a viable channel for the concept as defined; it only determines who carries the conduct liability.

## 6. Open items

| ID | Question | Next step |
|---|---|---|
| D-1 | GewO § 34k text and whether a platform fee triggers it | fetch gesetze-im-internet.de/gewo/__34k.html |
| D-2 | German position on affiliate/finfluencer paid recruitment for credit/investment | BaFin Merkblatt; UWG commentary |
| D-3 | Tied-agent provisions (V-13) | WpHG § 2(10)/WpIG fetch |
| D-4 | Paid search policy for consumer credit (H15) | Google Ads financial-services policy page (dated) |

## 7. Channel-by-channel under the conduct rules (E-45)

The conduct rule decides channels, not marketing spend. § 505a(1) S.2 says the
loan may be granted only if repayment is likely, and WpHG § 63(1) requires
best-interest conduct. A channel that finds customers *because* they have no funded
capital to trade is a channel that finds customers whose repayment is unlikely —
the rule forbids the sale, however it is sourced.

| Channel | Lawful? | Why |
|---|---|---|
| Direct B2B sale of software to a licensed lender/broker | Yes | the platform sells a tool; the lender keeps the duty |
| Partner channel via a BaaS/BSP | Yes in principle | Same, plus the partner’s licence |
| Affiliate / finfluencer recruitment | **Unverified and high risk** | Paid recruitment of consumer credit can trigger § 34k and UWG; conduct risk lands on the platform |
| Marketplace advertising to consumers | **No as designed** | Advertising targets the population the conduct rule excludes |
| Bank branch / bank partner | Yes for information, not for the product | The bank’s own § 505a assessment still excludes the demand population |

**The finding:** the only channel that survives the conduct rules sells
*software to licensed institutions*; every consumer-acquisition channel sells the
product to the population the rules exclude. Distribution therefore reinforces
the pivot, not the lender.