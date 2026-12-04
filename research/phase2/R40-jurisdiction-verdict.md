# R40 — Jurisdiction verdict

Status: complete 2026-11-24. Four rows verified: Germany, the United States, the
EU (R36) and offshore (R38). This is the phase-2 addendum to
`FINAL_FEASIBILITY_REPORT.md` § 10; Germany stays the negative case.

**The question, once, so every row is comparable.** Test the same three
functions for each jurisdiction: (1) may the platform lend to the customer; (2) may it
hold and realise the customer's securities on default; (3) what price band does
the law permit. The product needs all three at once.

## 1. The grid

| Route | Lend? | Realise collateral on default? | Price band | Status |
|---|---|---|---|---|
| **Germany (DE)** | No: the consumer loan needs a § 34c GewO BaFin permission (E-05/E-06); the deposit business even needs § 32 KWG (E-08) | No third-party default sale (AGB § 307/§ 498, E-12–E-14); the broker's § 290 BGB clearing may absorb the margin (R5) | 8.64 % peer, 17.28 % ceiling; the § 505a/§ 505d sustainability route only reaches the p = 1 price of ~41–43 % (E-24a) | **verified** |
| **USA (US)** | Yes, by an LLC under Reg U — but only up to **50 % loan-to-value** (E-46); arranging is on the same terms | Not as a third-party instruction; the carrying broker's own margin close-out applies (R37 § 5) | The price must fit the 50 % LTV: $15k against $15k of stock is exactly at the cap | **verified** |
| **EU alternative (R36)** | Only as a licensed firm's own credit: CCD2 Art 2(2)(e) excludes credit from an investment firm or credit institution *involved in the transaction*; MiFID Annex I B(2), passported only with the service (Art 34(1)) | The firm is the position holder; the loan is the firm's own money, so the broker's close-out is the only lawful realisation | Initial capital EUR 150k–750k (IFD Art 9); retail CFDs capped permanently (AFM 3.33/5/10 % margins); NL 12 %, FR 8.56 % above EUR 6 000, LT 40 % + 0.04 %/day presumptively unreasonable | **verified** |
| **Offshore (R38)** | A *dealing* licence only (Seychelles US$100k, E-50), not a lender licence; Stake itself is the onshore case (E-49) | No third-party realisation; the broker's margin does it | The Seychelles FSA may condition holding client assets; no permitted band for German clients was found | **verified** |

## 2. What the four rows say together

- **In every tested jurisdiction the only retail-legal form is a licensed firm's
  own-money margin account.** Germany forbids the third-party consumer loan; the
  US allows it only to 50 % of the stock's value; the EU allows it only as
  credit granted by an investment firm *involved in the transaction*, at
  EUR 150k–750k of initial capital, with retail CFD forms permanently capped;
  offshore buys a dealing licence, not the customer.
- **The supporting number is in R39.** The 50 % US cap is a 2:1 margin loan —
  exactly the broker's own standard; the NL 12 % and FR 8.56 % caps sit below
  the 8.64 % peer rate; the p = 1 price of 41–43 % is far from the EU's
  permitted and sustainable pricing. So where a lender form is permitted, the
  arithmetic loses money; where the arithmetic could work, the form is a margin
  account.
- **One institution appears in all four rows:** the broker/margin position. That
  is why the pivot in D-028a is not a concession to regulation — it is what
  regulation leaves.

## 3. The one nuance jurisdiction actually buys

| Lever this changes | Germany | EU | US | Offshore |
|---|---|---|---|---|
| Who may be the counterparty | BaFin-permitted lender (not available) | MiFID firm / credit institution | LLC, but 50 % LTV | licensed dealer for non-EU clients |
| The maximum size of the loan | n/a (lending forbidden) | firm capital and own funds; retail CFD caps | 50 % LTV, § 220.12 50 % initial | licence conditions |
| Whether the customer can be served | only via the licensed intermediary route (R2/R16) | yes, with a passport, as a service | yes, unless the customer's state reclassifies or bars it | only where the client is lawfully served |
| The price band | 8.64–17.28 % | as permitted per state (NL 12 %, FR 8.56 %) | the margin rate of the broker | dealer terms |

The nuance is narrow but real: jurisdiction decides **who owns the loan and how
much leverage is possible**, not whether the product is a loan or a margin
account. Every route with a price that works turns out to be the broker's
position; every route that keeps the loan turns out to have no price that works.

## 4. What would falsify this

- A member state whose law licenses a non-bank firm to lend to retail against
  securities *and* lets it realise the collateral without the broker, at a price
  above the peer rate. R36 found none and marks the national NCA instruments of
  CySEC/BaFin/AMF/CNMV as unfetched, so this is open, not established.
- An offshore licence that permits enforcement against the customer's local
  securities and a price above the verified default rate. R38 found none: the
  Seychelles and Vanuatu licences are dealing licences, and St Vincent refuses
  forex outright.
- A broker arrangement that pays the platform for the software *and* shares the margin
  economics. No partner offer exists; R2/R21 assume no commission.

**Verdict.** The question "can the platform do this, and where?" has one answer in
every jurisdiction tested: **only as the licensed margin account it was trying to
avoid.** Germany says no directly. The US caps it at the broker's own 50 %. The
EU permits it only as an investment firm's own credit, at capital the firm must
hold, with retail CFD leverage capped. Offshore buys a dealing licence that
cannot lawfully take the customer. The jurisdiction work therefore closes the
last open door in the phase-1 report — not because a regulator singled the
product out, but because in every regime the loan-with-naked-default-remedy is
arithmetically the same thing as the margin account, and that is who the law
lets hold the securities.
