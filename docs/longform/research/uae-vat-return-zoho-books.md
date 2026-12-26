# Research: UAE VAT return in Zoho Books (calendar long 30 Dec 2026), checked 25 Dec 2026
Working title: UAE VAT Return in Zoho Books: How to File VAT 201 Step by Step (2026)
Doubts answered (real People-also-ask style, from Zoho UAE FAQ + a Zoho Community thread on a stuck VAT filing):
1. When is the UAE VAT return due (28 days) and quarterly or monthly?
2. Can Zoho Books file the VAT return directly with EmaraTax, and which plan has it?
3. What do I do if the numbers differ from EmaraTax (under / over AED 10,000)?
4. Can I undo Lock Filing? (No, per Zoho help.)
5. How do I record the VAT payment after filing?

| fact | value | source | status |
|---|---|---|---|
| Return deadline | "usually within 28 days of the end of the tax period" | https://u.ae/en/information-and-services/finance-and-investment/taxation/vat/filing-a-tax-return-for-vat (opened 25 Dec) | official UAE government portal |
| Deadline (Zoho wording) | "within 28 days from the end of the tax period"; example Oct-Dec 2017 quarter due 28 Jan 2018 | https://www.zoho.com/ae/books/vat/faq/general/vat-returns-filing.html | Zoho official |
| Zoho guide: due on the 28th of the month after the period ends | Q1 (Jan-Mar) due 28 April, Q4 due 28 January (Stagger 3 example) | https://www.zoho.com/ae/books/vat/guides/vat-return.html | Zoho official |
| Filing channel | electronically via the FTA portal EmaraTax | u.ae page above | official |
| Period length | quarterly if annual turnover below AED 150 million, monthly at AED 150 million or more; FTA may assign a different period | u.ae page above | official. Tell viewer: your EmaraTax account shows your assigned period |
| Form name | VAT201; sections: taxpayer details, sales (output), purchases (input), net VAT due (Box 14 = Box 12 minus Box 13), declaration | https://www.zoho.com/ae/books/vat/guides/vat-return.html | Zoho official (u.ae page does not name the form) |
| Penalties pointer | Late filing makes the taxpayer liable to fines under Cabinet Resolution No. 40 of 2017 on administrative penalties. No amounts on the u.ae page | u.ae page above | official; NO amounts used |
| Zoho Books edition | "United Arab Emirates (English)" edition, VAT set up at org creation: business location UAE + emirate, designated-zone option, TRN; location cannot be changed after entry | https://www.zoho.com/ae/books/help/vat-uae/index.html | Zoho official |
| Which plan has VAT filing | UAE pricing page: Free = no VAT features listed; Standard lists "Track VAT, direct VAT filing (New), VAT returns and audit reports". Help page does NOT say which plans include it | https://www.zoho.com/ae/books/pricing/ (opened 25 Dec) | Zoho official; say "Zoho's pricing page lists it under Standard" |
| Plan prices (AED/org/month, billed annually) | Standard 60, Professional 90, Premium 120, Elite 280, Ultimate 660; monthly billing 69 / 129 / 159 / 349 / 799; excl. local taxes; 14-day free trial | same, 25 Dec 2026 | Zoho official, optional in long only |
| Connect to EmaraTax | Settings > Taxes (under Taxes & Compliance) > EmaraTax pane > Connect; tick "I agree to connect Zoho Books to EmaraTax" > Connect; log in with FTA credentials | https://www.zoho.com/ae/books/help/vat-uae/vat-return-filing.html and FAQ https://www.zoho.com/ae/books/vat/faq/vat-returns/index.html | Zoho official |
| Connection lifetime | help page: connection stays active for ONE hour; reconnect via EmaraTax page (Reconnect) or VAT > VAT Returns (Connect); fetched data stays. (A search summary said "until you reconnect" - conflicting; help page opened directly is used) | help page | Zoho official; in video say "Zoho help says one hour" |
| Fetch | fetches VAT Returns and Voluntary Disclosures recorded on EmaraTax; fetched returns appear in VAT > VAT Returns > To-be Filed | help page | Zoho official |
| Mismatch rule | under AED 10,000 on a previous return: include in next return (toggle "Include previous period's unfiled transactions" > OK); over AED 10,000: Voluntary Disclosure | help page + FAQ | Zoho official |
| Investigate mismatch | click Verify next to the VAT box, slide "Show values recorded in EmaraTax portal" | help page | Zoho official |
| Adjustments | only in Box 7: click Adjust under Tax Amount; fields Date, Reference#, Amount (minus sign for negative), Account, Reason; click Adjust | help page | Zoho official |
| Lock Filing | VAT > VAT Returns > To-be Filed > Lock Filing > Lock; any user with filing permission; freezes transactions; "Once you lock a VAT return, you won't be able to unlock it"; if mismatches remain Zoho Books values override EmaraTax values | help page | Zoho official |
| Submit | return must be Locked; Submit to EmaraTax (top right) > tick agreement > Submit; Voluntary Disclosure needs a reason; Zoho-generated returns marked Filed, fetched-then-submitted marked Submitted | help page | Zoho official |
| Record payment | after filing: VAT > VAT Returns > All Filings > More icon > Record Payment; fields Paid Through, Amount Paid, Payment Date, Reference Number, Description > Save | help page + FAQ | Zoho official |
| Export backup | Export dropdown > PDF > Export (backup before submitting) | help page | Zoho official |
| Resync | To-be Filed > select return > Re-sync Now (Sync with EmaraTax) | help page | Zoho official |
| Paying FTA | FAQ lists eServices (card, 0.68% fee, FAB Magnati), bank transfer (GIBAN beneficiary), eDebit | https://www.zoho.com/ae/books/vat/faq/vat-returns/index.html | Zoho FAQ, secondary for FTA fees; skip fee in Shorts |

## Not verified -> NOT used
- tax.gov.ae page "Filing VAT Returns and Making Payments" timed out twice on fetch; the 28-day rule is confirmed on u.ae and Zoho instead.
- Any late-filing / late-payment penalty AMOUNT or percent (third-party guides quote 14% from April 2026 and AED figures: not confirmed on an official page).
- Weekend / holiday due date shift (only a Zoho 2018 example; not confirmed by FTA).
- Zero-return rule, refund timing, Box numbering of the FTA form beyond Zoho's guide.
- "Mark as Filed" offline option (a search summary mentioned it; the opened help page has no such button).
- Real Zoho UAE screens: none in assets/screens (index.yaml is an India GST org). Use whiteboard cards only; do NOT use books/taxes_compliance.

## Script plan (for the later long run)
Structure rapid-faq (brief asked; last used 22 Dec by zoho-crm-whatsapp-automation, so check the 4-long rotation rule in structures-used.md before writing; fallback step-by-step-tutorial). Hook idea: result-first or question, differ from "contrarian" (26 Dec). Order: due date -> which Zoho plan -> connect -> mismatch -> adjust -> lock (cannot undo) -> submit -> pay; hard one last = mismatch over AED 10,000 / Voluntary Disclosure. Honest line: Zoho help gives menu paths but no UAE screenshots here, so boards only. CTA at payoff; OUTRO next video: uae-einvoicing-faq or uae-einvoicing-penalties (real).
