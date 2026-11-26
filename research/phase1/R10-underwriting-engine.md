# R10 — The underwriting engine

Priority P1. Depends on R6. Status: **drafted, self-reviewed only** (D-004).
H11 is examined here and **refuted**.

Question: does a proprietary trading-competence score add *incremental*
predictive power over income, debt-to-income, and account behaviour, enough to
be a credit-decision input — and can it be built lawfully?

---

## 1. The signal question, stated as a test

A score is an underwriting asset only if

    AUC(income, DTI, Schufa, behaviour, score) > AUC(income, DTI, Schufa, behaviour)

and the increment survives out-of-sample, on a population the model has never
seen, against the base rate of *default* (not of "losing money").

Three facts make this test unusually hard here:

1. **The base rate is extreme.** In this population the majority of accounts
   are closed out (89 % of paths, C-01). A score that predicts *close-out* is
   predicting the base rate — which is what an "AUC 0.75 vintages" deck slide
   usually hides.
2. **Power requires far more labels than available.** To separate PD 20 %
   from PD 37 % (R19's ceiling break-even) at 80 % power and 5 % significance, with a
   binary classifier, needs on the order of **10²–10³ defaulted cases**, not
   accounts. R19's base case produces ~18 000 defaults — but only *after*
   lending, which § 505a does not permit (§ 3 below).
3. **The label is not repayment.** "Account closed out" is not "debt
   uncollectible"; § 505d(2) makes the second label exist only where the
   assessment was *proper enough*, i.e. the score's own success destroys its
   label (E-14). That is a self-reference the model cannot escape.

## 2. Cold start and the wrong-kind-of-label problem

At launch the company has no outcome data. The three possible data sources
each fail for a different reason:

| Source | Content | Why it fails |
|---|---|---|
| The **broker's** trading records | fills, P&L, margin calls | owned by the broker; purpose limitation (Art. 5(1)(b) GDPR) forbids use for credit scoring without a new legal basis and consent (R24); the broker is a *competitor for the same customer* and has no incentive to hand over the label |
| **SCHUFA** and open-banking data | existing debt, late payments | predicts *general* creditworthiness, on which R1 § 3 shows the concept's problem is not located — the customers are often *good* credit risks and *bad* traders; the score would add nothing to the § 505a answer |
| A **self-assessment quiz** | self-reported knowledge | self-report is not competence; it is what overconfident people score highest on (R11). It is also gameable by the person whose only path to credit is the quiz |

The broker's data is the only source with actual trading outcomes, and it is
the one the company cannot get lawfully or commercially. **There is no cold
start that is both lawful and informative.** This is not a data-engineering
problem; it is a property-rights problem.

## 3. § 505a makes learning-on-customers illegal by design

The lender must assess *before* granting (E-13). That rules out:

- online learning on live loans,
- "start with 3 % of the book and learn from outcomes",
- pilot lending as data collection.

A pilot is only lawful if the ex-ante assessment itself is honest — and an
honest ex-ante assessment in this population must refuse credit (R6 § 1).
So the company cannot run the experiment that would validate the score, unless
the score is already validated, and it cannot be validated without the
experiment. The loop is closed. `V-12` is now answered against substitution:
BGB § 505b(2) requires the check to rest on „einschlägige und genaue
Informationen zu Einkommen, Ausgaben sowie anderen finanziellen und
wirtschaftlichen Umständen“ (E-71) and § 505d(1)–(2) prices a defective
check (E-72), so a literacy score can be at most a supplementary input, and
the statistics of the substitution stay unavailable until after the harm.

## 4. Model risk and governance

If the engine were built, regulated use would require, at minimum:

- **explainability per decision** (adverse-action reasoning), which a
  black-box trading score cannot give;
- **Art. 22 GDPR** reviewability of any purely automated adverse decision;
- **model validation, monitoring and drift control**, with a credit-risk
  function under the WpIG/CRR regime (R2 § 5, R23);
- **documentation that the model was developed on lawfully held data**.

None of these is optional for a licensed lender, and each costs more than the
€ 75 fee earns (R19 § 1).

## 5. What a *predictive* score would actually tell the company

Assume, counterfactually, that the score works perfectly. A perfect score tells
the lender, per applicant, whether the customer will lose money trading. The
lender's own § 505a duty then requires it to **refuse** the applicant who will
lose. The commercial implication is the inverse of the founder's premise: a
*successful* underwriting engine shrinks the market to the customers who do not
need the product. The engine's value is therefore not in the business plan at
all — it is in a different product (R28 Alternatives 2 and 7).

## 6. Verdict

**H11 refuted.** The engine fails on three independent counts: no lawful label
source, no lawful learning path under § 505a, and a self-referential label
(§ 505d). Even a perfect engine would not make the *concept* viable, because a
perfect engine refuses the customers the product exists for. **H04 (credit
scoring as the differentiator) is also refuted.**

**Consequence if false:** a validated, lawfully sourced, validated model with
incremental AUC and a viable population would reopen this module. That requires
a licensed lender partner willing to share purpose-scoped data — which is
Alternative 7 in R28, and would be built *for* the partner, not sold to
consumers.
