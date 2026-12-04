# R22 — Financial ledger and reconciliation (conditional build)

**There is one source per value, not one system that owns every value.** The broker is the **only** authoritative source for trading-account prices and observed collateral. The lender's journal controls posted loan debt and cash movements in its books; the bank statement proves bank settlement. When those sources disagree with the platform, open a break and suspend affected decisions; never overwrite, net away, or substitute a quote to make balances agree.

Status: proposed controls, not partner obligations or tested delivery. Basis: `../../BUILD_SPEC.md` R21–R23; `R21-technical-architecture.md` §§ 1–4; `../../MASTER_INDEX.md` § 5 (design, not evidence).

## 1. Concrete requirements and their interpretation

> “The ledger is authoritative for: cash, principal, interest accrual, settlement, write-off and the *legal* status of each claim.” — `BUILD_SPEC.md` R22
> “Duplicates … are prevented by an idempotency key on the payment instruction, not by a nightly report.” — `BUILD_SPEC.md` R22 (ellipsis omits example)
> “a trading event is not a loan event; the ledger only records cash and claim state. The trading side stays at the broker.” — `BUILD_SPEC.md` R22
> “Reconciliation runs against the bank's own accounts daily, and a break is an incident, not an adjustment.” — `BUILD_SPEC.md` R22
> “read-only mirror of broker positions, marked with a timestamp and a source id” — `BUILD_SPEC.md` R21

Interpret “cash” and “settlement” in the first quote as the lender's **own** booked flows, not the broker account or proof that a payment settled. Claim status is recorded from approved lender evidence; an accounting entry does not itself establish or extinguish a right. No customer money touches a platform account (`BUILD_SPEC.md` R21).

## 2. Authoritative inputs and the reconciled record

| Value | Authority | Reconciled evidence / hard boundary |
|---|---|---|
| Loan-related bank cash (disbursement, repayment, refund) | Servicing bank's definitive posted statement or agreed settlement record | Lender double-entry journal is authoritative for its postings; match external reference, currency, value date, amount and counterparty. Instruction acceptance is not settlement. |
| Broker cash and trading settlement | Broker cash statement and broker settlement records | Separate cleared, unsettled, restricted and available; do not treat broker cash as a lender deposit, payment or pledge. Capture institution/account type. |
| Securities and derivative positions | Broker's reconciled custody/position records and official corrections | Keep settled and pending units separately; derivatives are not custody shares. Obtain underlying custody evidence through broker if needed; platform holdings are a mirror. |
| Principal, interest, fees, write-off and claim state | Lender journal/servicing core and lender-approved documentary decisions | Separate allocation and legal state from accounting write-off; a flat account does not reduce principal. |
| Price, FX for trade collateral, margin, collateral composition, haircut and value | **Broker alone** for this trading-account context | Store broker mark, multiplier, FX/haircut, time, currency and context exactly as received. No vendor price, last-price fallback or independent mark overrides broker data. |
| Effective lender security/priority and recovery | Lender legal approval supported by broker evidence, and actual cash settlement for recovery | Legal recognition and receipt are separate facts, not alternative collateral valuations. Before accepted rights, gross broker value is not creditable; if data is missing or disputed, it is unavailable, not repriced to zero. |

