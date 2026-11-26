# R25 — Product design and journey

Status: research module, accessed 2026-11-24. Inputs: `BUILD_SPEC.md` R25, R3, R6, R13, R17, R24. Confidence per claim.
Texts quoted are the repo copies of gesetze-im-internet.de pages (header in each file shows URL + HTTP 200) unless a URL is given.

## 0. Conclusion

1. **The conduct rule that most constrains the design is WpHG § 63(1)** — the firm must act „ehrlich, redlich und professionell im bestmöglichen Interesse seiner Kunden" — read with **BGB § 505a(1) S.2** („nur abschließen, wenn … wahrscheinlich ist, dass der Darlehensnehmer seinen Verpflichtungen … nachkommen wird"). Together they forbid the product's use case: lending to a customer whose repayment depends on staying in a leveraged trade after a loss (R6 § 4). Confidence: verified (text); application to this product is analysis, not a BaFin view.
2. **WpIG contains no conduct-of-business rules** I could find in the fetched §§ 1, 2, 15, 17 (grep for Werbung/Marketing/Kunden returned only licence/capital provisions). The conduct text is WpHG § 63 (and § 70 inducements), which applies to *Wertpapierdienstleistungsunternehmen*; a WpIG institute is one. The consumer-credit conduct text is BGB §§ 491a–512 and, as lender-side duties, § 655a(2) (intermediary „wie ein Darlehensgeber gemäß § 491a"). Confidence: verified for text; whether a pure § 655a intermediary is also a WpDU is **unverified** (R2 § 7).
3. The margin depends on friction that regulators target: delayed acceleration (§ 498 two-week notice), forbearance (§ 497a), anytime termination if § 505a was breached (§ 505d(1)), fee only after revocation lapses (§ 655c). The conduct rules and the margin are in direct tension (§ 5).

## 1. The 16-step journey, with the rule that governs each step

| # | Step | Governing text | Design rule |
|---|---|---|---|
| 1 | Awareness | WpHG § 63(6); CCD2 Art. 7(7)-(8) (§ 2 below) | advertising rules, R26 |
| 2 | Eligibility pre-check | BGB § 505b(3) S.1 | no social-network/Art. 9 data |
| 3 | Income/expense evidence | § 505b(2),(3) S.3 | verified documents, not self-declaration only (R24) |
| 4 | Affordability | § 505a(1) | assessed for the *loan*, not for the trade; a decline is communicated „unverzüglich" with referral to debt counselling |
| 5 | Credit decision | § 505a(1); GDPR Art. 22(1); CCD2 Art. 18(8) | automated decline/accept needs human-review path |
| 6 | Credit contract + broker-intermediation contract | § 655b(1): „Der Vertrag darf nicht mit dem Antrag auf Hingabe des Darlehens … verbunden werden" (intermediation contract in Textform, separate); (2) nullity if not | two documents, two clicks, not one flow screen |
| 7 | Revocation window | § 355(2): „Die Widerrufsfrist beträgt 14 Tage" | no funds deployed to leverage inside the window by default |
| 8 | Disbursement; fee due | § 655c: fee only if „das Darlehen … geleistet wird und ein Widerruf … nicht mehr möglich ist" | no upfront/withheld fee; the 0.5 % commission is deferred ≥ 14 days |
| 9 | Deposit at broker | R3 § 6 / R17 purpose clause | funds go to the named account, never via a platform account (R21) |
| 10 | Monitoring | — | read-only mirror; alerts informational, no variable rewards |
| 11 | Margin call | broker's terms (E-31/E-32) | notice states loan balance *and* equity separately (§ 3) |
| 12 | Close-out by broker | R3 § 5-6: no third-party instruction right found | platform cannot trigger it |
| 13 | Residual claim | § 505d(2); § 762 BGB (Spiel/Wette: „Durch Spiel oder durch Wette wird eine Verbindlichkeit nicht begründet") for derivative deficits | residual shown with its legal status; no collection pressure language |
| 14 | Servicing/forbearance | § 497a(1),(2): „angemessene Nachsicht walten lassen"; referral to Schuldnerberatung | forbearance is a state, not a courtesy |
| 15 | Acceleration | § 498(1) Nr. 2: two-week deadline with declaration; S.2 offer a settlement conversation | notice is a workflow gate |
| 16 | Settlement / write-off | § 502 cap; § 505d(1) S.3 no Vorfälligkeitsentschädigung | cancellation path always visible (§ 4) |

Note: `BUILD_SPEC.md` R25 cites "§ 655b(2)" for Textform; the fetched text puts Textform in **§ 655b(1)** and nullity in (2). Confidence: verified.

## 2. Anti-gamification: what the fetched sources support

| Source | Quote / content | Strength |
|---|---|---|
| ESMA Discussion Paper ESMA35-43-3682, 2023-12, https://www.esma.europa.eu/sites/default/files/2023-12/ESMA35-43-3682_Discussion_Paper_on_MiFID_II_investor_protection_topics_linked_to_digitalisation.pdf (accessed 2026-11-24), ¶ 95 | „Easy, fast and a game-like experience can lead to negative effects such as poor investment outcomes due to the fact they might entice excessive trading." | **supervisory discussion**, not law; the paper itself says its boxes are "not … final views nor legal requirements" (¶ 17) |
| same, ¶ 96 | firms should celebrate „the reaching of a long-term investment goal or the diversification of a portfolio" rather than "individual trades" | design reference for what is allowed |
| same, ¶ 98 | variable rewards, "spin the wheel", "hitting a jackpot" language = gambling-like techniques | the clearest prohibition list |
| ESMA press release "ESMA makes recommendations to improve investor protection", https://www.esma.europa.eu/press-news/esma-news/esma-makes-recommendations-improve-investor-protection (accessed 2026-11-24; date of release not read, **unverified**) | „Gamification techniques in trading apps and personal recommendations on social media may cause retail investors to engage in trading behaviour without understanding the risks involved." | institutional statement |
| WpHG § 63(1), (3) | best-interest duty; staff pay/targets must not create incentives against client interest | hard law, anchors the above |
| CCD2 Art. 7(7), verified in repo copy of 2023/2225 | Member States „shall prohibit advertising for credit products which: (a) encourages consumers to seek credit by suggesting that credit would improve the financial situation …; (c) falsely suggests that credit leads to an increase in financial resources" | hard EU law (credit-side) once transposed — **transposition status unverified** |
| CCD2 Art. 7(8)(a) | Member States **may** prohibit advertising that „highlights the ease or speed with which credit can be obtained" | optional; relevant to "instant leverage" UX |
| BaFin | search returned only secondary articles quoting a "Merkblatt 2023"; **no BaFin primary text read** | unverified — do not rely |

**Rules adopted (design, flagged as stricter than law where so):**
no streaks, badges, leaderboards, confetti on trades; no variable rewards; no "unlock leverage" tiers; no push notifications on price moves; no re-borrow prompt after a loss (R6 § 4: this removes the customer's actual use case and with it demand); no gambling vocabulary.

## 3. Separate debt and equity displays

Mandatory in design (not statute-quoted; basis: § 63(6) WpHG „redlich und eindeutig … nicht irreführend" and § 491a pre-contract clarity):
* Screen A *Credit*: outstanding principal, accrued interest, next instalment, effective rate, total payable (CCD2/§ 491a data), revocation/termination links.
* Screen B *Position*: market value, margin level. No single "net worth" or "profit" line that nets loan against position until the position is closed; no percentage return on borrowed capital shown as "return".
* A loss display always shows "you still owe X" next to "position is worth Y". Confidence: design choice, medium.

## 4. Transparency of cost and the cancellation path

* Total cost: loan interest + 0.5 % commission + broker costs + service fee, one table, in euros over the term (WpHG § 63(7): information on „alle Kosten und Nebenkosten"; § 63(8) carves out services that are part of a consumer-credit financial product already covered by credit information rules — **how (7)/(8) apply to the combined product is unverified**).
* Cancellation: revocation 14 days (§ 355(2)); contract termination by customer at any time if § 505a was breached (§ 505d(1) S.3); early repayment per § 502 (R3 § 4). Each must be one tap from the credit screen, in the same visual weight as "increase credit". No retention flow with guilt copy.

## 5. Friction the margin depends on (honest accounting)

| Friction | Why the concept's margin wants it | Why it is exposed |
|---|---|---|
| Fee deferral/clawback | none — § 655c forces deferral | reduces revenue timing |
| § 498 two-week notice + § 497a forbearance | none; slows recovery | statutory; extends loss duration |
| Re-borrow after loss | main revenue source (R6 § 4) | § 505a(2) needs new assessment for a "deutliche Erhöhung" |
| Engagement/trading frequency (broker commission) | transaction commissions are revenue | gamification = the regulator's named harm; inducement limits § 70 WpHG |
| Hard-to-find cancellation | retention | contradicts § 505d(1) S.3 and best-interest duty |

Finding: every revenue lever the concept has beyond the 0.5 % origination fee is one the cited texts restrict. Confidence: medium (analysis over verified text).

## 6. Open items
| ID | Question | Next step |
|---|---|---|
| C-1 | BaFin primary view on gamification/DEPs | bafin.de Merkblatt/Aufsichtsmitteilung fetch |
| C-2 | Application of WpHG § 63(7)/(8) to a combined credit+broking offer | commentary or BaFin FAQ |
| C-3 | CCD2 Art. 7 transposition into German law | BGBl. / gesetze-im-internet changelog |
