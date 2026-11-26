# R24 — Data acquisition and governance

Status: research module, accessed 2026-11-24. Confidence labels per claim. "Verified" = primary text fetched this session and the sentence appears there.
Inputs: `BUILD_SPEC.md` R24, `EVIDENCE_REGISTER.md` § C (V-06, V-12), R2, R8, R15.

## 0. Conclusion

1. The concept may use what § 505b(2) calls *income, expenses and other financial and economic circumstances* — and only what is "erforderlich" and proportionate. It **may not** use special-category data (Art. 9 GDPR) for a general consumer loan, and **may not** use social-network data. Both are statutory bans, not consent-waivable (see § 2).
2. **The data right the concept cannot use: trading-behaviour/competence data as a substitute for the income test**, and any health, biometric, or social-network signal in the score. The "trading-literacy score" (R10/R11) is allowed at most as an *additional* factor under § 505b(2) S.3 ("die Faktoren … die für die Einschätzung relevant sind"), never in place of income/expense evidence. Confidence: high (text) / V-12 BaFin view unverified.
3. The loan file is the lender's § 505a/§ 505d defence. Missing documentation = the § 505d(1)/(2) consequences (rate cut, anytime termination, no default claims). The platform that builds the file for the lender is building the lender's only shield.

## 1. What the statute lets the lender collect (law as written)

Source: BGB § 505b, https://www.gesetze-im-internet.de/bgb/__505b.html (repo copy `research/sources/…bgb_505b_html.txt`; HTTP 200 status in header; accessed 2026-11-24). Confidence: **verified**.

| Para | Quote | Design consequence |
|---|---|---|
| (2) S.1 | „Die Kreditwürdigkeitsprüfung erfolgt auf der Grundlage einschlägiger und genauer Informationen zu Einkommen, Ausgaben sowie anderen finanziellen und wirtschaftlichen Umständen des Darlehensnehmers, die erforderlich sind und deren Einholung in einem angemessenen Verhältnis zu der Art, der Laufzeit, der Höhe und den Risiken des Darlehens … steht." | data minimisation is written into the credit statute; every field needs a necessity reason |
| (2) S.2 | „Die Informationen dürfen bei Allgemein-Verbraucherdarlehen keine besonderen Kategorien personenbezogener Daten gemäß Artikel 9 Absatz 1 der Verordnung (EU) 2016/679 umfassen." | no health/biometric/political data; consent does not lift this |
| (3) S.1 | „… aus einschlägigen internen oder externen Quellen, wozu auch Auskünfte des Darlehensnehmers gehören, erforderlichenfalls auch durch Abfrage bei einer Datenbank, aber nicht aus sozialen Netzwerken." | self-declaration, bank data, SCHUFA allowed; social media banned |
| (3) S.2 | „Der Darlehensgeber berücksichtigt auch die Auskünfte, die einem Darlehensvermittler erteilt wurden." | the platform's intake is legally the lender's input; the platform's errors are the lender's |
| (3) S.3 | „… in angemessener Weise zu überprüfen, soweit erforderlich auch durch Einsichtnahme in unabhängig nachprüfbare Unterlagen." | declared income alone is not enough; payslip/bank statement needed |
| (4) | „… die Verfahren und Angaben, auf die sich die Kreditwürdigkeitsprüfung stützt, festzulegen, zu dokumentieren und die Dokumentation aufzubewahren." | retention duty — conflicts with Art. 5(1)(e) only if retention exceeds need; resolve with a fixed schedule (§ 5) |
| (5) | „Die Bestimmungen zum Schutz personenbezogener Daten bleiben unberührt." | GDPR applies in full |

Parallel EU text (verified, repo copy of Directive (EU) 2023/2225, CELEX 32023L2225, Art. 18(3), (4), (8) and Art. 19(5)): same income/expense standard; special categories and social-network data excluded; and where the assessment uses automated processing the consumer may „request and obtain … a clear and comprehensible explanation … express the consumer's own point of view … request a review" (Art. 18(8)). Art. 19(2): only creditors "under the supervision of the national competent authority" and GDPR-compliant get database access. Confidence: verified for text. **Unverified: application date of 2023/2225 in Germany and the German transposition (BGB changes) — check BGBl. / gesetze-im-internet current § 505a–b version note.**

## 2. GDPR articles (fetched at https://gdpr-info.eu/art-5-gdpr/ , /art-6- , /art-9- , /art-22- ; secondary host, not EUR-Lex — EUR-Lex returned HTTP 202 empty to the fetcher; confidence **high**, not verified against the OJ)

