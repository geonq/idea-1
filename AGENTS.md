#Read `CODEMAP.md` first to find where code lives and how to verify it; update it in the same PR when files move (`python check_codemap.py` fails on stale paths).

 AGENTS.md

Instructions for AI assistants working in this repository. Read this before editing
anything. The human version is [`README.md`](README.md).

This is a **falsification dossier**, not a pitch. It exists to find what is true and
what would kill the idea. An answer that flatters the founders is the wrong answer.

## Read first, in this order

1. `FINAL_FEASIBILITY_REPORT.md` — the answer and the three load-bearing findings.
2. `MASTER_INDEX.md` — every module, its status and its file. Do not re-open a module
   that is already answered without a specific reason.
3. `EVIDENCE_REGISTER.md` — § A verified rows, § B computed facts, § C verification
   tasks. This is the source of truth. If a claim is not in here, it is not fact.
4. `DECISION_LOG.md` — the last ten entries tell you the current frontier and what the
   lead already reversed.
5. `OPEN_QUESTIONS.md` — what is unknown and what it would cost to know.
6. `BRIEF.md` — the original directive; read it for the mandate, not for the answer.

## Non-negotiable rules

1. **Never fabricate** a source, URL, statute section, statistic, date, partner or
   court decision. If you cannot fetch and read it, write `[UNVERIFIED]`.
2. **`verified` has one meaning**: you fetched the primary source, saved it under
   `research/sources/`, read it here, and can quote the decisive sentence. Quote it.
   A search snippet is not `verified`; it is `medium` at best.
3. Every material claim gets: source, publication date, jurisdiction, confidence, and
   the file:line where it is used.
4. Keep law as written, supervisory practice and institutional willingness separate.
   Only the first is verifiable from text.
5. Record contradictory evidence. Do not smooth it, and do not delete an earlier
   conclusion without saying so in the decision log.

## What already exists — do not redo it

The programme has answered, with quoted text:

- German licence classification (`WpIG § 2(3) No 2`, add-on only; `§ 17(1)` capital;
  `§ 15(7)` separation) and that the GewO loan-brokerage route is gone.
- Enforcement: `BGB § 498`, `§ 307`, `§ 505d`, `§ 491(2)`; no third-party close-out
  found in any German retail broker document read.
- Price: the corridor is empty, 0 of 36 combinations (`analysis/price_corridor.py`).
- Jurisdictions: no retail-legal third-party route in DE, EU, US, SG, ADGM, offshore;
  the only lawful form is a licensed margin account.
- Market: the demand population is the one the conduct rules exclude.
- Phase 4: the PFOF ban (1 July 2026) and the post-ban unit economics
  (`research/phase4/R52-money-cow.md`); Cayman does not license a pure lender, but
  BaFin's cross-border Merkblatt makes German marketing the trigger
  (`research/phase4/R51-offshore-cayman.md`).

If you believe one of these is wrong, **show the sentence that contradicts it** and
add a decision-log entry. "I think" is not evidence.

## Writing and file conventions

- Conclusion first. Dense. Tables where the content is enumerable. No motivational
  language, no hedging filler.
- Legal terms in German with an English gloss on first use (`Darlehensvermittlung`).
- Cite as `E-xx`, `C-xx`, `V-xx` (register ids) and `file § section` or `file:line`.
- Research notes live in `research/phaseN/` as `RNN-slug.md`; never reuse an id.
  A note is typically 70–130 lines. Stop when the question is answered.
- Registers (`EVIDENCE_REGISTER.md`, `OPEN_QUESTIONS.md`, `RISK_REGISTER.md`) are
  **append-only**. Add rows; do not rewrite history.
- `MASTER_INDEX.md`, `BUSINESS_HYPOTHESES.md`, `DECISION_LOG.md`,
  `FINAL_FEASIBILITY_REPORT.md` are the lead's files. You may propose a change; the
  lead integrates it.

## How to close a verification task

An open task in `EVIDENCE_REGISTER.md` § C is closed only when all four hold:

1. The primary text is fetched and saved under `research/sources/`.
2. The decisive sentence is quoted in the new or updated row.
3. The row names the file and section where the claim is used.
4. The task is moved from "open" to "closed" with the date and the evidence id.

If the text answers only part of the question, mark it **partial** — do not close it.

## How to add a finding

1. Fetch the source; save it; note the URL and date in `fetch-manifest.txt`.
2. Add an evidence row (`E-xx`) or a computed fact (`C-xx`) with the quote.
3. Write the note in `research/phaseN/RNN-slug.md`, conclusion first.
4. Update `MASTER_INDEX.md` status for that module.
5. If a conclusion moved, add a `DECISION_LOG.md` entry: `D-0xx`, date, what changed,
   why, what would reverse it.
6. If something remains unknown, add it to `OPEN_QUESTIONS.md` or as a verification
   task — with the exact source that would close it.

## Do not

- Present `[UNVERIFIED]` material as a finding, in a commit message or a summary.
- Quote a source you did not fetch in this session.
- Edit the conclusion of an existing phase file to fit a new idea; write a new file
  and let the register show the change.
- Add credentials, client data, `.env` files or anything from a live system.
- Treat a search result, a blog or a competitor's marketing page as `verified` law.
- Assume the founder's hypothesis is the default. The default is the falsified one.

## Tooling

- On the original Windows machine, `curl`, `Invoke-WebRequest` and Python `urllib`
  fail with `SEC_E_NO_CREDENTIALS`; Node fetch works via
  `node analysis/tools/fetch.mjs <url>`. Git over HTTPS may need
  `git config http.sslBackend openssl` (already set in this checkout).
- On any other machine use your own web tool; the saved text in
  `research/sources/` is what the dossier relies on.
- Python 3.12, standard library only. Run the scripts listed in `README.md`; do not
  add dependencies without a reason in the decision log.
- Verify line counts with `Get-Content file | Measure-Object -Line`, not by guessing.

## Current frontier (2026-11-26)

Legal and economic falsification is closed. What remains is commercial:

1. Whether an explicit per-trade fee replaces €733 m of PFOF-era commission at German
   price sensitivity (the €1–2/trade price point is real; whether it scales is not).
2. Whether the margin/Lombard product — Trade Republic offers none today — is the
   wedge that makes the app more than another neobroker.
3. Whether the target segment (young, low-literacy, female-underserved) converts at a
   CAC below €75 with a quiz + credit bundle; the 90-day, 1,000-user test in
   `R52 §8` is the next experiment, not another memo.

Write the experiment result, not an opinion about it.
