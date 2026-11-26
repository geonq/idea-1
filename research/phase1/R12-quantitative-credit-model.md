# R12 — Quantitative credit model

**Verdict:** None of the 75 unsecured proxy scenarios covers funding and credit loss at 17.28%, even before acquisition and overhead. No point reaches a profitable €100m valuation at the assumed 3–5× revenue multiples and R19 costs, even if there are no defaults. These are conditional model results, not an empirical estimate of loan defaults or a legal ruling.

## 1. Inputs and evidence

| Input | Value | Basis / confidence |
|---|---|---|
| Ticket, fee, term | €15,000; 0.5% (€75); 36 months | R19/brief design; fee arithmetic C-05; assumes collection after the revocation window (E-12, DE statute) |
| Nominal annual price | 17.28%, configurable | 2 × 8.64% (E-25, verified DE unsecured MFI new-business rate, Sep 2026; E-29, DE BGH 1990 excerpt). 2× is a comparison heuristic, not a safe harbour (E-23/E-24). |
| Funding | 8.64% on outstanding performing balance | **Assumption:** same value as E-25 comparison rate, not measured lender funding; get a lender term sheet (V-07) |
| Balance | Linear principal repayment; average 50% of original balance for a fully performing loan | **Assumption** consistent with R18/R19 approximation. No prepayments; no reinstatement or accrued interest recovery. |
| E-27 anchors | IE-CBI 75%; FR-AMF >89%, rounded down to 89% | Verified *retail CFD trading losses* (IE 2013–14, FR 2009–13, cited by ESMA Decision 2018/796). **Assumption:** apply shares directly as 36-month stress PDs, not as observations with a common horizon. |
| C-01 anchor | 89% over 12 months | 12-month simulated broker close-out, not loan default. **Assumption:** treat every close-out as a default and extend the same monthly hazard for 36 months. Not pooled with E-27. |
| Loss given default (LGD) | 30/45/60/75/90% of exposure at default (EAD) | **Scenarios**, baseline 45% from R4/R19; net of ordinary recovery, not fitted. Default can occur with or without a trading loss. |
| § 505d(2) BGB claim bar | 0/25/50/75/100% of defaults | **Scenarios**, assumed constant by month. E-14 (DE statute) bars claims for breach in qualifying cases and has exceptions; incidence unverified (E-30/V-21). Does not model § 505d(1) interest reduction. |
| Collateral | €0 reliable in base; €8,250 hypothetical | C-08: no third-party close-out right in three terms reviewed, not a market-wide finding. C-01: 0.55 × L modelled account residual (code averages capped recoveries across paths, including survivors), not observed cash to a lender. C-02 is the full-cover theorem, not the source of 0.55. |
| Valuation and costs | €100m target, 3–5× revenue, €250 CAC, €18m annual fixed costs | Target from brief; multiples are **assumed**, not comps; costs are **unverified R19 assumptions**. No ancillary revenue is assumed. |
| Lender capital | 75% RWA density × 8% capital ratio = 6% of performing book | **Illustration only**: R4/R19 unsecured exposure assumption (V-07) × assumed planning ratio. Not a finding on CRR, actual own funds, buffers or funding commitments. |

## 2. Monthly cohort arithmetic

- For proxy probability `p` over `n` months, monthly hazard `h = 1 − (1 − p)^(1/n)`. Start with one performing loan; each month has default mass `D_t = S_t × h` and next survival `S_(t+1) = S_t − D_t`. Cohort totals are per loan × cohort size. No RNG is needed.
- Mid-month EAD is `B_t = L × (1 − (t − 0.5)/36)` for months `t = 1…36`. `A = Σ[(S_t − D_t/2) × B_t] / 12` is expected balance-years. Defaults pay interest until mid-month, then stop; interim arrears are not modelled.
- `Revenue = €75 + r × A`; `funding = 8.64% × A`. Revenue combines the platform fee and lender interest for the upper-bound economics; principal repayments and recoveries are not revenue.
- `EL = Σ D_t × B_t × [(1 − bar) × LGD + bar]` in the unsecured case, assuming the qualifying bar wipes out recovery on the affected claim. Hypothetical independent perfected collateral preserves up to `min(€8,250, (1 − LGD) × B_t)` for barred defaults; it is not added again on enforceable defaults.
- Gross break-even PD solves `EL = revenue`; funded break-even PD solves `EL = revenue − funding`. At the 2× price with no bar, divide those respective revenue budgets by `Σ D_t × B_t` to get the maximum LGD on EAD. Both tests exclude acquisition and fixed costs. Amounts are undiscounted.

## 3. Results

Selected rows from `python analysis/credit_model.py`, default price, EUR per origination. The script prints every LGD × bar cell for each proxy.

| 36m PD proxy | LGD | Bar | Gross revenue | EL | EL/revenue | Gross BE PD | Funded BE PD | Funded net |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 75.00% IE-CBI | 30% | 0% | 2,649.51 | 2,065.15 | 77.94% | 83.20% | 59.67% | −702.90 |
| 75.00% IE-CBI | 45% | 0% | 2,649.51 | 3,097.73 | 116.92% | 69.39% | 45.28% | −1,735.47 |
| 89.00% FR-AMF | 45% | 0% | 2,177.64 | 4,027.47 | 184.95% | 69.39% | 45.28% | −2,901.15 |
| 89.00% FR-AMF | 45% | 25% | 2,177.64 | 5,258.08 | 241.46% | 59.54% | 36.93% | −4,131.76 |
| 89.00% FR-AMF | 45% | 50% | 2,177.64 | 6,488.69 | 297.97% | 51.93% | 31.14% | −5,362.38 |
| 89.00% FR-AMF | 45% | 75% | 2,177.64 | 7,719.31 | 354.48% | 45.94% | 26.90% | −6,592.99 |
| 89.00% FR-AMF | 45% | 100% | 2,177.64 | 8,949.92 | 410.99% | 41.15% | 23.67% | −7,823.61 |
| 99.87% close-out | 45% | 0% | 1,074.51 | 5,729.13 | 533.19% | 69.39% | 45.28% | −5,154.38 |

