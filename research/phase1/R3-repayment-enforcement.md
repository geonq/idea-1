# R3 — Repayment enforcement, acceleration and liquidation: what German law permits

Phase 1, module S3 (executed by lead; `DECISION_LOG.md` D-004). All quotes read
in this repository 2026-11-24 from `research/sources/`.

Scope: can a missed instalment lawfully do what the founder says it does —
authorise a third party to reduce or close the customer's trading exposure, with
the residual debt surviving? And does that mechanism improve lender recovery?

Confidence: **high** on the statutory bars (§ 498, § 505d, § 307, § 655b/c are
quoted and unambiguous). **Low** on broker-contract mechanics, pledge perfection
and insolvency ranking — no broker terms or case law fetched yet; those are
verification tasks, not conclusions.

---

## 1. Conclusion first

Three findings, in order of severity:

1. **§ 505d(2) removes the lender's *secondary* claims in the default
   population — not the principal.** The text bars „Ansprüche wegen
   Pflichtverletzung": default interest, damages and default-cost claims go.
   The repayment claim for principal is a performance claim and survives in
   principle, so the statute obstructs the *penalty*, not the debt. Confidence:
   high on the text, **medium on the scope** — no judgment we read settles
   whether it reaches the principal claim (V-21).
2. **The acceleration that the mechanism presupposes is unavailable on a single
   missed instalment.** § 498(1) requires *two successive* missed instalments,
   10% (≤3 years) or 5% (>3 years) of nominal in arrears, and a two-week notice
   declaring that the whole residual debt will be demanded. A "first missed
   payment triggers liquidation" design accelerates earlier than the statute
   allows. A "three-strike" design is lawful self-restraint but is *not* the
   protective feature it would be marketed as.
3. **The liquidation right is an AGB clause, and the version that has commercial
   value is the version § 307 invalidates.** The more the platform can decide
   *when* and *what* to close unilaterally, the more it looks like
   `Finanzportfolioverwaltung` (R2 § 6) *and* the more it risks being an
   unreasonable disadvantage under § 307(2). The version that survives § 307 is
   mechanical, and the broker's own margin engine already does that (R5 § 4).

So the mechanism fails three ways: no right (permission), no basis (AGB), no
claim (statute). Each failure is independent.

## 2. § 498 — acceleration is available, but only late and only formally

`…bgb_498_html.txt`, BGB § 498(1):

> „Der Darlehensgeber kann den Verbraucherdarlehensvertrag bei einem Darlehen, das in
> Teilzahlungen zu tilgen ist, wegen Zahlungsverzugs des Darlehensnehmers **nur dann
> kündigen**, wenn 1. der Darlehensnehmer a) mit **mindestens zwei aufeinander folgenden
> Teilzahlungen** ganz oder teilweise in Verzug ist, b) bei einer Vertragslaufzeit bis zu
> drei Jahren mit mindestens **10 Prozent** oder bei einer Vertragslaufzeit von mehr als
> drei Jahren mit mindestens **5 Prozent des Nennbetrags** des Darlehens in Verzug ist und
> 2. der Darlehensgeber dem Darlehensnehmer erfolglos **eine zweiwöchige Frist** zur Zahlung
> des rückständigen Betrags **mit der Erklärung** gesetzt hat, dass er bei Nichtzahlung
> innerhalb der Frist die gesamte Restschuld verlange.
> Der Darlehensgeber **soll** dem Darlehensnehmer spätestens mit der Fristsetzung **ein
> Gespräch über die Möglichkeiten einer einverständlichen Regelung anbieten**. Ist der
> Darlehensgeber … nach § 497a Absatz 2 bis 4 zur **Nachsicht** verpflichtet, hat er die
> Nachsichtsmaßnahme spätestens mit der Fristsetzung anzubieten."

Arithmetic consequence on a € 15 000, 36-month loan at roughly € 460/month:

