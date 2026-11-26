# R11 — The knowledge assessment

Priority P2. Depends on R10. Status: **drafted, self-reviewed only** (D-004).
H04's second proposed moat ("assessment IP") is examined and **refuted**.

Question: can a knowledge or competence assessment be made valid, non-gameable
and independent enough to serve as a credit-decision input — and is it lawful?

---

## 1. What has to be true for the instrument to be useful

A gate is useful only if it predicts the outcome the lender cares about
(repayment) better than the information the lender already has, and if the
people it filters are the people who would otherwise be lent to.

Three requirements, each measurable:

| Requirement | Test | Status |
|---|---|---|
| **Validity** | does the score correlate with subsequent losses/defaults, out of sample, with incremental AUC over income/DTI/behaviour (R10 § 1)? | no evidence obtained; the literature on disaster myopia, confidence and "learning by trading" suggests self-assessed competence is at best weakly related to outcomes (V-12) **[VERIFY]** |
| **Non-gameability** | can a motivated customer pass without competence? | a fixed quiz is a cheat/modelling target; dynamic item generation costs more than it earns (R19) |
| **Independence** | may the lender substitute it for the § 505a income/expenditure test? | not answered by BaFin (V-12); a score is not an income assessment, and § 505a requires the lender to assess in the customer's interest, not to rely on the customer's self-report |

## 2. The direction of the bias runs against the instrument

The one verified statement about the relevant psychology is ESMA's own:
„This risk is possibly magnified by the overconfidence bias which has often
been observed in recent behavioural studies" — and leverage is a significant
indicator of overconfidence (ESMA Decision 2018/796, recital (54); E-28).

That single recital inverts the instrument's logic. Overconfident people
*overestimate* their knowledge, so a self-assessment quiz scores them highest.
The gate that lets the confident through is therefore likely to admit exactly
the population at greatest risk, and to reject the cautious customer who is
more likely to repay. This is a well-known failure mode of self-reported
competence instruments and it is a *direction*, not a spec: it says a validity
study must be run before the score may be used at all, and that the prior is
negative.

## 3. Education is not the product

If the score is valid and gates the market, the company's revenue is the fee
from customers who pass — a *training* business with a credit attachment, whose
margins are in the training and whose risk is in the credit (R19). If the score
is invalid, the credit decision is the training certificate — and § 505d(2)
makes the lender's claim depend on the very assessment whose validity is in
question (E-14). Either way the "knowledge layer" does not de-risk the loan; it
relocates the legal risk into the assessment's documentation.

## 4. Gaming and fair lending

Even a validated instrument can be gamed in ways that change the population's
character: applicants coach each other, answers circulate, and the marginal
applicant is the one who studied the quiz rather than the market. The result is
the classic adverse-selection outcome: the gate's marginal pass becomes the
lender's marginal loss, and the lender has documented a process that it knows
was gamed — which weakens, not strengthens, its position.

## 5. Verdict

**H04's second limb refuted.** The assessment is (a) unvalidated, (b) probably
negatively correlated with safety through the overconfidence channel the
supervisor itself names, (c) gameable, and (d) legally not a substitute for
§ 505a. It is not a moat; it is a marketing claim with a documentation
liability.

**Confidence:** medium-high on the direction (verified recital + structural
argument); the validity question itself is unanswered because the data does not
exist (V-12).

**Consequence if false:** a validated instrument with incremental AUC > 0.05
over the incumbent features and a passing population with materially lower
default rates would reopen the training-as-product route (R28 Alternative 5),
still without credit.
