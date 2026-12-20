# Zoho CRM WhatsApp automation: approved templates from workflow rules - fact sheet (researched 2026-12-20)
Calendar: long 22 Dec 2026, 18:30 IST. All pages below were opened with WebFetch on 2026-12-20 (never from a search snippet alone).

## Facts
| fact | value | source URL | official/secondary |
|---|---|---|---|
| Editions | "supported in the trial and all paid editions of Zoho CRM" (Free edition not mentioned -> not claimed) | https://help.zoho.com/portal/en/kb/crm/connect-with-customers/whatsapp/articles/whatsapp-integration | official |
| Who | "Only an administrator can initiate this integration" | same | official |
| Prerequisites | Facebook Business Manager account, verified business, WhatsApp Business account, registered phone number meeting Meta's requirements; unused number, migrating an existing number not supported | same (+ older article version, instant-messaging/articles/whatsapp-integration) | official |
| Connect path | Setup > Channels > Business Messaging > WhatsApp > Details > Integrate | same | official |
| Template path | Setup > Automation > Actions > WhatsApp Notification tab > WhatsApp Templates bubble > +New WhatsApp Template | same | official |
| Template fields | name, related module (standard or custom), language, category, message body; body can hold merge fields, only fields of the selected module are available; Save | same | official |
| Categories (Zoho) | Utility = informational, tied to an ongoing / suspended / completed transaction (order confirmations, payment failure notices); Marketing = promotional (events, offers, welcome texts, abandoned-cart reminders) | same | official |
| Approval | Saving submits the template to Meta for review; only Meta-approved templates can be sent or appended; approval time varies with content and language; cannot be edited while under review or after approval | same | official |
| Recipients | templates can only be sent to leads or contacts; the module choice only affects which data fields are available | same | official |
| Where approved templates are used | as actions in Workflow Rules, Blueprint, Journey Builder; manually from a record: dropdown next to Send Email > Send WhatsApp Template. The Zoho page gives NO step text for Workflow Rules (screenshot only) | same + older article version (confirmed: no step text, "Instant Actions" not mentioned) | official |
| 24-hour window (Zoho) | CRM users can reply within 24 hours of receiving a customer message, then the window closes; users cannot start conversations with leads or contacts, WhatsApp enforces this | same | official |
| Charges (Zoho) | "Messages sent by the company are charged"; credits bought under Setup > Channels > Business Messaging (Buy Credits only after number is active), auto-recharge available; Zoho page says per conversation (outdated vs Meta) | same | official |
| Workflow rule steps | Setup > Automation > Workflow Rules > Create Rule > pick module > name + description > Next > "when" (Record Action, Date field value, Score value, ...) > condition (Records Matching the Conditions / All Records / ...) > Instant Actions / Scheduled Actions; "you cannot save a rule without creating either an instant or a scheduled action" | https://help.zoho.com/portal/en/kb/crm/automate-business-processes/workflows/articles/configuring-workflow-rules | official |
| WhatsApp in the workflow article | the action lists on this page do NOT mention WhatsApp (instant actions: email, tasks, meetings, calls, field updates, webhooks, custom functions, create record, Zia agents; Cliq / Slack / Webex notifications). Exact WhatsApp action label therefore UNCONFIRMED -> script says so | same | official |
| Meta pricing model | per message since 1 Jul 2025 (conversation-based pricing deprecated); rate-card update 1 Jan 2027 for USD, INR, IDR cards (+ Colombia) | https://developers.facebook.com/docs/whatsapp/pricing | official (Meta) |
| Meta 24 h window | "When a WhatsApp user messages you ... a 24-hour timer called a customer service window starts"; non-template messages only while open, otherwise only template messages | same | official (Meta) |
| Meta categories factor into pricing | "Categories also affect pricing" | https://developers.facebook.com/docs/whatsapp/business-management-api/message-templates | official (Meta) |
| Template statuses (Meta) | In-Review "can take up to 24 hours"; Approved = can be sent; Rejected = "cannot be sent in template messages"; Paused / Disabled (negative feedback, low read rates) cannot be sent | same | official (Meta) |
| Template review (Meta) | initial decision "up to 24 hours"; common rejection reasons: variable parameters with special characters such as #, $, %; message starts or ends with a parameter (dangling parameters); duplicate of an existing template; if rejected "you can edit it and resubmit for approval, or appeal the decision"; appeals must include a sample, decided within 24 hours | https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-review | official (Meta) |
| Miscategorised templates (Meta) | a Utility template that should be Marketing is changed automatically to Marketing, normally with one day of notice; since 16 Apr 2025 businesses that got a misuse warning get no notice, change is instant; status stays Approved; you can request a review of utility->marketing changes; 60 days to appeal | https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-categorization | official (Meta) |

