# Research: ZATCA Phase 2 in Zoho Books - click-by-click (calendar long, 25 Dec) - pages opened 21 Dec 2026
Builds on docs/longform/research/zatca-phase2-zoho-books.md (15 Nov) and zatca-wave25-explained.md. Must NOT repeat the 15 Nov video: this is the walkthrough.
| # | Fact | Source | Type |
|---|---|---|---|
| 1 | Wave 25 = taxpayers whose VAT-subject revenue exceeded SAR 187,500 in 2022, 2023, 2024 or 2025; ZATCA notifies targeted taxpayers to connect "by no later than February 1, 2027" | https://zatca.gov.sa/en/MediaCenter/News/Pages/Wave25-E-invoicing.aspx (opened 21 Dec) | official |
| 2 | Step 1: Fatoora portal > "Onboard New Solution Unit/Device"; enter number of devices (only Zoho Books = 1); copy or export the OTP | https://www.zoho.com/sa/books/help/e-invoicing/phase-2.html (opened 21 Dec) | Zoho |
| 3 | OTP valid one hour -> enter in Zoho Books within it to "Generate CSID". The help page gives NO menu path for typing the OTP -> do not name a menu; show as a board step | same | Zoho |
| 4 | Renew: Fatoora "Renew Existing Cryptographic Stamp Identifier", then Zoho Books Settings > Taxes & Compliance > e-Invoicing > "Renew CSID" | same | Zoho |
| 5 | Push: Sales > Invoices > select invoice > "Push to Fatoora". Standard invoices pushed before sending to customer; Simplified Tax Invoices within 24 hours of sending | same | Zoho |
| 6 | Push statuses: Yet-to-be Pushed, Push Initiated, Pushed, Failed (retry after fixing the error) | same | Zoho |
| 7 | Mandatory - organisation: Organization Name; Company Address (Building Number, Street, Additional Number, District, City, State/Province); Zip/Postal Code | same | Zoho |
| 8 | Mandatory - customer: Display name; Billing Address in Arabic (Country/Region, Address, Additional Number, District, City, State); Zip Code | same | Zoho |
| 9 | Mandatory - invoice: Item Name in Arabic; Customer Name in Arabic | same | Zoho |
| 10 | Permission: Settings > Roles (Users and Roles) > New Role / Edit > e-Invoicing section > tick "Push Transactions" > Save | same | Zoho |
| 11 | Recurring invoice preferences include "Create, Push, and Send Invoices"; quotes: "Create, Push and Send" | same | Zoho |
| 12 | Clearance: standard tax invoices must be cleared by ZATCA before sharing with the buyer; simplified reported within 24 h of issue | ZATCA detailed guidelines pp.31 / 12 (see zatca-phase2-zoho-books.md rows 8-9) | official |
## Not verified -> NOT used
- Penalty amounts; "ZATCA approved software" wording; exact Zoho Books screen for typing the OTP; B2B customer national-ID rule (older table row 17 - not on the page text read today -> drop it).
- Screens are from a sample India org: show only generic Books screens (invoices_list, settings_home, integrations), never GST settings for a Saudi video.

## Script plan (script-writer, 21 Dec 2026)
- Structure: step-by-step-tutorial (not among the last 4 long: rapid-faq, mistakes-to-avoid, timeline-update, deadline-countdown). WHY: pure setup walkthrough, search intent "how to connect Zoho Books to ZATCA".
- Hook: result-first (last long hook was mistake / result-first; here the finished result "status Pushed" in the first sentence).
- Title (exact, calendar): ZATCA Phase 2 in Zoho Books: Step-by-Step Integration (OTP, CSID). Thumb: 4 STEPS / ZATCA / ZOHO BOOKS, pill OTP + CSID.
- Facts used beyond the 12 rows above: older table rows 1-3, 5, 7-12 (dates, clearance, reporting, stamp, QR 9 tags, scanned paper). Dropped: national-ID rule, "View List Of Solutions and Devices" (older row 14, outside rows 1-12), six-months notice (older row 4 says "following waves").
- Honest line: Zoho help page gives no menu path for the OTP entry (scene s07, repeated in s12b).
