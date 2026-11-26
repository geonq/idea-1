# TALOS — Research Brief (read this first, every subagent)

## What we are researching

A proposed German launch of an intermediary that lets retail customers borrow
consumer credit which is then deposited into a trading account and leveraged by a
broker ("credit-backed leveraged trading"). The company would not lend its own
capital and would not run the brokerage. Revenue: ~0.5% loan origination
commission, brokerage transaction commission, servicing fees, B2B licensing.
Proposed enforcement: repayment failure authorises the company to force the
broker to reduce or close the customer's trading exposure, with the residual debt
surviving the liquidation.

Mandate: decide whether this can become a defensible financial-infrastructure
company worth >€100m. Not to flatter the founder's hypothesis.

## Tooling on this machine (important)

Windows schannel TLS is broken: `curl`, `Invoke-WebRequest` and python `urllib`
all fail with `SEC_E_NO_CREDENTIALS`. **Node's fetch works.** Use:

    node analysis/tools/fetch.mjs <url> [--max 40000] [--links] [--grep PATTERN]
    node analysis/tools/fetch.mjs --batch urls.txt --out research/sources

Always fetch from `D:\Pi\projects\talosv2` (all paths relative to it).

## Evidence rules (non-negotiable)

1. **Never fabricate** a source, URL, regulation, statistic, date, partnership,
   or court decision. If you cannot verify it, write `[UNVERIFIED]` and add a
   row to `OPEN_QUESTIONS.md` or `EVIDENCE_REGISTER.md` instead of asserting it.
2. Every material claim gets: source, publication date, jurisdiction, confidence
   (`verified` / `high` / `medium` / `low` / `unverified`), and relevance.
3. `verified` means: you fetched the primary source in this session and the claim
   appears there. Quote the decisive sentence.
4. Distinguish **law as written** from **supervisory practice** from
   **institutional willingness**. Only (1) is verifiable from text.
5. Contradictory evidence must be recorded, not smoothed over. A hypothesis is
   only promoted when contradictory evidence was actively sought.

## File ownership (do not write files assigned to another module)

| Path | Owner |
|---|---|
| `MASTER_INDEX.md`, `BUSINESS_HYPOTHESES.md`, `DECISION_LOG.md`, `FINAL_FEASIBILITY_REPORT.md`, `RED_TEAM_REPORT.md` | lead only |
| `EVIDENCE_REGISTER.md` | module S1 |
| `REGULATORY_MATRIX.md`, `research/phase1/R2-*.md` | module S2 |
| `research/phase1/R3-*.md` | module S3 |
| `research/phase1/R4-*.md` | module S4 |
| `COMPETITOR_DATABASE.md`, `PARTNER_DATABASE.md` | module S5 |
| `TECHNICAL_ARCHITECTURE.md` | module S6 |
| `RISK_REGISTER.md`, `OPEN_QUESTIONS.md` | append-only, any module may add rows |
| `analysis/**` | lead only |

## Style

Dense, conclusion-first, no motivational language. Tables over prose where the
content is enumerable. Write German legal terms in German with an English gloss.
State the confidence of every finding, and the exact next verification step for
anything not verified.
