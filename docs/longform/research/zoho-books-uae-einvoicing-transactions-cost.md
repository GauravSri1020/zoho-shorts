# Research: Zoho Books UAE e-invoicing - what counts as a transaction, 100 free, packs (checked 2027-01-01)

| fact | value | source | type |
|---|---|---|---|
| Revenue >= AED 50M: ASP by 30 Oct 2026, mandatory 1 Jan 2027 | yes | https://www.zoho.com/ae/books/e-invoicing/ (opened 1 Jan 2027) | official (Zoho) |
| Revenue < AED 50M: ASP by 31 Mar 2027, mandatory 1 Jul 2027 | yes | same | official (Zoho) |
| Government entities: ASP by 31 Mar 2027, mandatory 1 Oct 2027 | yes | same | official (Zoho) |
| Same dates, ASP deadline moved to 30 Oct 2026, go-live unchanged | yes | Deloitte ME + KPMG (Jul 2026) + Clyde & Co (Dec 2026) | secondary x3 |
| First 100 transactions each year free on Professional and higher plans | yes | Zoho AE page | official |
| Packs AED: 100=41, 500=185, 1,000=330, 5,000=1,500, 10,000=2,700, 50,000=11,500, 100,000=20,000; >100k contact support | yes | Zoho AE page | official |
| Purchased transactions never expire | yes | Zoho AE page | official |
| "Each eInvoice, credit note, or vendor bill fetched counts as one transaction" | yes | Zoho AE page | official |
| Setup steps: Tax IDs in eInvoicing settings; in EmaraTax select Zoho Software Trading LLC as ASP; finish setup in Books to connect to Peppol | yes | Zoho AE page | official |
| Penalties amounts are set by MoF; Zoho page gives none | yes | Zoho AE page | official |
| VAT group members: 24-month grace (1 Jan 2027 - 31 Dec 2028) for e-invoices between members | yes | EY (Feb 2026 MoF guidelines) | secondary, only one outlet -> NOT used |

Not verified -> not used: exact menu path inside Books for eInvoicing settings; whether "100 free" resets on calendar or subscription year; whether drafts/bills created manually count; VAT group grace (single source); any penalty amount.
Worked arithmetic (ours, label as example): 300 invoices + 20 credit notes a month = 3,840 transactions a year -> 3,740 paid -> buy 5,000 pack AED 1,500 (or 3 x 1,000 + 7 x 100... do NOT claim cheapest without showing math). Use only as "example, your numbers differ".
Doubts answered: "Does each Zoho Books e-invoice, credit note and fetched vendor bill count against the 100 free transactions?" and "Do purchased packs expire?"

## Script plan
Structure: comparison-verdict (decision = which pack; criteria = what counts, free 100, price each; rounds = pack vs pack; verdict by business size). Not used in the last 4 long videos. Hook: number (differs from last, question).
