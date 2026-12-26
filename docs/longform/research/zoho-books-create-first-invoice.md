# Research: How to Create an Invoice in Zoho Books (customer, item, invoice, send, payment) - checked 25 Dec 2026
Video id: zoho-books-create-first-invoice | Publish: Tue 29 Dec 2026 18:30 IST | Shorts: w1229a-..., w1229b-...
All pages opened with WebFetch on 25 Dec 2026. Help pages are the US edition (zoho.com/us/books/help); labels can differ by region.
The real screens in assets/screens are from a sample INDIA organisation (field is "Selling Price" there; US help page calls it "Rate").

## Script plan
- Structure: `step-by-step-tutorial` (assigned by the brain). WHY: pure evergreen setup, 5 numbered steps on real screens
  (customer > item > invoice > send > payment), test it, common errors at the end.
  ROTATION NOTE: structures-used.md lists zatca-phase2-books-steps (25 Dec) as step-by-step within the last 4 long rows, so
  `python -m longform.validate` flags the rotation check. The brain asked for this structure for 29 Dec on purpose; by publish
  date there are other videos between (27/28 Dec). Brain: add the 27/28 Dec lines to structures-used.md and the check passes.
- Hook type: mistake ("Save as Draft does not send anything") - last video hooks were number / contrarian / question / result-first.
- Title options: (1) How to Create an Invoice in Zoho Books: Customer, Item, Send, Get Paid (2026) <- chosen
  (2) Zoho Books Invoice Tutorial: First Customer, Item and Invoice (Step by Step)
  (3) Zoho Books: Save as Draft or Save and Send? Your First Invoice, Step by Step
- Thumbnail: chip ZOHO BOOKS | l1 FIRST | l2 INVOICE | l3 5 STEPS | pill DRAFT = NOT SENT.
- Not repeated: zoho-books-beginners-faq (free plan, limits, 5-step order, one thin first-invoice chapter). This video is the deep
  version of its step 3-5 only; wrong invoice fixes are in zoho-books-wrong-invoice-fix (only pointed to, not re-taught).
- Next video in OUTRO: zoho-books-automation (uploaded 21 Nov; recurring invoices + payment reminders).

## Doubts this video answers (doubts_bank-style; found = where)
1. How do I create an invoice in Zoho Books step by step? - Zoho help "Invoices" page + Google PAA style (title phrase)
2. Save as Draft or Save and Send - what is the difference? Does Draft email the customer? - Zoho help invoices page; community "#8 Your First Invoice for Real This Time"
3. Do I need to add the customer and the item first, or can I do it inside the invoice? - community post #8 (customer while building the invoice)
4. How do I record a payment against an invoice (and a part payment)? - Zoho help "Record Payment for Invoice"
5. How do I show VAT on a Zoho Books invoice (UAE)? - Zoho Books UAE VAT help (tax set on the item, auto-populates)

