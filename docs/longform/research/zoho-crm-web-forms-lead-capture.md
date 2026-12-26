# Zoho CRM web forms: capture website leads automatically - fact sheet (researched 2026-12-25)
Calendar: long Mon 28 Dec 2026, 18:30 IST. Every page below was opened with WebFetch on 2026-12-25 (never from a search snippet alone).
Sources: [A] https://help.zoho.com/portal/en/kb/crm/generate-leads/web-forms/articles/set-up-web-forms (also opened via /portal/kb/articles/set-up-web-forms)
[B] https://help.zoho.com/portal/en/kb/crm/faqs/channels/articles/faqs-webforms
[C] https://help.zoho.com/portal/en/kb/crm-nextgen/connect-with-customers/webforms/articles/nextgen-web-form-auto-response-rule
[D] https://help.zoho.com/portal/en/kb/crm-nextgen/manage-crm-data/record-management/articles/nextgen-approve-records
[E] https://help.zoho.com/portal/en/kb/crm/automate-business-processes/assignment-rules/articles/set-assignment-rules
[F] https://help.zoho.com/portal/en/community/topic/web-to-lead-form-not-working (Zoho Community thread)

## Facts
| fact | value | source | official/secondary |
|---|---|---|---|
| Menu path | Setup > Channels > Webforms | A, B, C | official |
| Who can use it | users with the Manage Webform permission | A | official |
| Modules | Leads, Contacts, Cases, custom modules; team modules need Professional or above | A | official |
| Create | Setup > Channels > Webforms, choose the module in the drop-down, click New Form, enter Form Name + Module, continue to the builder | A | official |
| Builder | drag and drop fields, WYSIWYG editor for font, background colour, label alignment, form width; Preview button | A | official |
| Default fields | Leads / Contacts: Last Name, Email, Phone. Last Name cannot be removed (Leads / Contacts); Cases: Subject cannot be removed | A | official |
| Custom fields | must be created in the module first, then dragged in | A, B | official |
| Field types | Text, Integer, Percentage, Decimal, Currency, Date/Time, Email, Phone, Pick List, URL, Text Area, Checkbox, Multi-select Pick List; Lookup, Auto Number, Formula NOT supported | B (FAQ 15) | official |
| Mandatory / hidden fields | field Settings icon > "Mark as required field" > Done; "Mark as hidden field" + value > Done; hidden values are submitted but not shown | A | official |
| Lead source per form | drag the Lead Source field, Settings, mark hidden, enter a default value per form (example "Website" or "blog") | B (FAQ 9) | official |
| Buttons | default Submit and Reset, can be renamed | A | official |
| Form Location URL | page that hosts the form, starts http:// or https://; only submissions from that domain accepted; "*" accepts any location; max 255 characters (else "undefined" appears when generating code); counts per plan: Standard and Professional 5, Enterprise 10, Ultimate 20, Developer 5; Link format ignores it | A, B | official |
| Domain mismatch | "Nothing is captured if the domain doesn't match the URL hosting the form" | B (FAQ 5) | official |
| iFrame trap | Community reply (undated body, moderation note 23 Jun 2025): on WordPress / Google Sites the form sits in an iFrame, so the iFrame source URL differs from the page URL; entering the page URL means submissions are not fetched; fix = enter the iFrame source URL or an asterisk | F | official (Zoho Community, moderator-style note, author not named) |
| Assign Owner | pick a specific user (all records go to him) or an assignment rule (create or select, including Round Robin) | A | official |
| Without a rule | FAQ: create an assignment rule before setup, "otherwise records go to the admin" | B (FAQ 1) | official |
| Assignment rule path | Setup > Automation > Assignment > Create Assignment Rule | E | official |
| Assignment rule applies to | records created through import, Webform and API; NOT records created manually | E | official |
| Round robin | "When multiple users are selected, the records will be assigned based on the round-robin pattern" (users, roles or groups) | E | official |
| Assignment rule steps | module, rule name, description; all records or criteria; type by category (users / roles / groups) or by condition; optional availability check (online status, shift timing); optional follow-up task; default user for records that cannot be assigned | E | official |
| Notify owner | "Notify [Record] Owner": choose an email template; internal notifications come from notifications@zohocrm.com | A | official |
| Acknowledge Visitor | sends an email to the person who submitted; choose From and Reply to; either an existing auto-response rule (no match -> the acknowledgement template is sent) or a default template for all visitors | A | official |
| Auto-response rules path | Setup > Channels > Webforms > Auto-Response Rules tab > Create Rule | C | official |
| Auto-response rule steps | rule name + module > Next; Rule Entry page: define criteria, Select Template (or + Create Template), From field, optional Add Reply, choose sender source (account email, organization email, record owner, another user); Done; Add Condition for more (up to 25 conditions per rule, 25 criteria each); Reorder conditions; Save to activate | C | official |
| Auto-response limits | Free 1, Standard 5, Professional 10, Enterprise 20, Ultimate 25 rules | C | official |
| Several rules at once | "You can create several rules for different webforms tied to the same CRM module, and run several at once" (older FAQ B says only one active at a time - conflict; the newer page C is used and the video says the older FAQ differs) | C vs B (FAQ 16) | official |
| Disable / delete | toggle beside the rule; a disabled rule does not work for its webform until re-enabled; deleting a rule tied to a webform disables the Acknowledge Visitor option on that form | C | official |
| Spam protection options | Standard captcha, reCAPTCHA, file upload, script / iFrame embed codes: paid editions only. Standard Captcha = Advanced Fields, "helps block automated spam" | A | official |
| reCAPTCHA | only reCAPTCHA v2 ("I'm not a robot" checkbox); register the site with Google reCAPTCHA first; in reCAPTCHA Settings enter Label, Site Key, Secret Key, theme Default or Dark, tick acknowledgement, Save; one reCAPTCHA per webform; registered domain must match the Form Location URL; for iFrame embeds disable domain validation | A | official |
| Spam Possibility slider | set the score above which records are held for manual review; default tolerance 90-100%; held records appear under Awaiting [Module]; there you can review values, merge duplicates, edit failed records, block IPs | A | official |
| Double Opt-in | needs the primary email field on the form; confirmation email; record added only after confirmation; Customize Email Template / Customize Confirmation Page; Splash Message not available with it; to add to an existing form toggle Enable Double Opt-in, Save, republish the code | A | official |
| Request for Approval | if on, records wait for approval before they enter the module; if off, they go straight into the module | A | official |
| Where waiting records are | module tab > ellipsis (...) > Awaiting Leads (label changes per module) > Awaiting Approval; categories Awaiting Approval, Duplicate, Validation Failed, Email Parser Records, Blocked | D | official |
| What lands there | all submissions from a webform set to manual approval + submissions whose spam score is in the configured range; Validation Failed = webform records that fail an active validation rule | D | official |
| Who can approve | users whose profile has the Approve records permission (A: "Approve Web-to-Leads/Contacts/Cases") | A, D | official |
| How to approve | open a record > Approve; Edit and Approve (then Save and Approve); Change Owner and Approve; duplicates: Merge | D | official |
| Reject | page describes no "reject" button; closest = Delete (permanent) and Block IP (stops future submissions from that IP, only for records with a spam score); View Blocked IPs > Unblock IP; blocked records deleted after 90 days | D | official |
| Publish formats | Source code (HTML), Embed, iFrame (also add the script to the page head tag), Link (shareable URL), QR code (Enterprise and above) | A | official |
| Publish rules | form must be on an active web server, will not work from a desktop file; keep the hidden inputs xnQsjsdp, xmIwtLD and actionType | A, B | official |
| Edition notes | link format: all paid editions + developer; script / iFrame embed codes, standard captcha, reCAPTCHA, file upload: paid editions only; QR: Enterprise and above | A | official |
| WordPress | generate the form, choose the WordPress tab, copy code, paste in the WordPress HTML editor, preview, publish; for source code keep the hidden fields | B (FAQ 11) | official |
| Troubleshooting checklist (hosted form not working) | switch HTTP references to HTTPS; keep the three hidden fields; third-party sites may alter special characters; check whether records wait for approval; confirm you have permission to view the assigned user's records; verify the domain name ("*" accepts any); confirm the form is active | B (FAQ 7) | official |
| Activate / deactivate | Webforms page, click the form's Status icon; to deactivate click it again and confirm "Deactivate now" | B (FAQ 8) | official |
| Why leads not under Leads | approval may hold them (old wording "Manual Approval" under Lead Assignment; newer article calls it "Request for Approval") | A, B (FAQ 13) | official |
| Emails to new leads | FAQ: there is no automatic email generator for leads; capture with web forms and "create a workflow rule to send emails" | B (FAQ 21) | official |
| File upload | up to 3 files, combined within 20 MB; if exceeded, submission blocked and no record is created | A | official |
| Privacy Policy checkbox | Advanced Fields: form submits only if the box is checked | A | official |
| Cookie consent / visitor tracking | optional; not used in the video beyond one mention | A | official |

