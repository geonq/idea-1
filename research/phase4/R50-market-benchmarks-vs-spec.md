# R50 — Market benchmarks vs the arbitrage spec

Scope: test the owner's credit-arbitrage spec (borrow €500k at 1.9% / 20y fixed; on-lend
as loans from €200 at 6%; keep the spread) against public market numbers. Germany, US,
offshore. Legality, not morality. No partner commitments.

## 1. The three numbers in the spec, against the market

| Input | Spec | Market | Source (fetched 2026-11-25) |
|---|---|---|---|
| 20y fixed funding (DE, secured) | 1.9% | **4.43%** (20y, 24.11.2026); 20y range 4.3–4.9%; 10y 4.0–4.5% | hypofriend.de/de/bauzinsen; vergleich.de/aktuelle-bauzinsen.html |
| Non-bank warehouse funding (consumer assets) | — | **SOFR + 350–500 bp ≈ 7–9%**, "can move materially higher for first-time institutional facilities" | axisgroupventures.com/post/warehouse-financing-for-fintech-lenders |
| Price for small-ticket consumer loans | 6% | **up to 195% APR** on $500–$5,000 tickets; **net charge-off 51.4%** of average receivables; ~1/3 of portfolio in default; 75% of pre-tax income from refinancing | CRL, *Lost Opportunities*, 27 Jan 2026 (OppFi 10-K data), responsiblelending.org |
| Banks with deposit funding, $1,000–$2,500 tickets | — | APRs **<36%**, and "only a few … short-term profitability is the primary goal" | FDIC Small-Dollar Loan Pilot, FDIC Quarterly 2009 3(2), fdic.gov/system/files/2024-07/smalldollar.pdf |
| US per-state licence (California CFL) | — | $25,000 net worth, $25,000 surety bond, ~$475–500 state+NMLS fees | Financial Code § 22104 (california.public.law); legalhelp.us CFL requirements |
| DE licence capital | 1.9% "arbitrage" | **€5m** CRR credit institution; **€750k** WpIG, securities credit only | KWG § 33(1) Nr. 1 d; KWG § 32(1) Satz 2 (verified 2026-11-25) |

FDIC pilot scale, for calibration: 31 banks, 16,000 loans, $18.5m aggregate; SDLs 8,346
loans / $5.5m (avg ≈ $659); NSDLs 7,681 / $13.0m (avg ≈ $1,690).

## 2. Corrected arithmetic (the part that decides)

Per €100 principal, 36-month amortising loan, 6% APR: monthly payment €3.042, total
€109.50 → **interest = 9.5% of principal**.

Funding the same €100 for 36 months at 4.43%: 100 × 4.43% × 3 = **€13.29** (simple;
compounded slightly more).

→ At 6% price and 4.43% funding the loan is **negative by €3.8 per €100 before any
default**. At 5% PD / 45% LGD (another €2.25) it is negative by €6.0 per €100.

Break-even APR, 36 months, 4.43% funding:

