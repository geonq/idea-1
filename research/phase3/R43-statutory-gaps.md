# R43 — Statutory gaps (V-05, V-09, V-10, V-13, V-14, V-15, V-16)

Fetch date for every item: 2026-11-25. Quotes are verbatim from the fetched page. This is not legal advice.

## 1. § 25b KWG — outsourcing (V-14)
Question: what does the statute require when a lender outsources a material activity?
Correct URL: https://www.gesetze-im-internet.de/kredwg/__25b.html (the KWG abbreviation path is `kredwg`, not `kwg`; `kwg/` returned 404).
Quote (1): "Ein Institut muss abhängig von Art, Umfang, Komplexität und Risikogehalt einer Auslagerung von Aktivitäten und Prozessen auf ein anderes Unternehmen, die für die Durchführung von Bankgeschäften, Finanzdienstleistungen oder sonstigen institutstypischen Dienstleistungen wesentlich sind, angemessene Vorkehrungen treffen, um übermäßige zusätzliche Risiken zu vermeiden."
Quote (1) Satz 4: "Ein Institut hat im Rahmen seines Risikomanagements ein Auslagerungsregister zu führen; darin sind sämtliche wesentlichen und nicht wesentlichen Auslagerungen zu erfassen."
Quote (2): "Die Auslagerung darf nicht zu einer Übertragung der Verantwortung der Geschäftsleiter an das Auslagerungsunternehmen führen. Das Institut bleibt bei einer Auslagerung für die Einhaltung der vom Institut zu beachtenden gesetzlichen Bestimmungen verantwortlich."
Quote (3) Satz 3 (written agreement; Auslagerungsunternehmen duties): "Eine Auslagerung bedarf einer schriftlichen Vereinbarung, die die zur Einhaltung der vorstehenden Voraussetzungen erforderlichen Rechte des Instituts, einschließlich Weisungs- und Kündigungsrechten, sowie die korrespondierenden Pflichten des Auslagerungsunternehmens festlegt."
Quote (3) Satz 4 (third country): "Hat bei einer wesentlichen Auslagerung ein Auslagerungsunternehmen seinen Sitz in einem Drittstaat, ist vertraglich sicherzustellen, dass das Auslagerungsunternehmen einen inländischen Zustellungsbevollmächtigten benennt, an den Bekanntgaben und Zustellungen durch die Bundesanstalt bewirkt werden können."
Quote (4a): "Die Bundesanstalt kann auch unmittelbar gegenüber Auslagerungsunternehmen, auf die wesentliche Aktivitäten und Prozesse im Sinne des Absatzes 1 Satz 1 ausgelagert wurden, im Einzelfall Anordnungen treffen, die geeignet und erforderlich sind,"
Consequence: every outsourced broker/custody/KYC/core-banking provider needs a written contract with instruction/termination rights, BaFin access, an Auslagerungsregister entry and a German process agent if it sits in a third country; the board stays liable. **V-14: answered.**

## 2. KWG § 33 and initial capital (V-09)
Question: what initial capital must a new credit institution show?
URL: https://www.gesetze-im-internet.de/kredwg/__33.html
Quote § 33(1) Nr. 1: "die zum Geschäftsbetrieb erforderlichen Mittel, insbesondere ein ausreichendes Anfangskapital bestehend aus hartem Kernkapital nach Artikel 50 der Verordnung (EU) Nr. 575/2013 abzüglich des Postens nach Artikel 26 Absatz 1 Buchstabe f der Verordnung (EU) Nr. 575/2013, im Inland nicht zur Verfügung stehen; als Anfangskapital muss zur Verfügung stehen:"
Quote Nr. 1 d): "bei CRR-Kreditinstituten ein Betrag im Gegenwert von mindestens 5 Millionen Euro."
Quote Nr. 1 c): "bei Finanzdienstleistungsinstituten, die auf eigene Rechnung mit Finanzinstrumenten handeln, und bei Finanzdienstleistungsinstituten, die das eingeschränkte Verwahrgeschäft im Sinne des § 1 Absatz 1a Satz 2 Nummer 12 erbringen, ein Betrag von mindestens 750 000 Euro und"
Correction to the brief: the EUR 5m rule is in Directive 2013/36/EU Art 12, not CRR Art 12. The CRR Art 12 text on legislation.gov.uk (UK-onshored version) is "Financial holding company or mixed financial holding company with both a subsidiary credit institution and a subsidiary investment firm", deleted by Reg. (EU) 2019/876. URL: https://www.legislation.gov.uk/eur/2013/575/article/12?view=plain
CRD Art 12 (https://eur-lex.europa.eu/legal-content/DE/TXT/HTML/?uri=CELEX:32013L0036, read through headless browser): "(1) Unbeschadet anderer allgemeiner Bedingungen, die im nationalen Recht festgelegt sind, verweigern die zuständigen Behörden die Zulassung für die Aufnahme der Tätigkeit eines Kreditinstituts, wenn ein Kreditinstitut nicht über getrennte Eigenmittel verfügt oder wenn sein Anfangskapital weniger als 5 Millionen EUR beträgt."
"(4) Besondere Kategorien von Kreditinstituten, deren Anfangskapital geringer als der in Absatz 1 genannte Betrag ist, können von den Mitgliedstaaten unter folgenden Bedingungen zugelassen werden: a) Das Anfangskapital beträgt mindestens 1 Million EUR,"
Consequence: a deposit-taking/lending CRR-Kreditinstitut needs EUR 5m CET1 initial capital; a EUR 750k entity is only viable as a (Wertpapier-)institut that does not take that route. **V-09: answered** (statute is KWG § 33(1) Nr. 1 d) + CRD Art 12(1); EUR-Lex plain fetch returned HTTP 202 empty, only the headless browser worked).

