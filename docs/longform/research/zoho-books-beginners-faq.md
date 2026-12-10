# Zoho Books for beginners 2026 - fact sheet (researched 2026-12-10)

Doubts (doubts_bank.yaml, zoho_books): where to start; is it easy to learn; disadvantages; is it free (revenue limit) and do bank feeds cost extra.
All pages opened with WebFetch on 2026-12-10 unless listed under "Not verified".

## Facts
| fact | value | source URL | official/secondary | checked 2026-12-10 |
|---|---|---|---|---|
| Free plan exists, no time limit (India page) | "available indefinitely as long as revenue for the financial year does not exceed the threshold of 25 lakhs" | https://www.zoho.com/in/books/pricing/ | official (India, INR) | 2026-12-10 |
| Free plan revenue limit (US page) | under $50K revenue per financial year | https://www.zoho.com/books/pricing/ | official (US, USD) | 2026-12-10 |
| Free plan limits | 1 user + 1 accountant; 1,000 invoices and 1,000 bills/expenses per year (US page: 1,000 invoices + 1,000 expenses); 50 receipt autoscans/month; 5 scheduled reports; email support; add-ons not supported except document autoscans | https://www.zoho.com/in/books/pricing/ , https://www.zoho.com/books/pricing/ | official | 2026-12-10 |
| Free plan includes (India) | invoices, quotes, bills, expenses, journals, bank reconciliation, sales/purchase orders, inventory tracking, GST reports + filing, 50+ reports | https://www.zoho.com/in/books/pricing/ | official | 2026-12-10 |
| What happens when revenue passes the limit | NOT stated on either pricing page | - | - | 2026-12-10 |
| India paid plans (INR/org/month, excl. tax; monthly / annual billing) | Standard 899/749 (3 users); Professional 1,799/1,499 (5); Premium 3,599/2,999 (10); Elite 5,999/4,999 (15); Ultimate 9,599/7,999 (25) | https://www.zoho.com/in/books/pricing/ | official, region India, server-rendered | 2026-12-10 |
| US paid plans (USD/org/month; monthly / annual) | Standard 20/15 (3 users); Professional 50/40 (5); Premium 70/60 (10); Elite 150/120 (10); Ultimate 275/240 (15) | https://www.zoho.com/books/pricing/ | official, region US | 2026-12-10 |
| 14-day free trial of paid plans; pay-as-you-go, no long-term commitment | stated | https://www.zoho.com/in/books/pricing/ | official | 2026-12-10 |
| Bank feeds - US page | "Connecting bank feeds" listed under Standard and above; page does not say Free includes them (Free lists only bank reconciliation) | https://www.zoho.com/books/pricing/ | official | 2026-12-10 |
| Bank feeds - India page | page does not describe bank feeds; only "Banking & reconciliation" (Standard) / "Bank reconciliation" (Free); names partner banks Standard Chartered, Kotak Mahindra, HSBC | https://www.zoho.com/in/books/pricing/ | official | 2026-12-10 |
| Bank feed providers | Yodlee (third-party); Plaid for US and Canada editions only | https://www.zoho.com/books/help/banking/feeds.html | official | 2026-12-10 |
| Org setup path (help page) | Settings (top right) > Profile (under Organization); 5 sections (Basic Details, Address Details, Contact Details, Regional Settings, Additional Settings); mandatory fields marked *; Save | https://www.zoho.com/books/help/settings/organization-profile.html | official | 2026-12-10 |
| Cannot be changed after setup | organization location (and base currency tied to it) - for another country create a new organization | https://www.zoho.com/books/help/settings/organization-profile.html | official | 2026-12-10 |
| Tax ID path | Settings > Taxes and Compliance > Taxes > Tax Settings > Tax Registration Number | https://www.zoho.com/books/help/settings/organization-profile.html | official | 2026-12-10 |
| Capterra rating (from search result text only) | 4.4 / 683 reviews; G2 4.4 / 327 | WebSearch snippet; Capterra page itself returned 403 | secondary, UNOPENED | 2026-12-10 |

### Suggested answers per doubt
- Where to start: sign up (quick setup) > Settings > Profile (check currency/location first, they are locked) > taxes (Taxes and Compliance) > add customers/items > first invoice. Order is our suggestion; Zoho's own "getting started" page returned 403, so do not claim "Zoho says do X first". Say "a sensible order".
- Is it free: yes, a Free plan exists with the limits above; say limits depend on region (India 25 lakh, US $50K). State the region on screen.
- Do bank feeds cost extra: US pricing page puts bank feeds in Standard and above (a plan tier, not a separate add-on price). Free-plan feed availability not stated, so say "check your region's pricing page".

