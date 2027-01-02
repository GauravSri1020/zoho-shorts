# Research: Zoho Voice + Zoho CRM click-to-call and call logs (UAE / Saudi / India availability) - checked 2 Jan 2027
Video id: zoho-voice-crm-click-to-call | lane: DAILY-LANE long (no calendar Shorts) | for queue/long when a free day exists
Pages opened with WebFetch on 2 Jan 2027. Help pages are the Zoho Voice help (zoho.com/voice/help); CRM screens in assets/screens are a sample INDIA org.

## VERDICT on the topic
HOLDS for: what Zoho Voice is, plans, how to integrate with CRM (two routes), click-to-call, call logs.
DOES NOT HOLD for the Gulf angle: no official page opened names UAE or Saudi Arabia (numbers page, number-purchase page, FAQ, pricing, home). India: Zoho's FAQ says you cannot use Zoho Voice from India to call inside India (DoT) and Zoho does not provide Indian numbers. => Do NOT title or promise "UAE / Saudi numbers". Title on CRM click-to-call; the country part is a short, honest chapter ("check the Numbers module, ask support").
Replacement topic if this is judged too thin: zoho-crm-telephony-phonebridge (not researched) - only if Gaurav wants a Gulf-relevant phone topic.

## Title (<=100, keyword first)
Chosen: **Zoho Voice + Zoho CRM: Click-to-Call and Call Logs Setup (Step by Step)** (73 chars)
Alt: Zoho CRM Click to Call With Zoho Voice: Setup, Call Logs, Plans Explained

## Fact table
| # | Fact | Value | Source URL | Class |
|---|---|---|---|---|
| F1 | What it is | Cloud-based VoIP phone system for small and mid-sized businesses: virtual business numbers on any device, extension calling, local and toll-free numbers from multiple countries, pay-as-you-go voice credits, no special equipment | https://www.zoho.com/voice/ | official |
| F2 | CRM integration claim | "Seamlessly integrate your Zoho Voice phone system with CRM and helpdesk systems"; ZDialer browser extensions "Place calls with a single click" | same | official |
| F3 | Route 1: Telephony marketplace | Zoho CRM > Setup > Channels > "Telephony" > "Telephony Marketplace" > select Zoho Voice > Install > "Setup Zoho Voice" prompt (all users or specific users) > Install. Then Zoho Voice > Settings > Zoho Telephony > select CRM portal > "Integrate Product" > import agents. Assign outgoing numbers on the "Call Config" page (calls work in CRM only after numbers are assigned to admins and telephony agents). Only super admins / admins can configure. | https://www.zoho.com/voice/help/zoho-crm-telephony-integration.html | official |
| F4 | Route 1: click-to-call + logs | Click-to-call button next to phone numbers in CRM for agents with an assigned outgoing number. Call logs in the CRM "Calls" module, updated automatically; notes added under Call Disposition saved to the call log entry. | same | official |
| F5 | Route 2: native (ZDialer) | Install ZDialer (Chrome, Firefox, Edge) > Zoho Voice "Integration" module > "Integrate" under Zoho CRM > Next > select CRM portals > Submit > Next > choose users > Import > Next > department and role > Save > Next > Manage Numbers > "Add Number" > Submit > confirm "Post Call Logs to Zoho CRM" is enabled (optional "Post Call Summary to Zoho CRM" for Call Intelligence summaries) > "Complete Integration". Every phone number in CRM web interface then shows a click-to-call icon. ZDialer is required for click-to-call, dial pad and incoming pop-ups. | https://www.zoho.com/voice/help/zoho-crm-native-integration.html | official |
| F6 | Licences on route 1 | Basic plan: imported agents become licensed Zoho Voice users (email invite). Standard / Contact Center: imported agents are free Telephony users, no Zoho Voice web app, they use ZDialer mobile app and browser extensions. Source lists no Zoho CRM edition requirement. (Another help page says the Zoho Telephony integration is only in Enterprise Telephony Standard plan - sources differ, see below.) | F3 page; https://help.zoho.com/portal/en/kb/zoho-voice/zoho-voice-faqs/articles/zoho-voice-frequently-asked-questions | official |
| F7 | FAQ on CRM integration | Integration offers "limited features like click-to-call, call pop-ups, call notes, etc."; admin can "download call logs and reports" in the Zoho Voice admin portal (Enterprise Telephony Standard) | FAQ above | official |
| F8 | Number types | Personal, Personal Unlimited, Local, Toll-Free. Personal = one user, one call at a time; Local shareable, multiple calls at once; toll-free reachable inside the country only, reachability from other countries not guaranteed; outbound calls cannot be made from toll-free numbers (pricing page). | https://www.zoho.com/voice/help/numbers.html ; https://www.zoho.com/voice/pricing.html | official |
| F9 | Buying a number | Zoho Voice left menu > Numbers > filter by type or country > Search > Buy Number > Continue > Display Name > attach proof of address > optionally assign agents > Buy (credits) > Zoho Voice support verifies and approves. "Numbers cannot be purchased while on a trial period using free credits." Some regions need extra documents (ID/passport); contact support@zohovoice.com first. | https://help.zoho.com/portal/en/kb/zoho-voice/setup/articles/number-purchase | official |
| F10 | Documents | All number types: local address proof for the area code + Business Registration Letter; some countries extra documents. "100+ area codes worldwide". | numbers.html | official |
| F11 | India | "you cannot use Zoho Voice from India to make calls inside India as it is restricted by the DoT. We don't provide Indian numbers either." Users outside India can use another country's number to call Indian numbers. | FAQ above | official |
| F12 | UAE / Saudi | Not mentioned on home, pricing, numbers, number-purchase or FAQ pages -> availability NOT verified. | - | not verified |
| F13 | Data centres | Home page: US, EU, IN, AU available, CA being set up. Older FAQ line: "available only in the US data center as of now" - contradicts; home page used, FAQ line dropped. Users in IN/AU cannot use the same email as in the US version (pricing page note). | https://www.zoho.com/voice/ | official (conflict noted) |
| F14 | Plans (two editions) | Enterprise Telephony: Solo (free base, 250 outgoing free minutes for additional users), Basic (1,000 incoming + 250 outgoing per licence), Standard (per admin incl. 10 telephony agents; agents use Zoho apps), Contact Center (2,500 incoming + 500 outgoing, one free local number per licence). Business Phone: Solo, Team (up to 10 users), Office (up to 30), Corporate (up to 100). Free minutes vary by data centre. | https://www.zoho.com/voice/pricing.html | official |
| F15 | Prices | Page text shows NO currency amounts; the credit value is blank; only credits are quoted (number rental: local 1, toll-free 2, personal 3, mobile 5, unlimited 10 credits/month). Trial 15 days, no card. Credits non-refundable. Zoho Voice is not included in Zoho One. | same | official |
| F16 | Unlimited calling | "Truly Unlimited Plan" only in US, Canada, Mexico, UK and 10 other EU countries named on the pricing page; "14 countries" on home page | same + home | official |

