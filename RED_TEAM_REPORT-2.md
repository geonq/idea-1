# Red team report #2 — second adversarial pass

Compiled by the lead from the reviewer child (`cca93298`, read-only, no write
tool) plus the lead's own verification fetches. Every finding below is either
verified in this session or explicitly marked as an objection.

## Ranked weaknesses

1. **The price corridor's identity is mis-specified as the operative test.**
   `analysis/price_corridor.py` solves `(1+r)^T (1−LGD) + fee = (1+m)^T`, i.e.
   the price that survives an LGD loss on *every* loan. That is a **p = 1**
   stress bound, not the break-even price. The operative test is the joint
   PD/LGD calibration. **Accepted.** Correction: R19 is now the primary
   model (≈ 37 % break-even default at the ceiling price, against a 75–89 %
   loss proxy); the corridor identity is retained as a double-loss stress
   bound with that label. The verdict is unchanged, the formulation is not.

2. **§ 505d(2) is over-read in finding 2.** The text bars „Ansprüche wegen
   Pflichtverletzung" (default interest, damages, default costs), where a
   proper assessment would have prevented the loan. **The principal claim
   survives in principle.** **Accepted.** Finding 2 narrowed across R3, R4,
   R19, FINAL and the decision log (D-026). What remains supportable: any
   value that depends on default interest or penalty is destroyed in the
   default population, and the principal still has to be enforced without a
   third-party close-out (finding 3).

3. **The funding assumption (8.64 % = retail lending rate) is too high.**
   A lender that funds at the 2.44 % deposit rate has a wider buffer, so the
   break-even default rate is ≈ 49 % at LGD 30 % / 33 % at LGD 45 %, not 19 %.
   **Accepted as a sensitivity, not a correction.** Even at deposit funding
   the break-even default rate stays below the 75–89 % loss proxy.
   Flagged in R19 as a two-column table.

4. **D-017 generalises from three broker documents.** Two prohibit
   assignment; one (IG Europe) is silent. The generalisation to the
   *market* is the weak step. **Accepted.** What would refute it: a broker
   that assigns claims anyway, a bank AGB permitting a pledge, or a
   tri-party control agreement in which the lender is custodian — the V-18
   file names the document types to request.

5. **The usury ceiling is a soft rule applied to an average rate.** BGH reads
   only as an excerpt; the 90–100 % band can suffice on harsh facts.
   **Accepted.** It is exactly why the final report does not rest on one
   ceiling multiple but on the finding that the corridor is empty at every
   market rate fetched (C-06, C-09).

6. **E-27 is a loss frequency, not an LGD.** **Accepted** (the register
   marks this already); it is why finding 2's cohort model is a stress
   proxy, not a measured default curve.

## Arithmetic

The reviewer could not run Python. Re-derivations accepted after the lead's
re-run of both scripts:

- `price_corridor.py` reproduces 22.24 %, 32.50 %, 47.37 % and the 17.28 %
  ceiling with the gap arithmetic.
- `credit_model.py` reproduces 0 of 25 funded scenarios, 8.44 % gross /
  4.51 % funded as the maximum loss-covering LGD at 17.28 %.
- The R19 break-even at the ceiling reproduces (≈ 37 % with I = 3 890;
  R19 equation.

## What would change the report

- A judgment or commentary settling whether § 505d(2) reaches the principal
  claim (V-21).
- A broker term sheet that assigns claims or names a non-broker lender
  (V-18).
- A BaFin register extract showing a WpIG add-on holder (V-26) and written
  pricing from a lender for the *identical* product.
