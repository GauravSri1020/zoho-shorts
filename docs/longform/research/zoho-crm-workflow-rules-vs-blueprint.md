# Zoho CRM Workflow Rules vs Blueprint vs Flow - which automation do you need? (calendar 2 Jan 2027, long script NOT written this run) - checked 25 Dec 2026

Doubts answered (real questions):
1. What is the difference between workflow rules and Blueprint in Zoho CRM, and when do I use which? (Zoho Community CRM thread "What is the difference between workflows, journeys, and blueprints?" https://help.zoho.com/portal/en-gb/community/topic/what-is-the-difference-between-workflows-journeys-and-blueprints - only the title/question seen, no answer used)
2. Which Zoho CRM edition has Blueprint (and workflow rules)? Is it in the Free / Standard edition? (People-also-ask style)
3. Can a workflow rule talk to other apps, or do I need Zoho Flow? (People-also-ask style)
4. Can workflow rules and Blueprint run together, and which one wins? (People-also-ask style)
5. How many workflow rules / Blueprints can I create on my edition? (People-also-ask style)

| Fact | Value | Source | Type |
|---|---|---|---|
| Workflow rules are in all five editions (Free, Standard, Professional, Enterprise, Ultimate) | as stated | https://www.zoho.com/crm/comparison.html | official |
| Rules per module (max active): Free 10 (5), Standard 30 (15), Professional 80 (40), Enterprise 125 (75), Ultimate 150 (100) | as stated | same | official |
| Org-wide: 2500 rules (max 2000 active), all editions | as stated | same | official |
| Conditions per rule: Standard 5, Professional 5, Enterprise 10, Ultimate 10 (Free not listed) | as stated | same + help page below | official |
| Blueprint: Professional and above; Free and Standard show "-" | as stated | same | official |
| Blueprint counts: Professional 3 (10 transitions each, 2 common), Enterprise 50 (100, 10), Ultimate 100 (300, 25) | as stated | same | official |
| Workflow actions per action block: 5 tasks, 5 email notifications; field updates 5 (Standard+) | as stated | same | official |
| Webhooks in workflow: Standard and above, 1 per action | as stated | same | official |
| Custom functions in workflow: Enterprise and Ultimate only | as stated (comparison page) | same | official |
| Blueprint "is available from the Professional Edition onwards of Zoho CRM" | quote | https://help.zoho.com/portal/en/kb/crm-nextgen/faqs/blueprint/articles/nextgen-faqs-blueprint | official |
| Workflow rules menu path: Setup > Automation > Workflow Rules, then Create Rule | as stated | https://help.zoho.com/portal/en/kb/crm/automate-business-processes/workflows/articles/configuring-workflow-rules | official |
| Triggers: a record action (created, edited, created or edited, deleted, field/section updated), a date field value, a score value, notes | as stated | same | official |
| Instant actions: email notifications, tasks, field updates, webhooks, custom functions (+ create record, Cliq/Slack/Webex notifications) | as stated | same | official |
| Scheduled actions: email, tasks, field updates, webhooks, functions; max 5 scheduled actions | as stated | same | official |
| Create record action: Professional and above | as stated | same | official |
| Execution order: assignment rules, review process, scoring rules, workflow rules, approval process, Blueprint, scoring rules, CommandCenter | as stated | same | official |
| The workflow rules help page does not mention Zoho Flow | as stated | same | official |
| Blueprint design path: Setup > Process Management > Blueprint > + Create Blueprint; pick module, layout, field; drag states; connect with + between states; set Before, During, After per transition | as stated | https://help.zoho.com/portal/en/kb/crm/automate-business-processes/blueprint/articles/design-a-blueprint | official |
| Blueprint: each state = a value of the chosen picklist field; transitions = conditions to move between states; replicates a business process in the CRM | as stated | FAQ page above | official |
| Status field under a Blueprint is not editable while the record is in the Blueprint; a "Roll Back" common transition is Zoho's suggested exception route | as stated | FAQ page above | official |
| "Other than Workflow, no other automation tool can override any action of Blueprint" (approvals and assignment rules cannot) | quote | FAQ page above | official |
| Actions by Zoho Flow: add actions in other apps as part of CRM workflow rules; Enterprise and above; one Action by Zoho Flow per condition; not in sandbox | as stated | https://help.zoho.com/portal/en/community/topic/easy-automation-across-apps-from-within-your-crm-30-10-2023 | official (Zoho Community announcement) |
| Zoho Flow CRM integration: triggers New/Updated module entry, new lead/contact, updated deal, new note, new user; actions create/update/fetch records, add note, send email template etc. | as stated | https://help.zoho.com/portal/en/kb/flow/user-guide/app-specific-documentation/articles/zoho-crm-help | official |
| Flow limitation: CRM triggers do not start a flow for imported records or updates made by CRM custom functions | quote | same | official |
| Real screen: crm/workflow_rules (targets Create Rule, Workflow Rules, Execute On, Actions, Status) | index.yaml | assets/screens/index.yaml | own screenshot |

Prices: none used (edition names and limits only; pricing varies by region - check your regional pricing page). Date checked: 25 Dec 2026.

Not verified -> not used: Zoho Flow plan limits and which Flow plan you need for the CRM integration; per-edition row for "Actions by Zoho Flow" on the comparison page (only a "-" row, no values) - use the Enterprise-and-above statement from the Zoho announcement only and say "Zoho's announcement"; whether Blueprint on Professional includes the 3-blueprint cap today in every region (comparison page, US); how the Community thread answers the workflow/journey/blueprint question; "Journeys" and CommandCenter details; any Blueprint step in the Blueprint intro page (that URL returned 404); what Zoho Flow itself costs; Zoho Desk/Projects/Recruit pages (other apps, not used).
Real screens available: crm/workflow_rules only for workflow-rule steps (targets above). No Blueprint or Flow screens exist: use whiteboard cards, say so in the video.

## Script plan
- Structure: comparison-verdict (planned by the brain; last 4 long: before-after-demo, myth-vs-fact, comparison-verdict (Bigin), step-by-step; note comparison-verdict was used 25 Dec by bigin-vs-zoho-crm - if the long script is written later, consider rotating to rapid-faq or myth-vs-fact). Shape: the decision (three tools, one CRM) -> criteria (trigger-based vs enforced path vs cross-app) -> round by round (Workflow Rules / Blueprint / Flow) -> edition table -> verdict per business type -> using them together (execution order).
- Hook type: question (previous long used number).
- Title options: (A) "Zoho CRM Workflow Rules vs Blueprint vs Flow: Which Automation Do You Need? (2026)" [pick]; (B) "Zoho CRM Blueprint vs Workflow Rules: Difference, Editions and When to Use Each"; (C) "Which Zoho CRM Edition Has Blueprint? Workflow Rules vs Blueprint Explained". Thumbnail: RULE vs BLUEPRINT / PICK ONE?
- Loop: "one of them can override the other" (execution order + FAQ quote) closed late.
- Shorts: a = workflow rule vs Blueprint difference; b = which edition has Blueprint.
