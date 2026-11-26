# R18 — Market sizing

Priority P1 (but decisive for the € 100m thesis). Depends on R6, R2. Status:
**drafted, self-reviewed only** (D-004).

Question: is the eligible market large enough that € 100m of revenue is
arithmetically reachable, before asking whether it is legally permitted?

Method: bottom-up, with every unknown made explicit and every excluded group
netted out. **No number in this module is a fetched market size**, because no
verified account-level German dataset was obtained (`V-03`, `V-04`). The
contribution of the module is therefore a *bound*, not a figure — which is the
honest form of the answer.

---

## 1. The revenue identity

Revenue per loan, at a lawful price, is

    revenue = fee (0.5% of L) + interest collected

and the interest collected is bounded by (i) the lawful rate ≈ 17.3 % (R4 § 1.1),
(ii) the term the customer actually stays in the position, and (iii) whether the
loan is repaid or resolved through collateral (R5 § 4: 89 % of paths close out before
maturity; residual ≈ 0.55 L).

Take L = € 15 000, fee € 75, full 3-year interest at 17.3 % on the average
outstanding balance (≈ 50 % of L) ≈ € 3 890 if repaid.
Expected interest is far below that: at a 50 % probability of full repayment,
≈ € 1 945, giving ≈ € 2 020 per loan; at the modelled close-out population
(89 %), a large share of loans never accrue a full term of interest.

Required loan volume for € 100m of revenue:

| Revenue per loan | Loans per year for € 100m | Implied ticket volume |
|---|---|---|
| € 3 965 (50 % repaid, 17.3 % on the average balance) | ≈ 25 200 | ≈ € 380m of new lending |
| € 1 983 (25 % repaid / early cure) | ≈ 50 400 | ≈ € 760m |
| € 75 (fee only, interest uncollected) | **1 333 333** | **€ 20bn** |

So the € 100m revenue target is reachable **on paper** at ~50k loans per year
if the price were lawful and half of all customers repaid. That is exactly why
the target looks plausible in the founder's deck and why the arithmetic matters:
the same model that produces € 100m revenue produces a **larger loss**, because
at LGD 45 % the same 50k loans destroy ≈ € 340m (50 000 × 0.45 × € 15 000 ×
0.5). Revenue is not the binding constraint. **Profit is** — R19.

## 2. The customer funnel, with exclusions applied

Bottom-up chain (each stage unverified):

    German adults                                       ~ 70m   [census, not fetched]
        with a securities account                       ?       [V-03]
            trading with leverage ≥ 5x                  ?       [V-03, V-04]
                not served by broker margin             ?       [V-09]
                    creditworthy under § 505a           ?       [V-12]
                        willing to pay ≥ 17.3 %          ?       [R6 § 3]
                            = eligible market

The last four filters are not independent. By R1 § 3 and R6 § 3, groups 3–5 are
*the same people*: anyone the broker serves is not in 4; anyone the broker
refuses is by construction in 5's excluded set; and anyone willing to pay the
lawful ceiling is the price-sensitive group that broker margin already serves
cheaper.

The eligible set is therefore not "small" in the ordinary sense. It is the
**intersection of three sets that the concept needs to be disjoint**, and the
honest statement of its size is: unmeasured, plausibly near zero, and **the
larger it is, the more it consists of people § 505a says must not be lent to**
(R6 § 3).

## 3. What size would be needed, and is it plausible?

To justify the cost structure in R19 (two licensed entities, credit operations,
compliance, marketing), the company needs roughly:

| Cost line | Order of magnitude | Note |
|---|---|---|
| Two-entity licensing and capital | € 750k + bank capital | WpIG § 17(1) No 1(c) (E-08); E-07 forces the split |
| Credit operations and underwriting | € 2–4m p.a. | assumption, unverified |
| Marketing at lawful CAC | € 250 × 50 000 = € 12.5m p.a. | R19; CAC from H15 (unverified) |
| Technology and data | € 2–3m p.a. | design, R21 |
| **Total recurring** | **≈ € 17–20m p.a.** | arithmetic on the rows above |

Against revenue ≈ € 96m at 50k loans and 50 % repayment, *if* the loss were
zero. With LGD 45 % and 89 % close-out the expected loss is a multiple of
revenue (R19). The company would need to be **large** before it was profitable
— and it cannot be large lawfully.

## 4. Verdict

- The € 100m revenue figure is reachable only in a world where a lawful price
  covers the loss — which R4 shows is empty for LGD 30–60 %.
- The eligible market, defined properly (netted for broker-served and
  § 505a-excluded customers), is **unmeasured and plausibly near zero**.
- The concept's demand is inversely related to its legality. This is not a
  market-size "gap"; it is a **structural feature** — the TAM is the harm
  population.
- **Confidence:** the *direction* is high (it follows from R1 § 3 + R4 § 4);
  the *magnitude* is unverified. `V-03`, `V-04`, `V-09` are the tasks that
  would convert it.
