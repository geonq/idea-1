# BUILD SPEC — R21, R22, R23, R24, R25, R26, R8, R17

Status: **design, not evidence.** Nothing in this file is a researched fact.
It is what would have to be built *if* Phase 0 in `R31` were ever answered
positively — and it is written down because the exercise itself is part of the
falsification: the system is a regulated financial institution with a credit
book, not an app.

---

## R21 — Technical architecture

Single purpose per service, one authoritative ledger, no client-side state as
truth:

| Layer | Design | Why a bank would insist |
|---|---|---|
| Core ledger | double-entry, append-only, one entry per cash event (fee, disbursement, interest, repayment, write-off) | the § 505d claim and the § 498 state machine are *ledger-derived*, not inferred |
| Loan lifecycle | explicit state machine, transition-guarded (see R3 § 8) | the § 498 2-week notice and the § 505a assessment are events with timestamps |
| Positions/collateral | read-only mirror of broker positions, marked with a timestamp and a source id | the mark is the bank's risk input; a stale mark is an undetected loss |
| Custody/pledge | no client money touching a platform account; pledge registered at the custodian or broker | § 491(2) No 1 and the insolvency ranking (V-19) |
| Reporting | immutable event export to the bank's reporting chain (COREP/FINREP interfaces) | WpIG/CRR reporting is not optional |
| Language | boring stack; no custom crypto; standard auth; audit log of every decision | DORA and the bank's outsourcing review (V-14) |

## R22 — Financial ledger and reconciliation

* The ledger is authoritative for: cash, principal, interest accrual,
  settlement, write-off and the *legal* status of each claim.
* **Duplicates** (two settlement events for one disbursement) are prevented by
  an idempotency key on the payment instruction, not by a nightly report.
* **Partial fills / non-identical events:** a trading event is not a loan
  event; the ledger only records cash and claim state. The trading side stays
  at the broker.
* **Reconciliation** runs against the bank's own accounts daily, and a
  break is an incident, not an adjustment.

## R23 — Security and resilience (DORA)

| Requirement | Design |
|---|---|
| Zero trust | no implicit trust between services; service identity on every call |
| Close-out safeguards | the back office cannot move a customer's positions; only the broker can |
| Erroneous liquidation remediation | a documented, audited and *bounded* process: an erroneous close-out by the platform produces a client-money refund, not a discretionary write-off |
| ICT risk | register, classification, incident process, RTO/RPO for the ledger; annual test |
| Third-party risk | the broker and the cloud are critical ICT providers under DORA Arts. 28–30 (V-14) |
| Audit | every human decision on a loan (approve/decline/forbear) is logged with its inputs |

## R24 — Data acquisition and governance

* **Legal basis:** consent plus contract for the customer's data; a separate
  legal basis for the broker's outcome data (joint controllership, purpose
  limitation, Art. 5(1)(b) GDPR).
* **Minimum data:** income evidence, account statements (PSD2), Schufa,
  trading statement from the broker *if the broker agrees*.
* **No labels without a lawful purpose:** a trading-outcome dataset collected
  to train a score must be justified *at collection*, which is the cold-start
  wall in R10 § 2.
* **Retention and deletion:** defined per category; the score's training data
  must not outlive its basis.
* **Derived-data rights:** new scores trained on a partner's data need the
  partner's written agreement; otherwise the model belongs to the partner.

## R25 — Product design and journey

16 steps: awareness → eligibility check → income/expenditure evidence →
affordability (§ 505a) → credit decision → contract in text form
(§ 655b(1); a breach makes the contract **void** under § 655b(2)) → revocation window (14 days) → disbursement (the fee may only
then be taken, § 655c(1)) → deposit at broker → monitoring → margin call →
close-out by broker → residual claim → servicing/forbearance (§ 497a) →
settlement and write-off, with a § 498 notice before any acceleration.

Anti-gamification: no streak, no bonus for more trades, no unlockable
leverage. **Debt and equity are displayed separately** — the customer's own
capital is never shown as a single blended balance, because blending them is
how the loss is hidden.

## R26 — Distribution

* No paid search for consumer credit without a licence (H15); with a licence,
  the **lawful** channels are the lender's own app and partner brokers.
* Advertising must state the leverage and the loss evidence, not a return.
* Channel and adverse selection: broker-app distribution selects the broker's
  customers, i.e. the population whose accounts the broker closes first
  (R6 § 3) — the channel is the adverse-selection mechanism.

## R8 — Credit structures (party map)

| Party | Provides | Bears | Recourse? |
|---|---|---|---|
| Broker | custody, execution, close-out, data | market risk of the position | no |
| Lender (bank/WpIG) | loan, capital | credit risk | yes (BGB § 491(2)) |
| Platform | origination, servicing, fee | conduct risk, model risk | as servicer |
| Customer | own capital + debt | **both** losses | yes |

The structure that would be worth building is the *inverse*: the platform as
the lender's outsourcing vendor (R28 #6), not as the lender.

## R17 — Contractual architecture

| Clause | Drafting requirement |
|---|---|
| Purpose | the loan may only fund an account at a named broker, with a named instrument class |
| Collateral | pledge over the account, registered; the customer may not withdraw without the lender's release |
| Close-out | the broker's close-out recited as a contractual event; cooperation and indemnity |
| Acceleration | § 498 mechanics verbatim; notice declared; settlement conversation (§ 497a) offered |
| Unfair-term control | no deviation from the essential statutory balance (§ 307) — which is why the discretionary enforcement clause is *not* drafted |
| Fee | due only after disbursement and only after the revocation window (§ 655c(1)) |
| Termination | revocation (14 days), early repayment with capped compensation (§ 502), § 505d(1) anytime termination |
| Data | purpose-limited, joint controllership, no training without a new basis |

The fact that this table contains **no discretionary enforcement clause** is
the design consequence of R3 § 5: the honest draft has nothing left in it that
differentiates the product from broker margin.
