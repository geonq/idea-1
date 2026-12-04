# R41 — Singapore and UAE: can a German-facing margin lender sit there?

Fetch date for every source below: 2026-11-25 (SSO shows "Current version as at 25 Nov 2026").
Scope: the platform = consumer loan, loan + own capital deposited at a broker, 5:1 leveraged position.
Method: web_fetch / web_browse only; quotes are verbatim from the fetched text. Nothing here is legal advice.

## Bottom line
- Singapore: the financing of exchange-listed securities is itself a MAS-regulated activity ("product financing"). A the platform-type lender would therefore sit under a CMS licence, not a bare moneylender licence. Verified: the activity definition. Unverified: the CMS capital and fee figures, the Moneylenders Act interest cap, and any rule on lending to non-residents.
- UAE: ADGM treats "Providing Credit" as a regulated activity. DFSA (DIFC) categories could not be read (site returned 403). Whether a free-zone firm may lend to retail clients outside the UAE is not settled by anything I read.
- No source read shows that either centre lets a licensee serve German consumers. German and EU law still apply at the borrower's end; this note does not cover them.

## 1. Singapore (MAS)

### 1a. CMS licence, SFA s. 86 and Second Schedule
- s. 86(1): "A corporation may make an application for a capital markets services licence to carry on business in one or more regulated activities."
- s. 86(3): "A capital markets services licence may only be granted if the applicant meets such minimum financial and other requirements as the Authority may prescribe". The figures are not in the Act. **No capital number is given here.**
- Second Schedule Part 1, the seven regulated activities: "(a) dealing in capital markets products; (b) advising on corporate finance; (c) fund management; (d) real estate investment trust management; (e) product financing; (f) providing credit rating services; (g) providing custodial services."
- Most relevant definition, "product financing": "means providing any credit facility, advance or loan to facilitate (directly or indirectly) — (a) the subscription of specified products listed or to be listed on an organised market; (b) the purchase of specified products listed or to be listed on an organised market".
  - It also covers "(d) where applicable, the continued holding of specified products", "whether or not the specified products are pledged as security".
  - The definition excludes "(f) any credit facility, advance or loan to — (i) a holder of a capital markets services licence to deal in capital markets products…; (ii) a holder of capital markets services licence for product financing; or (iii) a financial institution".
  - Reading (mine, not quoted): a loan to a retail client to buy listed securities falls within (a)/(b) and none of the exclusions I read removes it. The Act text does not say how the broker arrangement or a 5:1 leveraged structure would change that.
- "Providing custodial services" is defined in the same Schedule. The text I read covers "paying tax or other costs associated with the specified products" and "exercising rights, including without limitation voting rights". The opening words of the definition were not captured in my fetch window (see failures).
- URL: https://sso.agc.gov.sg/Act/SFA2001?ProvIds=pr86- and https://sso.agc.gov.sg/Act/SFA2001?ProvIds=Sc2-
- MAS overview page, quote: "A company must hold a capital markets services (CMS) licence to conduct activities regulated under the Securities and Futures Act 2001 (SFA)." URL: https://www.mas.gov.sg/regulation/capital-markets/apply-for-licensing-or-registration-of-capital-market-entities (the page itself says "Last updated on 25 Nov 2024").

### 1b. Moneylenders Act 2008 (the page is /Act/MA2008, not /MLA2008)
- s. 3: "Any person, other than an excluded moneylender, who lends a sum of money in consideration of a larger sum being repaid is presumed, until the contrary is proved, to be a moneylender."
- "Excluded moneylender" includes "(b) any person licensed, approved, registered or otherwise regulated by the Authority under any other written law, to the extent that the person is permitted or authorised to lend money". A CMS licensee is MAS-regulated, so it may fall under this exclusion. Unverified: which activities of a CMS licensee are covered.
- The same definition excludes "(ii) lends money solely to accredited investors within the meaning of section 4A of the Securities and Futures Act 2001". That exclusion does not help a retail consumer lender.
- Table of contents only, section text not read: "5 No moneylending except under licence, etc.", "7 Licensees to be companies", "30 Prohibition of unsolicited loans", "36 Maximum rate of interest and late interest", "51 Special provisions relating to non-resident principal".
  - Interest cap: **Unverified — the s. 36 text was not read.** I do not state a percentage.
  - Non-residents: s. 51 is titled "Special provisions relating to non-resident principal". That is about a non-resident lender, not a non-resident borrower, and I did not read its text.
- URL: https://sso.agc.gov.sg/Act/MA2008
- Registry of Moneylenders home page: "Through the regulating of Licensed Moneylenders, the Registry of Moneylenders cultivates a safe and professional moneylending industry in Singapore". It also says "Expect a better experience when our new website goes live on 30 November 2026." URL: https://rom.mlaw.gov.sg/

### 1c. May a Singapore entity lend to non-residents or EU consumers?
Unverified. Neither the SFA nor the Moneylenders Act text I read has a clause that permits or forbids it. Settling it needs the MAS licensing guidelines and the Moneylenders Act ss. 5 and 51, which I could not retrieve.

