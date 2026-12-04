# Idea #1: Credit-Backed Leveraged Trading

**Status:** `Archived (Falsified)` · **Scope:** `DE / EU / US / Cayman` · **Evidence:** `76 primary sources · 52 modules · 6 Python models`

> **TL;DR:** We researched a high-conviction retail fintech thesis (credit-backed leveraged trading + loan-interest arbitrage), mapped the full go-to-market and fundraising engine, and then ran a rigorous statutory and quantitative falsification before writing production code. Every high-margin angle hit a hard wall of law or unit economics, so we killed it cleanly and published the full dossier.

---

## Founder's Statement

We didn't put this together as an academic exercise. **We genuinely planned to launch it.** We hadn't built the production app yet because we wanted to stress-test the thesis first, but the product design, capital model, and fundraising strategy were already mapped out, including a people-finder pipeline for highly personalized outreach to VCs and angel investors. The goal was simple: find a real structural gap in retail markets, squeeze margin out of a tight space through sharp product mechanics, and move fast.

Two angles made this look like a massive opportunity on paper:

1. **Leveraged Retail Psychology & Access:** Under-capitalised retail traders don't want another research terminal. They want buying power, margin, and instant access inside a frictionless UI. Pairing credit access with a *"miss a payment, we close your position"* enforcement trigger sits right on top of retail overconfidence and loss aversion, creating a powerful acquisition and repayment hook.
2. **Loan-Interest & Flow Arbitrage:** Source cheap capital, lend to high-velocity retail traders, capture both the interest spread and brokerage flow, and use position liquidation to cap credit loss, scaling across the US and EU with an offshore/Cayman capital structure.

We pushed the incentive design right up to the regulatory perimeter to see what would actually clear. **Both angles broke on verified primary law and unit-economics math:**

| Angle | What breaks it (verified) | Bottom line |
|---|---|---|
| **Regulatory perimeter** | DE/EU securities-credit licensing (`WpIG § 2(3) Nr. 2`, €750k capital, `§ 15(7)` entity split), consumer affordability & conduct rules (`BGB §§ 505a-505d`, `WpHG § 63(1)`), US `Reg U` (50% LTV cap on indirect security) + `Reg X` (extends margin rules to offshore lenders), and US state usury/lending caps. | Regulators specifically closed the exact behavioural loop the product relies on. Even Cayman (no local lending licence) breaks at the marketing layer because BaFin and US rules attach to where the customer sits. |
| **Spread & close-out math** | Real funding costs (4.43% secured / 7-9% non-bank warehouse) vs. 74-89% retail leveraged loss rates (ESMA). At 5x leverage, the broker's own margin engine liquidates **89%** of 12-month paths before a third-party close-out ever fires, and 3/3 broker contracts read ban third-party liquidation rights. | Once the position is already closed by the broker, *"miss a payment, we close your position"* loses its leverage. **0 of 36** lawful price combinations cover expected losses (`analysis/price_corridor.py`). |

**The takeaway:** You don't just need good ideas. You need the discipline to decide when a good idea shouldn't be done, so you don't lose in the long run. Instead of burning 18 months and investor capital running into a brick wall, we tore our own thesis apart in a week using primary statutes, real broker contracts, and reproducible Monte Carlo models.

If you're working on retail brokerage, margin/Lombard infrastructure, or consumer credit (especially post-PFOF ban in the EU), this repo is a complete map of retail leverage psychology, loan/margin unit economics, and where the real legal boundaries sit.

---

**Verdict (phase 1-4, as of 2026-12-04):** the concept as briefed is not feasible
and not investable as an independent credit intermediary in Germany, the EU, the US,
or via an offshore/Cayman front end. The only retail-legal form is a **licensed firm's
own margin account**: a broker or Kreditinstitut lending against its own depot, under
its own close-out. Phase 4 adds the strategy layer: what is lawful, what prices, and
what actually earns money once Payment for Order Flow is gone (1 July 2026).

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
| `prototype/` | `credit_sim.py`: the mechanism run end to end on synthetic customers, with 9 tests |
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
python prototype/credit_sim.py           # end-to-end mechanism, JSON output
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

Public archive and falsification dossier. No secrets, no client data, no
credentials in this repository; `.env*`, keys and caches are git-ignored. The dossier
is research and decision support, not legal, tax or investment advice.
