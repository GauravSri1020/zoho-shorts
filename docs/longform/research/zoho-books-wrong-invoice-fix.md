# Research: Wrong invoice sent in Zoho Books - edit / void / delete / credit note (evergreen how-to) - checked 20 Dec 2026
Sources opened with WebFetch on 20 Dec 2026. Anything not in this table is NOT used. Screens = sample India org (no tax settings shown).

## Doubts answered (docs/longform/doubts_bank.yaml, block added_2026_12_19)
1. "I sent a wrong invoice to the customer - how do I fix it?" -> whole video (status decides: edit / void / delete / credit or debit note).
2. "Credit note for a Fatoora-pushed (shipped) invoice asks for a Sales Return first - why?" -> chapter 5, answered honestly: no official reason found; what Zoho documents about sales returns.

## Fact table
| # | Fact | Value | Source URL | Type |
|---|---|---|---|---|
| 1 | Edit invoice | Sales > Invoices > select invoice > Edit icon > make changes > Save. The page lists NO status limits | https://www.zoho.com/en-de/books/help/invoice/other-actions.html | Zoho |
| 2 | Clone | Sales > Invoices > select > three dots > Clone > adjust details on New Invoice page > Save | same | Zoho |
| 3 | Void | Sales > Invoices > select > three dots > Void > enter reason > Void it. "Once you void an invoice, it will not reflect on any of your sales transactions or reports." Page does not say when void is blocked | same | Zoho |
| 4 | Restore a voided invoice | select it > Convert to Draft > enter reason > Convert to Draft | same | Zoho |
| 5 | Void is "a better alternative to deleting an invoice permanently" | Pro tip on delete page: to keep a copy without it in reports/accounts, void it | same + https://www.zoho.com/books/help/invoice/delete-invoice.html | Zoho |
| 6 | Delete | Sales > Invoices > select > three dots > Delete > Delete it. Prerequisite: delete recorded payments first. "Once you delete an invoice, you will not be able to retrieve it again." No other blocks listed | https://www.zoho.com/books/help/invoice/delete-invoice.html | Zoho |
| 7 | Payment on invoice when deleting | "Show Payment History" option appears; select invoice > Payments Made tab > delete icon next to payment > confirm; then delete the invoice | https://www.zoho.com/sa/books/kb/invoices/no-delete-invoice.md | Zoho |
| 8 | UAE e-invoicing: pushed = locked | "Once a transaction is successfully pushed, you cannot edit any fields that affect the pushed e-invoice data." "you cannot delete a pushed transaction." Sent via Peppol: cannot be edited or deleted. Page does NOT mention voiding | https://www.zoho.com/ae/books/help/e-invoicing/ | Zoho |
| 9 | UAE correction | "To make corrections to a pushed invoice, you can create a credit note against it." Credit note follows the same send and validate workflow | same | Zoho |
| 10 | UAE statuses | Draft = Yet To Be Pushed; Pushed after sending with no errors; Failed = correct the errors and click Send Invoice again. Send Invoice is on the invoice details page, goes via Peppol | same | Zoho |
| 11 | KSA: Sent = locked | Under "Create e-invoices" warning: "you cannot edit or delete the invoice once it has been marked as Sent"; PDF values cannot be edited; invoice cannot be deleted | https://www.zoho.com/sa/books/help/e-invoicing/ | Zoho |
| 12 | KSA correction | Debit note to increase the amount, credit note to decrease it. Example: SAR 400 should have been SAR 350 -> credit note SAR 50; SAR 50 should have been SAR 500 -> debit note SAR 450 | same | Zoho |
| 13 | India: pushed to IRP | "you cannot void or delete it in Zoho Books"; fix = cancel the invoice and create a new one with a unique invoice number (India page, IRP) | https://www.zoho.com/in/books/kb/e-invoicing/void-delete-einvoiced-transactions.md | Zoho |
| 14 | Belgium Peppol FAQ pattern | create a credit note from the invoice and send via Peppol to cancel the wrong invoice; then a replacement invoice | https://www.zoho.com/books/kb/e-invoicing/belgium/correction-invoices-peppol.html | Zoho |
| 15 | Credit note from an invoice | Sales > Invoices > open invoice > More icon > Create Credit Note; New Credit Note page opens with invoice details filled in. Save as Draft / Save as Open | https://www.zoho.com/books/help/credit-note/ and https://www.zoho.com/sa/books/help/credit-note/ | Zoho |
| 16 | Sales return (Zoho INVENTORY help, not Books) | Open sales order > Create > Sales Return > enter quantities. Not possible for drop shipped or manually fulfilled orders. Stock rises only when received. On the return: More > Create Credit Note | https://www.zoho.com/ae/inventory/help/sales-returns/sales-returns-overview.html | Zoho |
| 17 | Community post (doubt 2) | User: shipped sales order, invoice pushed to Fatoora, credit note says Sales Return needed, calls it a bug. Post has no answer from Zoho | https://help.zoho.com/portal/en/community/topic/credit-note-for-shipped-invoices | User post |

