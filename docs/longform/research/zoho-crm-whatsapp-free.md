# Is Zoho CRM WhatsApp integration free? - fact sheet (researched 2026-12-10)
Calendar: long 9 Dec / Short 10 Dec. Pages opened with WebFetch 2026-12-10.

## Facts
| fact | value | source URL | official/secondary | checked 2026-12-10 |
|---|---|---|---|---|
| Edition availability | "supported in the trial and all paid editions of Zoho CRM" (Free edition not mentioned -> do not claim free edition) | https://help.zoho.com/portal/en/kb/crm/connect-with-customers/business-messaging/articles/whatsapp-integration | official | 2026-12-10 |
| Prerequisites | Facebook Business Manager account; verified business; WhatsApp Business account; registered phone number for WhatsApp Business API | same | official | 2026-12-10 |
| Phone number rule | only an unused number; numbers already on other WhatsApp products can't be used; migrating existing numbers not supported | same | official | 2026-12-10 |
| Who sets it up | only an administrator can initiate | same | official | 2026-12-10 |
| Connect menu path | Setup > Channels > Business Messaging > WhatsApp > Details > Integrate (then log in with Business Manager, pick business/WABA/profile, verify number, save) | same | official (page text; other article versions exist) | 2026-12-10 |
| Template menu path | Setup > Automation > Actions > WhatsApp Notification tab > WhatsApp Templates > + New WhatsApp Template | same | official | 2026-12-10 |
| Template categories | Utility (transaction-related) and Marketing (promotional) | same | official | 2026-12-10 |
| Template approval | saved template goes to Meta for review; only Meta-approved templates can be sent; approval time varies; cannot be edited while in review or after approval | same | official | 2026-12-10 |
| 24-hour rule | CRM users can reply within 24 hours of receiving a customer message; businesses can't start a one-to-one chat except via approved templates (page says only customer initiates; templates open it) | same | official | 2026-12-10 |
| Zoho side of cost | messages sent by the company are charged; credits bought under Setup > Channels > Business Messaging; auto-recharge available; no rates listed on the help page | same | official | 2026-12-10 |
| Zoho help page pricing wording is outdated | says Meta charges "per conversation" | same | official (outdated) | 2026-12-10 |
| Meta pricing model | per delivered message, by category + recipient country code; conversation-based pricing replaced 1 Jul 2025; user-to-business messages free | https://developers.facebook.com/docs/whatsapp/pricing | official (Meta) | 2026-12-10 |
| Customer service window | 24 h window opens when user messages you; non-template messages only while open | same | official (Meta) | 2026-12-10 |
| Free entry point window | up to 7 days from a Click-to-WhatsApp ad, if you reply within the 24 h window | same | official (Meta) | 2026-12-10 |
| 2026 Meta changes | from 1 Oct 2026: 1,000 free service messages/month per business phone number; utility messages in an open service window are charged again; rate-card update 1 Jan 2027 (USD, INR, IDR, Colombia) | same | official (Meta) | 2026-12-10 |
| Sending from automation | approved templates can be added as actions in Workflow Rules, Blueprint and Journey Builder; manual send from a record via dropdown next to Send Email > "Send WhatsApp Template" | Zoho help page above | official | 2026-12-10 |

### Answer to "is it free?" (safe wording)
The integration itself is included in the trial and all paid CRM editions, but it is not free to use: Zoho charges for messages you send (credits) and Meta charges per message; exact rates are not on the Zoho help page, so quote none.

## Not verified -> not used
- Any Zoho per-message credit price or Meta rate for a specific country (not opened; Meta rate cards not read).
- Whether the Free CRM edition has WhatsApp (page says trial + paid only).
- Whether Zoho passes Meta fees through at cost or adds markup.
- Menu paths in newer CRM UI versions (several article versions exist; used only the opened page's path, recheck on a real account).
- Zoho marketing page zoho.com/crm/whatsapp-integration/ (404).
- Third-party review/cost comparisons.

## Real questions people ask
1. Is Zoho CRM WhatsApp integration free? - search-derived topic from calendar entry (9/10 Dec); not seen as a verified PAA box
2. Which Zoho CRM edition do I need for WhatsApp? - help.zoho.com article scope (answered above); PAA not verified
3. Do I need Meta Business verification? - prerequisites section of the Zoho help article
4. Why can't I message a customer first / what is the 24-hour rule? - Zoho help article + Meta pricing docs
5. How do template messages get approved? - Zoho help article
6. Can I send WhatsApp automatically from a workflow? - Zoho help article (Workflow Rules/Blueprint/Journey Builder)
Note: items 2-6 are questions the sources answer, not confirmed Google PAA/forum entries; check doubts_bank.yaml before labelling them "real".

## Script plan (12 Dec 2026, long video `zoho-crm-whatsapp-setup`)
- Structure: `before-after-demo` (the "before" = can't message customers first / manual chasing, the "after" = automatic WhatsApp from a workflow, built step by step). Chosen because rapid-faq/step-by-step/teardown/myth-vs-fact were the last 4 long videos. Hook type: result-first (answer in the first 15 s).
- Doubts answered (doubts_bank zoho_crm_whatsapp): (1) is it free - ch1; (2) what first (BM / verified business / WABA / unused number / templates) - ch2-4; (3) native vs SalesIQ vs Marketplace - ch5, only documented facts, no invented differences; (4) automatic from a CRM workflow - ch6. Also covers zoho_crm_whatsapp_new (edition, verification, template approval).
- Title: "Zoho CRM WhatsApp Integration: Setup, Templates and Automation (Step by Step 2026)" (keyword in first 40 chars). Thumb: WHATSAPP / SETUP / NOT FREE.
- Extra facts opened 12 Dec 2026 from help.zoho.com: only admin initiates; number unused, no migration; Integrate screen choices (number, nickname, Leads/Contacts, assign users/groups/roles); Terms + Commerce Policy review; trial + all paid editions. SalesIQ path (Settings > Messaging Channels > WhatsApp > Add) and Go4WhatsUp by Inwizards come from doubts_bank found_in notes only.
- Real screens: crm/webforms (Channels area), crm/leads_list x2, crm/workflow_rules (Workflow Rules, Create Rule, Execute On, Actions, Status). No Business Messaging screen exists, shown as flow2/checklist.