E-36: for cash held as a deposit by a licensed bank-broker, the model records a deposit claim, not segregated securities or platform-held cash. [WpHG § 84(3a)/(4)](https://www.gesetze-im-internet.de/wphg/__84.html) distinguishes funds held „im Rahmen des Einlagengeschäfts“ from the protection of client instrument ownership; [KWG § 1(1) sentence 2 no. 1](https://www.gesetze-im-internet.de/kredwg/__1.html) identifies „Einlagen oder anderer unbedingt rückzahlbarer Gelder“. DE, accessed 2026-11-24; confidence **verified** on texts, **high** on the deposit distinction; actual partner structure/priority **unverified** (R21 § 1).

## 3. Posting and lifecycle controls

- Template for a confirmed disbursement: debit principal receivable, credit lender cash (or clear the posted settlement-clearing leg); a repayment debits bank cash and credits documented principal/interest/fee allocations. No posting for a mere request, order, trade execution or portfolio mark. If bank cash lands unallocated, use tracked lender suspense, not a synthetic repayment.
- Use balanced journals per currency at the approved scale, explicit FX legs where applicable and deterministic, versioned allocation/rounding. Every posting carries lender account, loan ID, economic event, source/version, effective and booking time, and correction linkage. Reversals and rebooks retain the original entry; accounting write-off and legal release are separate.
- Partial fills: match immutable execution ID and quantity per fill, not order ID alone. Update broker pending units and cash separately; only broker settlement moves broker settled balances. A bust/correct references the old fill, reverses or replaces its effect and triggers replay. A broker close-out that settles in instalments is still not a loan receipt.
- Corporate actions: ingest broker event ID, instrument mapping, ex/record/pay dates, ratio, entitlement, currency and withholding. Keep expected entitlements pending; book settled cash/units in the broker mirror only after confirmation. Validate split units, dividend/withholding, cash-in-lieu and successor identifiers; unresolved elections or corrections are breaks. Only a bank-confirmed lender-side transfer posts to loan cash.
- Duplicates: constrain `(source, account, event ID, version)` and a separate unique lender payment-action key per economic intent. Record raw and normalised digests. Identical replay is a no-op; conflicting payload at the same key is quarantined. A new legitimate fill survives even if amount/time/order ID equal a prior fill.
- On unknown payment outcome (timeout or restart), check the bank by original key; no new key or resubmission until a definitive partner outcome. Posting and inbox/outbox commit together; journal replay never sends money again.

## 4. Reconciliation runbook (proposed acceptance limits)

Run daily after signed-off partner cutoffs and continuously check sequences/freshness. Run an intraday match after close-out batches and before releasing a blocked money workflow. Compare independent bank statements, broker snapshots/statements and platform postings/mirror, each at a documented as-of watermark; missing source means **incomplete**, not a zero balance.

| Check | Proposed tolerance / response |
|---|---|
| Journal balance, bank settled cash, debt principal and account identity | **Zero** unexplained difference at currency minor unit; zero missing/mismatched IDs. Compare gross items before balances; never offset opposing breaks. |
| Units, fill IDs and versions, collateral composition and mark identity/value | **Exact** after documented decimal normalisation at the same cutoff and broker valuation version. A mark of a different timestamp is not comparable. Gaps and unknown IDs are zero tolerance. |
| Display arithmetic only | At most **one currency minor unit** per displayed amount when reproduced from the same broker inputs and documented rounding; no tolerance for ledger totals, collateral evidence or suppressed breaks. |
| Timing | Pending only if matched to a real reference and within the agreed settlement window; default proposed escalation by the next agreed statement cutoff if unexplained. Mark freshness is per instrument/session; no new risk action without an approved threshold. |

1. Lock inputs and cutoffs: source IDs, hashes, currency, time zone, sequence watermark, trade/value/booking dates, counts and balances; validate completeness and link run ID to prior open cases.
2. Match opening + movements = closing by account/currency/instrument; match bank references and broker fill/settlement/corporate-action versions. Separate timing differences from missing, conflicting or misallocated items.
3. Create immutable break ticket showing expected and observed data, impacted account/cohort, age, owner and next checkpoint. A mismatch of identity, quantity, settled cash or usable price/collateral pages on-call immediately (proposed); pause new funding, collection effects and collateral-dependent decisions for the affected scope as applicable. Continue unaffected servicing.
4. Lender settlements/ledger operations investigate cash and debt; broker duty desk confirms trading and valuation records; security/incident lead evaluates widespread breaks, integrity failure and major incident criteria (R23). Escalate unresolved cases at the next cutoff to lender risk and broker relationship owner; don't wait for a cutoff on customer harm.
5. If broker and the platform disagree, quarantine the mirror and show last known value only as stale/disputed. If broker confirms its record, rebuild from its checkpoint; if the broker record is wrong, require its versioned correction. Where FE cash differs, bank evidence goes to lender finance for controlled postings; no local edits to force a match.
6. Re-run the affected and downstream cuts; require two-person lender sign-off, matched source evidence and a recorded unblock. Export run result, remaining aged exceptions and all correction links; aggregate recurring breaks for trend and incident review.

## 5. Worked break cases (synthetic; no production evidence)

| Input at matched cutoff | Expected action |
|---|---|
| An order for 10 units receives two distinct fills of 4 units each; one fill is redelivered | Pending execution totals 8, not 4 or 12; the unfilled 2 remain outside executed quantity. Loan journal unchanged. |
| The broker later busts one fill | Link correction to the original execution, rebuild pending and settled projections from authoritative records, open a break if settlement legs are missing. |
| Broker shows €600 sale proceeds; no transfer appears on lender bank statement | Broker cash is not lender cash. No repayment or offset to debt. Escalate only if a real expected transfer is due and still unmatched. |
| Broker corrects a mark from €10.01 to €10.00 at the same effective time | Require a source correction/version; one cent is not a tolerance on the mark itself. Rebuild and review decisions taken before correction. |
| A timed-out €500 disbursement is found on the bank statement | Match the original instruction, post once and close the uncertain instruction. Never create a fresh key to make the retry succeed. |

## 6. Verification gates

- **Unverified:** broker identifiers, statement precedence, mark freshness and correction/replay window. Settle by reconciling signed production-like examples including late fills and a broker correction against the contract.
- **Unverified:** acceptable tolerances, accounting templates, settlement SLA and dispute ownership. Settle with a lender-signed reconciliation and posting acceptance pack before first funding.
- **Unverified:** corporate-action, duplicate and outage handling at volume. Settle with a replay fixture containing two equal fills, one duplicate, a bust, a split, a delayed cash transfer and a timed-out bank instruction; require one posting per settled flow and exact closing balance.