## 3. WpIG § 2(3)/(4) and tied agents (V-15, V-13)
Question: is lending to customers an ancillary service, and under which number?
URL: https://www.gesetze-im-internet.de/wpig/__2.html
Quote § 2(3) Nr. 2: "die Gewährung von Darlehen oder anderen Krediten an andere für die Durchführung von Wertpapierdienstleistungen, sofern das Unternehmen, das die Kredite oder Darlehen gewährt, an diesen Geschäften beteiligt ist,"
Other § 2(3) entries: Nr. 1 "die Verwahrung und die Verwaltung von Finanzinstrumenten mit Ausnahme von Rechnungseinheiten für andere, einschließlich Depotverwahrung und verbundener Dienstleistungen wie Cash Management oder die Verwaltung von Sicherheiten ..."; Nr. 4 "Devisengeschäfte, wenn diese im Zusammenhang mit der Erbringung von Wertpapierdienstleistungen stehen,"; Nr. 3, 5, 6, 7 cover corporate advice, recommendations, issue services, underlying-related services.
Quote § 2(4) intro: "Nebengeschäfte im Sinne dieses Gesetzes sind" — Nr. 1 eingeschränktes Verwahrgeschäft, Nr. 2 Drittstaateneinlagenvermittlung, Nr. 3 qualifiziertes Kryptoverwahrgeschäft, Nr. 4 Kryptowertpapierregisterführung. No loan item.
Quote § 3 (excerpt read, first 7000 chars): "Als Wertpapierinstitut gelten nicht" ... Nr. 6 "Unternehmen, die Wertpapierdienstleistungen im Sinne des § 2 Absatz 2 ausschließlich für ihre Mutterunternehmen oder ihre Tochter- oder Schwesterunternehmen erbringen;" URL: https://www.gesetze-im-internet.de/wpig/__3.html
Consequence: margin lending is Nr. 2 only as a Nebendienstleistung tied to a Wertpapierdienstleistung the lender itself takes part in; it is not a stand-alone Kredit (KWG Kreditgeschäft). A lender that wants to lend Wertpapierkredit with its own funds on a EUR 750k WpI footing still needs a check whether the loan is "ausschließlich ... Nebendienstleistung" — Unverified, no BaFin text read. **V-15: answered (Nr. 2).**
Tied agents (V-13): § 2(3)/(4) contain no tied-agent concept and § 3 (first 7000 chars) lists exemptions, not tied agents. Unverified: § 3 remainder and the WpIG definition of vertraglich gebundener Vermittler (likely § 2(10)/§ 3(2) area or KWG § 2(10)); the check is https://www.gesetze-im-internet.de/wpig/__3.html offset 7000+ and https://www.gesetze-im-internet.de/kredwg/__2.html. **V-13: still open.**

