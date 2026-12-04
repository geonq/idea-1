# R47 — Leveraged trading losses and literacy-only underwriting

Scope: `EVIDENCE_REGISTER.md` § C, V-16 and V-12. Public-source research, not legal advice.
Live retrievals were on **2026-11-25** (Windows system date); HTTP statuses refer to the response read, normally after redirects. The cached CCD2 text is identified separately.

## Conclusions

- **V-16 — partly answered.** § 99 WpHG still bars the § 762 BGB defence on qualifying financial derivatives. LG München I applied that rule in its reasoning on bank-executed Eurex options losses. No direct judgment enforcing a standalone loan for a trading deficit was verified. Such a loan has its own repayment basis under § 488(1) BGB, provided it is valid, funded and due.
- **V-12 — answered for covered consumer credit.** No source found that a literacy score may substitute. §§ 505a–505b BGB require an assessment grounded in financial information; § 512 bars a contractual waiver to the consumer’s detriment. CCD2 Art. 18(3), EBA guidance and BaFin’s consumer explanation all point to repayment capacity, not trading competence.

## V-16 — distinguish the derivative, a protected retail balance and the loan

### Statutory text

[§ 762 BGB](https://www.gesetze-im-internet.de/bgb/__762.html) — 2026-11-25, HTTP 200; both subsections read in full:

> (1) Durch Spiel oder durch Wette wird eine Verbindlichkeit nicht begründet. Das auf Grund des Spieles oder der Wette Geleistete kann nicht deshalb zurückgefordert werden, weil eine Verbindlichkeit nicht bestanden hat.
>
> (2) Diese Vorschriften gelten auch für eine Vereinbarung, durch die der verlierende Teil zum Zwecke der Erfüllung einer Spiel- oder einer Wettschuld dem gewinnenden Teil gegenüber eine Verbindlichkeit eingeht, insbesondere für ein Schuldanerkenntnis.

[§ 99 WpHG](https://www.gesetze-im-internet.de/wphg/__99.html) — 2026-11-25, HTTP 200; entire operative provision:

> Gegen Ansprüche aus Finanztermingeschäften, bei denen mindestens ein Vertragsteil ein Unternehmen ist, das gewerbsmäßig oder in einem Umfang, der einen in kaufmännischer Weise eingerichteten Geschäftsbetrieb erfordert, Finanztermingeschäfte abschließt oder deren Abschluss vermittelt oder die Anschaffung, Veräußerung oder Vermittlung von Finanztermingeschäften betreibt, kann der Einwand des § 762 des Bürgerlichen Gesetzbuchs nicht erhoben werden. Finanztermingeschäfte im Sinne des Satzes 1 und der §§ 100 und 101 sind die derivativen Geschäfte im Sinne des § 2 Absatz 3 und Optionsscheine.

- [§ 2(3) no. 3 WpHG](https://www.gesetze-im-internet.de/wphg/__2.html) — 2026-11-25, HTTP 200 — expressly lists „finanzielle Differenzgeschäfte“. Classification as a CFD is not a finding of civil unenforceability; § 99 does not require exchange trading and does not create a claim or cure other defects.
- **No general post-2020 abolition of the exclusion:** the current official § 99 text expressly preserves it. The [old/new WpHG comparison](https://www.buzer.de/gesetz/1262/al65984-0.htm?setmobile=1) shows § 37e a.F. already excluded the defence; [Dejure’s § 99 chronology](https://dejure.org/gesetze/WpHG/99.html) dates the renumbering to 03.01.2018. The repeal of [former § 764 BGB](https://dejure.org/gesetze/BGB/764.html), effective 01.07.2002, is not a repeal of § 99. All three fetched 2026-11-25, HTTP 200.
- [§ 100(2) WpHG](https://www.gesetze-im-internet.de/wphg/__100.html) (2026-11-25, HTTP 200) separately states: „Ein Finanztermingeschäft, das einer Rechtsverordnung nach Absatz 1 widerspricht (verbotenes Finanztermingeschäft), ist nichtig.“ This refers to a regulation under § 100(1), not automatically to every BaFin product intervention.

### Judgment actually read — not a collection suit

**LG München I, Endurteil vom 08.09.2023, 35 O 12827/22**, [full text](https://de.openlegaldata.io/case/lg-munchen-ii-2023-09-08-35-o-1282722), reasons B.I.2.b.bb.(2)(f); [numbered text](https://de.openlegaldata.io/api/cases/392789/), Rn. 84–87; both fetched 2026-11-25, HTTP 200.

> Den verbindlichen Finanztermingeschäften kann ein möglicher Spielcharakter gerade nicht entgegengehalten werden, § 99 WpHG.

- Attribution: the full-text reasons A expressly identify **Landgericht München I** as the court; [Dejure’s decision record](https://dejure.org/2023,47209) agrees (2026-11-25, HTTP 200). The Open Legal Data wrapper’s `court` field and slug say **München II** for the same file number, so this file cites “LG München I (wrapper: München II), 35 O 12827/22” wherever it appears rather than choosing silently.
- Facts and result (Tatbestand, Tenor): the investor sought damages or unwinding for bank-executed Eurex written options traded June 2019–March 2020; the court dismissed the claim. Rn. 84–87 reject an analogy to gambling law in the § 138 BGB analysis and explain why potential game character does not defeat binding derivatives. This is not a judgment awarding a CFD top-up or a lender’s repayment claim.
- Court searches: [Rechtsprechung im Internet, Entscheidungssuche](https://www.rechtsprechung-im-internet.de/jportal/portal/page/bsjrsprod.psml) (interactive form, HTTP 200) returned 1 unrelated insolvency result for `Differenzeinwand`, 24 for `Börsentermingeschäft` (17 BGH; no direct collection holding established from the results reviewed). Direct `action=bsjrs&QueryTerm=Differenzeinwand` attempt returned HTTP 500.
- [BGH decision search](https://www.bundesgerichtshof.de/SiteGlobals/Forms/Suche/EntscheidungssucheBGH_Formular.html?nn=373178&searchString=Differenzeinwand&submit=Suchen) returned HTTP 200 but showed general results; the legacy candidate PDF link redirected to the search landing page. [Dejure § 99 case list](https://dejure.org/dienste/lex/WpHG/99/1.html) returned HTTP 200 and led to the München judgment; the linked Bayern Recht redirect itself returned 403.

### Retail CFD and independent funding: different claims

[BaFin Allgemeinverfügung, 23.07.2019, VBS 7-Wp 5427-2018/0057](https://www.bafin.de/SharedDocs/Veroeffentlichungen/DE/Aufsichtsrecht/Verfuegung/vf_190801_allgvfg_Differenzgeschaefte.html), Tenor 2(c) — 2026-11-25, HTTP 200:

> CFD mit unabdingbarem Negativsaldoschutz für Kleinanleger.

For CFDs covered by the German retail measure, the provider must cap aggregate CFD liability at the funds on the CFD account; [BaFin’s implementation guidance](https://www.bafin.de/SharedDocs/Veroeffentlichungen/DE/Auslegungsentscheidung/WA/ae_200901_Leitlinien_CFD_Allgeminvfg.html), § a (2026-11-25, HTTP 200), says the terms must exclude top-ups and expressly provide for margin close-out. Thus § 99 cannot by itself turn a protected negative balance into an amount due. This CFD rule does not itself cap an unrelated securities margin loan.

[§ 488(1), sentence 2 BGB](https://www.gesetze-im-internet.de/bgb/__488.html) — 2026-11-25, HTTP 200:

> Der Darlehensnehmer ist verpflichtet, einen geschuldeten Zins zu zahlen und bei Fälligkeit das zur Verfügung gestellte Darlehen zurückzuzahlen.

**Text-based conclusion, not a holding:** an independent lender can in principle enforce its own valid, disbursed and due loan even when the proceeds funded a trading loss. The cause of action is § 488(1) sentence 2, not § 99 WpHG. § 762(2) targets an obligation to the winning party in satisfaction of a game or wager, not an independent advance merely because of its use. A broker’s relabelling of a protected shortfall or acquisition of the underlying claim is not evidence of such an advance. For covered consumer credit, [§ 505d BGB](https://www.gesetze-im-internet.de/bgb/__505d.html) (2026-11-25, HTTP 200) specifies conditional interest, termination and breach-claim consequences, not automatic cancellation of principal.

Unverified — read a German appellate merits judgment addressing a § 488 collection claim for the same broker-linked post-loss funding structure, including whether the underlying deficit was legally owed.

## V-12 — financial information is mandatory; the format can be proportionate

[§ 505a BGB](https://www.gesetze-im-internet.de/bgb/__505a.html) — 2026-11-25, HTTP 200; all three subsections read. § 505a(1), sentences 1–2:

> Der Darlehensgeber hat vor dem Abschluss eines Verbraucherdarlehensvertrags die Kreditwürdigkeit des Darlehensnehmers eingehend zu prüfen. Der Darlehensgeber darf den Verbraucherdarlehensvertrag nur abschließen, wenn aus der Kreditwürdigkeitsprüfung hervorgeht, dass es wahrscheinlich ist, dass der Darlehensnehmer seinen Verpflichtungen, die im Zusammenhang mit dem Darlehensvertrag stehen, vertragsgemäß nachkommen wird.

[§ 505b(2), sentence 1 BGB](https://www.gesetze-im-internet.de/bgb/__505b.html) — 2026-11-25, HTTP 200; specifies the basis of the test:

> Die Kreditwürdigkeitsprüfung erfolgt auf der Grundlage einschlägiger und genauer Informationen zu Einkommen, Ausgaben sowie anderen finanziellen und wirtschaftlichen Umständen des Darlehensnehmers, die erforderlich sind und deren Einholung in einem angemessenen Verhältnis zu der Art, der Laufzeit, der Höhe und den Risiken des Darlehens für den Darlehensnehmer steht.

- § 505b(3) requires appropriate verification, independent documentation where needed; (4) requires documentation of procedures and inputs. Proportionality affects collection/verification depth, not whether a competence-only questionnaire is a financial assessment. No uniform payslip requirement follows; verified other repayment resources may matter.
- [§ 512 BGB](https://www.gesetze-im-internet.de/bgb/__512.html) — 2026-11-25, HTTP 200: „Von den Vorschriften der §§ 491 bis 511 darf, soweit nicht etwas anderes bestimmt ist, nicht zum Nachteil des Verbrauchers abgewichen werden.“ It also addresses circumvention by alternative arrangements. A contractual literacy waiver does not displace the in-scope test.
- [Art. 229 § 71 EGBGB](https://www.gesetze-im-internet.de/bgbeg/art_229__71.html) — 2026-11-25, HTTP 200: qualifying relationships already existing before 20.11.2026 generally remain under prior law, subject to enumerated exceptions. [§ 505b old/new comparison](https://www.buzer.de/gesetz/6597/al251727-0.htm) (same date, HTTP 200) shows the old express income/expenses sentence in the mortgage rule; do not back-project the new common wording onto old general-consumer loans.

**CCD2, Directive (EU) 2023/2225, Art. 18(3), first sentence:** [EUR-Lex OJ text](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32023L2225#art_18) — 2026-11-25, HTTP 200 via `web_browse` (plain fetch returned 202 without the article). The live text matches `research/sources/https_eur_lex_europa_eu_legal_content_EN_TXT_HTML_uri_CELEX_32023L2225.txt:657–678`.

> The assessment of creditworthiness shall be carried out on the basis of relevant and accurate information on the consumer’s income and expenses and other financial and economic circumstances which is necessary and proportionate to the nature, duration, value and risks of the credit for the consumer.

Art. 18(3) also names evidence of other repayment sources and requires appropriate verification; Art. 18(6) conditions lending on likely repayment. Art. 2(2)(e) excludes certain investment-firm/credit-institution credit **to carry out** an instrument transaction in which that lender is involved (archive line 238). That is not an exemption for any independent loan to fund an already-realised loss or a waiver of national law. Classify the actual contract; [§ 491](https://www.gesetze-im-internet.de/bgb/__491.html) (including narrow restructuring exception in (5)) and [§ 506](https://www.gesetze-im-internet.de/bgb/__506.html) (including gratuitous deferral of existing debt in (1) no. 3), both 2026-11-25 HTTP 200, distinguish new loans from certain workout arrangements.

### Guidance and search outcome

[BaFin, *Was sich bei Buy now, pay later & Co. ändert*](https://www.bafin.de/DE/verbraucherinnen-verbraucher/themen-finanzprodukte/kredite-immobilienfinanzierung/kredite/verbraucherkreditrichtlinie/verbraucherkreditrichtlinie_node.html), „So läuft die Kreditwürdigkeitsprüfung ab“ — 2026-11-25, HTTP 200:

> Kreditgeber müssen prüfen, ob Sie wahrscheinlich Ihre Raten und Zinsen vertragsgemäß zahlen können. Nur dann dürfen die Anbieter Ihnen einen Verbraucherkredit oder eine Finanzierungshilfe gewähren.

BaFin discusses digital financial checks and notes that payslips are usually not requested for BNPL. That is consumer guidance about repayment checks, not approval of any trading-literacy tool.

[EBA/GL/2020/06, Final Report](https://www.eba.europa.eu/sites/default/files/document_library/Publications/Guidelines/2020/Guidelines%20on%20loan%20origination%20and%20monitoring/884283/EBA%20GL%202020%2006%20Final%20Report%20on%20GL%20on%20loan%20origination%20and%20monitoring.pdf), § 5.2.1 para. 96, p. 35 — 2026-11-25, HTTP 200:

> Institutions and creditors should, in line with the relevant consumer protection legislation, assess the borrower’s ability and prospect to meet the obligations under the loan agreement, covering, in particular, an assessment of the borrower’s source of repayment capacity, taking into account specificities of the loan, such as nature, maturity and interest rate.

Para. 85 lists employment, repayment sources, financial commitments and regular expenses; para. 101 allows suitable models only if the guidelines are met. The guidelines are supporting supervisory material within their scope, not a the platform-specific ruling. The securities appropriateness inquiry into knowledge/experience (§ 63(10) WpHG; München judgment Rn. 77) addresses a different question.

- [BaFin expert search](https://www.bafin.de/SiteGlobals/Forms/Suche/Expertensuche/Expertensuche_Formular.html?documentType_=Basepage+News+Publication&templateQueryString=Kreditw%C3%BCrdigkeitspr%C3%BCfung) `Kreditwürdigkeitsprüfung` (HTTP 200, 42 hits; first page reviewed) led to the consumer explanation above, not to a literacy exemption.
- [Rechtsprechung im Internet](https://www.rechtsprechung-im-internet.de/jportal/portal/page/bsjrsprod.psml) form `Kreditwürdigkeitsprüfung 505b` (HTTP 200, 3 hits) showed two BGH credit-reporting disputes and one BSG social-law result. [Dejure’s § 505b case preview](https://dejure.org/gesetze/BGB/505b.html) (HTTP 200) surfaced credit-reporting/score cases, not a literacy substitution ruling.
- Web searches `Kreditwürdigkeitsprüfung 505a 505b Finanzkompetenz` (BaFin site filter), `Kreditwürdigkeitsprüfung 505b Einkommen Ausgaben Urteil` (Dejure site filter), and `"Kreditwürdigkeitsprüfung" "Einkommen" "Ausgaben" "BaFin" "505b"` yielded generic or no results, not a pertinent authority. No source found that a literacy score may substitute; the searches are not proof of absence.

Unverified — obtain a published BaFin interpretation that addresses whether and how a named trading-competence score may be used as a supplementary input for this specific product (not as a substitute for the statutory financial basis).
