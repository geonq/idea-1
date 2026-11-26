# TALOS — credit-backed leveraged trading

Private research dossier on a proposed German product: let retail customers borrow
consumer credit, deposit it into a trading account and leverage it with a broker.
This repository is the falsification record, not a pitch deck.

**Verdict (phase 1–3, as of 2026-11-26):** the concept as briefed is not feasible
and not investable as an independent credit intermediary. The only retail-legal form
is a **licensed firm's own margin account** — a broker or Kreditinstitut lending
against its own depot, under its own close-out. A third party cannot lend into a
leveraged account, keep a residual claim after the broker liquidates, and enforce it.
Phase 4 adds the strategy layer: what is lawful, what prices, and what actually earns
money once Payment for Order Flow is gone (1 July 2026).

Read the negative first. If you only read one file, read
[`FINAL_FEASIBILITY_REPORT.md`](FINAL_FEASIBILITY_REPORT.md).

## Start here

| Order | File | Why |
|---|---|---|
| 1 | [`FINAL_FEASIBILITY_REPORT.md`](FINAL_FEASIBILITY_REPORT.md) | The answer, the three fatal findings, the arithmetic, the surviving route |
| 2 | [`MASTER_INDEX.md`](MASTER_INDEX.md) | Every module, its status and its file |
| 3 | [`EVIDENCE_REGISTER.md`](EVIDENCE_REGISTER.md) | 76 evidence rows, 18 computed facts, 26 verification tasks — the source of truth for facts |
| 4 | [`DECISION_LOG.md`](DECISION_LOG.md) | Every reversal and correction, dated, with its reason |
| 5 | [`OPEN_QUESTIONS.md`](OPEN_QUESTIONS.md) | What is still unknown, and why it matters |
| 6 | [`research/phase4/R52-money-cow.md`](research/phase4/R52-money-cow.md) | Unit economics after the PFOF ban: what a neobroker actually earns |

## What is in here

| Path | Contents |
|---|---|
| `research/phase1/` | R1–R34: the original falsification programme — legal classification, leverage mathematics, affordability, lender economics, jurisdictions, product, moat, red team |
| `research/phase2/` | R36–R40: EU alternatives, US, offshore, longevity, jurisdiction verdict |
| `research/phase3/` | R41–R51: statutory depth — Singapore/UAE, BaFin CFD measure, KWG § 33 / § 25b / WpIG, IFR, EBA proxies, partner doctrine, tied agents, broker recourse, § 505d application |
| `research/phase4/` | R50–R52 and `FINAL_FEASIBILITY_REPORT` addenda: market benchmarks, offshore (Cayman), the money cow |
| `research/verification/` | The verification tasks that were executed as separate files (V-11, V-18, V-21, V-26) |
| `research/sources/` | Every fetched primary text, verbatim, with `fetch-manifest.txt`; `v18/`, `v18pdf/`, `phase2/` hold term sheets and competitor documents |
| `analysis/` | The Python models behind the numbers: price corridor, break-even, credit cohorts, leverage Monte Carlo, longevity Monte Carlo, and their JSON outputs |
| `prototype/` | `talos_sim.py`: the mechanism run end to end on synthetic customers, with 9 tests |
| root | The registers: evidence, hypotheses, risks, regulatory matrix, competitors, partners, compliance audit, build spec, brief, decision log |

## The verdict at a glance

1. **Licence.** Lending for securities trading is a `Wertpapiernebendienstleistung`
   (WpIG § 2(3) No 2), add-on only, € 750,000 initial capital (WpIG § 17(1) Nr. 1 c))
   — and it cannot be combined with a KWG § 32 permission in the same entity
   (WpIG § 15(7)). The GewO loan-brokerage route is gone (§ 34c(1) Nr. 2
   *weggefallen*).
2. **Enforcement.** The first lawful acceleration needs two successive missed
   instalments, 10 %/5 % of nominal in arrears and a declared two-week notice
   (BGB § 498). No German retail broker document read grants a third party a
   close-out right; two expressly exclude assignment and pledge. The broker's own
   close-out happens first.
3. **Claim.** Where a proper creditworthiness assessment would have prevented the
   loan, the lender cannot assert claims for breach (BGB § 505d(2)); the assessment
   must rest on income and expenses, not a literacy score (§ 505b(2)).