| Trigger in the founder's design | Lawful? | Why |
|---|---|---|
| 1 missed instalment → close positions | **no acceleration** | fails § 498(1) No 1(a) and No 1(b) |
| 2 consecutive missed (€ 920) → accelerate | **no** | fails the 10% test (€ 1 500 at ≤3 years) |
| 3 consecutive missed (€ 1 380) → accelerate | **no** at 36 months | still below 10% unless the instalment is >€ 500 |
| 4 consecutive missed (€ 1 840) → accelerate | yes, if notice given | 2-week notice + declaration required |

This is a quantitative point, not a lawyer's caveat: for a small loan the *first
lawful acceleration* arrives after a quarter of missed payments, at which point
the trading account has long since been closed by the broker (R5: −10% month is
ordinary at 5× broker leverage; 89% of paths are flat inside 12 months).

The „soll" sentence is not decorative: it obliges an offer of an amicable
settlement *at the latest with the notice*, and § 497a(2)–(4) may require
forbearance. An automated "strike" engine that closes positions before offering
a conversation is inconsistent with the statutory sequence even where the
acceleration itself is lawful.

Note also what § 498 does *not* say: it constrains **Kündigung** (termination and
acceleration of the residual debt). It does not by itself authorise any
dispositive act over the customer's *trading* account. Those are two different
legal objects — a loan claim and a brokerage claim. The founder's design elides
them; the law does not. (Contrast BGB § 491(2) sentence 2 No 1 below.)

## 3. The two-regime fork in § 491(2): recourse *or* collateral, not both

`…bgb_491_html.txt`, BGB § 491(2):

> „Allgemein-Verbraucherdarlehensverträge sind Darlehensverträge zwischen einem
> Unternehmer als Darlehensgeber und einem Verbraucher als Darlehensnehmer. **Keine
> Allgemein-Verbraucherdarlehensverträge sind Verträge, 1. bei denen sich die Haftung
> des Darlehensnehmers auf eine dem Darlehensgeber zum Pfand übergebene Sache
> beschränkt**, …"

This is the structural fork the concept tries to stand on with both feet:

| Design | Consumer-credit regime | Lender's recovery |
|---|---|---|
| **Full recourse**, purpose = trading | applies: § 491a–§ 505e incl. § 505a creditworthiness check, § 505d sanctions, § 498 acceleration limits | claim on the *person* for the full residual, but § 505d(2) can delete it |
| **Non-recourse**, liability limited to the pledged account | **does not apply** — outside §§ 491 ff. entirely | only the collateral ≈ 0.4–0.55 × principal (R5 § 4) |
| Founder's design: full recourse **and** "the collateral will cover it" | applies, with all its duties | claim on the person that is unenforceable exactly where needed (§ 505d(2)), plus a collateral that covers half |

German law already answers the question the founder has not asked: you can have
a securities-backed loan without the consumer-credit duties *only* by giving up
recourse to the person. The concept's entire safety story is built on having
both, and the statute expressly separates them. This is the same conclusion R5
reaches from the mathematics (C ≥ L), arrived at from the law.

## 4. § 505d — the claim dies in the default population

`…bgb_505d_html.txt`, BGB § 505d:

> „(1) Hat der Darlehensgeber gegen die Pflicht zur Kreditwürdigkeitsprüfung verstoßen,
> so ermäßigt sich 1. ein … gebundener Sollzins auf den marktüblichen Zinssatz am
> Kapitalmarkt für Anlagen in Hypothekenpfandbriefe … Der Darlehensnehmer kann den
> Darlehensvertrag **jederzeit fristlos kündigen**; ein Anspruch auf eine
> Vorfälligkeitsentschädigung besteht nicht. …
> (2) Kann der Darlehensnehmer Pflichten, die im Zusammenhang mit dem Darlehensvertrag
> stehen, nicht vertragsgemäß erfüllen, so **kann der Darlehensgeber keine Ansprüche
> wegen Pflichtverletzung geltend machen, wenn die Pflichtverletzung auf einem Umstand
> beruht, der bei ordnungsgemäßer Kreditwürdigkeitsprüfung dazu geführt hätte, dass der
> Darlehensvertrag nicht hätte geschlossen werden dürfen.**
> (3) Die Absätze 1 und 2 finden keine Anwendung, soweit der Mangel der
> Kreditwürdigkeitsprüfung darauf beruht, dass der Darlehensnehmer dem Darlehensgeber
> **vorsätzlich oder grob fahrlässig** Informationen … unrichtig erteilt oder vorenthalten hat."