## Doubts answered (docs/longform/doubts_bank.yaml, zoho_crm_whatsapp + zoho_crm_whatsapp_new)
1. "How do I send an automatic WhatsApp message from a CRM workflow?"
2. "How do WhatsApp template messages get approved?" (and what happens when one is rejected)
3. "How do I message a customer after the 24-hour window? (templates)" - CRM version of the SalesIQ doubt.
Found_in notes as in the bank (help.zoho.com + Meta docs); not confirmed Google PAA.

## Not verified -> not used
- The exact label of the WhatsApp action inside a workflow rule ("WhatsApp Notification" vs another wording): Zoho's WhatsApp article shows it only as a screenshot and the workflow-rules article does not list it. A Zoho Community post (undated) says "You can now use WhatsApp messages in workflow rules" and mentions associating a notification, but it is undated and gives no menu text -> not quoted.
- Whether WhatsApp can be a scheduled (delayed) action: workflow article lists scheduled actions without WhatsApp -> not claimed.
- Blueprint and Journey Builder step text (page gives none) -> only "can be appended" is used.
- What a rejected template looks like inside Zoho CRM, and whether Zoho allows editing a rejected template (Zoho page silent; Meta says edit and resubmit or appeal) -> script says Zoho does not describe it.
- Zoho credit prices, Meta rates per country, whether Zoho adds markup -> no amounts.
- Which edition has workflow rules (not opened for WhatsApp) -> not claimed.
- Meta "service message" definition for the 1,000 free tier -> not used.
- Third-party guides (Woztell, WATI, timelines.ai, Zapier) -> not used.

## Script plan
- Structure: rapid-faq (6 questions answered one by one, each a chapter). First picked mistakes-to-avoid, but zoho-books-wrong-invoice-fix took it the same day and the validator blocked it (last 4 longs: deadline-countdown, timeline-update, comparison-verdict, mistakes-to-avoid), so the script was reframed as questions. Different from the setup video (before-after-demo).
- Hook type: mistake / problem ("Rule is on. Nothing sends."), answer in the first 15 s: a rule only sends a Meta-approved template.
- Loop opened in the hook: one question can quietly change what a message costs -> closed in chapter 4 (Meta re-categorises Utility to Marketing). Mid-video re-hook at the start of chapter 4 ("the part most guides skip").
- Visual kinds: hook2, headline, compare x2, flow2, dates, checklist x2, story x3, stat x2, celebrate2, outro + 3 PODCAST scenes on crm/workflow_rules (targets Create Rule, Actions, Status, Execute On). No WhatsApp screens exist -> boards.
- Title: Zoho CRM WhatsApp Automation: Send Approved Templates from Workflow Rules (2026). Thumb: WHATSAPP / AUTOMATION / 6 ANSWERS.
- Outro next video: zoho-crm-whatsapp-setup (exists, live since 20 Dec 2026). Consistent with Shorts w1222a / w1222b (templates path, 24-hour rule, Utility / Marketing, charges: check Meta's rate card).
