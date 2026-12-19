# Zoho Analytics for beginners - fact sheet (researched 2026-12-19)

Doubts answered (doubts_bank.yaml, zoho_analytics, all open before this video):
1. Is Zoho Analytics like Tableau / Power BI?
2. Is Zoho Analytics included in Zoho CRM?
3. Is Zoho Analytics free?
4. How can I learn Zoho Analytics from zero?
5. How do I combine Zoho CRM + Zoho Books data in one dashboard?
(6th doubt, Ask Zia / Claude = already answered in zoho-analytics-claude; only linked as next video.)

All pages opened with WebFetch on 2026-12-19 (WebFetch returns a model summary of the page; quotes are as returned).
IMPORTANT: the Zoho Analytics pricing page (zoho.com/analytics/pricing.html) shows NO price amounts in the fetched text
(price fields blank). Regional pages /in/analytics/pricing.html and /analytics/integration/zoho-crm.html = 404.
So: NO paid price is used in the script.

## Facts
| fact | value | source URL | official/secondary | checked |
|---|---|---|---|---|
| Free plan exists | 2 users, 10K rows, 5 workspaces, unlimited reports and dashboards (pricing page table) | https://www.zoho.com/analytics/pricing.html | official (global page, no region/currency shown) | 2026-12-19 |
| Always Free Plan details | "Always Free Plan ($0)"; 2 users (Account Administrator + 1 shared user); up to 5 workspaces; up to 10,000 rows; up to 3 scheduled imports from public web URLs; up to 3 SQL query tables; no add-ons can be purchased; no backup, white labeling or multiple admins; basic support by email and forum, phone support paid only | https://help.zoho.com/portal/en/kb/analytics/administrative-guide/subscriptions/articles/pricing-and-payments | official help | 2026-12-19 |
| Trial | 15-day free trial of paid plan features, no credit card required (pricing page, product page); after trial the account moves to Free if you do not buy | pricing page + help pricing article | official | 2026-12-19 |
| Over the free row limit | data stays; you cannot add new rows until you upgrade | help pricing article | official | 2026-12-19 |
| Downgrade to Free effects | extra users deactivated; only 3 query tables stay active; only 3 scheduled imports continue | help pricing article | official | 2026-12-19 |
| How rows are counted | total rows across all workspace tables in the account; example 2 workspaces x 3 tables x 10,000 rows = 60,000 rows | help pricing article | official | 2026-12-19 |
| Paid plan names | Basic, Standard, Premium, Enterprise (+ Dedicated Compute, quote only) | pricing page | official | 2026-12-19 |
| Paid plan starting users / rows | Basic: from 2 users, 0.5M rows; Standard: 5 users, 1M rows; Premium: 15 users, 5M rows; Enterprise: 50 users, 50M rows (pricing page "starts at") | pricing page | official | 2026-12-19 |
| Paid plan prices | NOT shown on fetched pages (blank). help page has example USD figures but not the pricing page -> NOT USED | - | not verified -> not used | 2026-12-19 |
| Product description | "Agentic Analytics Platform"; "End-to-end agentic BI and analytics platform"; connect and blend data from 500+ live sources; 50+ chart types (product page); pricing page says 80+ visualization options (conflict -> neither used) | https://www.zoho.com/analytics/ | official | 2026-12-19 |
| AI | Zia "super agent" with built-in agents (understand, build dashboards, write SQL and formulas, pipelines, Python); MCP Server; "Your data is never used to train AI models." | https://www.zoho.com/analytics/ | official | 2026-12-19 |
| Basic concepts | Workspace = container grouping tables + reports + dashboards + how tables relate; Table = spreadsheet-like data with typed columns; Report types: charts, pivot tables, summary views, tabular views; Dashboard = reports on one page | https://help.zoho.com/portal/en/kb/analytics/user-guide/getting-started/articles/basic-concepts-of-zoho-analytics (via search result summary; page itself not opened) | official (summary only) | 2026-12-19 |
| Getting started page lists | Account Setup, Basic Concepts, FAQ, Video Demos, Webinars (45-60 min), Sample Gallery, Solutions | https://help.zoho.com/portal/en/kb/analytics/user-guide/getting-started/articles/getting-started-with-zoho-analytics | official | 2026-12-19 |
| Official videos | "Zoho Analytics - Overview" 17:18; Import Data from Files 2:51; Creating Query table 4:39; Creating Charts 5:17; Creating Dashboard 4:49; Getting Started with Ask Zia 4:36; Setting up Zoho Books Advanced Analytics Add-on 3:54 | https://zoho.com/analytics/video-demo.html | official | 2026-12-19 |
| Free beginner lessons | a Zoho Community post says "14 free lessons for the first touch with the Zoho Analytics BI tool", YouTube playlist; no date on page | https://help.zoho.com/portal/en/community/topic/zoho-analytics-free-lessons-for-beginners | official (Zoho community post) | 2026-12-19 |
| CRM connector - what it is | "Advanced Analytics for Zoho CRM", for "Zoho CRM (& Zoho CRM Plus)"; set up by Account admin / Org admin | https://www.zoho.com/analytics/help/connectors/zoho-crm.html | official | 2026-12-19 |
| CRM connector - cost | page does NOT say whether it is free or needs its own plan; points to pricing comparison "Check Features Availability and Limits". Listed under Basic, Standard, Premium, Enterprise tiers. Not stated for Free -> not claimed | same + help.zoho.com advanced-analytics-zoho-crm article | official | 2026-12-19 |
| CRM setup path (from CRM) | Marketplace icon in side pane > Integrations > Zoho > Advanced Analytics for Zoho CRM > Get Started > choose modules and fields > set sync option > Save | same + https://help.zoho.com/portal/en/kb/analytics/users-guide/business-apps-analytics/sales-analytics/articles/advanced-analytics-zoho-crm | official | 2026-12-19 |
| CRM setup path (from Analytics) | Home > Import Your Data > Zoho Apps tab > Zoho CRM > workspace name > choose organization, modules, fields, sync interval > Create. Initial import: a few minutes to a couple of hours | same | official | 2026-12-19 |
| CRM modules synced | 17: Leads, Contacts, Accounts, Deals, Tasks, Meetings, Calls, Products, Quotes, Sales Orders, Purchase Orders, Invoices, Campaigns, Vendors, Price Books, Cases, Users (+ notes) | help advanced-analytics-zoho-crm article | official | 2026-12-19 |
| Sync frequency by plan (CRM and Books) | Enterprise real-time (CRM) / every 1 hour (Books); Premium+ every 1 hour (CRM); Standard+ every 3, 6 or 12 hours; Basic+ daily. NOTE CRM page: real-time = Enterprise, 1 hour = Premium+; Books page: 1 hour = Enterprise | zoho-crm.html and zohobooks.html connector pages | official | 2026-12-19 |
| Synced CRM tables | auto-managed, cannot add or edit data directly in them | help.zoho.com CRM article (via search summary) | official | 2026-12-19 |
| Books connector eligibility | "A paid Zoho Analytics plan (Basic or above)" AND "A paid Zoho Books plan (Professional or above), or a Zoho CRM Plus or Zoho One subscription"; only Account Admin / Org Admin; Books organization must be live (test orgs cannot be integrated) | https://www.zoho.com/analytics/help/connectors/zohobooks.html | official | 2026-12-19 |
| Books connector - cost | page does not mention pricing | same | official | 2026-12-19 |
| Books setup from Analytics | Import Your Data > Finance > Zoho Books > workspace name, single or multiple organizations > pick modules and fields, set sync frequency > Create | same | official | 2026-12-19 |
| Books setup from Books | Settings > Integrations & Marketplace > Zoho Apps > Connect next to Zoho Analytics > Configure > modules and fields > sync schedule > save; single organization only | same + https://www.zoho.com/en-de/books/help/integrations/advanced-analytics.html (that page: "Settings > Zoho Apps under Integrations", "Save and Sync", one-way sync, admin only, only the admin who set it up can open the workspace by default; others must be added) | official | 2026-12-19 |
| Books sync is one-way | "a one-way sync" Books -> Analytics | en-de books help page | official | 2026-12-19 |
| Manual sync | Sync Now on Data Sources page, up to five times between scheduled syncs | zohobooks.html | official | 2026-12-19 |
| CRM + Books combine | CRM connector page: Analytics "automatically creates lookup relationships between Zoho CRM and the following apps" and lists Zoho Books; also: import Books into the CRM workspace via Create (+) > New Table / Import Data > Zoho Books > authenticate > modules and fields > schedule > Create; other combos: right-click common column > Change to Lookup Column. (Books page itself does not give CRM+Books steps; says lookups are automatic when importing from CRM, Desk, Salesforce, Zendesk.) | zoho-crm.html + help CRM article | official | 2026-12-19 |
| Query Tables | "allow you to combine data from different tables to create reports"; SQL Query Suggester exists | help CRM article | official | 2026-12-19 |
| Power BI | Free: no price, no credit card, but reports cannot be shared ("Upgrade to Pro or Premium to share reports"); Pro $14.00 per user per month billed yearly; Premium Per User $24.00 per user per month billed yearly; Power BI Desktop "available as a free download"; prices in USD, may differ by currency/country/region | https://www.microsoft.com/en-us/power-platform/products/power-bi/pricing | official (Microsoft, US page) | 2026-12-19 |
| Tableau | pricing pages returned 403; search snippets conflicting (Creator 75/70/98 etc) -> NO Tableau price or claim used | - | not verified -> not used | 2026-12-19 |
| Zoho Analytics vs Power BI / Tableau comparison pages | zoho.com comparison URL = 404; no vendor-page comparison verified. No claim "better/cheaper/easier" is made. Video only compares documented plan facts (free plan, sharing, connectors) and says "verdict = depends on your stack" | - | not verified -> not used | 2026-12-19 |

