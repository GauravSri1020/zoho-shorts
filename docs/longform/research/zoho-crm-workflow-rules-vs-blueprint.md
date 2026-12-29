# Zoho CRM Workflow Rules vs Blueprint vs Flow - which automation do you need? (calendar 2 Jan 2027, script written 29 Dec) - checked 25 Dec 2026, re-checked 2026-12-29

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

Prices: none used (edition names and limits only; pricing varies by region - check your regional pricing page). Date checked: 25 Dec 2026; re-opened 2026-12-29 (checked 2026-12-29): comparison page, Blueprint FAQ, configuring-workflow-rules, design-a-blueprint, Zoho Flow announcement, Flow CRM help. All numbers and quotes above unchanged. Differences noted: workflow instant actions now also list meetings, calls, tags, Zia agents; scheduled actions also list create record (max 5 per rule); comparison page marks 'Actions by Zoho Flow' unclear, so only the announcement (Enterprise and above) is used. Not re-checked this time, so NOT used in the script: webhooks '1 per action', field updates '5 (Standard+)', 5 email notifications per action block.

Not verified -> not used: Zoho Flow plan limits and which Flow plan you need for the CRM integration; per-edition row for "Actions by Zoho Flow" on the comparison page (only a "-" row, no values) - use the Enterprise-and-above statement from the Zoho announcement only and say "Zoho's announcement"; whether Blueprint on Professional includes the 3-blueprint cap today in every region (comparison page, US); how the Community thread answers the workflow/journey/blueprint question; "Journeys" and CommandCenter details; any Blueprint step in the Blueprint intro page (that URL returned 404); what Zoho Flow itself costs; Zoho Desk/Projects/Recruit pages (other apps, not used).
Real screens available: crm/workflow_rules only for workflow-rule steps (targets above). No Blueprint or Flow screens exist: use whiteboard cards, say so in the video.

## Script plan
- Structure: rapid-faq (changed from the 25 Dec plan: comparison-verdict was used 25 Dec; myth-vs-fact is in the last 4 longs in the log, so the validator rejects it). WHY: five real questions, each answered on its own card, the hard one (which wins / execution order) last; the "one can override the other" loop opens in the hook and closes in Q5.
- Hook type: question (previous long: news). Doubts answered: 1 difference (Q1), 2 edition (Q2), 5 how many rules/Blueprints (Q3), 3 other apps / Flow (Q4), 4 together + which wins (Q5).
- Title: "Zoho CRM Workflow Rules vs Blueprint vs Flow: Which Automation Do You Need? (2026)". Thumbnail: RULE vs / BLUEPRINT / PICK ONE? + pill "+ FLOW".
- Script: docs/longform/scripts/zoho-crm-workflow-rules-vs-blueprint.json. Real screen: crm/workflow_rules x3 podcast scenes (Create Rule, Status, Execute On, Actions, Workflow Rules, Big Deal Rule). Blueprint and Flow = boards, said honestly.
- Left out as unverified: Flow plan needed, Free-edition condition count, any Blueprint/Flow screen.
- Shorts of the day (w0102a/b) untouched.
