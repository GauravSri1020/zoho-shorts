# Research: Zoho Flow - connect two apps without code (CRM deal -> Books invoice), free plan, Flow vs Zapier - checked 2 Jan 2027
Video id: zoho-flow-connect-apps | Publish: Sat 9 Jan 2027 18:30 IST | Shorts: w0109a-zoho-flow-free-plan (cta-a), w0109b-zoho-flow-crm-deal-books-invoice (cta-b)
All pages opened (WebFetch / curl) on 2 Jan 2027. Zoho Flow has NO screen in assets/screens/index.yaml -> every Flow step is a BOARD (flow2 / checklist), never an invented screen.

## Title (<=100, keyword first)
Chosen: **Zoho Flow Tutorial: Connect Apps Without Code (CRM to Books Invoice, Free Plan)** (79 chars)
Alt: Zoho Flow for Beginners: Connect Zoho CRM to Zoho Books in 10 Minutes (no: do not promise a time)

## Fact table
| # | Fact | Value | Source URL | Class |
|---|---|---|---|---|
| F1 | What it is | "an AI-powered integration platform that enables you to connect your apps and automate your workflows" | https://www.zoho.com/flow/ | official |
| F2 | App count | "integrate 1,000+ cloud and on-prem apps" (Zoho's own page; Zoho's Zapier page FAQ says "connects to 1,000+ cloud apps") | https://www.zoho.com/flow/ , https://www.zoho.com/flow/alternatives/zoho-flow-vs-zapier.html | official |
| F3 | Trigger types | Help: app, schedule, webhook, URL, email and RSS/Atom feed triggers. Pricing page names Webhook, URL, RSS, Email triggers under Base apps. | https://help.zoho.com/portal/en/kb/flow/user-guide/create-a-flow/building-a-flow/articles/create-a-flow-from-scratch | official |
| F4 | Definitions | "Flows are the workflows you create to connect different apps on the Zoho Flow platform. Each flow consists of a trigger and one or more actions." | https://www.zoho.com/flow/pricing.html (FAQ) | official |
| F5 | What counts as a task | "A successful execution of an action in a flow counts as a task." FAQ example: one trigger + two actions, run once = 2 tasks, run twice = 4 tasks. | same | official |
| F6 | Free plan | 100 tasks/month (fixed), 5 flows, 15-min polling, 30 days flow history, base apps, logic and utilities (Decision, Delay, Set Variables, Send Mail). "create up to 5 flows and utilise up to 100 tasks per month". | same | official |
| F7 | Standard plan | 5k tasks/month base (tiers up to 5M), unlimited flows, 15-min polling, 60 days history, base apps, custom functions (Deluge), logic and utilities | same | official |
| F8 | Professional plan | 10k tasks/month base (tiers up to 5M), unlimited flows, 5-min polling, 90 days history, adds premium apps, on-prem integration, auto rerun ("Most Popular") | same | official |
| F9 | Trial | 15-day free trial, all apps/tasks/features, no credit card required | same | official |
| F10 | Overage | With overage on, flows keep running past the task limit; extra tasks billed at end of the billing cycle; set in Settings > Billing and Usage | same | official |
| F11 | Yearly discount | "Yearly - Save over 15%" | same | official |
| F12 | Create a flow (steps) | My Flows > "Create Flow" (top right; or "+" on left panel) > name + optional description > "Create" opens the builder > pick trigger type; for app trigger click "Configure" in the App trigger box > pick app > "Next" > choose the app event > "Next" > select connection or "+New" > "Done" > fill fields > "Done" > add actions from "App" section on the left (drag onto builder; "Logic" section for logic) > connection per action > drag the small dot from trigger/action to the next action > optional "Test & Debug" icon > click the slider at the top to switch the flow on | https://help.zoho.com/portal/en/kb/flow/user-guide/create-a-flow/building-a-flow/articles/create-a-flow-from-scratch | official |
| F13 | Trigger mechanism | Realtime (app pushes data) or polling (checked at intervals); fixed per trigger, shown as a label next to the trigger name. Trigger can be changed after configuring but not deleted unless the flow is deleted. | same + https://help.zoho.com/portal/en/kb/flow/user-guide/create-a-flow/typesoftriggers/articles/types-of-trigger-app-trigger | official |
| F14 | CRM -> Books template | Template "Generate an invoice in Zoho Books for newly closed deals in Zoho CRM": trigger Updated deal (Zoho CRM), action Create invoice (Zoho Books). Page itself notes the description says it triggers when an existing deal is updated while the title says newly closed deals -> add a Decision to check the stage (our inference, Decision is a real step: F6). | https://zohoflow.com/en-eu/apps/zoho-crm/integrations/zoho-books | official (Zoho Flow site) |
| F15 | CRM triggers / Books actions named | CRM triggers incl. New lead, New contact, New module entry, Updated deal, New note. Books actions incl. Create invoice, Send invoice, Create customer, Record customer payment. Books triggers incl. Invoice created, Customer payment received. | same | official |
| F16 | Help sections | Overview, Get started, Create a flow (Building a flow, Triggers, Actions & logic, subflow), Webhooks, AI in Flow, On-premise, Manage your flows, Dashboard, Settings, Subscription and add-ons, Troubleshooting | https://help.zoho.com/portal/en/kb/flow/user-guide | official |
| F17 | Flow vs Zapier (Zoho's own claims, vendor marketing) | Both count each action as a task. Zoho: unlimited users on every plan; "Choose from 10K to 5M tasks/month" (Zapier "begins from 2,000"); auto-rerun up to 8 times; Zoho "native first-party integrations with 50+ Zoho apps". Zoho admits Zapier's "9,000+ app library" is "significantly larger" (FAQ). Page is undated and internally inconsistent (feature table vs FAQ) | https://www.zoho.com/flow/alternatives/zoho-flow-vs-zapier.html | official but vendor claim |
| F18 | Pricing currency / region | zoho.com/flow/pricing.html says "Prices mentioned are inclusive of local taxes", shows no region name. Page structured data lists priceCurrency USD with Standard 15 and Professional 25.56 but does NOT say which tier/billing period -> NOT used. | https://www.zoho.com/flow/pricing.html | official |

## Real questions (where found)
1. Is Zoho Flow free? How many flows / tasks on the free plan? - Zoho Flow pricing FAQ "Does Zoho Flow have a free edition?" (Google PAA style)
2. What counts as a task in Zoho Flow? - Zoho pricing FAQ "What is a task?"
3. How do I create an invoice in Zoho Books when a deal is won in Zoho CRM? - Zoho Community threads "How do you convert a deal to an invoice?" and "Invoice from Deal" (titles seen in search results 2 Jan, threads not opened; answers not used)
4. Zoho Flow vs Zapier: which is cheaper / better for Zoho apps? - search suggestions + Zoho's comparison page + Capterra/TrustRadius compare pages (seen as results only)
5. How do I create a flow from scratch? Trigger vs action? - Zoho help "How to create a flow from scratch in Zoho Flow"
6. What happens when I run out of tasks? - Zoho pricing FAQ (overage)

## Chapter outline (7-10 min, search intent; stop when answered)
1. HOOK + what Zoho Flow is (0:00-1:00): trigger + action, apps talk to each other with no code. Board: trigger -> action diagram.
2. Free plan and what a task is (1:00-2:45): 5 flows, 100 tasks, task counting example (F5/F6), paid tiers Standard/Professional named by limits only. Board: task-counter.
3. Build the flow step by step (2:45-6:00): Create Flow > Configure > Zoho CRM > Updated deal > connection > Zoho Books > Create invoice > field mapping (F12, F14). Board: checklist.
4. Make it safe (6:00-7:30): Updated deal fires on any edit -> Decision for the stage; Test & Debug; switch on; History to debug (30 days free). Board + real CRM screen optional (crm/leads_list shows Deals in sidebar only; not needed).
5. Flow vs Zapier (7:30-8:45): neutral, Zoho's claims labelled as Zoho's claims; Zapier has the larger app library (Zoho admits it); pick Flow if most apps are Zoho.
6. OUTRO: next video + question. Note: rely on books/invoices_list only if showing "the invoice it created" (real screen, India sample org).

## Boards vs real screens
- Flow UI: NO real screen exists -> all boards (flow2 trigger/action diagram, checklist of the 13 steps, task-counter, plan comparison table Free/Standard/Professional from F6-F8).
- Real screens allowed: books/invoices_list (result: the new invoice), books/integrations (Books > Settings > Integrations & Marketplace > Zoho Apps: Connect for Zoho CRM - shows Books-CRM native link, not Flow; use only as "native alternative", say so).
- Never show: a Flow canvas, Flow menus, prices as screenshots.

## Not verified -> not used
- Any price amount in USD/INR/AED (tier and period ambiguous in page data; no region stated) -> only limits quoted, say "check the pricing page for your region".
- Zapier prices or app counts as our own claim (only Zoho's page; undated; contradictory) -> at most "Zoho says", no numbers on screen.
- Polling interval in the app-trigger help page (says 5 min Free/Standard, 15 Professional) contradicts the pricing page (15/15/5) -> pricing page used, help line dropped.
- Exact field names in the Create invoice action, and a Decision condition on deal Stage (help page not opened) -> said "fill in the deal fields" / "check the deal stage" only, no field names.
- Zoho Flow menu left-bar names beyond "My Flows" -> not used.
- Mobile app, AI/Zia flow creation details, on-prem agent -> one line at most ("Zoho says Zia can build a flow from plain English"), no steps.
- Independent outlet comparisons (Capterra ratings etc.) -> seen as search results only, not opened -> not used.
