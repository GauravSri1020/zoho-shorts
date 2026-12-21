# Research: Zoho Books recurring invoices not sent automatically (daily-lane evergreen, 21 Dec 2026)
| # | Fact | Source | Type |
|---|---|---|---|
| 1 | A contact person is NOT mandatory ("It is not mandatory to associate a contact person with each customer"). The customer needs at least one email address, and that same email must be selected under Email Communications in the recurring profile | https://www.zoho.com/en-sg/books/kb/general/contact-person-details-missing.html (opened 21 Dec) | Zoho |
| 2 | Fix path: Sales > Recurring Invoices > the profile > Edit icon > scroll to Email Communications > pick the address > Save | same | Zoho |
| 3 | Auto-sending applies only to FUTURE child invoices, and only if the profile preference is "Create, Push, and Send Invoices" / "Create, Charge, Push, and Send Invoices" (KSA/e-invoicing orgs). Past child invoices: edit the invoice, update Email Communications, send manually | same | Zoho |
| 4 | Preferences (US help): "Create Invoices as Drafts" (you send manually; optional email when drafts are generated), "Create and Send Invoices" (sent automatically), "Create, Charge and Send Invoices" (needs saved card). Org default: Settings > Sales > Recurring Invoices, or Recurring Invoices > More > Preferences; a choice made inside a profile applies to that profile only | https://www.zoho.com/us/books/help/recurring-invoice/preferences.html | Zoho |
| 5 | Charge option, on success: "Do nothing" or "Send a thank you note along with the invoice"; on failure: send failure notification / and retry / retry without notification; up to three retries; "After all retries, suspend the recurring invoice" | same | Zoho |
| 6 | Edits to a profile apply to upcoming invoices only; Delete does not delete generated child invoices; Stop / Resume are bulk actions under Sales > Recurring Invoices | https://www.zoho.com/us/books/help/recurring-invoice/other-actions.html | Zoho |
| 7 | Real screen: books/recurring_invoices (list empty state, + New, sidebar Recurring Invoices) | assets/screens/index.yaml | repo |
## Not verified -> NOT used
- Why "Next Invoice Date passed although Active" happens (only a Community thread); the "Unable to send invoice" template-placeholder cause (Community only); the 2021 "charged but not emailed" report. Say in the video: "if all this is right and it still fails, contact Zoho support".
- Labels differ by edition (US "Create and Send Invoices" vs "Create, Push, and Send" on e-invoicing orgs) - say so.

## Script plan
Structure: before-after-demo (last used 12 Dec; not in the last 4 long videos) - the painful before (created, never emailed) -> two fixes -> the catch (only future child invoices) -> honest limits. Hook: question. Doubt answered: "why are my recurring invoices created but not emailed in Zoho Books?"
Packaging: title keyword first; thumb NOT / SENDING? / 2 FIXES.