## Real user questions (doubts) answered
1. "Why is my Zoho CRM web form not creating leads?" - Zoho Community thread "Web to lead form not working" (user on the free plan: form on his site, no error, no leads, nothing in approval) + Zoho FAQ 7 / 13.
2. "How do I add a Zoho CRM web form to my website / WordPress?" - Zoho FAQ 11 + help article.
3. "How do I send an automatic reply when someone fills my Zoho CRM form?" - Zoho FAQ 16 + auto-response rules article.
4. "How do I stop spam on a Zoho CRM web form (captcha)?" - Zoho help article (captcha / reCAPTCHA / Spam Possibility) + Awaiting Leads.
5. "How do I assign web form leads to salespeople automatically (round robin)?" - Zoho assignment rules help.
(Found_in: Zoho Help + Zoho Community, opened 25 Dec 2026; not Google PAA-confirmed.)

## Not verified -> not used
- Prices of Zoho CRM editions (not needed; video says which features are paid-edition only, no amounts).
- Whether the Free edition has webforms at all: the auto-response table lists a Free row (1 rule), but the setup article does not name the Free edition for webforms -> script says "Zoho lists a Free row for auto-response rules" only; the user in the Community thread used the free plan, not quoted as proof.
- Maximum number of webforms per account and fields per form: Zoho's page says it does not cover them.
- Default Lead Source for webform leads: the pages do not say -> script says Zoho does not say, use a hidden Lead Source field.
- Exact "reject" button for held records: not documented (Delete / Block IP only).
- Bulk approve: not documented.
- The exact look of the form builder, Form Details screen and Awaiting Leads screen: no screenshots exist in assets/screens (only the empty Webforms page, Leads list, Workflow Rules list) -> boards for those parts, the video says so.
- WordPress plugin "Zoho CRM Lead Magnet" (wordpress.org, third party / not on a Zoho help page I opened) -> not used.
- Zoho Sites "Add > Element > Forms > CRM Form" (seen only in a search snippet, page not opened) -> not used.
- The Community moderation note's author (not named) -> the video says "a Zoho Community reply".
- Zapier / Unbounce approval-queue behaviour, forum complaints -> not used.
- Anything about GDPR / consent law -> not claimed; only the Zoho feature names.

