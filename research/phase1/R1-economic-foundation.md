# R1 — Economic foundation

Priority P0. Status: **drafted, self-reviewed only** (D-004). This module asks
the question the founder's thesis never asks: *what is the customer actually
buying, and is it worth more than it costs?*

---

## 1. The transaction restated without the branding

The customer borrows L at rate r, deposits it at a broker, and trades with
leverage. Three positions are created at once:

1. A **debt** of L + interest, full recourse, to a lender.
2. A **margin position** of L / (own capital) with the broker, margin-called
   and closed out by the broker (E-19: close-out standardised at 50 % of initial
   margin).
3. A **gamble on a zero-sum-minus-costs process**: after spread, commission,
   financing and slippage the aggregate retail result is negative by
   construction.

The customer's benefit is not "credit" as such; it is **position size**. The
question is whether the extra size has positive expected value for the person
buying it. Under any of the standard behavioural accounts — overconfidence,
illusion of control, gambler's fallacy, near-miss reinforcement — the answer is
no, and the customer cannot know it. That asymmetry (the seller can measure it,
the buyer cannot) is what makes the transaction a candidate for § 138(2)
exploitation of inexperience rather than a neutral sale.

## 2. Need versus vulnerability: the brief's own fork

The founder's premise ("underserved borrowers need capital to trade") collapses
into two mutually exclusive readings:

| Reading | Statement | Consequence |
|---|---|---|
| **Need** | Customers are creditworthy, informed, and merely lack a lender willing to accept a securities portfolio as security | The product is a **secured** loan at a rate near the broker's margin rate; there is no reason for a 0.5 %+27 % structure, and the whole "assessment engine" is unnecessary. A wealth manager or a private bank does this today |
| **Vulnerability** | Customers cannot fund a position that keeps them solvent, and are buying credit to stay in a losing trade | The product works only by exploiting exactly the state § 138(2) names (Zwangslage, Unerfahrenheit, Mangel an Urteilsvermögen) — and § 505d(2) then bars the lender's claim (E-14) |

This is not a rhetorical dilemma. It is the fork the business must resolve
before a single line of code, because the two readings have different
customers, different pricing, different partners and different legal exposure.
**The founder's materials describe the second reading while claiming the
first.** That is the central marketing/legal inconsistency of the concept.

## 3. Substitutes, measured by price

The relevant substitute is not a traditional bank loan; it is **broker margin**,
which is already available to the same customer on the same asset with no new
counterparty:

| Substitute | Cost of borrowing | Collateral | Recourse | Source |
|---|---|---|---|---|
| Broker margin loan | from **4.38 %** (cash 3.38 %) | the account itself | broker set-off/close-out, no consumer-credit duties | E-26 |
| German MFI, loans to households, **consumption** (unsecured, new business) | **8.64 %** | consumer credit | full recourse | E-25 |
| **This concept** | lawful ceiling ≈ **17.3 %** (2 × 8.64 %); rate needed to cover loss ≈ **32 %** at LGD 45 % (E-23, E-24, C-06) | securities account | full recourse | R4 § 2 |

The concept's honest comparison is with the first row. Broker margin is
cheaper, instant, requires no credit assessment under § 505a, no text-form
contract under § 655b(1), void if breached (§ 655b(2)) (E-12), and creates no § 505d exposure. For a
creditworthy, informed customer the product is **strictly dominated**: it
charges a new intermediation fee for money the broker already lends at the
market rate.

For a non-creditworthy customer the product is not a substitute but an
**increase in permitted loss**: the broker would not have lent, and the product
lends precisely to the person the broker's limit was protecting.

## 4. Is there any genuine value added?

Three candidates, each examined:

| Claim | Verdict |
|---|---|
| *"Better rates than the broker"* | Impossible: the lender must fund, price risk and earn a margin; the broker lends against its own custody and its own execution revenue (E-26). The lender's floor (17–41 % at LGD 30–60 %) is 3–8× the broker's rate |
| *"Access for customers the broker won't serve"* | That is adverse selection by construction: the excluded population is the higher-risk one, and the product's safety claim (§ 505a assessment) is precisely the filter being bypassed. R6 |
| *"Education/trading literacy before credit"* | Laundering a credit product as education: if the score is non-predictive the assessment fails § 505a (V-12); if it is predictive, the lender's own data says the customer should not be lent to. R11 |

There is a fourth, not in the materials: **portfolio-secured lending to
high-net-worth customers as a private-banking product** (Alternative 3 in R28).
That is a real business, worth less than the concept claims, and not what the
company is building.

## 5. Conclusion

**H01 and H03 are revised downward:** the economic foundation is negative for
the customer population the concept can actually serve, and the only customer
for whom the concept is neutral is the one for whom it is redundant. The
"underserved need" is either a need that broker margin already meets or a
vulnerability that the product monetises. No third reading survived this
module.

**Consequence if false:** if a large, creditworthy, informed population were
borrowing at above-market rates purely for convenience, the product would be a
pricing innovation. That population does not exist in the German retail data
the module could obtain (broker margin at 4.4 % is already available to it,
E-26); the module is therefore closed with **medium-high** confidence rather
than verified, because the population sizes themselves remain unmeasured
(V-03, V-04, V-09).