## Real questions (where found)
1. How do I set up click to call in Zoho CRM with Zoho Voice? - Zoho Voice help "Zoho CRM - Telephony Integration" / "Native Integration" titles (Google results 2 Jan)
2. Where do call logs show in Zoho CRM? - same help pages (Calls module, "Post Call Logs to Zoho CRM")
3. Does Zoho Voice work in the UAE / Saudi Arabia? - typed-query style (Gulf audience); search 2 Jan found no official answer -> video must say "Zoho's pages do not list it"
4. Can I use Zoho Voice in India? - Zoho Voice FAQ (DoT answer)
5. How much does Zoho Voice cost / is there a free plan? - pricing page (Solo = free base, credits)
6. Difference between ZDialer native integration and Zoho Telephony (PhoneBridge)? - the two Zoho help pages above

## Chapter outline (7-9 min)
1. HOOK + what Zoho Voice is, and the 2 ways to connect to CRM (0:00-1:15). Board: two-route diagram.
2. Route 1, Telephony marketplace, step by step (1:15-3:30): F3. Board: checklist (no Telephony screen exists).
3. Route 2, ZDialer native route (3:30-5:30): F5 incl. "Post Call Logs to Zoho CRM". Board: checklist.
4. Make a call and find the log (5:30-6:30): click-to-call icon, Calls module, Call Disposition notes (F4). Screen: crm/leads_list (Phone column, Create Lead, Deals in sidebar) to show where phone numbers live - do not claim the icon is visible in the screenshot.
5. Numbers and countries (6:30-7:45): numbers types, proof of address, trial cannot buy (F8-F10), India rule (F11), UAE/Saudi: "not listed on Zoho's pages - ask support before paying" (F12).
6. Plans without prices (7:45-8:30): Enterprise Telephony vs Business Phone, credits, trial 15 days (F14-F15). OUTRO.

## Boards vs real screens
- Real (assets/screens/index.yaml, sample India org): crm/leads_list (targets: Create Lead, Filter, Sort, Phone, Deals, Contacts, Reports, MCP Server, Search records), crm/workflow_rules, crm/webforms, crm/mcp_server, crm/api_names. NO Setup > Channels > Telephony screen, NO Zoho Voice screen, NO Calls module screen.
- Boards for everything in Zoho Voice and the Telephony setup: flow2 (two routes), checklist (F3 / F5 steps), number-types table, plans table (limits only).

## Not verified -> not used
- UAE / Saudi availability (numbers, regulatory approval, prices) -> not claimed; video says it is not listed.
- Any price in AED / USD / INR; credit-to-currency value (blank on page) -> not used; only credit numbers and "check pricing for your region".
- Conflict: one Zoho page says Telephony integration needs Enterprise Telephony Standard only; the CRM help page describes Basic and Contact Center too -> say "depends on your Zoho Voice plan, check the pricing page"; no edition claim.
- Zoho CRM edition required (source silent) -> not stated.
- Call Intelligence / AI summaries beyond the setting name "Post Call Summary to Zoho CRM" -> not used.
- WhatsApp / Telegram channels, Power Dialer, BYOC -> not covered.
- Third-party provider pages (CloudTalk, FreJun, globalcallforwarding) -> not opened / not used.

## Script plan (2 Jan 2027)
Structure: rapid-faq (last rapid-faq long was workflow-rules-vs-blueprint same day; this topic is six separate real questions, the natural fit). Hook type: number ("two ways", 15-day trial).
Doubts answered, one chapter each: Q1 set up click to call (both routes), Q2 where call logs show, Q3 Telephony vs ZDialer (PhoneBridge question), Q4 numbers and countries (UAE/Saudi: "not listed on Zoho's pages, ask support"), Q5 India (DoT), Q6 cost (credits and limits, no prices).
Visuals: 3 PODCAST on crm/leads_list (Phone+Lead Name, Contacts+Deals+Search records, Create Lead+Phone), boards for all Zoho Voice screens. Next video: Zoho CRM Web Forms (lead capture).
