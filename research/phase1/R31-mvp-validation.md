# R31 — MVP and validation gates

Priority P1. Status: **drafted, self-reviewed only** (D-004).

The gates below are **falsification gates**: each one has an answer that ends
or reframes the project. A gate is not "passed" by being skipped; an
unanswered gate is a `no` for funding purposes.

---

## 1. Phase 0 — Can the concept be committed to at all? **Currently: no.**

| Gate | Question | Status | Evidence |
|---|---|---|---|
| 0.1 | Is the activity lawful as designed? | **no** (needs a WpIG permission, E-05/E-06) | R2 |
| 0.2 | Can a price be both lawful and loss-covering? | **no** (0 of 36 combinations, C-06; break-even LGD ≈ 21 %) | R4 |
| 0.3 | Is there any eligible customer with binding demand? | **implausible**, unmeasured | R1, R6, R18 |
| 0.4 | Can the lender recover? | **no in the default population** (§ 505d(2), E-14) | R3 |
| 0.5 | Is enforcement available? | **unverified, likely not** (partner, V-18) | R3 § 6 |

Phase 0's exit is: **do not build.** The remaining phases are listed so that
the programme can be resumed if any of 0.1–0.5 changes, not as a plan of
record.

## 2. Phase 1 — Legal closure (30–60 days, no capital, no licence)

| Gate | Test | Method | Exit |
|---|---|---|---|
| 1.1 (Q1) | Is there a reading of § 2(3) No 2 under which this platform is not a Wertpapierinstitut? | paid legal opinion + BaFin Merkblatt | if yes, continue; if no, **stop the credit model** |
| 1.2 (Q2) | Does § 505d(2) actually apply to this population? | two independent opinions + case law | if it does (expected), **stop** |
| 1.3 (Q10) | Is the failure debt a § 762 game/wager? | BGH doctrine review | if yes, the loan purpose is legally hollow |
| 1.4 (Q9) | Does the per-trade fee survive WpHG § 70? | § 70 text + BaFin practice | if no, revenue line 2 disappears |

Cost ≈ € 15–40k for opinions; the only spend that should be approved before
Gate 1.1/1.2 are answered.

## 3. Phase 2 — Partner proof (60–120 days)

| Gate | Test | Exit |
|---|---|---|
| 2.1 | One broker confirms in writing that it would accept a third-party close-out instruction, with indemnity | if none, **the product has no mechanism** (RISK-04) |
| 2.2 | One lender confirms it would consider the segment at a rate inside the lawful ceiling, on collateral it can perfect | if none, **no revenue line 1** (RISK-05) |
| 2.3 | Pledge perfection and insolvency ranking confirmed by counsel (V-19, V-20) | if the collateral ranks behind the broker, the design reverts to unsecured (R20 § 2) |

## 4. Phase 3 — Data and model (90–180 days, lawful by construction)

| Gate | Test | Exit |
|---|---|---|
| 3.1 | Lawful data partnership with a lender or broker, purpose-scoped, joint controllership | without it, R10 has no input |
| 3.2 | Retrospective validation on a labelled sample, incremental AUC over income/DTI, out of sample | if the increment is ≤ 0, the moat is empty (R10 § 5) |
| 3.3 | BaFin view on a competence score as a § 505a input | if no, the score is marketing (V-12) |

## 5. Phase 4 — Minimal product, one book (only if 1–3 pass)

A single book under a single permission, with a written credit policy, a
servicing runbook, the § 498 settlement process, and a limit on
purpose-restricted lending. **No consumer launch before 1.1–1.2 are answered
positively.** The minimum lawful product is not a pilot; it is the licensed
entity.

## 6. Phase 5 — Unit economics, real

| Gate | Test | Exit |
|---|---|---|
| 5.1 | Measured default and recovery on 200+ loans under the enacted policy | d must be < break-even (R19) or the product is loss-making |
| 5.2 | Measured CAC through lawful channels (renewable, revoked) | CAC < fee + interest or the first transaction is a loss |
| 5.3 | A fee that survives § 655c(1) (after disbursement and after the revocation window) | if the fee cannot be collected, the model has no front-end |

## 7. Phase 6 — Scale, and Phase 7 — the decision

Phase 6 is the first phase in which the € 100m question becomes meaningful,
and R18 shows it is answered in the negative before it is asked. Phase 7 is
the programme's actual output: `FINAL_FEASIBILITY_REPORT.md`.

## 8. What is *not* a gate, and why

- A landing page with "join the waitlist" measures curiosity, not
  creditworthiness.
- A "no-code" prototype measures the team's ability to build forms.
- A signed LOI from a broker for *software* (R28 #2) is useful but does not
  validate the credit product.
- A founder-arranged "test loan" to a friendly customer is a criminal
  exposure, not a pilot.

## 9. Verdict

Gate 0 fails on 0.1, 0.2 and 0.4 — each independently. The honest programme
outcome is **not to run Phases 2–6 for the credit product**, and to run
Phase 1 only to the extent needed to close the open questions for the record
(`V-05`, `V-13`, `V-17`). Anything else spends money to confirm what
quoted statute already decides.
