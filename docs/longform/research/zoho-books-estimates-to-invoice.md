# Research: Zoho Books Quotes (formerly Estimates): create, send, accept, convert to invoice - checked 2 Jan 2027
Video id: zoho-books-estimates-to-invoice | Publish: Tue 5 Jan 2027 18:30 IST | Shorts: w0105a-books-estimates-now-quotes (cta-b), w0105b-books-convert-quote-to-invoice (cta-c)
All pages opened with WebFetch on 2 Jan 2027. Help pages are the US edition (zoho.com/us/books/help); the India page says the same. The UAE help URL returned 404; the UAE KB page (zoho.com/ae/books/kb/invoices/estimate-invoice-convert.html) lists the topic as "Quotes". Labels can differ by region.

## Key finding (changes the title)
Zoho renamed the **Estimates** module to **Quotes** ("The Estimates module has been renamed to Quotes"). People still search "estimate", so the title carries both words. Do NOT say "Sales > Estimates" anywhere.

## Fact table
| Fact | Value | Source URL | Type |
|---|---|---|---|
| Module name | Estimates renamed to Quotes; path Sales > Quotes | https://www.zoho.com/us/books/help/estimate/ | official |
| Same rename on India help | "Quotes (Formerly Estimates)" | https://www.zoho.com/in/books/help/estimate/ | official |
| Create | Sales > Quotes > + New (top right) | https://www.zoho.com/us/books/help/estimate/ | official |
| New Quote fields | Customer Name, Quote# (auto-populated, Settings icon for custom number), Reference#, Quote Date, Expiry Date; optional Salesperson, Project Name, Select Price List | same | official |
| Items | Item Table; "+ New Row" dropdown/More icon inserts headers or subtotals (subtotal rows: Global, Canada, US editions only) | same | official |
| Other fields | Shipping Charges, Adjustment (negative sign decreases), Customer Notes, Terms and Conditions | same | official |
| Save buttons | Save as Draft / Save and Send | same | official |
| Retainer option | "Create a retainer invoice for this quote automatically" (needs payment gateway) | same | official |
| Expiry Date | last day the quote is valid; customer must accept or reject on or before it | same | official |
| Send by email | Open draft > Details page > Send Quote > (optional Attach Quote PDF) > Send | same | official |
| Sent outside Zoho | Open quote > More icon > Mark as Sent | same | official |
| Drafts in reports | Drafts are excluded from reports until sent or marked as sent | same | official |
| Customer accepts online | via Customer Portal (must be set up first); accept / reject there | same | official |
| Portal: customer side | Customer opens "Quotes" in the left sidebar, selects the quote, clicks Accept or Decline (can negotiate via comments) | https://www.zoho.com/us/books/help/customer-portal/ | official |
| Portal: your side | Sales > Customers > customer (needs email) > "Invite to Portal" (or More > Configure Customer Portal); customer clicks Accept Invitation, sets password; Reinvite in Overview tab | same | official |
| Mark as Accepted | Open quote > More > Mark as Accepted (customer accepted elsewhere) | estimate page | official |
| Mark as Declined | Open quote > More > Mark as Declined (page text is self-contradictory about "approved by the customer") | estimate page | official |
| Public link option | Settings > Module Settings > Sales > Quotes > General: "Allow customers to accept or decline the quotes via a public link" (off by default) | https://www.zoho.com/us/books/help/quote/preferences.html | official |
| Accepted quotes editing | "Allow editing of accepted quotes" (off by default) | same | official |
| Auto-convert setting | "Automate accepted quotes to invoices conversion": Don't convert / Convert accepted quotes to draft invoices / Convert accepted quotes to invoices and email it to the customer | same | official |
| Convert to invoice | Sales > Quotes > open quote > Convert > Convert to Invoice > New Invoice page: check Customer Name, Invoice#, Invoice Date > Save as Draft or Save and Send | https://www.zoho.com/us/books/help/quote/convert-to-inv.html | official |
| When to convert | after the customer accepts, or after you mark it accepted and work is complete | same | official |
| Status after | quote marked "Invoiced" once the invoice is saved as draft or sent | same | official |
| Progress invoice | if enabled, popup offers "Invoice the entire amount" | same | official |
| Fields kept on conversion | Customer Notes, Terms and Conditions, billing + shipping address | preferences page | official |
| Change customer after converting | delete the invoice, edit the quote, convert again | convert page | official |
| Clone | quote > More > Clone > New Quote page > Save / Save and Send | https://www.zoho.com/us/books/help/quote/other-actions.html | official |
| Delete | not possible if the quote has an invoice or retainer invoice | same | official |
| PDF | quote > PDF/Print at top | same | official |
| Share-link expiry | default 90 days from generation, Link Expiration Date can be set (this is the link, not the quote's Expiry Date) | same | official |
| Quote import | CSV, TSV, XLS up to 10 MB | estimate page | official |
| API | cannot convert a quote via API, but create-invoice API accepts estimate_id | https://www.zoho.com/books/kb/quotes/convert-quote-to-invoice-using-api.html (seen in search result only) | secondary, NOT used |

## Not verified -> not used
- What happens when the Expiry Date passes (an "Expired" status): NO official page says it. Say only "the customer must accept on or before that date".
- A complete list of quote statuses (pages mention Draft, Sent, Accepted, Declined, Invoiced only).
- Which plans include Quotes / customer portal (page lists Free..Ultimate without detail). Do not claim a plan.
- Whether the Mark as Declined rule ("only when no further changes possible") is meant literally; show the button, skip the rule.
- UAE-edition labels (UAE help URLs 404). Say "menu labels can differ by region".
- Anything about VAT on quotes (not researched).

## Real questions the video answers (where found)
1. "Where is Estimates in Zoho Books / it says Quotes" (Zoho help banner "Quotes (Formerly Estimates)"; search term "zoho books estimate" still used) 
2. "How do I convert an estimate into an invoice?" (Zoho KB title "How do I convert an estimate into an invoice?" zoho.com/books/kb/invoices/estimate-invoice-convert.html; Zoho Community "Converting Quotes to Invoices" series)
3. "Can I convert an accepted estimate automatically?" (Zoho Community "Function #1: Convert an accepted Estimate to Sales Order automatically"; the preference above answers it natively)
4. "How does the customer accept or decline a quote?" (Customer Portal help page)
5. "What does the expiry date do?" (estimate help page; answer stays narrow)
6. "Can I change the customer after converting?" (convert help page)
PAA boxes could not be read (search API returns no PAA); these come from Zoho's own KB/Community titles.

## Suggested chapters (7-9 min, stop when the doubt is answered)
0. Hook: "Estimates is now called Quotes - here is the full path from quote to invoice" (board, 20 s)
1. Quote vs invoice, 30 s (compare board: quote = offer, expiry date, not a bill; invoice = request for payment). Keep to what Zoho says.
2. Create a quote: Sales > Quotes > + New, customer, Quote Date, Expiry Date, items, notes (board/form checklist)
3. Send it: Save and Send vs Save as Draft (draft not in reports), Send Quote, Mark as Sent
4. Accept / decline: portal (invite to portal), public link setting, Mark as Accepted / Declined
5. Convert to invoice: Convert > Convert to Invoice, check fields, status Invoiced; auto-convert setting; changing customer
6. Mistakes: wrong customer, clone a quote, cannot delete once invoiced. Outro.

## Real screens (assets/screens/index.yaml) - only these are honest
- books/invoices_list, target "Sales menu": sidebar shows Sales expanded with Customers, Quotes, Sales Orders, Invoices (viewed 2 Jan). Honest for "Sales > Quotes" location ONLY (cursor on the Sales menu). Do not click "New Invoice" on it for a quote step.
- books/invoices_list, "Invoices (sidebar)": for the end, "now you land in Invoices".
- books/customers_list, "Customers (sidebar)" / "New": for the portal-invite step only as location (the invite button is on the customer page, not shown).
- books/invoice_new: honest for the converted invoice page (Customer Name, Invoice#, Invoice Date, Save as Draft, Save and Send) - the convert step opens this same New Invoice form. Use it after the convert board.
- books/settings_home: location of Settings gear only; the Quotes module settings page is NOT in the index -> board.
## Must be boards
The New Quote form, quote Details page (Send Quote, More menu, Convert button), customer portal, Quotes preferences page, status chips.

Date checked: 2 Jan 2027.

## Script plan
- Structure: myth-vs-fact (last 4 longs: comparison-verdict, timeline-update, deadline-countdown, rapid-faq; the name change "Estimates is now Quotes" and the quote-vs-invoice confusion are natural myths). Hook type: news (the rename), differs from the last video (question).
- Myths: 1 no estimates (renamed Quotes); 2 quote = invoice; 3 Save and Send is the only way to send; 4 customer must reply by email (portal / public link / Mark as Accepted); 5 conversion starts from zero + 6 conversion is always manual (auto-convert setting); hard question: wrong customer after converting (delete invoice, edit quote, convert again).
- Doubts answered: rows 1-6 of "Real questions" above. Title = "Zoho Books Quotes (Estimates): Create, Send, Get Accepted, Convert to Invoice (2027)".
- Real screens: invoices_list (Sales menu), customers_list, invoice_new; quote form / details / portal / settings are boards. Next video: "How to Create an Invoice in Zoho Books ..." (zoho-books-create-first-invoice).