## Not verified -> not used
- Any Zoho Analytics paid price (pricing page blank; help-page USD examples not used).
- Whether CRM connector or Books connector works on the Free plan (not stated).
- "Is Analytics included in CRM?" - no page says included; only: CRM Plus / One subscription counts for Books eligibility; CRM connector page lists Analytics paid tiers. Answer given as "not stated as included; connector needs a paid Analytics plan per the Books page; CRM page does not say" - never "yes included".
- Zoho One / CRM Plus bundling of Analytics itself (not opened) - not claimed.
- Tableau anything; any Power BI vs Zoho "better" claim; Capterra / CostBench / third-party reviews (CostBench contradicts itself on free plan; ignored).
- Free plan row count after trial is documented; 15-day trial is on the page; the older "14-day" style does not apply.
- 80+ vs 50+ chart types conflict -> not used.
- Zoho Analytics Free plan screen / UI: no real Analytics screen exists -> board kinds only.

## Script plan
Structure: `comparison-verdict` (Books "bill approval" long was the last use, 29 Nov; the last four longs by date used
step-by-step, teardown, myth-vs-fact, before-after, rapid-faq, news-impact). The decision people face = "which BI tool /
which plan / do I need it", criteria rounds = price-free-entry, sharing, data sources, learning, verdict by business type.
Hook type: contrarian (answer-first: "included in CRM? the pages do not say so" + "same job, different rules"); recent longs used question / news / result-first.
Title options: (1) What Is Zoho Analytics? Free Plan, vs Power BI, CRM + Books Dashboard (2026) [chosen]; (2) Zoho Analytics Free Plan: 10K Rows, 2 Users, Limits Explained; (3) Zoho Analytics vs Power BI: Free Plan, Sharing, CRM + Books Connector. Thumbnail: IS IT FREE? / VS POWER BI / 5 ANSWERS.
Mid hook ~45%: "Now the part nobody explains: combining CRM and Books."
Podcast scene: one only, books/integrations (real Books screen, Zoho Apps list), narrated carefully.
Next video: zoho-analytics-claude (scheduled 19 Nov 2026 per daily/ file; confirm it is public before render).