## Script plan
- Structure: before-after-demo (Gaurav's order). Last 4 longs in structures-used.md: deadline-countdown, step-by-step-tutorial, comparison-verdict, myth-vs-fact (before-after-demo last used 21 Dec) -> allowed. WHY: the feature is a pure before (someone copies website enquiries into CRM by hand) -> after (form fills Leads, assigns owner, replies to the visitor) transformation.
- Hook type: result-first / question mix: "Someone fills your website form. A lead appears in Zoho CRM, owned by the right person, and the visitor gets an email - with no copy-paste." Last long was number (bigin) -> different. Proof: Zoho help pages opened 25 Dec 2026.
- Loop opened in hook: "the form that says submitted and creates nothing - one reason is in the embed step" -> closed in chapter 7 (iFrame URL). Mid-video re-hook at the start of the spam chapter ("the part nobody tells you: a form without protection...").
- Title: Zoho CRM Web Forms: Capture Website Leads Automatically (Step by Step 2026). Options: (1) this one; (2) Zoho CRM Web Form Not Creating Leads? Build, Embed and Fix (2026); (3) How to Add a Zoho CRM Web Form to Your Website (2026). Picked 1 (search keyword first 40 chars, promise = automatic leads). Thumb: ZOHO CRM / WEB FORM / AUTO LEADS, pill "NO COPY-PASTE".
- Real screens: crm/webforms (New Form, Webforms tab, Auto-Response Rules), crm/leads_list (Lead Name, Filter), crm/workflow_rules (Create Rule, Execute On) for the "extra email from a workflow" aside. Builder / form details / Awaiting screens are boards.
- Outro next video: zoho-crm-whatsapp-automation ("Zoho CRM WhatsApp Automation: Send Approved Templates from Workflow Rules (2026)", live 22 Dec): lead arrives -> workflow rule.
