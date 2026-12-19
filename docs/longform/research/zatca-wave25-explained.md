# Research: ZATCA Wave 25 Explained (calendar long, 23 Dec 2026), verified 19 Dec 2026
Rule: official source OR 2 independent reputable outlets. "not verified -> not used".
Opened today: ZATCA news page for Wave 25 (zatca.gov.sa, WebFetch OK on 19 Dec), ZATCA Phase 2 landing page, ZATCA Violations & Fines page (Phase 1), Zoho Books KSA help page. EY + KPMG alerts seen in search (opened 12 Dec).

| # | Fact | Value | Source | Type |
|---|---|---|---|---|
| 1 | Announcement | 24 July 2026, Twenty-Fifth Wave of Phase Two (Integration Phase) | https://zatca.gov.sa/en/MediaCenter/News/Pages/Wave25-E-invoicing.aspx | official |
| 2 | Who | taxpayers whose VAT-subject revenues exceeded SAR 187,500 | same | official |
| 3 | Which years | in any of 2022, 2023, 2024 or 2025 | same | official |
| 4 | 2025 new | first wave to include calendar year 2025 revenue (EY) | https://www.ey.com/en_gl/technical/tax-alerts/saudi-arabia-announces-25th-wave-of-phase-2-e-invoicing-integration | secondary + KPMG https://kpmg.com/us/en/taxnewsflash/news/2026/07/saudi-arabia-e-invoicing-mandatory-for-taxpayers-with-revenue-above-sar-187500.html (2 outlets) |
| 5 | Deadline | integrate with the Fatoora Platform "no later than February 1, 2027" | ZATCA page (#1) | official |
| 6 | Notification | ZATCA will notify all targeted taxpayers directly; the page does not say the channel or the date | ZATCA page | official |
| 7 | Notice period | ZATCA informs each following wave at least six months before its Integration Date | ZATCA page | official |
| 8 | What Phase 2 adds | integration with Fatoora, e-invoices in a specific format, additional invoice fields | ZATCA page | official |
| 9 | Phase 1 / Phase 2 dates | Phase 1 (Generation) 4 Dec 2021; Phase 2 (Integration) in gradual waves from 1 Jan 2023 | ZATCA page + https://zatca.gov.sa/en/E-Invoicing/PreparingYourBusiness/Phase2/Pages/How-to-prepare.aspx | official |
| 10 | Wave 24 | taxable turnover above SAR 375,000 in 2022, 2023 or 2024; comply no later than 30 June 2026 -> Wave 25 threshold is half | EY https://www.ey.com/en_gl/technical/tax-alerts/saudi-arabia-announces-24th-wave-of-phase-2-e-invoicing-integration + KPMG https://kpmg.com/us/en/taxnewsflash/2025/10/saudi-arabia-mandatory-e-invoicing-24th-group-taxpayers.html | 2 outlets |
| 11 | Wave 26 | search 19 Dec 2026 (EY, KPMG, ZATCA results) shows NO Wave 26 announcement; newest is Wave 25. Say only "as of 19 Dec I found none; re-check before render" | searches | negative, hedged |
| 12 | Clearance / reporting | standard tax invoices cleared by ZATCA before sharing with buyer; simplified invoices reported within 24 hours | ZATCA e-invoicing Detailed Guidelines v2 p.31 / p.12 https://zatca.gov.sa/en/e-invoicing/introduction/guidelines/documents/e-invoicing_detailed__guideline.pdf (read 15 Nov, see zatca-phase2-zoho-books.md #8-9) | official |
| 13 | Scanned paper | a paper invoice converted by scanning/copying is NOT an e-invoice | Guidelines p.8 | official |
| 14 | CSID | cryptographic stamp identifier links the solution unit; stamp proves origin + integrity | Guidelines p.10 | official |
| 15 | Phase 1 fines (context only) | SAR 5,000 not issuing e-invoices; SAR 10,000 deleting or amending e-invoices after issue; first-time warning for no QR / no buyer VAT number / not reporting a malfunction; fines depend on violation type and repetition | https://zatca.gov.sa/en/MediaCenter/News/Pages/E-invoicing-Violations-Fines.aspx (Phase 1 page, 2021) | official, PHASE 1 only |
| 16 | Fatoora onboarding in Zoho Books | Fatoora portal > Onboard New Solution Unit/Device > number of devices (Zoho Books only: 1) > OTP valid one hour > enter OTP in Zoho Books to generate CSID > Fatoora "View List Of Solutions and Devices" to confirm | https://www.zoho.com/sa/books/help/e-invoicing/phase-2.html (opened 19 Dec) | Zoho help |
| 17 | Renew CSID | Zoho Books Settings > Taxes & Compliance > e-Invoicing > Renew CSID; Fatoora "Renew Existing Cryptographic Stamp Identifier" | same | Zoho help |
| 18 | Permission | Settings > Roles > e-Invoicing section > Push Transactions | same | Zoho help |

## Doubts answered (docs/longform/doubts_bank.yaml, added_2026_12_12 block)
- "Who must integrate with Fatoora by 1 February 2027 and how will I be notified?" (status open -> this video, id zatca-wave25-explained). Related short doubt: "Does SAR 187,500 include me?" (flow-20261221-zatca-wave25).

## Not verified -> NOT used (dropped)
- Phase 2 non-integration penalty amounts (SAR 5,000-50,000 per blogs / one search summary; ZATCA Phase 2 page not read; Violations page opened is Phase 1 only) -> script says honestly that the Wave 25 notice states no penalty and shows Phase 1 official fines as context only.
- Decision No. 1448-99-238 (EY only, single source).
- "Penalties applied since 1 July 2026 for Wave 24" (one source, unverified).
- Exact day / channel of ZATCA notices; whether non-notified taxpayers are exempt (not stated).
- Revenue measured how (net of VAT? tax year definition): ZATCA says "revenues subject to VAT"; nothing further -> not used.
- Zoho Books KSA screen paths for first-time OTP entry (help page gives none); no KSA screens in assets/screens/index.yaml -> board kinds only, no PODCAST.
- Fatoora portal URL / login steps on ZATCA's own site (How-to-prepare page is a PDF link, not readable) -> onboarding steps attributed to Zoho's help page only.
- "Approved by ZATCA" wording for any software.

## Script plan
Structure: deadline-countdown (last used 5 Dec long, 6 long videos ago; not in last 4). Why: a dated compliance deadline; viewer asks who / by when / what if I miss it. Hook type: number (1 Feb 2027 + SAR 187,500); last long was news.
Packaging: titles considered: (1) ZATCA Wave 25 Explained: Who Must Integrate by 1 February 2027 (chosen, given), (2) ZATCA Wave 25 Deadline: Are You In? SAR 187,500 Check, (3) Saudi E-Invoicing 1 February 2027: Wave 25 Rules. Thumb: "ZATCA WAVE 25 / ARE YOU IN?" pill "1 FEB 2027".
Links to: long 25 Dec = ZATCA Phase 2 in Zoho Books step by step.