Read together with the statutory test in § 505a(1) (R2 § 7: income, expenses, and
a *probability* of performance), the selection effect is exact:

- Default occurs. The borrower's income was, at origination, insufficient to
  service the loan *and* the trading exposure. That is precisely the fact pattern
  in which a proper assessment would have refused the loan.
- Therefore § 505d(2) bars the lender's claim for breach of that obligation.
- Therefore there is no residual debt to enforce, no acceleration to justify, and
  nothing for the liquidation right to secure.
- § 505d(1) additionally cuts the interest to a Pfandbrief benchmark and hands
  the borrower an anytime termination right without prepayment compensation
  (§ 502's Vorfälligkeitsentschädigung falls away).

The exception in § 505d(3) requires intent or gross negligence *by the
borrower* in the information supplied. A platform that markets the product to
financially inexperienced customers cannot rely on arguing that its own customers
were grossly negligent; and a design that *automates* the income evidence
(open-banking pull) makes the lender's own knowledge of the insufficiency
harder to deny.

**This is the legal analogue of R5's wrong-way risk.** R5: the collateral is
worth least exactly when the loan is most likely to default. Here: the *claim
itself* is unenforceable exactly when the loan is most likely to default. Both
are properties of the structure, not tail events.

## 5. § 307 — the liquidation clause is the clause that gets struck

`…bgb_307_html.txt`, BGB § 307(1)–(2):

> „(1) Bestimmungen in Allgemeinen Geschäftsbedingungen sind unwirksam, wenn sie den
> Vertragspartner des Verwenders entgegen den Geboten von Treu und Glauben **unangemessen
> benachteiligen** …
> (2) Eine unangemessene Benachteiligung ist im Zweifel anzunehmen, wenn eine Bestimmung
> 1. mit **wesentlichen Grundgedanken der gesetzlichen Regelung**, von der abgewichen wird,
> nicht zu vereinbaren ist oder 2. **wesentliche Rechte oder Pflichten**, die sich aus der
> Natur des Vertrags ergeben, so einschränkt, dass die Erreichung des Vertragszwecks
> gefährdet ist."

The § 307(2) No 1 limb is directly engaged by a clause that lets a creditor
close the debtor's positions on a *single* missed instalment while § 498 requires
two missed instalments, a 10% arrear threshold and a two-week notice. A clause
that abridges a statutory consumer protection to a stricter regime is the
textbook case for `Unwirksamkeit` under § 307(2) No 1, unless it is a genuine
`Individualvereinbarung` (which a mass-market app flow is not).

The § 307(2) No 2 limb catches the *discretionary* version: if the platform may
choose whether and what to liquidate, the customer's essential right to control
their own account (and the broker's own margin priority) is displaced to the
point where the contract's purpose — providing credit *and* access to trading —
is undermined for the customer.

Consequence: the clause is either struck (no mechanism) or narrowed into the
mechanical version that duplicates the broker's engine (no differentiation).
There is no *third* drafting that is both effective and differentiated, and the
founder's design cannot be fixed by better drafting. That is a fatal, not a
solvable, objection (RED_TEAM classification).

## 6. Who may close: the authority question — **now answered, negatively**

`[VERIFY]` passed on 2026-11-24 (child thread, `research/verification/V-18-broker-pledge.md`).
Three German broker documents were read in full; **none grants a third party a
closable authority over a client's positions, and two expressly forbid the
assignment/pledge of the account claims** (E-31, E-32).

| Candidate authority | Basis | Status on the evidence |
|---|---|---|
| Broker, own margin engine | broker's terms with the client | **verified**: happens, and pre-empts the mechanism (R5 § 4) |
| Customer, instructed by lender | client's mandate, revocable | revocable at will; worthless in the state that matters |
| Platform, in customer's name | `Vollmacht` + broker consent | exercising discretion = `Finanzportfolioverwaltung` (R2 § 6) |
| Lender, in own name | no contract with the broker | **no basis found**; broker terms limit representation (`grundsätzlich ausgeschlossen`, Scalable AGB 6.3) |
| Platform as pledgee enforcing | `Pfandrecht` over the account claim | **blocked in practice**: Scalable AGB 15.2 and comdirect AGB 20.5 exclude assignment/pledge of non-money claims; BGB §§ 1274(2), 399 make an exclusion effective (E-33) |

**The one working form is captive.** Scalable Capital's own credit terms let it
realise pledged securities itself, after notice (Besondere Vertragsbedingungen
Credit, Ziff. 12.1) — because it *is* the broker and the lender in one group.
That is the product the concept tries to sell, already operated by a broker-
bank, and it is not available to a third-party lender (E-34).

So § 6 is now a finding, and it is the fourth fatal one: the mechanism needs
an authority that German retail brokerage contracts do not grant, and the only
firm that can grant it is the broker itself — which makes the lender a broker
(a bank), not a platform renting access.

### 6.1 Insolvency and priority

The mechanism is only valuable if the lender's claim outranks the broker's own
claim on the account and survives the borrower's insolvency. The statute
protects client **securities** in the broker's insolvency (§ 84(4) WpHG), but
**cash at a bank-broker is only a deposit claim** (§ 84(3a) WpHG) and open
derivatives net out with the client as an unsecured creditor (§ 104(2), (5) InsO)
— verified as statute text, practical ranking medium (E-35, V-19/V-20).

Further detail from the read terms:

- Client-money segregation protects *cash held for the client*; open positions and
  unrealised P&L are contractual claims, not segregated assets. `[VERIFY]`
- A pledge over the customer's claim against the broker requires an agreement
  with the broker and gives at most `Absonderungsrecht` (§ 50 InsO) if perfected
  before the opening of proceedings. `[VERIFY]`
- A broker's right of set-off and its margin/close-out rights are typically
  contractual and prior in practice. `[VERIFY]`

This is the same ordering problem R5 § 7 states as a condition (condition 2) and
the same one S4 must solve for the lender to accept the collateral at all.

## 7. The conflict that § 307 also exposes

The platform would simultaneously be:

1. the party paid per trade (`Anlagevermittlung`, R2 § 3),
2. the party that benefits when the customer trades more,
3. the party that decides when the customer's positions are closed,
4. the party that recommended the loan that put the customer at 25× on own
   capital (R5 § 3).

Each pair is a conflict; (3) against (2) is the disqualifying one, because the
closure decision can convert a customer's temporary loss into a realised loss at
the moment that best serves the lender's recovery — and possibly the platform's
commission. Even if lawful, no conduct supervisor accepts a design where the
same firm sets the trigger, benefits from the trigger and executes the trigger
without independent control. The mechanical, non-discretionary version is the only
survivable design (R2 § 6), and it is redundant (R5 § 4).

## 8. Enforcement state machine (lawful transitions only)

| State | Entry condition | Lawful next state | Legal gate |
|---|---|---|---|
| CURRENT | instalments on schedule | PAYMENT_PENDING | — |
| PAYMENT_PENDING | due date reached, unpaid | PAYMENT_FAILED | — |
| PAYMENT_FAILED | instalment unpaid | NOTIFICATION | no dispositive right yet; no acceleration |
| NOTIFICATION | 2 successive missed **and** arrears ≥10%/5% of nominal (≥2.5% for Immobiliar) | GRACE (2 weeks) | § 498(1) No 1 + written notice **declaring** the whole residual will be demanded |
| GRACE | 2 weeks running, still unpaid, conversation + § 497a forbearance offered | ACCELERATION | § 498(1) No 2, „soll" settlement offer, Nachsicht |
| GRACE | settled | CURRENT | — |
| DISPUTED | customer contests the payment | GRACE or HARDSHIP_REVIEW | no closure while disputed |
| HARDSHIP_REVIEW | hardship evidenced | RESTRUCTURING or CLOSED | § 491(5) repayment arrangements; § 497a |
| ACCELERATION | residual declared due | RESTRICTED_ACCOUNT (exposure instruction only if lawful, R2 § 6) | WpIG/authority question |
| RESTRICTED_ACCOUNT | exposure reduced, residual outstanding | RECOVERY | residual survives liquidation **only if § 505d(2) does not bar it** |
| RECOVERY | paid or settled | CLOSED | — |
| RECOVERY | not paid | ENFORCEMENT (title, § 201 InsO) | § 505d(2) may bar; § 307 may void the clause |
| Any | § 505d applies | CLAIM BARRED | no residual, no acceleration, interest reduced, anytime termination |

Two transitions in this table do not exist in the founder's design and must:
**DISPUTED** and **HARDSHIP_REVIEW**. Both are where a court will look when it
decides whether the clause was `unangemessen` (§ 307) and whether the assessment
was proper (§ 505a/§ 505d).

## 9. What the mechanism would have to purchase to improve recovery

Liquidation improves lender recovery only if it recovers *more* than the
broker's own engine would have:

| Requirement | Status |
|---|---|
| The account still holds value at the moment the platform acts | **refuted** — broker closes first (R5 § 4) |
| The platform's closure is earlier than the broker's | requires acting *before* the maintenance threshold, i.e. converting a provisional loss into a realised one — a conduct, not a credit, benefit |
| The proceeds reach the lender rather than the broker's margin claim | unverified, ordering problem § 6.1 |
| The residual debt survives | **barred in the default population** § 505d(2) |
| The clause survives § 307 | only in the redundant mechanical form |

So the mechanism cannot improve recovery on any branch that is both lawful and
operative. R5's H07 refutation is therefore confirmed on independent, legal
grounds: it is not a modelling artefact.

## 10. A second, unresolved legal exposure: is the trading debt itself enforceable?

`…bgb_762_html.txt`, BGB § 762:

> „(1) Durch Spiel oder durch Wette wird eine Verbindlichkeit nicht begründet. Das auf
> Grund des Spieles oder der Wette Geleistete kann nicht deshalb zurückgefordert werden,
> weil eine Verbindlichkeit nicht bestanden hat.
> (2) Diese Vorschriften gelten auch für eine Vereinbarung, durch die der verlierende
> Teil zum Zwecke der Erfüllung einer Spiel- oder einer Wettschuld … eine Verbindlichkeit
> eingeht, insbesondere für ein Schuldanerkenntnis."

If any material part of the customer's trading deficit is legally a `Wette` debt,
then (a) the deficit is not a legal obligation, (b) a loan whose purpose is to
fund it is financing a non-obligation, and (c) the lender's claim on the person
is exposed to the same defence the broker is not exposed to. Whether
exchange-traded leveraged losses fall inside § 762 is a question of BGH doctrine
that this repository has **not** sourced. It is recorded as an open question, not
a finding, precisely because it would be devastating if true and is easy to
overstate. `[VERIFY — V-16]`

## 11. Verification tasks opened

| ID | Task | Source to obtain |
|---|---|---|
| V-16 | BGH doctrine: are leverage/derivative deficits `Spiel`/`Wette` or enforceable exchange obligations? | BGH judgments (e.g. the `Börsentermingeschäft` line), § 762 commentary |
| V-17 | § 497a BGB text (forbearance) and its interaction with § 498 | gesetze-im-internet.de/bgb/__497a.html |
| V-18 | Whether a retail broker's terms permit a third-party close-out instruction, and on what indemnity | 3–5 brokers' `Kundenvereinbarung`/`Sonderbedingungen` |
| V-19 | Pledge perfection over a securities account in Germany: form, notification, priority vs broker set-off | BGB §§ 1273 ff., 1280; broker `Pfand`-terms; InsO § 50 |
| V-20 | Insolvency treatment of open positions/claims vs segregated client money | WpHG custody provisions; InsO; BaFin guidance |
| V-21 | Whether § 505d(2) is applied ex officio and its interaction with § 307 AGB control | BGH/OLG case law; commentary |
| V-22 | § 502 Vorfälligkeitsentschädigung cap interaction with § 505d(1) | fetched § 502 text; case law |

None of V-16…V-22 blocks the conclusion in § 1: § 498, § 505d, § 307 and § 491(2)
are quoted statute and each independently breaks the mechanism.