4. **Price.** At LGD 45 % the loss-covering rate is 32.5 % against a lawful ceiling
   of about 17.3 % (2 × the 8.64 % comparison rate, E-25). 0 of 36 corridor
   combinations work.
5. **Market.** The customers who demand it are the population the conduct rules
   exclude; any sanctioned structure concentrates exposure on them.

The surviving commercial route (R28, FINAL § 6): sell the software, the assessment
and the servicing to a **licensed** firm, do not take the loan or its commission,
and let that firm run its own margin account. Phase 4 makes the same point on the
revenue side: after the PFOF ban, the money is in flow fees and collateralised
margin, earned by the licensed entity — not in an unsecured retail loan book
([`R52`](research/phase4/R52-money-cow.md)).

## Conventions

- **`verified`** means the primary source was fetched into `research/sources/` and the
  decisive sentence was read here. Quote it. Nothing is quoted from memory.
- Every material claim carries source, date, jurisdiction and confidence
  (`verified` > `high` > `medium` > `low` > `unverified`). Unverified claims are
  marked `[UNVERIFIED]` and tracked in `OPEN_QUESTIONS.md` / `EVIDENCE_REGISTER.md`.
- Contradictory evidence is recorded, not smoothed. See `RED_TEAM_REPORT.md`, and the
  corrections in `DECISION_LOG.md` (D-023, D-026, D-028, D-035).
- Cite as `file § section` or `file:line`, not as "the law says".
- Legal terms stay in German with an English gloss on first use.
- Registers (`EVIDENCE_REGISTER`, `OPEN_QUESTIONS`, `RISK_REGISTER`) are append-only.
  A conclusion changes only with a new evidence row and a decision-log entry.

## Reproduce the numbers

Requires Python 3.12, standard library only.

```powershell
python analysis/price_corridor.py     # 0 of 36 combinations clear
python analysis/breakeven_default.py  # break-even default rate by LGD and price
python analysis/credit_model.py       # 36-month cohort scenarios
python analysis/leverage_mc.py         # layered-leverage ruin and recovery
python analysis/longevity_mc.py        # 10-year survival, vendor vs lender
python prototype/talos_sim.py           # end-to-end mechanism, JSON output
python -m unittest discover -s prototype -p "test_*.py"
```

Each script prints to stdout and, where applicable, writes JSON into
`analysis/outputs/`. The `.json` files committed here are the outputs used in the
report.

## Fetching sources

On the original machine, `curl`/`Invoke-WebRequest` fail (Windows schannel,
`SEC_E_NO_CREDENTIALS`) and Node's fetch works:

```powershell
node analysis/tools/fetch.mjs <url> [--max 40000] [--links] [--grep PATTERN]
node analysis/tools/fetch.mjs --batch urls.txt --out research/sources
```

On any other machine, use your agent's own web tool, save the text under
`research/sources/` with a slugged filename, and append the URL and date to
`research/sources/fetch-manifest.txt`. The quote, not the tool, is what matters.

## State of verification (2026-11-26)

- 76 evidence rows (E-01…E-76), 18 computed facts (C-01…C-18).
- 26 verification tasks: **15 closed, 10 partial, 1 open** (V-06, the consumer-credit
  rate series; E-25 now carries the ECB figure, so the task is narrow, not void).
- Phase 4 closed the offshore question (R51) and the PFOF reset (R52). The open
  strategic question is commercial, not legal: whether an explicit-fee + margin +
  execution-markup model replaces €733 m of commission at German price sensitivity.

## Contributing

Two people, one `main`. Work in branches, open a pull request, keep commits small and
descriptive.

- If you add a **fact**, add its evidence row and its source file first.
- If you change a **conclusion**, add a `DECISION_LOG.md` entry (`D-0xx`) saying what
  changed, why, and what would reverse it.
- If you cannot verify something, write `[UNVERIFIED]` and add it to
  `OPEN_QUESTIONS.md`. Do not assert it.
- `AGENTS.md` contains the same rules in the form an AI assistant needs. Point your
  Claude at it before it touches anything.

## Status

Private repository, shared with the co-founder. No secrets, no client data, no
credentials in this repository; `.env*`, keys and caches are git-ignored. The dossier
is decision support for the founders, not legal, tax or investment advice.
