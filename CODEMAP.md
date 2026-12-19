# CODEMAP

Idea #1 is an archived falsification dossier for credit-backed leveraged retail trading. Most of the repo is research prose at the root and in `research/`. Code is limited to reproducible Python models in `analysis/`, a standard-library prototype in `prototype/`, and two Node source fetchers in `analysis/tools/`. `EVIDENCE_REGISTER.md` is the source of truth for claims. There is no CI. Checked by `python check_codemap.py`.

## Layout

| Dir | Purpose |
| --- | --- |
| `analysis/` | Quantitative models; JSON results in `analysis/outputs/`; source fetchers in `analysis/tools/` |
| `prototype/` | Simulated underwriting and exposure prototype with unit tests |
| `research/` | Module write-ups by phase (`research/phase1/` to `research/phase4/`), saved primary sources (`research/sources/`), checks (`research/verification/`) |

Root documents: `FINAL_FEASIBILITY_REPORT.md` (answer), `MASTER_INDEX.md` (module index), `EVIDENCE_REGISTER.md`, `DECISION_LOG.md`, `OPEN_QUESTIONS.md`, `BRIEF.md`, `RISK_REGISTER.md`, `REGULATORY_MATRIX.md`.

## Features

| Feature | Code | Entry point | Tests | Verify |
| --- | --- | --- | --- | --- |
| Price corridor (0 of 36 lawful prices cover losses) | `analysis/price_corridor.py`, `analysis/price_corridor.json` | `python analysis/price_corridor.py` | none | output matches `analysis/price_corridor.json` |
| Layered leverage Monte Carlo | `analysis/leverage_mc.py` | `python analysis/leverage_mc.py` | none | output matches `analysis/outputs/leverage_mc.json` |
| Business longevity Monte Carlo | `analysis/longevity_mc.py` | `python analysis/longevity_mc.py` | none | output matches `analysis/outputs/longevity_mc.json` |
| Credit scenarios (R12) | `analysis/credit_model.py` | `python analysis/credit_model.py` | none | same |
| Break-even default rate | `analysis/breakeven_default.py` | `python analysis/breakeven_default.py` | none | same |
| Underwriting prototype | `prototype/credit_sim.py` | `python prototype/credit_sim.py` | `prototype/test_credit_sim.py` | `python -m unittest discover -s prototype -p "test_*.py"` |
| Primary-source fetch | `analysis/tools/fetch.mjs`, `analysis/tools/browse.mjs` | `node analysis/tools/fetch.mjs <url>` | none | file saved under `research/sources/` |

## Where to fix X

| Bug class | Look here first |
| --- | --- |
| A number in a report disagrees with a model | the model in `analysis/`, then the claim row in `EVIDENCE_REGISTER.md` |
| A claim lacks a source | `EVIDENCE_REGISTER.md`, `research/sources/` |
| Module status wrong | `MASTER_INDEX.md` |
| Prototype output changed | `prototype/credit_sim.py`, `prototype/test_credit_sim.py` |

## Commands

| Task | Command |
| --- | --- |
| Prototype tests | `python -m unittest discover -s prototype -p "test_*.py"` |
| Rerun models | `python analysis/<model>.py` (stdlib; see each file's docstring) |
| Codemap | `python check_codemap.py` |