## 2. UAE

### 2a. ADGM (FSRA), Financial Services and Markets Regulations 2015, Schedule 1
- Chapter list read on the "Part 2 Activities" page: "Chapter 1 Dealing in Investments", "Chapter 6 Custody", "Chapter 7 Credit", "Chapter 10 Managing Assets".
- Para 48: "Entering into a Credit Facility with a person in his capacity as a Borrower or potential Borrower is a specified kind of activity." Para 48(2) also covers exercising "the Lender's rights and duties under a Credit Facility". Chapter 7 also lists para 50 "Arranging Credit".
- Para 79(1)(b), non-ADGM persons: "A Non-ADGM Person does not carry on an activity of the kind specified by paragraph 4 by … entering into a transaction as principal with a person in the Abu Dhabi Global Market, if the transaction is the result of a legitimate approach." This exclusion covers paragraph 4 (dealing as principal) and does not cover paragraph 48.
- Reading (mine): para 48 has no territorial limit on the face of the text I read. Whether an ADGM firm may lend to retail clients abroad is set by FSRA conduct rules (COBS), which I did not read.
- URLs: https://en.adgm.thomsonreuters.com/rulebook/part-2-activities , https://en.adgm.thomsonreuters.com/rulebook/48-providing-credit , https://en.adgm.thomsonreuters.com/rulebook/79-non-adgm-persons

### 2b. DFSA (DIFC)
Unverified — blocked: https://www.dfsa.ae/ (HTTP 403 via web_fetch). web_browse loaded only the navigation menu ("Authorisation Services … Overview … Getting Help"); no category text was read. Three further paths I tried returned 404 (see failures). I therefore make no statement on DFSA "Providing Credit" or "Arranging Credit" categories or retail-client rules.

### 2c. CBUAE
Unverified — blocked: https://www.centralbank.ae (HTTP 403, Cloudflare "Just a moment..."). I did not retry through web_browse, because the DFSA browse attempt had already shown that route returns only a menu on these sites.

## 3. Comparison with E-50
E-50 concluded that the Seychelles, Vanuatu, SVG and Belize licences are dealing licences and not lender permissions. Singapore is a different case, because the regime names lending in its own right. SFA Second Schedule lists "product financing" as a regulated activity, and the ADGM Regulations list "Providing Credit" (para 48). Both centres therefore have a licence category that matches the platform's lending leg, unlike the offshore dealing licences in E-50. The compensating finding is that neither source read gives a permission to serve German retail clients: the MAS capital and fee figures, the moneylender interest cap and every DFSA category are unverified. A Singapore CMS licence is a real lender-grade route, but the evidence here does not show it is open to a German-facing consumer product. It is also not a quick one: s. 86(3) hands the minimum financial requirements to MAS to prescribe. The dossier should treat both centres as "lender licence exists, German consumer access unproven", which is stronger than E-50's offshore finding and weaker than an approved route.

## Single checks that would settle the open points
- Interest cap and non-resident borrowers: read Moneylenders Act ss. 5, 36 and 51 at https://sso.agc.gov.sg/Act/MA2008 (needs a retry; the server returned 202 empty).
- CMS capital and fees: read the MAS licensing page's eligibility and fee sections (only the headline page was read).
- DFSA categories: read the DFSA Rulebook GEN module through a browser session that is not blocked.
- ADGM retail lending abroad: read FSRA COBS and the "Providing Credit" exclusions (para 49).

## Sources that failed
- Unverified — blocked: https://www.mas.gov.sg/regulation/capital-markets-services (HTTP 404)
- Unverified — blocked: https://sso.agc.gov.sg/Act/MLA2008 (HTTP 404; the correct code is MA2008)
- Unverified — blocked: https://www.mlaw.gov.sg/moneylenders (404 page; the same for /moneylenders/)
- Unverified — blocked: https://www.dfsa.ae/ (HTTP 403; web_browse returned the menu only)
- Unverified — blocked: https://www.dfsa.ae/what-we-do/authorisation (403) and /authorisation/overview (404)
- Unverified — blocked: https://www.centralbank.ae (HTTP 403)
- Unverified — blocked: https://dfsaen.thomsonreuters.com/rulebook/gen-21-financial-services , /gen-2-financial-services-activities , /gen-241-financial-services (all 404 guessed URLs)
- Unverified — blocked: https://www.mas.gov.sg/regulation/capital-markets/capital-markets-services-licence and /regulation/guidelines/guidelines-on-licensing (404)
- Unverified — blocked: https://sso.agc.gov.sg/Act/MA2008?ProvIds=pr5- and ?ProvIds=pr36- (HTTP 202 empty body on every retry; ss. 5 and 36 unread)
- Partially read: the SFA Second Schedule fetch returned HTTP 202 empty for the "providing custodial services" definition's opening words, so only its later limbs were read.
