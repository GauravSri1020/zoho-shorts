# Research: Zoho Books payment reminders (calendar long 27 Dec 2026), checked 25 Dec 2026
Doubts answered (new, see final answer for doubts_bank lines):
1. Where do I turn on automatic payment reminders in Zoho Books?
2. Why did my customer not get the payment reminder?
3. How do I stop reminders for one invoice or one customer?
4. Are Bills reminders the same as invoice reminders?
5. How do I send a reminder by hand for an overdue invoice?
(Existing doubt: "How do I automate invoices, reminders and approvals?" -> video zoho-books-automation, 21 Nov.)

| fact | value | source (all opened 25 Dec 2026) | status |
|---|---|---|---|
| Menu path | Settings (top right) > Reminders (under Reminder & Notifications) > Invoices tab or Bills tab | https://www.zoho.com/ae/books/help/settings/reminders.html ; https://www.zoho.com/books/help/settings/reminders.html | Zoho official |
| Menu path (new UI label) | Settings > Setup & Configurations > Reminders; Invoices tab for customer invoices, Bills tab for bills | https://www.zoho.com/en-fr/books/kb/reminders/rem-addnew.html ; our real screen books/payment_reminders | Zoho official + real screen |
| Two kinds on Invoices tab | Manual Reminders (Reminder For Overdue Invoices, Reminder For Sent Invoices) and Automated Reminders | UAE help page + real screen | Zoho official |
| Manual reminders default | Enabled by default for all customers | UAE help page | Zoho official |
| Manual = template, you send it | Screen text: "You can send this reminder to your customers manually, from an overdue invoice's details page" (sent but not overdue: from a sent invoice's details page) | real screen books/payment_reminders | real screen |
| Edit manual template | Click the edit icon next to "Reminder For Overdue Invoices", change content/format, optional Insert Placeholders, Save | UAE help page | Zoho official |
| Send manual reminder | Sales > Invoices > open an overdue invoice > Reminders > Send Now (UAE help). US KB wording: open the invoice > More Actions > Send Reminder. Labels differ by page/region -> say "check your own invoice menu" | UAE help page; https://www.zoho.com/books/kb/payments/invoice-reminders.html | Zoho official, wording differs |
| Automated, based on due date | Three reminders by default; each can go before or after the due date at an interval you choose | UAE help page | Zoho official |
| Suggested schedule | Reminder 1 a few days before the due date, Reminder 2 on the due date, Reminder 3 (final) after the customer misses it | UAE + US help pages | Zoho official |
| Turn one on | Slide the toggle next to a reminder under Automated Reminders (configure: name, recipients, timing), tick "Enable this reminder", click Save | UAE + US help pages | Zoho official |
| Add more | + New Reminder (Automated Reminders; name, days before/after due date, recipients) | https://www.zoho.com/en-fr/books/kb/reminders/rem-addnew.html | Zoho official |
| Up to 30 | KB FAQ: "You can enable up to 30 automatic reminders"; the help pages state no cap -> say "Zoho's FAQ says up to 30" | https://www.zoho.com/books/kb/payments/invoice-reminders.html | Zoho official (FAQ only) |
| Recipients | Invoice reminders can go to just you, the customer, or both | US help page; UAE help page | Zoho official |
| Real screen: default state | Sample org: Payment Expected and Reminder - 1 toggles are OFF; schedule text reads "Remind me 0 day(s) After due date" / "Remind me 0 day(s) After expected payment date" | real screen books/payment_reminders | real screen (sample org) |
| Expected payment date | Per invoice: open invoice > Reminder > Expected Payment Date > pick date > tick "Don't remind about payment until then" (pauses the regular customer reminders) > Save. Org-level "Payment Expected" reminder notifies users in your organization | UAE help page | Zoho official |
| Stop one invoice | Sales > Invoices > select invoice > Reminders > Stop Reminders > OK (for an invoice already paid) | UAE help page; https://www.zoho.com/books/kb/reminders/disable-rem-sp-invoice.html | Zoho official |
| Stop one customer | Sales > Customers > click customer > More icon > Stop All Reminders; "All reminders associated with the selected customer will be disabled" | https://www.zoho.com/books/kb/reminders/stop-rem.html | Zoho official |
| How to turn a customer back on | NOT stated on the opened page | stop-rem.html | gap -> say so |
| Bills tab | Separate tab: automated reminders for bills go to users in YOUR account (not to vendors/customers), on or before the due date, based on bill due date or expected payment date. Steps: Settings > Reminders > Bills tab > Automated Reminders > + New Reminder, name, Remind dropdown (you can include yourself), before/after due date, From, Enable this Reminder, Save | https://www.zoho.com/us/books/kb/reminders/auto-rem-for-bills.html ; UAE help page | Zoho official |
| Bill reminder fields | Bill reminders use Email To / Cc / Bcc; no sender/content options (KB rem-addnew) vs From + content editable (KB auto-rem-for-bills) -> pages differ, not used | two KB pages | conflict -> NOT used |
| Community symptom | Poster reports payment reminders "bounce back with: contact details are not available for this customer, even though there is an email listed for the contact" (thread has no Zoho answer on the page) | https://help.zoho.com/portal/en/community/topic/payment-reminder-no-contacts-for-the-customer | community post, cause NOT confirmed |
| Community doubt | "Is it possible to disable the automated email payment reminders for overdue invoices?" (no answer on the page) | https://help.zoho.com/portal/de/community/topic/disable-zoho-books-automated-payment-reminders | community, used only as a doubt |
| Past channel proof | Our earlier "payment reminders" video had 112 views (CHANNEL_INSIGHTS, 20 Nov) | internal | internal |

## Not verified -> NOT used
- Time of day reminders are sent; customer email requirements; whether draft invoices get reminders; whether a customer with no email gets a reminder; maximum for invoices on help pages (only the FAQ says 30); how to re-enable a customer after Stop All Reminders; any "No contacts for the customer" cause or fix (community only); any Gulf-specific difference; plan/edition limits for reminders; third-party blog claims (duedropin, svennis, dev.to); WhatsApp reminders.
- Amounts in examples (AED 4,500 invoice, SAR 12,000 invoice, dates) are labelled EXAMPLE in the video, not Zoho numbers.

## Script plan
Structure: mistakes-to-avoid. WHY: the doubt "why did my customer not get the reminder" has several separate causes in Zoho's own pages (off toggle, recipient, manual vs automated, paused/stopped, Bills tab), each with a symptom -> why -> fix on screen. Last 4 longs: step-by-step, before-after-demo, rapid-faq... (validator checked): comparison-verdict (Bigin), myth-vs-fact (WorkDrive), before-after-demo (recurring), step-by-step (ZATCA) - mistakes-to-avoid was last used 20 Dec (wrong-invoice-fix), outside the last 4.
Hook type: mistake (last long = contrarian). Open loop: the fourth mistake is the one that silences reminders without any error; closed in chapter 4. Mid re-hook ~45%: "now the part nobody tells you: the switches YOU flip".
Real screens: books/payment_reminders (3-4 PODCAST scenes: sidebar + tabs, toggle, manual row + edit pencil, Bills tab), books/invoices_list, books/customers_list (Stop Reminders / Stop All Reminders paths; no Zoho screen for those menus -> say so).
Gulf: AED / SAR examples, no GST screens.