```text
IE-CBI loss proxy (E-27) | monthly hazard 3.78% | PD36 75.00%
Funded non-negative: 0/25; 2x unbarred LGD max: 38.49% gross, 19.79% funded
FR-AMF loss proxy (E-27) | monthly hazard 5.95% | PD36 89.00%
Funded non-negative: 0/25; 2x unbarred LGD max: 24.33% gross, 12.58% funded
Hypothetical protected EUR 8,250, LGD 45%, bar 100%: EL 4,027.47, funded net -2,901.15
close-out proxy (C-01) | monthly hazard 16.80% | PD36 99.87%
Funded non-negative: 0/25; 2x unbarred LGD max: 8.44% gross, 4.51% funded
```

The strongest gross row clears credit loss, but not funding. Even crediting hypothetical protected collateral at the FR-AMF proxy only restores the unbarred economics in that sensitivity. The C-06 ~21% threshold is not directly comparable: R4 applies a compounded end-of-term haircut without separate default probabilities or an amortising balance. This model separates PD, EAD, net LGD, and funding.

## 4. Back-solving a €100m company

For multiple `M`, annual required revenue is `€100m/M` (€20m at 5×, €33⅓m at 3×). `N = ceil(required revenue / lifetime revenue per origination)` in steady state, not in launch year. `New lending = N × €15,000`, `performing book = N × A`, `capital proxy = 6% × book`. No additional capital for delinquent exposures or bank/company buffers is included. R18's E-08 €750k WpIG initial-capital figure applies only to the relevant licensed structure; it is not a substitute for lender book capital and is not added here.

```text
EUR 100m value | annual steady-state volumes | capital proxy at lender
case          mult   rev EURm    loans   new EURm book EURm  cap EURm result EURm
combined PD89   3x      33.33   15,308     229.62    186.27      11.18      -66.24
combined PD89   5x      20.00    9,185     137.78    111.76       6.71      -46.94
combined PD0    3x      33.33    8,412     126.18    189.27      11.36       -3.12
combined PD0    5x      20.00    5,047      75.70    113.56       6.81       -9.07
platform fee    3x      33.33  444,445   6,666.68  5,408.02     324.48      -77.78
platform fee    5x      20.00  266,667   4,000.01  3,244.81     194.69      -46.67
Best 2x contribution before fixed costs: 44.64% of revenue; EUR 14,879,300 at 3x, EUR 8,927,580 at 5x
2x fixed-cost hurdle: EUR 18,000,000; minimum revenue even at PD0: EUR 40,324,477
No viable PD at the 2x price and EUR 20m-33.33m revenue with R19 costs.
All internal checks passed.
```

- **Combined** is a lender-plus-platform upper bound, not revenue the brief's intermediary books. Annual result is `N × (revenue − EL − funding − CAC) − €18m`; PD89 uses 45% LGD and zero bar. The brief's **platform** books €75, not loan interest. Its result shown is `N × (€75 − €250)` before any overhead, and the book and capital at PD89 would sit with a partner lender.
- C-07/R18 quotes ~25,200 loans for €100m **revenue**, not valuation. Its denominator ~€3,965 is near full-term collection (€3,963 here), not the ~€2,020 R18 itself states at half repayment under its all-or-nothing model. R12 instead collects interest until simulated default and removes that inconsistency.
- **Implied operating break-even PD: none**, not even 0%. At 2×, half of interest goes to funding, so before EL and fixed costs the contribution share is `0.5 − (€250 − €37.50)/revenue per loan`. That share is maximised at zero default and 17.28%, since revenue per loan is then highest. Lower prices and positive EL cannot improve this upper bound. Across 3–5×, the largest contribution is below €18m. The fee-only platform is loss-making at any PD given the CAC assumption.

## 5. Thresholds that would change the verdict

- **First number to measure: 36-month loan default incidence.** At 45% LGD and no claim bar, below **45.28%** flips funded combined unit margin positive before CAC/overhead. At a 25% bar, the threshold is **36.93%**. Alternatively, keeping the FR-AMF proxy and no bar would require LGD below **12.58% of EAD**. Validate with a lender's matched, mature loan vintages and net recoveries; E-27/C-01 do not measure either.
- **Valuation is a separate hurdle.** Even with zero defaults, combined fixed costs must fall below **€14.88m/year at 3×** or **€8.93m at 5×** at current CAC and funding; strictly lower for positive profit. At current costs, even zero defaults require >€40.32m annual revenue, equivalent to <2.48× for a €100m value. These are necessary economic hurdles, not evidence of a market or valid multiple.
- **Platform-only:** effective CAC must be below **€75** to have positive contribution before overhead without another revenue source. A lower PD alone cannot change this arithmetic. Confirm contracted platform fees and channel CAC, a lender's funding/credit appetite, and a signed enforceable broker arrangement (C-08, V-18/V-19) before claiming any feasible launch volume.

Confidence: high on arithmetic conditional on these inputs. Unverified: product-level PD, recovery and claim-bar frequency (mature lender vintages and DE legal review), funding/capital (lender term sheet), and eligible volume or multiples (qualified demand and comparable transactions). The stress grid does not rule out a different population or business model.
