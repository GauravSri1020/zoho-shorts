# Research: Zoho Books bank reconciliation: add account, bank feeds vs statement import, match/categorize, reconcile - checked 2 Jan 2027
Video id: zoho-books-bank-reconciliation | Publish: Wed 6 Jan 2027 18:30 IST | Shorts: w0106a-books-bank-feeds-vs-import-statement (cta-a), w0106b-books-reconcile-bank-account (cta-b)
All pages opened with WebFetch on 2 Jan 2027. Help pages are the US edition (zoho.com/us/books/help/banking); Kuwait edition feeds page opened too. Labels can differ by region. No real banking screen exists -> nearly all boards.

## Fact table
| Fact | Value | Source URL | Type |
|---|---|---|---|
| Add account with feeds | Banking (left sidebar) > Add Bank Account or Credit Card (top right) > Connect Now > choose Bank Feeds Service Provider > accept terms > Proceed > pick bank, enter login > select account > choose start date > Continue | https://www.zoho.com/us/books/help/banking/add-accounts.html | official |
| History when connecting | "Up to the last 90 days can be fetched"; older transactions must be imported as statements | same | official |
| (conflict) | bank-feeds page sets no maximum under "Fetch Bank Feeds From" -> say "Zoho's help says up to 90 days at connect time" or skip the number | https://www.zoho.com/us/books/help/banking/bank-feeds.html | official |
| Add manually | Connect page > Add Account > Select Account Type (Bank), Account Name, Account Code, Currency, Account Number, Bank Name, Bank Identifier Code (IFSC, IBAN...), Location, Users > Save | add-accounts page | official |
| Credit card manual | same form, type Credit Card (no Account Number / BIC / Location) | same | official |
| PayPal | separate flow, 90 days default | same | official |
| Feed refresh | "fetched every 24 hours" automatically for banks without multi-factor authentication | bank-feeds page | official |
| MFA banks | refresh manually; manual refresh limited to once a day; feeds cover the previous day | same | official |
| Deactivate / credentials | account > More > Deactivate Feeds / Update Credentials | same | official |
| Gulf | Wio Bank PJSC (UAE): choose it under partner banks after Add Bank or Credit Card, feeds without a third-party provider | https://www.zoho.com/kw/books/help/banking/feeds.html | official |
| Gulf | Provider is Yodlee ("list of banks supported by Yodlee"); page gives no other Gulf-country bank lists | same | official |
| Import statement path | Banking > click the account > More icon (top right) > Import Statement | https://www.zoho.com/us/books/help/banking/add-transactions.html | official |
| Import formats | CSV, TSV, XLS, OFX, QIF, MT940, N43, CAMT.053, CAMT.054; PDF for listed banks (choose Bank Name) | same | official |
| Import wizard | Choose File > Amount Column Type (Double Column / Single Column and Amount Type / Single Column with Negative Values) > Character Encoding, File Delimiter > Next > Map Fields > Next > Preview > Import | same | official |
| Statement History | account > More > Statement History; duplicates excluded by default; Excluded / Manually Excluded filters, Restore | same | official |
| Undo | More > Undo Last Import > preview > Undo Import | same | official |
| Email statements | Banking > More next to Add Bank Account or Credit Card > View Auto-Forwarded Statements > Add to Bank | same | official |
| Banking overview card | feed icon, Amount in Bank vs Amount in Zoho Books, uncategorized count; More: Edit Account, View Transactions, Import Statement, Mark as Inactive | https://www.zoho.com/us/books/help/banking/banking-overview.html | official |
| Match (one click) | account > Uncategorized Transactions tab > Best Matches filter > Match (or Match All) | https://www.zoho.com/us/books/help/banking/match-and-categorize-transactions.html | official |
| Match (manual) | Find Other Matches > Match tab, Possible Matches > Select each > Save when amounts equal the line | same | official |
| Adjustment | + Create New Transaction in the Match tab (Apply To, Date, Account, Amount, Reference#) e.g. gateway fee | same | official |
| Categorize | fill vendor/customer + expense/deposit account > Categorize; Add Details for more fields | same | official |
| Unmatch / Uncategorize | All Transactions > select > Unmatch / Uncategorize (uncategorize deletes the created transaction) | same | official |
| Transaction rules | Banking > Transaction Rules tab > + New Rule; Mark Transaction As Recognized or Categorized | https://www.zoho.com/us/books/help/banking/transaction-rules.html | official |
| Reconcile | account > More > Reconcile Account > Initiate Reconciliation > Start Date, End Date, Closing Balance > Start Reconciliation > select transactions (+Add Transaction) > difference zero > Reconcile, or Save and Reconcile Later | https://www.zoho.com/us/books/help/banking/reconciliation.html | official |
| Result | status "Reconciled" | same | official |
| Rules | opening balance can't be edited once transactions are reconciled; only matched, categorized, manually added transactions appear in the reconciliation window | same | official |
| Undo / delete | More > Reconcile Account > hover period > More dropdown > Undo Reconciliation (or Delete icon) > Proceed; if not latest, delete later reconciliations first | same | official |

## Not verified -> not used
- Which UAE / Saudi / other Gulf banks support automatic feeds (only Wio Bank PJSC named by Zoho; Mashreq NEOBiz integration surfaced in search, its help page 404'd -> not used). Tell viewers to search their bank inside Add Bank Account or Credit Card.
- Statement import file size limit (not on the page; the 5 MB figure there is for attachments, not imports).
- Bank feeds in Saudi/Qatar etc. and plan requirements (none stated).
- Statement line status definitions beyond Uncategorized / Matched / Categorized / Manually Added / Excluded used in the match page.
- Any UAE VAT / accounting claims on reconciliation (not researched).

## Real questions the video answers (where found)
1. "Bank feeds vs import statement in Zoho Books - which one?" (Zoho Community thread "Direct Feed (Bank)"; Zoho help structure)
2. "How do I add a bank account in Zoho Books?" (Zoho help Adding Accounts; KB "find if my bank supports automatic feeds")
3. "Zoho Books bank feed not updating / how often" (help page 24-hour rule, MFA)
4. "Match vs categorize - what is the difference?" (match-and-categorize help)
5. "How do I reconcile a bank account in Zoho Books / difference not zero" (reconciliation help)
6. "Can I undo a reconciliation?" (reconciliation help)
PAA boxes could not be read; questions come from Zoho's own help/KB/Community titles.

## Suggested chapters (7-9 min)
0. Hook: "Your books say one balance, your bank another. Here is how to make them agree."
1. Add the account: feeds path vs Add Account manually (form fields) - check your bank in the list (Gulf caveat)
2. Feeds vs statement import: 24 h refresh, MFA manual refresh once a day, Import Statement wizard, undo import
3. Match: Best Matches, Find Other Matches, adjustment for fees
4. Categorize: vendor/customer + account, Add Details; transaction rules teaser; unmatch
5. Reconcile: Initiate Reconciliation, dates, Closing Balance, difference zero, Reconcile; undo. Outro.
Stop there; leave bank-feed troubleshooting for another video.

## Real screens (assets/screens/index.yaml)
- NONE shows Banking. books/invoices_list (viewed 2 Jan) has a "Banking" sidebar item but no click target for it -> do not click it. Could be used as a still to show "Banking is in the left sidebar" without a click target only if the composer allows a cursor-less screen; otherwise board.
- books/documents_inbox has a "Bank Statements" inbox (target "Bank Statements") but that is the Documents inbox, not Banking import: do NOT use for the import step (different feature).
## Must be boards
Everything: connect flow, manual account form, Import Statement wizard, Uncategorized Transactions tab, match / categorize panes, reconcile window.

Date checked: 2 Jan 2027.

## Script plan
- Structure: mistakes-to-avoid (last 4 longs: comparison-verdict, rapid-faq, step-by-step-tutorial/myth-vs-fact...; validator OK). Hook type: mistake. Why: reconciliation fails at known points, so six mistakes that keep the difference above zero map onto the add / feeds / import / match / adjust / reconcile flow.
- Mistakes: 1 bank not in feeds list (search; Wio named by Zoho only), 2 feed "broken" = 24 h / MFA once a day, 3 import wizard (Amount Column Type, Preview, Undo Last Import), 4 categorize a line already in Books (my reading, flagged), 5 fee / short payment (Create New Transaction; AED example is mine), 6 wrong dates / closing balance / lines missing from window; opening balance locks after reconcile. Undo + checklist at the end.
- Doubts answered: questions 1-6 above. Real screens: 3 PODCAST stand-ins (invoices_list, bills_list = Banking in sidebar, no click; settings_home = "Workflow Rules is not Transaction Rules"), each said on screen to be a stand-in.
- Own advice flagged in script: check closing balance/dates, Match before Categorize, categorize-twice reading, "look for a missing line first".
- Next video: Zoho Books Year-End Closing Checklist (uploaded).