| Art. | Operative text (extract) | Use here |
|---|---|---|
| 5(1)(b) | "collected for specified, explicit and legitimate purposes and not further processed in a manner that is incompatible" | a score-training dataset must be declared at collection; cannot be repurposed from servicing data |
| 5(1)(c) | "adequate, relevant and limited to what is necessary" | same test as § 505b(2) |
| 5(1)(e) | "kept in a form which permits identification … no longer than is necessary" | retention schedule, § 5 below |
| 6(1)(a),(b),(f) | consent; "necessary for the performance of a contract"; legitimate interests unless overridden | consent for open-banking pull; Art. 6(1)(b) for the loan itself; (f) is weak for model training on loan customers |
| 9(1)/(2)(a) | special categories prohibited; "explicit consent" exception | irrelevant in practice: § 505b(2) S.2 closes it for consumer credit |
| 22(1) | "right not to be subject to a decision based solely on automated processing, including profiling, which produces legal effects … or similarly significantly affects him or her" | an auto-decline/accept engine needs the Art. 22(2)/(3) path (human review) — see CCD2 Art. 18(8) |

**Unverified:** CJEU C-634/21 (SCHUFA scoring as "decision" under Art. 22) — search returned no case page; I do not cite its holding. Check: curia.europa.eu case C-634/21 judgment text.

## 3. Sources, by what each may be used for

| Source | Use | Legal route | Status |
|---|---|---|---|
| Customer self-declaration (income, rent, loans, dependants) | § 505b(3) S.1 | contract / pre-contract, Art. 6(1)(b) | verified (text) |
| Payslips / tax assessment | verification, § 505b(3) S.3 | same | verified (text) |
| Bank-account data via open banking (account information service) | income/expense verification, existing obligations | Art. 6(1)(a) consent + PSD2 AIS authorisation of the provider | **PSD2 text not fetched** (EUR-Lex 202); AIS licence/90-day re-consent rule **unverified** — V-06 stays open |
| SCHUFA (arrears, existing credits) | § 505b(3) S.1 „Abfrage bei einer Datenbank" | only a lender may query (CCD2 Art. 19(2)); the platform queries only as agent of the lender | CCD2 verified; SCHUFA contract terms/cost **unverified** (search gave only home pages) |
| Broker trading statements | affordability of the *position*, not income | consent + broker agreement | **no broker agrees** (R3/R16: E-31, E-32) → cannot be a required input |
| Social networks, device/psychometric profiling | — | **banned** § 505b(3) S.1 | verified |
| Health, ethnicity etc. | — | **banned** § 505b(2) S.2 | verified |

## 4. Derived-data rights

* Customer data processed by the platform for the lender: platform = Auftragsverarbeiter (Art. 28) **or** joint controller (Art. 26) if it sets purposes. Because § 505b(3) S.2 makes the platform's intake legally the lender's input, expect the bank to demand processor status. Confidence: medium (inference from text; no BaFin/DPA view read).
* A model trained on the lender's loan outcomes belongs, absent a clause, to whoever holds the data right — the partner. `BUILD_SPEC.md` R24 says the same; no contrary evidence sought here. A score "moat" (R27) therefore requires a written derived-data licence **and** an Art. 5(1)(b) purpose stated at collection. Confidence: medium.
* Cold-start wall: no labelled outcome data exists lawfully before launch (R10 § 2).

## 5. Retention (proposal — design, not law)

| Category | Basis | Period |
|---|---|---|
| Loan file (procedures, inputs, decision; § 505b(4)) | statutory duty | life of the loan + limitation period; **exact German period unverified** (check BGB § 195/199 and HGB § 257) |
| Open-banking transaction data | consent | delete raw after extraction of income/expense features, keep derived figures in the file |
| Declined applicants | Art. 6(1)(f), Art. 5(1)(e) | short fixed period (needed to evidence the § 505a(1) S.3 refusal duty) |
| Model-training extracts | separate basis | only if declared at collection; deleted with basis |

## 6. Loan file as § 505b(4)-style evidence (note)

The brief calls it § 505a(4); the fetched § 505a has **no (4)** (text ends at (3)); the documentation duty is **§ 505b(4)**. Correct the cross-reference in `BUILD_SPEC.md`/R2 (not edited by this module). § 505d(3) removes the lender's penalty only where the borrower „vorsätzlich oder grob fahrlässig Informationen im Sinne des § 505b Absatz 2 und 3 unrichtig erteilt oder vorenthalten hat" — the file must therefore prove *what the customer declared and what was checked*. Confidence: verified.

## 7. Open items

| ID | Question | Next step |
|---|---|---|
| V-06 | SCHUFA B2B terms, price; PSD2 AIS access and consent period | SCHUFA Vertriebs-/Preisseite; EUR-Lex 2015/2366 via browser |
| D-1 | CJEU C-634/21 holding | curia judgment |
| D-2 | Transposition of CCD2 into BGB and application date | gesetze-im-internet changelog |
| D-3 | Processor vs joint controller position of a loan intermediary | DPA (DSK) guidance |
