# R21 — Technical architecture (conditional build)

**Decision: the broker is authoritative for positions, execution, marks and collateral; the lender is authoritative for the loan.** the platform is a read-only observer of the brokerage account and a lender-side workflow/evidence provider. Giving the platform authority to close positions on loan default would sink the build: it requires a right absent from all three terms reviewed by V-18, and does not repair the wrong-way risk in R5 § 6 or the partner-withdrawal case in R20 § 1.

Status: design, not deployment evidence (`../../BUILD_SPEC.md` R21–R23; `../../MASTER_INDEX.md` § 5). This is a conditional architecture, not a reversal of the no-build verdict (`../../FINAL_FEASIBILITY_REPORT.md` §§ 1, 3, 6). Design controls below are proposals; partner feasibility is unverified.

## 1. Trust and custody boundary

- Broker owns trading execution, margin, prices, collateral quantities and valuation. The platform never originates, routes, amends or cancels a trading order, including through an operator, delegated credential or queued event.
- Lender owns bank money movements, loan terms, posted debt, claim state and customer remediation decisions. A single authoritative loan ledger runs inside the lender's control boundary; the platform cannot maintain a competing book.
- the platform owns its event receipt history, workflow and evidence; its projections are disposable. No platform account holds customer money. A platform balance is not a cash claim on the platform.
- E-36 is a specific cash warning: cash held **as a deposit** by a licensed bank-broker is a claim on the deposit institution, not a segregated securities asset. [WpHG § 84(3a)](https://www.gesetze-im-internet.de/wphg/__84.html) says „Die Absätze 1 bis 3 gelten nicht …“ for funds held „im Rahmen des Einlagengeschäfts“; § 84(4) separately requires protection of ownership rights in client instruments. [KWG § 1(1) sentence 2 no. 1](https://www.gesetze-im-internet.de/kredwg/__1.html) refers to „Einlagen oder anderer unbedingt rückzahlbarer Gelder“. Both DE texts accessed 2026-11-24; confidence **verified** as text; **high** on deposit/segregation distinction, actual account structure and lender priority **unverified**.
- Contract evidence: [Scalable (20 Nov 2026), 6.3/15.2](https://de.scalable.capital/terms-and-conditions), [comdirect (Nov 2026), 20.5](https://www.comdirect.de/cms/docs/cori6762.pdf), [IG Europe (Jun 2026), 10(1)/14(4)/28(14)](https://www.ig.com/usermanagement/customeragreements?igCompany=igde&agreementType=customer_agreement&productCode=IGCFD&locale=de_DE&legalEntity=IGE); access 2026-11-24 per `../verification/V-18-broker-pledge.md` § 2. Confidence **high** for scoped conclusion from the clause review; bespoke agreements and market-wide coverage **unverified**. This is not a blanket statutory ban.

## 2. Modules and the failures each must contain

| Service / ownership | Control | Failure contained |
|---|---|---|
| Loan lifecycle / lender | Guarded approval, funding, delinquency, cure, settlement and accounting write-off. Require lender evidence for each transition; a credit event cannot transition a trade. | Missed instalment masquerades as margin breach, position closure masquerades as loan repayment (R5 §§ 1, 4). |
| Loan journal & bank adapter / lender | Append-only double-entry; record bank-confirmed settlement, separately track payment intent and uncertain outcomes. Reconcile daily (R22). | Duplicate funding, repayment inferred from broker proceeds, unbalanced recovery. |
| Broker adapter / platform | Read-only account entitlement; isolate parsing and quarantine per account and schema version. Keep raw provenance. | Broker gap, cross-account mapping error, revocation or mass liquidation (R20 § 1). |
| Position projector / platform | Replay broker snapshots and events at an explicit sequence watermark; isolate the trade, settlement and freshness states. | Partial liquidation shown as flat; old event overwrites newer broker state. |
| Collateral evidence / lender + platform | Model deposit claim, securities and derivatives distinctly; record account holder, actual obligor/custodian and priority-evidence reference. Broker reports values; lender confirms rights. | E-36: broker equity mistaken for recoverable pledged value; broker exit/set-off/ranking assumptions (R20 § 2). |
| Pricing and risk / platform | Accept only broker marks and collateral inputs for production; validate, age and display them. Compute separate risk estimates and scenario sensitivities, never replacement marks. | Spread/gap stress, stale values and model outputs passed off as executable prices (R5 §§ 4, 6; R20 § 1). |
| Reconciliation, evidence and reporting / platform to lender | Freeze affected projections/decisions on breaks. Export signed-off journal and decision evidence with schema version and run IDs; lender owns its filing chain. | Silent ledger drift, false security asserted downstream; untraceable corrections. |
| Identity, case management and ops / lender + platform | Per-service identity, scoped roles, audited manual review; no broker trading credentials even in break-glass (R23). | Compromised account, operator shortcut or mistaken risk signal creates an order. |

Deploy bounded modules before distributing all of them: one relational write boundary for lender journal/workflow, one isolated broker-ingress worker, read-only query/reporting projections. Use lender-supported LTS JVM/Kotlin or Java (proposed), exact decimal/fixed-point types and PostgreSQL-compatible transactions; no custom cryptography or client-side source of truth.

## 3. Position and collateral state machines

- **Position observation:** `UNSEEN → OPEN → PARTIALLY_REDUCED → FLAT_PENDING_SETTLEMENT → SETTLED`; verified fills may add/reopen exposure under a new or broker-versioned lifecycle. Broker order/margin-call and close-out notices are observations, not approvals. A close-out notice does not imply a fill or a zero remaining quantity.
- Apply transitions only on authenticated broker events or a reconciled checkpoint; exact positions/fill quantities, not the notice title, determine remaining exposure. Cancels/busts use a versioned correction and replay; terminal financial states are not silently rewritten.
- **Feed health (orthogonal):** `CURRENT → STALE / GAP / DISPUTED → RESYNCING → CURRENT`. Missing data is not flat. Keep the last observation for support with an explicit timestamp; block dependent actions until broker snapshot plus contiguous replay reconcile.
- **Collateral evidence (orthogonal):** `UNRECORDED → OBSERVED_ONLY → ACKNOWLEDGED → RELEASED / IMPAIRED`. `ACKNOWLEDGED` requires broker evidence of the arrangement and lender legal approval of the specific rights and priority; any dispute, insolvency signal or revocation invalidates its use pending review. Release requires confirmed lender/broker records; no implied right to sell.
- A broker haircut/value says nothing about a lender's legal right to recover. In this design recognise **zero collateral credit for lending decisions** without accepted rights and confirmed current data; display gross broker equity separately from recognised credit and from outstanding debt.

## 4. Integration, pricing and event sourcing

- Proposed broker fields: immutable broker/account/instrument identifiers, position quantity and unit, margin/equity and settled/unsettled cash, broker mark type/value/currency/time, broker-produced FX/haircut and collateral values, broker event ID/version, per-stream sequence/epoch, broker close-out reason, executions and settlements, and corporate-action IDs. Bind account entitlements at ingress.
- Proposed surface: authenticated snapshots and cursor replay of fills, corrections, settlements, positions, balance/mark/collateral and corporate actions; webhook or polling delivery, plus daily statements and support escalation. Version the contract, bound payload/page size, and require an as-of sequence/cutoff. No order, transfer or pledge-write endpoint.
- Validation rejects missing currency, scale, unsupported instruments or mismatched account/snapshot IDs. Only combine broker marks/FX with matching broker valuation context; monitor staleness and gaps per product/session. Shadow stress (market gap, spread, financing, partner withdrawal) is labelled hypothetical; no quote, index feed or model fills a broker-data gap.
- Immutable receipt log: schema/version, source, account, source event ID and sequence, effective/received time (UTC), correlation/causation, raw payload digest and restricted evidence reference. Separate broker facts, posting facts and derived alerts. Loan state is event-sourced; external evidence remains immutable but owned by its source.
- Commit accepted message ID, state change, balanced journal if required and outbox in one local transaction; publish at least once. Dedupe delivery on source/account/event/version, and money movement on stable lender action key. Same key + same payload returns stored outcome; same key + different payload quarantines. Before retrying an uncertain bank call, query the bank by original instruction key (R22).
- Snapshots speed rebuild but do not replace history. Replays use pinned rule versions, verify stream sequence and never repeat external effects. Separate queues and load-shed nonessential reads during R20 correlated spikes; no automatic failover to non-broker market data.

## 5. Failure injection acceptance (proposed)

| Drill | Pass condition |
|---|---|
| Missed instalment while trade remains open | Only the lender's delinquency workflow changes. No broker order or notification that could be interpreted as an instruction. |
| Broker directly closes half the position and feed gaps | Retain half-size only as the last observed state; quarantine the account. Resume after a consistent broker checkpoint and contiguous replay. |
| Bank-broker enters distress with cash marked as available | Show deposit-claim exposure to the actual obligor; block collateral-dependent actions and route the unresolved rights question to the lender. |
| Correlated spread widening / mark burst | Fairly drain per-account queues, preserve events, degrade nonessential reads and expose queue lag; never reuse an expired mark as current. |
| Broker withdraws or credentials are revoked | Stop new linked lending, switch to servicing/run-off, recover evidence via the agreed export; no assumption that another broker can execute existing positions. |
| Repayments continue during broker outage | Bank-confirmed loan movements still post exactly once; cash, debt and unavailable collateral remain separate in reporting. |

## 6. Make vs buy and gates

| Decision | Boundary / reason |
|---|---|
| **Use lender core** for loan ledger, servicing and payment rails | Tested money movement and one lender-owned book; build the evidence bridge, not a shadow accounting authority. |
| **Use broker** for custody, trade and pricing | Do not build an execution engine nor buy a market-data substitute for the broker's collateral marks. |
| **Build** adapter contract, provenance, state projections, risk overlays and reconciliation | These preserve evidence during partial fill, correction, stale data or partner loss; make adapters replaceable but do not assume accounts are portable. |
| **Buy** managed identity/KMS, relational storage, messaging, immutable backups and telemetry | Use standard controls; prove export and recovery so infrastructure failure does not erase lender evidence (R23). |

- **Unverified:** snapshot/replay rights, freshness and support SLAs; settle with a signed broker feed agreement and replay against its sandbox statements.
- **Unverified:** lender integration and custody/priority; settle with a lender-approved account-level custody opinion and recorded journal/reconciliation acceptance before funding.
- **Unverified:** load and recovery headroom; settle with a correlated-close-out and broker-withdrawal drill that proves stale data blocks dependent decisions while loan servicing continues.

**Release rule:** do not start funding until all three gates have passed; do not add a platform close-out capability to get around a failed gate.