## Disadvantages (only well-sourced)
Opened pages could not confirm independent reviews (Capterra, G2, Software Advice all returned 403). Only Zoho's own plan-limit pages are usable:
- Free plan is capped: 1,000 invoices / 1,000 bills-expenses per year, 1 user + 1 accountant, 5 scheduled reports, email-only support, no add-ons (official pricing pages).
- Free plan has a revenue ceiling (25 lakh INR / $50K USD).
- Org location/base currency cannot be changed after setup (official help).
- Bank feeds listed from Standard upward on the US page (official).
Review-style cons (payroll not built in, bank-feed reliability, email/chat-only support, automation setup complicated for non-technical users) appeared only in a search-result summary of Capterra/G2, not in opened pages -> NOT used until >=2 opened reviews confirm.

## Real screens usable (assets/screens/index.yaml, all `books/` keys; targets not individually listed, read index.yaml for coordinates)
| scene idea | screen key | what it shows |
|---|---|---|
| Starting point for all setup | books/settings_home | All Settings: Organization (Profile...), Users & Roles, Taxes & Compliance, Setup & Configurations, Customization, Automation |
| Tax setup (India) | books/taxes_compliance | Settings > Taxes & Compliance > Taxes > GST Settings, "registered for GST?" toggle |
| First customer | books/customers_list | empty state "Every sale starts with a customer", + New / Import |
| First item | books/item_new | New Item form: Name, Goods/Service, Unit, Selling Price |
| First invoice | books/invoice_new | New Invoice form, Save as Draft / Save and Send |
| Where invoices live | books/invoices_list | empty invoices list, NEW INVOICE button |
| Automation teaser | books/recurring_invoices, books/payment_reminders | recurring invoice list; automated reminders |
| Connections | books/integrations | Zoho Apps incl. WhatsApp, SMS in sidebar |
| Receipts | books/documents_inbox | Autoscan (ties to free plan 50 scans) |
No real screen exists for: organization Profile page, pricing, bank feeds / Banking module. Use illustration or none.

## Zoho news check (zoho.com/blog, opened 2026-12-10)
Source: https://www.zoho.com/blog/ (no pricing posts in last 7 days)
- 2026-12-09 - "E-invoicing for RCM supplies in Zoho Books (India)" - https://www.zoho.com/blog/books/einvoicing-for-rcm-supplies-in-zohobooks-india.html (product news, Books; relevant)
- 2026-12-09 - "Work where you chat: Bring documents, tools, and actions into Zoho Cliq" - https://www.zoho.com/blog/cliq/work-where-you-chat.html
- 2026-12-08 - "6 things to do before connecting MCP to Zoho Recruit" - https://www.zoho.com/blog/recruit/recruiters-guide-to-mcp.html
- 2026-12-07 - Ruby vulnerability update (CVE-2026-132825), security notice - https://www.zoho.com/blog/general/update_on_ruby_vulnerability%28cve-2026-132825%29.html
No pricing or plan changes found. (URLs are paths reported by the page, prefixed with https://www.zoho.com; not each post opened.)

## Not verified -> not used
- Any claim that Zoho Books is "easy to learn" (no official source; only opinion).
- Review-based cons (payroll, support speed, bank-feed reliability, migration) - sources 403.
- Zoho "Getting started" page order - 403 (en and in).
- Whether the Free plan includes live bank feeds.
- What happens after the revenue limit is crossed.
- Pricing in other regions (UK, UAE, etc.) - not opened.
- Exact Zoho help page for free-plan terms beyond pricing pages.

## Real questions people ask
1. Zoho Books tutorial for beginners - where do I start? - Google PAA 5 Dec 2026 (doubts_bank.yaml)
2. Is Zoho Books easy to learn? - Google PAA 5 Dec 2026
3. What are the disadvantages of Zoho Books? - Google PAA 5 Dec 2026
4. Is Zoho Books free (revenue limit) and do bank feeds cost extra? - Google PAA 5 Dec / Money Crashers review Dec 2026 (per doubts_bank.yaml; not re-opened)
5. How do I automate invoices, reminders and approvals? - same bank entry; already assigned to long video zoho-books-automation
