# Research: Zoho Books bills - record a vendor bill and pay it (evergreen long, queue) - checked 27 Dec 2026
Sources: Zoho's own help pages (opened with WebFetch 27 Dec 2026). Anything not in this table is NOT used.
Doubts: "How do I enter a vendor bill in Zoho Books?", "How do I pay a bill in parts?", "How do I import bills?", "Can I delete a bill that has a payment?" (derived from what the pages leave unclear; not confirmed PAA).

| # | Fact | Value | Source | Type |
|---|---|---|---|---|
| 1 | Definition | "A Bill is a document that indicates the amount you owe your vendors for the goods or services you buy from them." | https://www.zoho.com/us/books/help/bills/ | Zoho |
| 2 | Create | Purchases > Bills (or Shift + B) > + New (top right; or C + B). Fields: Vendor Name, Bill#, Order Number, Bill Date, Due Date, Payment Terms (a term adjusts the due date) | https://www.zoho.com/us/books/help/bills/basic-functions.html | Zoho |
| 3 | Lines | add items; "+ Add another line" dropdown > "+ Add items in bulk"; Edit icon > Billable > pick a Project > Update; add open purchase orders below Item Details > Add | same | Zoho |
| 4 | Save | notes, attach files, template, then Save as Draft or Save as Open | same | Zoho |
| 5 | Journal | open bill > Display Journal (scroll down) or More > View Journal | same | Zoho |
| 6 | Record payment | open bill > Record Payment (top right). Payments Made defaults to the full amount, "you can also choose to pay a part"; Payment Date; Payment Mode; Paid Through; optional checkbox "Send a Payment Made email notification"; Save | same | Zoho |
| 7 | Import | Purchases > Bills > More icon > Import Bills > Choose File (CSV, TSV, XLS, max 1 MB; sample file) > Next > Map Fields > Next > Preview > Import | same | Zoho |
| 8 | Statuses | Draft (created, not active), Pending Approval (when transaction approval is on), Open (active), Overdue (due date crossed), Unpaid (no payment recorded), Partially Paid, Paid, Void (no longer active) | https://www.zoho.com/us/books/help/bills/manage-bills.html | Zoho |
| 9 | Filter | Purchases > Bills > "All Bills" dropdown at top; custom view for other criteria | same | Zoho |
| 10 | Clone | Bills > More > Clone, review, save | https://www.zoho.com/us/books/help/bills/other-actions.html | Zoho |
| 11 | Recurring | Bills > More > Make Recurring, review, save | same | Zoho |
| 12 | Attach | open bill > Attach icon; sources: computer, cloud (Zoho Docs, Google Drive, Dropbox, OneDrive), Documents folder; drag-drop limit 5 files, 5 MB each | same | Zoho |
| 13 | Void | More > Void > reason > Void it; delete applied credits / payments first. Reactivate: Convert to Draft + reason | same | Zoho |
| 14 | Delete | open bill > More > Delete > confirm; delete applied credits / payments first | same | Zoho |
| 15 | Bill count limit | expenses + bills combined per plan: Professional 10,000; Premium 25,000; Elite 100,000; Ultimate 100,000 (US pricing region help page) | https://www.zoho.com/us/books/help/bills/ | Zoho (say "per Zoho's US help page") |

## Not verified -> NOT used
Tax / VAT on bills, vendor credits steps, landed costs, approval workflow details (see bill-approval video), Free/Standard plan limits, what a status shows after a part payment beyond "Partially Paid", pricing.

## Screens (assets/screens/index.yaml)
books/bill_new, books/bills_list (sample India org: show no tax settings). Everything else = boards (flow2 / checklist / compare), never an invented screen.

## Related channel videos (outro next)
zoho-books-bill-approval, zoho-books-items-setup, zoho-books-create-first-invoice.