## 4. IFR own funds for a EUR 750k Wertpapierinstitut (V-10)
Question: what is the own-funds floor?
URL: https://eur-lex.europa.eu/legal-content/DE/TXT/HTML/?uri=CELEX:32019R2033 (headless browser; plain fetch returned HTTP 202 empty)
Quote Art 11(1): "Wertpapierfirmen müssen jederzeit Eigenmittel gemäß Artikel 9 in Höhe von mindestens D vorhalten, wobei D der höchste der folgenden Beträge ist: a) ihre Anforderung für fixe Gemeinkosten, berechnet gemäß Artikel 13; b) ihre permanente Mindestkapitalanforderung gemäß Artikel 14; c) ihre K-Faktor-Anforderung, berechnet gemäß Artikel 15."
Quote Art 11(2): "Abweichend von Absatz 1 ist D der höhere der in Absatz 1 Buchstaben a und b genannten Beträge, wenn eine Wertpapierfirma die in Artikel 12 Absatz 1 genannten Bedingungen als kleine und nicht verflochtene Wertpapierfirma erfüllt."
Quote Art 13(1): "Für die Zwecke von Artikel 11 Absatz 1 Buchstabe a beträgt die Anforderung für fixe Gemeinkosten mindestens ein Viertel der fixen Gemeinkosten des Vorjahres."
Quote Art 13(3): "Übt eine Wertpapierfirma ihre Geschäftstätigkeit seit weniger als einem Jahr ... aus, so verwendet sie für die Berechnung gemäß Absatz 1 die veranschlagten fixen Gemeinkosten, die in ihren mit ihrem Antrag auf Zulassung vorgelegten Prognosen für die ersten zwölf Monate der Handelstätigkeit enthalten sind."
Quote Art 14: "Für die Zwecke von Artikel 11 Absatz 1 Buchstabe b ist die permanente Mindestkapitalanforderung mindestens gleich der Höhe des Anfangskapitals gemäß Artikel 9 der Richtlinie (EU) 2019/2034."
Quote Art 12(1) lit. a-i (SNI thresholds incl.): "der nach Artikel 19 gemessene Wert der ASA ist gleich null; der nach Artikel 18 gemessene Wert der CMH ist gleich null;" and "die bilanzielle und außerbilanzielle Gesamtsumme der Wertpapierfirma beträgt weniger als 100 Mio. EUR;" (AUM threshold lit. a is cut off at "unter 1,2" in the fetched window).
Quote Art 15(1): "... beläuft sich die Anforderung für K-Faktoren mindestens auf die Summe aus folgenden Elementen: a) K-Faktoren für Kundenrisiken („Risk-to-Client“, RtC) ... b) ... Marktrisiken ... c) K-Faktoren für Firmenrisike[n]" (window ends mid-word).
Euro amounts: the IFR text gives formulas, not euro figures, for fixed overheads (25% of prior-year overheads) and K-factors (coefficients in Arts 15 ff., not read). The EUR 750k permanent minimum is set by Directive (EU) 2019/2034 Art 9, not read — Unverified; the document that settles it is https://eur-lex.europa.eu/legal-content/DE/TXT/HTML/?uri=CELEX:32019L2034 Art 9. Do not use any euro figure for K-factors until the Art 15(2) coefficients are read.
Consequence: required own funds = max(EUR 750k-type permanent minimum, 25% fixed overheads, K-factors); margin lending with credit risk is likely a K-factor driver, so capital planning cannot stop at the floor. **V-10: partly answered** (structure verified; the 750k number and K-coefficients still open).

