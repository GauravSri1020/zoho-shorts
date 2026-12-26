# Zoho Books year-end closing checklist - fact sheet (researched 2026-12-25)

Working title: Zoho Books Year-End Closing Checklist: Lock Transactions, Reconcile, Reports (2026)
Day: Thu 31 Dec 2026. Long script NOT written in this run (later brain run). Planned structure: deadline-countdown.
All pages below were opened with WebFetch on 2026-12-25 (help pages are global/AU editions; menu names can differ slightly by edition - say so on screen).

## Doubts this video answers (from Zoho year-end KB question list + People-also-ask style)
1. How do I lock transactions in Zoho Books so nobody can change last year? (Short a)
2. What should I check in Zoho Books before I close the year? (Short b)
3. Does Zoho Books carry balances forward to the new fiscal year automatically? (opening balances)
4. What do I do with invoices that will probably never be paid? (write off)
5. Does Zoho Books move my profit to equity at year end? (Retained Earnings)
Source of questions: Zoho Books KB "Year End Accounting" index (25 questions) https://www.zoho.com/au/books/kb/year-end-accounting/ ; not yet checked against Zoho Community threads.

## Facts
| fact | value | source URL | official/secondary |
|---|---|---|---|
| Transaction locking path | Accountant (left sidebar) > Transaction Locking | https://www.zoho.com/books/help/accountant/transaction-lock.html | official |
| Lockable modules | Sales, Purchases, Banking, Accounts, plus "All Transactions" (all at once) | same | official |
| Lock steps (KB) | Click the Lock icon next to the module > select Lock date > enter a reason > click Lock | https://www.zoho.com/en-ng/books/kb/year-end-accounting/prevent-changes.html | official |
| Reason required | yes: when locking, editing a lock and unlocking | transaction-lock.html | official |
| Effect | "Once the modules are locked, their transactions cannot be modified or deleted." All-lock: "no modifications or deletions can be made across any modules" | transaction-lock.html | official |
| KB wording | cannot add, modify or delete transactions recorded prior to the date | prevent-changes.html | official |
| Lock date itself stays open | "you can still create transactions on the date that is specified as the lock date and modify them" | https://www.zoho.com/books/kb/accountant/lock-date.html | official |
| Example for 31 March close | set lock date as April 1st (so for 31 Dec close, 1 Jan - our application of Zoho's example) | lock-date.html | official |
| Buttons | Lock, Switch to Lock All Transactions, Edit, Unlock (with Unlock Partially), Disable Partial Unlock, "Restrict transaction locking with negative stock" | transaction-lock.html | official |
| Unlock | Transaction Locking > Unlock next to module/All Transactions > reason > confirm; Unlock Partially for a date range | transaction-lock.html | official |
| Partial unlock limit | not allowed if org has inventory-tracking items | transaction-lock.html | official |
| Lock blocked when | negative stock in period (if setting on); a sale in the period depends on a purchase dated after the lock date | transaction-lock.html | official |
| Related purchases | if sales are locked you cannot unlock related purchase transactions (COGS) | transaction-lock.html | official |
| Which roles can lock | NOT stated on the page | - | not verified |
| Reconcile path | Banking > select account > gear icon > Reconcile Account > Initiate Reconciliation | https://www.zoho.com/books/help/banking/reconciliation.html | official |
| Reconcile fields | Start Date, End date, Closing Balance (from bank) > Start Reconciliation | same | official |
| Reconcile goal | Closing Balance and Cleared Amount the same, difference zero; then click Reconcile (or Save and Reconcile Later); status becomes Reconciled | same | official |
| Reconcile only shows | matched, categorized and manually added transactions | same | official |
| Opening balance warning | cannot be edited once transactions have been reconciled | same | official |
| Undo | Reconcile Account page > hover period > More dropdown > Undo Reconciliation > Proceed (delete later reconciliations first if not the latest) | same | official |
| Why reconcile | helps identify banking errors, possible fraud, uncashed checks | https://www.zoho.com/au/books/kb/year-end-accounting/bank-reconciliation.html | official |
| Year-end order (Zoho guide) | reconcile, review receivables, reports, then Transaction Locking "to prevent transactions from being created, edited, or deleted" | https://www.zoho.com/books/guides/year-end-accounting.html | official (guide) |
| Outstanding customer balances | Customer Balances report | year-end-accounting guide | official (guide) |
| Aging report | AR Aging Details under Receivables (Reports) | https://www.zoho.com/au/books/kb/year-end-accounting/unpaid-invoices.html | official |
| Write off | Sales > Invoices > open invoice > Record Payment dropdown > Write Off > Reason > Write Off; recorded under bad debts account | unpaid-invoices.html | official |
| Write-off timing | guide says usually after six months past due date (Zoho's suggestion, not a rule) | year-end-accounting guide | official (guide) |
| Final reminder before write-off | invoice Reminders dropdown > Send Now | unpaid-invoices.html | official |
| Payables report | Reports > Payables > Vendor Balance Summary (what you owe each vendor: Billed Amount, Amount Paid, Closing Balance) | https://www.zoho.com/books/help/reports/payables.html | official |
| Payables aging reports | Payable Summary/Details, AP Aging NOT confirmed on opened page | - | not verified |
| P&L path | Reports > Business Overview > Profit and Loss | https://www.zoho.com/au/books/kb/year-end-accounting/income-and-expenditure.html | official |
| P&L compare | Customize report (top left) > Date Range: This Year > Compare With: Previous Year | same | official |
| Cash flow | Zoho guide: review Cashflow report to plan budget | year-end-accounting guide | official (guide) |
| Balance Sheet | guide only lists it among statements to send the accountant; no review steps; no menu path opened | guide | not verified for path |
| Opening balances / fiscal year | "The closing balance of the last day of the previous fiscal year will become the opening balance for the new fiscal year." Handled automatically | https://www.zoho.com/au/books/kb/general/closing-opening-balance.html | official |
| Invoice numbering | does not restart for new fiscal year, continues same series; change prefix on invoice to restart (Invoices > New > Settings icon next to Invoice Number > edit prefix > Save) | same | official |
| Customer balances | carry forward automatically; check Sales > Customers > customer > Statement tab, Opening Balances field | https://www.zoho.com/au/books/kb/year-end-accounting/customer-balance-carry-forward.html | official |
| Retained earnings | Zoho Books does NOT auto-move earnings to another equity account; all earnings tracked by default under Retained Earnings (an Equity account); manual move via Accountant > Manual Journals > + New Journal | https://www.zoho.com/au/books/kb/year-end-accounting/equity-acc-automatic-transfer.html | official |
| Share with accountant | invite as user (Settings > Roles under Users & Roles; Users tab > Invite Accountant) or export reports (Reports > report > date range > Export As) | https://www.zoho.com/au/books/kb/year-end-accounting/share-reports-accountant.html | official |
| Depreciation | guide: record with a Manual Journal under Accountant | year-end-accounting guide | official (guide) |

## Not verified -> not used
- Which user roles may lock/unlock (page silent).
- AP aging / Payable Summary report names and unpaid-BILLS review steps (guide covers customer receivables only). In the video: say "Zoho's guide covers invoices; for bills open the list under Purchases > Bills and use the Vendor Balance Summary report".
- Balance Sheet menu path and any "review" steps (only "send to accountant" is documented). Do not invent.
- How to change the fiscal year / first month of fiscal year (not opened).
- Any Gulf (UAE/KSA) year-end legal deadlines, VAT filing dates, audit rules: not researched; do not claim.
- Whether locking works the same on every regional edition; say "menus can differ slightly by edition".
- Prices / plan availability of Transaction Locking: not checked, do not mention.

## Real screens (assets/screens/index.yaml)
- books/invoices_list (targets: New, New dropdown; empty state) - usable only for "open Sales > Invoices" step, no useful click target for overdue review.
- books/bills_list (targets New, New dropdown) - same for Purchases > Bills.
- books/settings_home - NOT the place for Transaction Locking (it lives under Accountant). Use only for "Settings > Reminders" if mentioned.
- No screen for Accountant > Transaction Locking, Banking, Reports: say so, use whiteboard/cards; ask Gaurav for screenshots if PODCAST scenes are required (>=3 real screens needed for the long: currently only invoices_list, bills_list, settings_home exist - request: transaction_locking, bank_reconcile, reports_pl).

## Script plan (for the later long-script run)
Structure: deadline-countdown (rotate: last 4 long videos used timeline-update, comparison-verdict, mistakes-to-avoid, step-by-step-tutorial, before-after-demo, myth-vs-fact; deadline-countdown not used recently). Frame as "your last 5 days of the year": day-by-day order reconcile > receivables/bills > reports > lock on 1 Jan > check opening balances.
Hook type: number or story ("one lock date mistake leaves 31 December open"). Open loop: the lock-date off-by-one-day. Mid re-hook: "what does NOT carry over automatically": invoice numbering and Retained Earnings.
Series links: outro next -> zoho-books-wrong-invoice-fix or zoho-books-beginners-faq (both exist).
