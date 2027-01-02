# Research: Saudi VAT Return in Zoho Books (ZATCA) - long video Thu 7 Jan 2027, checked 2 Jan 2027
Video id: zoho-books-saudi-vat-return | Shorts: w0107a-zoho-books-mark-as-filed-zatca (cta-c), w0107b-saudi-vat-return-monthly-or-quarterly (cta-a)
Why this topic: ZATCA Wave 26 does NOT exist yet (ZATCA news page opened 2 Jan 2027, newest e-invoicing item is still Wave 25; search found no Wave 26 anywhere; ZATCA informs a new wave at least 6 months before its date). Replacement = Saudi VAT return in Zoho Books. Timely: a quarter ending 31 Dec 2026 is due by 31 Jan 2027.
All pages below were opened on 2 Jan 2027 (WebFetch / curl), not read from snippets.

## Fact table
| # | Fact | Value | Source URL | Type |
|---|---|---|---|---|
| 1 | Who files monthly | VAT-registered businesses with annual supplies of goods and services above SAR 40 million | https://zatca.gov.sa/en/MediaCenter/News/Pages/Submit-VAT-Return-for-Oct-andQ3-2026.aspx (news 20 Oct 2026) | official |
| 2 | Who files quarterly | VAT-registered businesses with annual supplies of SAR 40 million or less; Q3 2026 return due "no later than October 31, 2026" | same | official |
| 3 | Late-filing fine | minimum 5%, maximum 25% of the VAT value that had to be declared | same | official |
| 4 | How ZATCA says to file | "through the ZATCA App"; help line 19993 (24/7), @Zatca_Care, info@zatca.gov.sa, live chat | same | official |
| 5 | Due-date rule | file by the last day of the month following the month the tax period ends. Examples: Jan 1-31 -> 28 Feb; Jan 1-Mar 31 -> 30 Apr (Zoho page). Consistent with ZATCA's Q3 -> 31 Oct | https://www.zoho.com/sa/books/vat/faq/vat-filing ; https://www.zoho.com/sa/books/vat/guides/vat-returns-ksa.html | Zoho page (secondary for the rule) + ZATCA example (official) |
| 6 | Q4 2026 derived date | quarter 1 Oct-31 Dec 2026 -> due 31 Jan 2027 by rule #5 (derived, say "by the same rule") | derived from #2, #5 | derived - say so |
| 7 | Deadlines use Gregorian calendar | not Hijri | Zoho guide above | Zoho page |
| 8 | Reporting period setting | Settings > Taxes & Compliance > Taxes > VAT Settings; fields TRN (15-digit number), VAT Registered On, International Trade, Reporting Period: Monthly or customize. Help lists no quarterly preset | https://www.zoho.com/sa/books/help/vat-sa/set-up.html | Zoho help |
| 9 | Generate return | Reports > Tax Returns (under Taxes) > Generate VAT Return (top right) > Tax Return Reporting Period pop-up: Start Date, End Date > Generate | https://www.zoho.com/sa/books/help/vat-sa/vat-filing.html | Zoho help |
| 10 | Return columns | Status, VAT Returns (period), Filed On, Total Tax Payable, Total Tax Reclaimable, Balance Due | same | Zoho help |
| 11 | Return sections | VAT on Sales, VAT on Purchases, Net VAT Due | same | Zoho help |
| 12 | Cannot generate next return until the previous one is marked as filed | yes | same | Zoho help |
| 13 | Mark as Filed | open the return > Mark as Filed (top right) > File Tax Return pop-up: Date of Filing, optional "Carry Forward Reclaimable Amount", OK. "Only updates the status in Zoho Books. You must submit the VAT return to the tax authority separately." | same | Zoho help |
| 14 | Record payment | Reports > Tax Returns > dropdown next to the return > Record Payment: Paid Through, Payment Date, Amount Paid, Location > Save (vat-filing page). tax-payment page adds Reference Number + optional Description and says: file with ZATCA, mark as filed, THEN record payment/claim | https://www.zoho.com/sa/books/help/vat-sa/tax-payment.html | Zoho help |
| 15 | Record claim (negative Net VAT) | dropdown > Record Claim: Deposit To, Payment Date, Amount Reclaimed, Location. Claims only through a bank account (payments: bank or cash) | both Zoho pages | Zoho help |
| 16 | Other places to record payment | Accountant > Tax Payments > Record Payments; Banking > account > Add Transaction > Tax Payment. History: Accountant > Tax Payments > Payment History tab | tax-payment page | Zoho help |
| 17 | ZATCA audit file | Reports > VAT Audit Report > Generate ZATCA Audit File > Start/End Date > Generate; status "Generation in Progress" -> Download; XLSX file | vat-filing page | Zoho help |
| 18 | Payment method (general) | bank transfer via SADAD; extension request answered in 20 days; correction form within 20 days, differences below SAR 5,000 can go on next return | https://www.zoho.com/sa/books/vat/guides/vat-returns-ksa.html | Zoho guide (secondary, not opened on ZATCA) - optional, label as Zoho's guide |
| 19 | Context (optional board, careful) | ZATCA news 1 Jan 2027: Minister of Finance extended the fines-cancellation / exemption initiative for 6 months, 1 Jan - 30 Jun 2027 (late registration, late payment, late filing, VAT return correction fines). Conditions: registered, submit all due returns, pay full principal tax. Excludes evasion fines, VAT Law Art. 45 fines, fines already paid. If extended further it will not cover fines on returns due after 31 Dec 2026 | https://zatca.gov.sa/en/MediaCenter/News/Pages/Cancellation-of-fines-Jan-2027.aspx | official, single source (no outlet found yet) -> use only as "ZATCA announced" with date, no advice on whether the Q4 return is covered |
| 20 | Zoho Books does NOT file directly with ZATCA for VAT | the KSA help says file separately; the direct EmaraTax filing is UAE only (https://www.zoho.com/blog/books/direct-vat-filing.html). Say only "Zoho's Saudi help tells you to submit separately" | KSA help #13 | Zoho help |

## Real questions the video answers (found where)
1. Does "Mark as Filed" in Zoho Books file my VAT return with ZATCA? - Zoho KSA help page (note on Mark as Filed); search results for "Zoho Books KSA VAT return mark as filed" return only Zoho help pages (no forum thread found on 2 Jan).
2. Monthly or quarterly Saudi VAT return - which am I, and when is it due? - ZATCA news + Zoho KSA VAT FAQ "Understanding Deadlines for VAT Filing in Saudi Arabia" (https://www.zoho.com/sa/books/vat/faq/vat-filing).
3. How do I generate a VAT return in Zoho Books (Saudi Arabia)? - Zoho Academy FAQ https://www.zoho.com/books/academy/sa/taxes-and-compliance/vat-returns.html and help page.
4. Can I generate the next return / why is Generate VAT Return blocked? - Zoho help note (#12).
5. How do I record the VAT payment or a refund claim in Zoho Books? - Zoho help tax-payment page.
6. Community: a Zoho Community post asked for a cash-basis VAT return report in Saudi Arabia (https://help.zoho.com/portal/ja/community/topic/cash-basis-vat-return-report-required-in-saudi-arabia?page=46, seen in search only, not opened -> do NOT state cash/accrual facts in the video).

## Suggested outline (7-9 min, stop when answered)
0. HOOK: "Mark as Filed does not file your VAT return" (mistake hook). 25 s.
1. Ch 1 - Are you monthly or quarterly? SAR 40 million rule, due-date rule, Q3 example, Q4 -> 31 Jan 2027 (derived), fine 5-25%. Board: stat + dates + compare.
2. Ch 2 - Check the Zoho Books setup: VAT Settings (TRN, VAT Registered On, Reporting Period). Board (flow2/checklist) - no KSA screen.
3. Ch 3 - Generate the return: Reports > Tax Returns > Generate VAT Return > dates; read the 3 sections; optional audit file. Boards.
4. Ch 4 - File with ZATCA (outside Zoho, ZATCA App per ZATCA), then Mark as Filed (date, carry forward), then Record Payment / Claim. Boards. Common mistake list (mark before filing, cannot generate next, forgetting payment record).
5. OUTRO: general info disclaimer; next video. Fines-initiative board only as a dated ZATCA announcement if length allows.

## Real screens (assets/screens/index.yaml) - honest fit
None fits. books/taxes_compliance is the INDIA GST settings page (not for Gulf). books/settings_home shows the Settings gear tile grid of an India org: could be used ONLY for a generic "Settings > Taxes" moment if the tile label "Taxes" exists (target "Taxes" exists) but the KSA "VAT Settings" page is not there -> prefer no "real". All steps = whiteboard / boards (flow2, checklist, compare, stat, dates). No PODCAST scenes possible -> ask Gaurav for KSA-edition screens (Reports > Tax Returns, Generate VAT Return, Mark as Filed pop-up) later; sample data only.

## Must be shown as boards
Every Zoho Books KSA step (no screens), the 40M rule (compare), due dates (dates board), fine range (stat), the 3 return sections (checklist).

## Not verified -> not used
- Any direct ZATCA VAT-law page text for "last day of month following" (ZATCA VAT page URL 404 / not found); rule taken from Zoho's pages + ZATCA's own Q3 example. Say "Zoho's guide says" for the rule.
- Q4 2026 due date 31 Jan 2027 is derived, not stated by ZATCA -> say "by the same rule".
- Whether the Jan 2027 fines-exemption covers a Q4 2026 return (ZATCA text only says further extensions exclude fines on returns due after 31 Dec 2026; no advice given).
- ZATCA App menu steps for filing (not opened), SADAD/bank transfer (Zoho guide only, optional).
- Zoho Books KSA paid plans/prices (not needed).
- Cash vs accrual basis for the KSA VAT return (community post not opened).
- Any penalty other than the 5-25% late-filing fine; penalties for late payment.
- Grouping / special periods (custom start-end dates are allowed in Zoho, but what ZATCA accepts is not verified).

## Risks
- Zoho help pages are edition-specific; labels may change. Re-open zoho.com/sa help 5 Jan (daily brain fact-check).
- The 1 Jan 2027 fines-exemption page is one official source, dated yesterday; fine as "ZATCA announced", not as advice.
- If ZATCA announces Wave 26 before 7 Jan, keep this video but mention it in the outro only.
Date checked: 2027-01-02.