## 5. Usury — § 138 BGB and BGH relative-difference test (V-05)
Question: at what rate is a consumer instalment loan sittenwidrig?
Statute URL: https://www.gesetze-im-internet.de/bgb/__138.html
Quote § 138(1): "Ein Rechtsgeschäft, das gegen die guten Sitten verstößt, ist nichtig."
Quote § 138(2): "Nichtig ist insbesondere ein Rechtsgeschäft, durch das jemand unter Ausbeutung der Zwangslage, der Unerfahrenheit, des Mangels an Urteilsvermögen oder der erheblichen Willensschwäche eines anderen sich oder einem Dritten für eine Leistung Vermögensvorteile versprechen oder gewähren lässt, die in einem auffälligen Missverhältnis zu der Leistung stehen."
Case: BGH, 13.03.1990 - XI ZR 252/89 (BGHZ 110, 336). Source: https://dejure.org/dienste/vernetzung/rechtsprechung?Text=XI%20ZR%20252/89 (dejure.org excerpt of the judgment as quoted in BGH III ZR 24/87 entry; bundesgerichtshof.de press-release URL guess .../Pressemitteilungen/DE/2004/0604.html returned 404; XI ZR 116/04 is a Rechtsberatungsgesetz case, not usury).
Quote: "Der Bundesgerichtshof bejaht ein auffälliges Mißverhältnis zwischen Leistung und Gegenleistung grundsätzlich erst dann, wenn der Vertragszins rund doppelt so hoch ist wie der Marktzins"
Quote: "Da es sich bei der Überschreitung um 100% nicht um eine starre Grenze, sondern nur um einen Richtwert handelt, ist die Anwendung des § 138 Abs. 1 BGB auch noch zu billigen, wenn die relative Zinsdifferenz zwischen 90% und 100% liegt und die von der Bank festgelegten sonstigen Kreditbedingungen die Belastung des Kreditnehmers ins Untragbare steigern"
Quote: "Übersteigt dagegen der Vertragszins den Marktzins relativ um weniger als 90%, so hat der Bundesgerichtshof ein auffälliges Mißverhältnis regelmäßig verneint"
Consequence: a margin-loan rate near double the Bundesbank market effective rate (and certainly above ~90% excess) risks nullity; price against the Bundesbank average, keep a documented buffer. Unverified: whether the rule applies unchanged to Lombard/Wertpapierkredite (the case is about Ratenkredit); check a later BGH Lombardkredit decision. **V-05: answered for consumer instalment credit; transfer to margin lending open.**

## 6. § 762 BGB — Spiel/Wette and deficits (V-16, V-21 partial)
Question: can a customer refuse a leveraged/derivative deficit as Spiel/Wette?
URL: https://www.gesetze-im-internet.de/bgb/__762.html
Quote § 762(1): "Durch Spiel oder durch Wette wird eine Verbindlichkeit nicht begründet. Das auf Grund des Spieles oder der Wette Geleistete kann nicht deshalb zurückgefordert werden, weil eine Verbindlichkeit nicht bestanden hat."
Quote § 762(2): "Diese Vorschriften gelten auch für eine Vereinbarung, durch die der verlierende Teil zum Zwecke der Erfüllung einer Spiel- oder einer Wettschuld dem gewinnenden Teil gegenüber eine Verbindlichkeit eingeht, insbesondere für ein Schuldanerkenntnis."
BGH decision: not found. Searches ("BGH § 762 BGB Differenzgeschäfte ...") returned only bundesgerichtshof.de home pages; dejure.org search URL returned an empty page. Unverified — blocked: https://dejure.org/dienste/vernetzung/rechtsprechung?Text=%C2%A7%20762%20BGB%20Differenzgesch%C3%A4ft (no result list). One check that would settle it: dejure.org "wird zitiert von" list on https://dejure.org/gesetze/BGB/762.html (fetched OK, 13,860 chars, case list not read).
Consequence: the statute alone offers the defence; whether courts apply it to exchange-traded or lender-financed margin positions is not verified, so do not rely on or ignore it. **V-16: still open** (statute quoted, no BGH holding).
§ 505d(1)-(4): no case law read in this task; whether courts apply it ex officio is not verified (V-21 partial: unchanged, no new claim). Unverified: https://www.gesetze-im-internet.de/bgb/__505d.html and one BGH/OLG decision citing it.

## Failed / blocked URLs
- https://www.gesetze-im-internet.de/kwg/__25b.html, .../kwg/__33.html, .../kwg/ — HTTP 404 (use `kredwg`).
- https://eur-lex.europa.eu/legal-content/DE/TXT/HTML/?uri=CELEX:32019R2033, ...32013R0575, https://eur-lex.europa.eu/eli/reg/2019/2033/oj/deu, https://eur-lex.europa.eu/eli/dir/2013/36/oj/eng — HTTP 202 empty (web_fetch); the first and CELEX:32013L0036 worked via web_browse.
- https://www.bundesgerichtshof.de/SharedDocs/Pressemitteilungen/DE/2004/0604.html — HTTP 404.
- https://de.wikipedia.org/wiki/Wucher_(Recht), https://www.eba.europa.eu/.../10880 — HTTP 404.
- https://dejure.org/dienste/vernetzung/rechtsprechung?Text=XI%20ZR%20126/08 — nothing found.
- https://www.gesetze-im-internet.de/bgb/__505d.html — fetch rejected (tool argument error), not read.
