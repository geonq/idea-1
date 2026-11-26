# R7 — Jurisdiction comparison

Priority P1. Depends on R2. Status: **drafted, self-reviewed only** (D-004).
The full matrix lives in `REGULATORY_MATRIX.md`; this module states the method,
the German result, and the conclusion the unpopulated columns already permit.

---

## 1. Method

16 dimensions per jurisdiction: (1) permission to lend to consumers,
(2) permission to interpose in trading (introduce/size/route), (3) a
securities-credit activity class, (4) initial capital, (5) creditworthiness
and affordability duties, (6) sanction for a defective assessment, (7)
enforceability of the residual claim, (8) acceleration rules, (9) unfair-term
control, (10) retail leverage/close-out rules, (11) negative-balance
protection, (12) inducements, (13) tied-agent/outsourcing rules, (14) pledge
perfection and insolvency ranking, (15) data-protection basis for trading
outcomes, (16) advertising restrictions.

## 2. German column (verified, R2/R3/EVIDENCE_REGISTER)

| Constraint | Status in Germany |
|---|---|
| Lending permission | required (KWG § 32) |
| Securities-credit permission | required, add-on only (WpIG § 2(3) No 2; § 15(2)) |
| One-entity combination | **forbidden** (WpIG § 15(7)) |
| Initial capital | € 750k WpIG + bank capital |
| Sanction for defective assessment | **claim barred** (BGB § 505d(2)) |
| Acceleration | 2 successive instalments + 10 %/5 % + declared notice (§ 498) |
| Unfair-term control | the strict closure clause is vulnerable (§ 307) |
| Retail close-out | 50 % of initial margin standardised (ESMA 2018/796) |
| Pledge ranking | unverified, plausibly behind the broker's set-off (V-19/V-20) |

Germany is therefore closed on the three decisive dimensions (§ 2(3) No 2,
§ 505d(2), § 307/§ 498). That is not a high bar; it is a **closed door**.

## 3. The other columns: not researched (deliberately)

| Jurisdiction | Status | Why no cell is filled |
|---|---|---|
| NL, LT, EE, IE, LU, FR, CY, MT, CH, UK, US, SG, UAE, AU | **not researched** | none of their primary texts is in the repository |

Any number placed in those cells from memory would be a fabrication of the
same kind as an invented case citation (D-002). They remain blank until
fetched (`OPEN_QUESTIONS.md` Q18/Q19).

## 4. What the empty columns can still decide

Two conclusions are available without researching a single foreign statute:

1. **The binding constraint is not the permission.** A WpIG-equivalent
   licence is purchasable in every EU jurisdiction; a *statutory bar on the
   lender's claim in the default population* is not. Relocating to escape
   § 505d is precisely the regulatory arbitrage the brief forbids (RISK-13),
   and it would be sold to consumers *because* the destination is worse for
   them — a finding to publish, not a strategy to adopt.
2. **A jurisdiction is only comparable if it has both an equivalent of
   § 505d(2) and a leverage/close-out regime.** A jurisdiction that lacks
   § 505d but permits 25× leverage is not a *foothold* for this product; it is
   the harm without the protection — i.e. the product is only cheap where the
   consumer is least protected. That comparison is the whole point of doing
   R7, and it can be stated now.

## 5. What the founder should take from this

The German answer is not "Germany is difficult". It is: **the concept's
attractiveness is inversely proportional to the consumer-protection standard
of the jurisdiction.** The natural next step is therefore *not* an
international roadmap but a decision on whether the company wants to sell a
product whose profitable jurisdictions are the ones with the weakest
protection. R28's ranking (B2B analytics, RegTech) is the answer that avoids
the question honestly.

## 6. To be run next (in this order)

1. **NL** — MiFID + consumer credit; the inducement ban is the sharpest
   contrast to § 70 WpHG.
2. **UK** — FCA Consumer Duty and affordability: a modern standard that both
   the German and the arbitrage reading can be tested against.
3. **LT/EE** — the licence-shopping candidates, researched with the express
   purpose of *rejecting* them on institutional grounds rather than
   discovering a loophole.
