# V-11 / V-01 / V-02 / V-25 — inducements, the German CFD basis, and broker margin

Verification note, 2026-11-24. Read together with `EVIDENCE_REGISTER.md`
E-52 (WpHG § 70) and E-53 (WpHG § 15). Statute text fetched from
gesetze-im-internet.de the same day.

## V-11 — the per-trade payment is a `Zuwendung`

**Text.** WpHG § 70(1): a securities services firm "darf im Zusammenhang mit
der Erbringung von Wertpapierdienstleistungen … keine Zuwendungen von Dritten
annehmen oder an Dritte gewähren, die nicht Kunden dieser Dienstleistung sind
oder nicht im Auftrag des Kunden tätig werden, es sei denn, 1. die Zuwendung
ist darauf ausgelegt, die Qualität der für den Kunden erbrachten Dienstleistung
zu verbessern und steht der ordnungsgemäßen Erbringung der Dienstleistung im
bestmöglichen Interesse des Kunden … nicht entgegen und 2. Existenz, Art und
Umfang … wird dem Kunden vor der Erbringung … unmissverständlich offen gelegt."

§ 70(2): "Zuwendungen … sind Provisionen, Gebühren oder sonstige
Geldleistungen sowie alle nichtmonetären Vorteile."

**Application.** A fee that the broker pays the platform per trade (or that the platform pays
the broker per trade) is paid by a third party that is not acting on the
customer's behalf. It is therefore a `Zuwendung` in the statutory sense — both
when received and when granted (§ 70(1) covers "annehmen oder … gewähren").

Lawful only if both tests pass:

1. **Quality test.** The payment must be "darauf ausgelegt, die Qualität der
   für den Kunden erbrachten Dienstleistung zu verbessern", and the firm must
   be able to **prove** it (§ 70(1) sentence 2). A payment whose amount rises
   with the customer's trading volume and losses is not designed to improve the
   service; it is designed to increase trading. On the statute alone this
   test very likely fails — but "very likely" is not "established": the
   statute does not name volume-based payments, so the conclusion is an
   application of the quality test, not a quotation.
2. **Disclosure test.** Existence, nature and amount (or the calculation
   method) must be disclosed to the customer before the service, in a
   comprehensive, accurate and intelligible way, and the exact amount must be
   reported afterwards and at least annually (§ 70(1) sentences 3–4).

**Finding.** The per-trade commission is a `Zuwendung`; it survives § 70 only
if it provably improves service quality — which a volume-linked payment cannot
show — and it must be disclosed pre-trade and annually. Confidence: **high**
that it is a `Zuwendung`; **medium** that the quality test fails in BaFin
practice, because the BaFin guidance (Merkblatt) was not fetched. The design
consequence is unchanged: the payment cannot be part of the lawful model
without the disclosure regime, and the quality test is the second reason to
drop it.

## V-01 — the German instrument: basis verified, measure not located

**Text.** WpHG § 15(1): "Der Bundesanstalt stehen die Befugnisse nach
Artikel 42 der Verordnung (EU) Nr. 600/2014 … entsprechend für
Vermögensanlagen … zu. Die Bundesanstalt kann Maßnahmen nach Satz 1 und
Artikel 42 … gegenüber jedermann treffen, soweit die Verordnung nicht
unmittelbar anwendbar ist." § 15(2): objections have no suspensive effect.

**What is established.** The German legal basis for a product intervention is
WpHG § 15, which applies MiFIR Art 42 (including to `Vermögensanlagen`).
Whether a **German general administrative act** ("Allgemeinverfügung") is in
force, and what its exact terms are (50 % close-out, leverage caps, NBP), was
**not established**: the BaFin site paths attempted on 2026-11-24 returned 404
(`/DE/Suche/suche_node.html`, `/DE/service/suche/suche_node.html`, the CFD
node and the 2019 announcement path), and no mirror was used.

**Consequence.** The report's statement stays as written: the ESMA measures
and their permanence are verified (E-19, E-51); the German instrument is a
legal basis, not a quoted measure. This is a confidence limit on the German
leverage descriptor, not on the verdict, which does not rest on it.

## V-02 / V-25 — broker margin exists and is priced at 3.99-7.6 %

**Text.** IBKR Ireland's rate table (2026-11-24): `EUR 0 ≤ 90,000 — 3.988% (BM + 1.5%)`; 90,000-900,000 — 3.488%; 900,000-44m — 3.238%. The table read `3.999%` a few hours earlier — the rate is benchmark-plus-spread and moves. The same page warns: `Losses may exceed the value of your original investment.` comdirect (E-38) quotes 6.55%, Consorsbank (E-39) 7.55%.

**Finding.** Broker margin (`Wertpapierkredit`) is available to the German retail customer today at 4.0-7.6 %, roughly a quarter to a third of the price the concept needs (24-31 %, C-14). The warning is consistent with full recourse, and negative balance protection is the CFD-specific retail measure (E-19), not a margin-loan feature — but the warning is not the loan contract, which was not read, so V-02 is **partial**. What stands: the target customer can already borrow more cheaply than the platform could lend, which is the `who is left` finding in the report. Confidence: high for the rates, medium for the recourse wording.

## What this changes in the repository

- `EVIDENCE_REGISTER.md`: E-52, E-53 added; V-11 and V-02/V-25 recorded as partial rather than closed after review. V-01 narrowed.
- `REGULATORY_MATRIX.md` § 1: the leverage row now cites E-53 for the basis.
- `COMPLIANCE_AUDIT.md`: the verification counts corrected to 5 closed / 5 partial / 16 open.