| Assumed PD / LGD | Break-even APR |
|---|---|
| 5% / 45% | **9.6%** |
| 5% / 100% | **15.5%** |
| 10% / 100% | **~31%** |
| 51.4% / 100% (the market's disclosed charge-off) | **~125%** |

Cross-check with the market: OppFi prices up to 195% against a 51.4% charge-off. The
market's price is not gouging; it is roughly break-even-plus-margin for that loss rate.
That coherence is the finding: **the price is a function of the loss rate, and 6% is a
price for a loss rate near 0–2%, not for this segment.**

So the 1.9% does not merely understate funding by 2.5 points. Combined with 6%, it
inverts the sign of the trade before a single default.

## 3. Why the 1.9% cannot be a market number

- 20y fixed DE retail: 4.3–4.9%. Even the cheapest secured mortgage money is 2.4–3.0
  points above 1.9%.
- Unsecured non-bank warehouse: 7–9%. For a first-time facility, higher.
- Therefore 1.9% for 20 years exists only as (a) related-party / subsidised funding,
  (b) a mispriced or floating facility, or (c) a grant. If (a), the spread is a transfer,
  and its legal home is transfer pricing (§ 1 AStG) and the interest barrier (§ 4h EStG),
  not the loan book.

## 4. The only structure where 6% is a true price

Collateral changes LGD, and LGD is the term that moves the break-even most:

- Unsecured consumer: LGD ≈ 90–100% → 6% needs PD ≲ 1–2%.
- Broker-held depot with contractual close-out (the broker-bank margin form): LGD ≈
  20–30% → at PD 5%, break-even ≈ **4.5–6.5%**, which 6% clears.
- That is the same conclusion as the earlier licence work: credit inside the broker's
  perimeter is the one place the spread exists. Outside it, 6% is below the funding cost.

## 5. Consequences for the product

1. The commission app does not depend on any of this and stays legal and cheap.
2. The arbitrage at €200/6% fails three tests at once: funding (1.9 vs 4.43), price
   (6 vs ~9.6 floor at benign assumptions), ticket (€200 vs €420 to cover €40/loan
   servicing, and vs ~€1,000+ to be robust).
3. A screening asset (the 10-step quiz) has a computable value: if it moves the loss
   rate from 51% to 15%, the required APR falls from ~125% to ~40%; if it reaches
   benign 5%/45%, the required APR is 9.6%. The quiz's worth is exactly the price
   reduction it buys — and it can be measured in weeks on operational labels
   (abandoned position, ignored margin call, complaint) without lending a euro.
4. Where 6% can be true, it is the collateralised, broker-perimeter loan; the honest
   "small and short" version of the spec is €1,000+ tickets at ~10–12% with a collateral
   or close-out term, not €200 at 6%.

## 6. The close-out mechanism (added after owner's note)

Owner: "we will notify people if they miss their payment their position will get closed; these
degens will make sure to have the payment on time."

This is an LGD lever and it is the right one. It is also, precisely, the margin-loan
mechanism (Wertpapierkredit), so it belongs to the licensed structure, not to the
unlicensed consumer-loan wrapper.

### 6.1 What it buys, numerically (PD 5%, 36 months, break-even APR)

| Funding | LGD 15% | LGD 45% |
|---|---|---|
| Broker deposit ~2.44% | **~5.3%** | ~6.9% |
| DE 20y secured 4.43% | ~7.6% | 9.6% |
| Non-bank warehouse ~7.6% | ~11.0% | ~13% |

So the close-out is worth roughly 2 points of break-even; cheap funding is worth another
~2. At the broker's 2.44% plus a collateralised close-out, 6% is a price with margin. At
market funding, 6% is still below break-even even with LGD 15%.

### 6.2 The German limit on "one missed payment → closed"

For a consumer installment loan it does not exist in that form. § 498(1) BGB: the lender
may terminate only if the borrower is in default with **at least two consecutive
installments**, is in default with **at least 10% of the nominal for terms up to three
years** (5% above three years), and the lender has set a **two-week** cure period with the
declaration that the whole balance will be demanded. On a €200 / 6% / 36-month loan the
monthly installment is ~€6.08 and 10% of nominal is €20 — the statutory threshold is
reached at about **four** missed installments, not one.

So the lawful form is the margin call, not the installment default: daily mark-to-market
on an LTV trigger, a cure period, and a close-out only to the extent needed (AGB control,
§ 307 BGB; default interest capped at § 288(1) via § 497(1), booked separately per
§ 497(2); forbearance under § 497a).

## 7. Still unmeasured

- Servicing cost per loan in 2026 for a digital lender (public per-loan figure not found;
  the €40 used above is a planning assumption, not a citation).
- Prepayment behaviour on 36-month micro-loans (drives the duration gap in §2).
- Whether 20y fixed funding at 1.9% exists at all in the owner's intended form.