## Fact table
| # | Fact | Value | Source URL | Class |
|---|---|---|---|---|
| F1 | Menu path to a new invoice | Sales (left sidebar) > Invoices > "+ New" (top right) | https://www.zoho.com/us/books/help/invoice/ | official |
| F2 | New Invoice fields | Customer Name; Invoice# (default transaction series, can choose another from dropdown); Order Number (if necessary); Invoice Date and Due Date (Terms determine the due date); Terms; Salesperson and Select Price List (optional); item table with Quantity, Rate, Tax, Discount (percentage or amount) per row; Shipping Charges; Adjustment (negative sign reduces); Customer Notes; Terms and Conditions; Attach File(s) to Invoice (Upload File) | same | official |
| F3 | Invoice number setting | Settings icon to the right of the Invoice# field turns auto-generated numbers on/off. Page gives no further numbering logic. | same | official |
| F4 | Save buttons | Save as Draft or Save and Send. Draft = saved to send later; saving as draft does not send. | same | official |
| F5 | Schedule send | Dropdown next to Save and Send > Save and Send Later > date under "When would you like to send the email?" > Schedule | same | official |
| F6 | Record payment while creating | tick "I have received the payment", pick Payment Method and Deposit Account; "+ Add Split Payment" for several methods; invoice saved as Paid; needs Sales Approval disabled | same | official |
| F7 | Status Overdue / Paid | Goes Overdue if past due date; Paid when customer pays or you record the payment manually | same | official |
| F8 | Send a draft later | Sales > Invoices > open the Draft > "Mail / SMS" dropdown > choose delivery method > review template > "Send". Snail mail needs purchased credits. | https://www.zoho.com/us/books/help/invoice/other-actions.html | official |
| F9 | Mark as Sent | Sales > Invoices > select a Draft > "Mark as Sent"; this lets you record payments against the invoice | same | official |
| F10 | Statuses named | Draft, Sent, Void (page names these three; a Sent status is needed before sharing the invoice link) | same | official |
| F11 | Edit | Sales > Invoices > open the invoice > Edit icon > change > Save | same | official |
| F12 | Create a customer | Sales > Customers > "+ New"; Customer Type: Business (B2B) or Individual (B2C); enter details; choose Currency (non-default currency only on certain plans); optional billing/shipping address tabs; Save. Page lists no required fields. | https://www.zoho.com/us/books/help/contacts/ | official |
| F13 | Customer optional fields | Credit Limit, Payment Terms, Address, Contact Persons, Custom Fields, Reporting Tags | same | official |
| F14 | Import customers | Sales > Customers > More icon > Import Customers > Continue > Choose File (sample file offered) > Next > check mapping > Next > Import | same | official |
| F15 | Search customers on a transaction | "Enter at least 3 characters to view matching customers or vendors" (name, customer number or company name) | same | official |
| F16 | Create an item | Items > Items > "+ New"; enter Type, Name and other details; Save. Sales Information: Rate (appears on invoices and sales orders), Account, Description. Fields in red are mandatory. Page does not describe Goods vs Service or tax fields (the real India screen shows Goods/Service radio, Unit, Selling Price). | https://www.zoho.com/us/books/help/items/ | official |
| F17 | Import items | Items > More icon > Import Items; CSV, TSV or XLS; file size limit 1 MB | same | official |
| F18 | Record offline payment | Sales > Invoices > select invoice > "Record Payment" dropdown (top right) > Record Payment, or "Record Offline Payment"; enter Amount Received, Payment Date, Deposit To; click Record Payment. Less than full amount = partial payment. Page does not state the status after a standard partial payment. | https://www.zoho.com/us/books/help/invoice/record-payment-for-invoice.html | official |
| F19 | Online payments | Once a gateway is integrated it is the default mode in the invoice's online payments section; customers pay via Customer Portal, invoice email or shared invoice link. | same | official |
| F20 | Edit template | Settings > PDF Templates (under Customization) > Invoices in Templates pane > hover template > Edit > change > Save. "+ New" creates a template. | https://www.zoho.com/us/books/kb/invoices/inv-customize.html and https://www.zoho.com/us/books/help/settings/templates.html | official |
| F21 | Template options | General: name, paper size (A4 or Letter), orientation, margins, font, colours, background image. Header and Footer. Transaction Details (logo, org name/address). Table. Total (payment details, amount in words, tax summary). Other Details (notes, payment options, bank details, invoice QR code (Invoices only), terms and conditions, signature). "Select Color Theme" dropdown. | templates.html | official |
| F22 | Default + preview | Hover template > Gear icon > Set as Default (applies to all transactions in that module). Settings icon > Preview. A default template can also be assigned to individual customers. | templates.html | official |
| F23 | UAE: tax on item | Items > Items > + New > select the Tax applicable on the item; Zoho Books auto-populates it on future transactions for that item. Standard Rate [5%] (most UAE transactions), Zero Rate [0%], Exempt (select the tax-exempt option when creating the transaction), Out of Scope. | https://www.zoho.com/ae/books/help/vat-uae/items.html | official (UAE edition) |
| F24 | UAE: invoice tax | "When you select an item to be invoiced, the default tax rate that you have set for the item will be applied to it." "A comprehensive Tax Summary Report will be displayed at the end, which is a requirement by the FTA." Sales table headers: Customer Tax Treatment, Place of Supply, Tax Rates. | https://www.zoho.com/ae/books/help/vat-uae/vat-in-transactions.html | official (UAE edition) |
| F25 | First invoice advice (Zoho Community series post by Zoho) | Add a new customer while building the invoice; check client email, total, due date before sending; "Send a test invoice to yourself first" (shows the Pay Now button); Save as draft / Save & Send / Schedule; enable online payment options before sending or clients may have to contact you for payment instructions; set default payment terms. | https://help.zoho.com/portal/de/community/topic/post8-your-first-invoice-for-real-this-time | Zoho-authored community post (official-ish; not a help page, no date shown) |
| F26 | Customer setup advice (same series) | List both approvers and payers as contact persons under one customer profile; changing a customer's address does not update existing transactions (edit each); import via Customers > More > Import Customers. | https://help.zoho.com/portal/en/community/topic/post4-setting-up-your-clients-the-right-way | Zoho-authored community post (same caveat) |

| F27 | Where payments are listed | "Once you record payment for an invoice, it will be saved in the Payments Received tab" (on the invoice, right side) and under Sales > Payments Received; edit = Pencil icon > Save | https://www.zoho.com/us/books/help/invoice/payments-received.html | official |

## Real screens used (assets/screens/index.yaml; India sample org)
- books/customers_list: targets New, Create New Customer, Import File, "Customers (sidebar)"
- books/item_new: Name, Goods, Service, Unit, Selling Price, Save
- books/invoice_new: Customer Name, Invoice#, Invoice Date, Terms, Due Date, Save as Draft, Save and Send, Make Recurring
- books/invoices_list: New, New Invoice, Import Invoices, All Invoices view, "Invoices (sidebar)", "Payments Received (sidebar)", Sales menu
No real screen for: invoice detail page (Record Payment, Mail/SMS), PDF Templates, item Tax field. Shown as boards; said out loud.
No India GST screen used. Gulf VAT is shown as a board / spoken from the UAE help page only.

## Not verified -> not used
- Where "+ New Customer" sits inside the invoice form (only the community post says you can add a customer while building the invoice; no help-page menu path) -> said "Zoho's own first-invoice guide says" and no click shown.
- Status after a partial payment (page silent) -> said "the page does not say".
- Which exact plan allows multi-currency customers (page says "certain plans") -> not used beyond that.
- Any VAT screen of the UAE invoice form, TRN field location, place-of-supply logic -> not shown, only the help-page sentences above.
- UAE e-invoicing (Peppol / ASP) rules for invoices -> out of scope here (other videos); nothing claimed.
- Review-site claims, "easy to learn", time-saving numbers -> not used.
- Invoice numbering format (INV-000001) -> help page does not give it; not stated.
- Sales Approval setting path -> not opened; only "requires Sales Approval to be disabled".
