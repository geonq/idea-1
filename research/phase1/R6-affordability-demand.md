# R6 — Affordability and demand

Priority P0. Depends on R1, R5. Status: **drafted, self-reviewed only** (D-004).

Question: can the borrowers repay from income, is the credit affordable in the
§ 505a sense, and who actually demands this product?

---

## 1. The statutory test cannot be passed honestly

BGB § 505a(1) (E-13): creditworthiness must be assessed in the interest of the
consumer, and credit may be granted **only if the performance is likely**
(die Kreditwürdigkeit … „nur erteilt werden darf, wenn … die Wahrscheinlichkeit
der Vertragserfüllung besteht"). CCD2 Art. 18(1), (3), (6) states the same
obligation (E-13).

Read literally, this requires the lender to forecast that the *borrower will
perform* — for a loan whose repayment depends on leveraged trading. What do we
know about that forecast? Not from opinion, but from the supervisors' own
evidence, which the lender is required to be able to cite:

| Population | Outcome | Source |
|---|---|---|
| French retail CFD investors, 2009–2013 (4 years) | **more than 89 % lost money overall**; average loss **€ 10 887** | ESMA Decision (EU) 2018/796, recital citing FR-AMF (E-27) |
| Irish retail CFD clients, 2013–2014 | **75 % suffered losses**; average loss **€ 6 900** | ESMA, citing IE-CBI thematic review (E-27) |

ESMA's own finding: CFDs are „not appropriate for the retail mass market
without appropriate restrictions" (E-19). A lender who must answer
"is performance likely?" has to answer against that evidence.

Therefore exactly one of these holds:

1. The assessment concludes performance is unlikely → § 505a(1) **prohibits**
   granting the credit.
2. The assessment concludes performance is likely → it contradicts the
   supervisor's published evidence, and the lender would be asserting, in
   writing, a forecast its own industry data refutes.
3. The assessment is merely formal → § 505d(2) bars the claim for breach in
   precisely the cases the assessment was supposed to prevent (E-14).

There is no fourth branch. This is why H05 ("credit only if performance
likely") is recorded as **refuted, not violated**: the statute's own condition
cannot be satisfied in good faith, which means the product cannot be lawfully
scaled. This module's finding is not that the company would break the rule; it
is that the rule forbids the product.

## 2. Affordability arithmetic

Design loan € 15 000 over 36 months. Monthly instalment at the lawful price
(≈ 8 %) is ≈ € 470; at the loss-covering price (≈ 27 %) it is ≈ € 610. For the
credit to be affordable without trading profit, the customer's disposable
income must exceed that from the start.

That arithmetic is the easy half. The hard half is that the customer does not
have € 15 000 of cash to buy securities — that is *why the loan exists* — so
the instalments must be paid from income while the securities held on margin
can be liquidated at any moment by the broker. Affordability under § 505a
therefore has to be assessed on a *market-dependent* basis, which is exactly
the modelling problem in R5/R12: the loan's serviceability and the collateral's
value are the same random variable.

## 3. Who demands this product (adverse-selection direction)

Three candidate demand groups, in order of size:

| Group | Demand | Why the product is not for them |
|---|---|---|
| Creditworthy, informed, already trading >5× | low | broker margin at 4.4 % is cheaper, instant, no consumer-credit duties (E-26) — R1 § 3 |
| Creditworthy, trading 2–5×, wants more size | *the concept's target* | broker does not refuse them; they can raise leverage limits or simply deposit more. Nothing binds. Their demand is a **convenience** demand, price-sensitive, and the concept is the more expensive option |
| Not creditworthy under § 505a, trading ≥ 5×, losing | *the only group whose demand binds* | the broker's risk limit is exactly the protection society placed on them; lending to them is financing losses the broker already refused to finance (RISK-07). The product's TAM is this group's size, and the product's harm is proportional to it |

The concept's demand is therefore *inversely* related to its legal compliance:
the larger the market, the more it consists of people the statute says must
not be lent to. R18 quantifies the consequence.

## 4. Demand realisation risk (H12)

Every safeguard the concept could adopt to survive R2–R4 reduces the demand:

- **Exposure caps and a ban on credit increases after losses** (RISK-07
  mitigation): removes the customer's actual use case — staying in the trade
  after a loss.
- **Cooling-off / training gates:** the 75–89 % of customers lose money; the
  training either filters them out (killing demand) or fails to change outcomes
  (killing the score).
- **Lifetime income cap under the usury ceiling:** removes the revenue.

The commercial question and the compliance question are not two questions. They
are the same question with opposite answers: **anything that makes the product
defensible removes the demand it monetises.** This is the same structure as
RISK-08 and is recorded as such.

## 5. Verdict

- Affordability: **not assessable honestly** for the product's purpose
  (§ 505a(1) requires a forecast the supervisors' own data contradicts).
- Demand: **inverse to legality**; the only binding demand group is the one
  the statute excludes.
- Consequence if false: if a large creditworthy group exists that genuinely
  cannot obtain broker margin and wants a consumer loan at ≥ 8 % instead, the
  demand half of this module fails. It is unmeasured (`V-03`, `V-04`), so this
  module is closed *negative on the argument* and `medium-high` on confidence,
  not `verified`.