## Not verified -> NOT used
- WHY Books asks for a Sales Return on a shipped / Fatoora-pushed invoice: no official Zoho Books page explains it. Video says so and gives only fact 16 + "ask Zoho support with the exact error". The "my reading" line is labelled as my reading, not Zoho's rule.
- Debit notes in the UAE: the UAE page does not mention them -> said "ask Zoho support or your accountant".
- Void rules for UAE/KSA pushed invoices (UAE page silent, KSA page silent) -> only "do not count on it".
- Whether a Sent (non e-invoiced) invoice can be edited / which fields: the Books edit page lists no limits; search snippets about "only fields not on the PDF" were NOT confirmed -> not used.
- The "I've Sent It and It's Wrong" community playbook is about ZOHO INVOICE, not Books -> not used as a Books fact.
- India optional-field edit permission for pushed transactions (India FAQ) -> true but India-only, left out for focus.
- Anything about a Void status stamp, numbering sequence effects of void/delete (Zoho Inventory / Invoice pages only) -> not used.
- Tax / VAT treatment of corrections, deadlines to issue credit notes, penalties -> not covered (video says ask your accountant).
- AED amounts: none used; only SAR amounts from Zoho's own example (fact 12).

## Screens (assets/screens/index.yaml) - 4 PODCAST scenes
p1 books/invoices_list (All Invoices view, Search); p2 books/invoice_new (Customer Name, Invoice#, Invoice Date, Save as Draft, Save and Send);
p3 books/creditnote_new (Customer Name, Credit Note#, Save as Draft, Save as Open); p4 books/invoices_list (Invoices (sidebar), All Invoices view).
Void / Delete / Clone / sales return / e-invoicing statuses = boards (flow2 / compare / headline), no invented screens.

## Related channel videos (OUTRO "next")
zoho-books-credit-notes (published): "Zoho Books Credit Note: Refund vs Apply to Invoice (5 Mistakes)".

## Script plan
Structure: mistakes-to-avoid (last 4 longs: news-impact-action, deadline-countdown, timeline-update, comparison-verdict). Why: people fix wrong invoices in the wrong order (delete instead of void, edit a locked invoice, wrong note); each mistake = symptom, why, fix.
Hook type: result-first (answer in the first 15 s; previous long was contrarian).
Title: "Sent a Wrong Invoice in Zoho Books? How to Fix It: Edit, Void, Delete or Credit Note (2026)" (88 chars, keyword in first 40).
Title options considered: (a) the above, (b) "Zoho Books: Delete or Void an Invoice? Fix a Wrong Invoice (2026)", (c) "Wrong Invoice Sent in Zoho Books? Credit Note vs Void vs Delete". Picked (a): matches the exact search phrase, promises the four tools.
Thumbnail: chip ZOHO BOOKS / WRONG / INVOICE? / FIX IT, pill "VOID? DELETE?" (adds the tools to the title).
Mid-video hook: start of chapter 3 ("the part most people hit by surprise: what if it already went through e-invoicing?"). Open loop: sales return answer at the end (closed in chapter 5).
Visual kinds (22 visual scenes): compare 3, flow2 4, headline 5, story 4, checklist 2, stat 1, celebrate2, hook2, outro + 4 PODCAST.
