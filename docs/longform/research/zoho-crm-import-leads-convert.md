# Research: Zoho CRM - import leads from CSV/Excel, then convert a lead to contact + account + deal - checked 2 Jan 2027
Video id: zoho-crm-import-leads-convert | Publish: Mon 4 Jan 2027 18:30 IST | Shorts: w0104a-crm-import-leads-csv (cta-c), w0104b-crm-convert-lead-what-happens (cta-a)
Pages opened with WebFetch on 2 Jan 2027 (help.zoho.com). Zoho has a NEW and a CLASSIC import tool; the help text below for steps = NEW tool; limits differ (see F5/F6). Tell viewers to trust the number on their own import screen.
Title: "Import Leads into Zoho CRM from CSV or Excel, Then Convert a Lead to a Deal (2027)"

## Real questions the video answers (where found)
1. How do I import leads from Excel or CSV into Zoho CRM? - Zoho help "Import data into a CRM module"; title-style search
2. How do I stop duplicate leads during import (skip / update)? - Zoho help + FAQ "How can I avoid duplicates between Leads and Contacts?"
3. What are the import limits (file size, rows) for my edition? - Zoho help (new and classic tool differ)
4. How does field mapping work, what if a column is not mapped / a required field is empty? - Zoho help import pages
5. How do I convert a lead to a contact, account and deal, and is it optional to create a deal? - Zoho help "Converting Leads" + Leads FAQ
6. Can I undo a lead conversion? - Zoho Leads FAQ ("Leads, once converted, cannot be reverted")

## Fact table
| # | Fact | Value | Source URL | Class |
|---|---|---|---|---|
| F1 | Import path (new tool) | Open the module (e.g. Leads), click the down arrow next to Create Lead, choose Import Leads. Import History: Setup > Data Administration > Import > Import History | https://help.zoho.com/portal/en/kb/crm/data-administration/import-data/articles/import-data-into-a-crm-module | official |
| F2 | Steps (new tool) | Upload (drag/drop or Browse; Charset default Auto-Detect; optional Notify Email) > Next > choose layout and action > Next > map files (Map File, dropdown per column) > Save and Next > post-import actions > Submit | same | official |
| F3 | Actions | Add as new / Update existing [records] only / Both | same | official |
| F4 | Duplicates | Add as new: pick a unique CRM field; rows whose value already exists are skipped. Update only: unique field finds existing records, none created. Both: adds missing, updates matches. Can skip updating empty values so existing data is kept (no exact label given) | same | official |
| F5 | Limits (new tool) | CSV, XLS, XLSX (VCF only for Leads, Contacts, Users); max 25 MB; max 500 columns; rows: Free 1,000; Standard / Zoho One Standard 20,000; Professional 50,000; Enterprise / Zoho One Enterprise 100,000; Ultimate / CRM Plus 200,000; Users module 1,000 | same | official |
| F6 | Limits (classic tool) | CSV: Standard 10 MB / 10,000 rows; Professional 10 MB / 20,000; Enterprise 25 MB / 30,000; Ultimate 25 MB / 50,000; Free 5 MB; XLS/XLSX/VCF max 5,000 records per batch; once started an import cannot be cancelled | https://help.zoho.com/portal/en/kb/crm/data-administration/import-data/articles/import-data | official (classic) |
| F7 | Mapping options | Auto Map (review it), Replace Empty Values, Assign Default Value, Create New Fields | F1 page | official |
| F8 | Post-import | "Assign owner based on Assignment rules" (choose a rule); "Enable Manual [Record] Approval"; "Trigger automation and process management for imported records"; follow-up tasks only when automation is unchecked; accept anti-spam policy > Submit | F1 page | official |
| F9 | Prep (classic page) | Profile needs Import permission (else the link is hidden); first row = column names; mandatory fields (Last Name for Leads) must be mapped and filled; >10 consecutive blank rows = end of file; dropdown values should already exist; no <script> tags | F6 page | official (classic) |
| F10 | Avoid lead/contact duplicates | Set Email on Leads to "Do not allow duplicate values" under Setup > Customization > Modules and Fields | https://help.zoho.com/portal/en/kb/crm/faqs/sales-force-automation/lead-management/articles/faqs-on-leads-management | official |
| F11 | Convert steps | Leads tab > select lead > on Lead Details click Convert > on Convert Lead page create a new account and contact or add to existing ones > optionally create a deal: fill mandatory Deals fields (Deal Name, Closing Date, Stage, Pipeline, Contact Role/Lead Source if required, owner of new records) > Convert. Needs the "Convert Leads" permission | https://help.zoho.com/portal/en/kb/crm/sales-force-automation/leads/articles/convert-leads | official |
| F12 | Duplicate search on convert | Looks at unique fields on Contacts/Accounts first, then lead email, company name, lead name (name only if email and company empty); you can add to an existing contact/account or create new | same | official |
| F13 | After convert | Permanent, cannot be reverted (also Leads FAQ: converted leads appear in the "My Converted Leads" view). Account is created only if the lead has a Company Name. Notes go to the deal (copy in account and contact); without a deal they stay in the contact. Tags carry over. Lead values fill contact fields only if empty. Validation rules are not checked during conversion | same + FAQ | official |
| F14 | Field mapping on convert | Setup > Customization > Modules and Fields > Leads > Layouts tab > More icon > Lead Conversion Mapping; map lead field to Account / Contact / Deal or None; only similar type and length | same | official |
| F15 | Mass Convert | Leads tab > select leads > More icon > Mass Convert; Contact and Account ticked by default, Deal optional (Deal Name); owner defaults to lead owner; subform mapping not applied | same | official |
| F16 | Deal optional | FAQ: a lead can be converted without a deal (checkbox on Convert Leads page). NOTE: FAQ label "Do not create a new Deal upon Conversion" vs help page label "Create a new Deal for this Account" - labels differ between pages | FAQ + F11 page | official (label conflict) |

## Chapter outline (8-10 min)
1. Hook: a file of 2,000 leads -> clean leads, no duplicates 0:40
2. Prepare the file (headers, Last Name, dropdown values, limits) - board/checklist
3. Start the import (Leads > arrow beside Create Lead > Import Leads) - REAL crm/leads_list, click "Create Lead" (honest: shows the button the arrow sits on; say the arrow aloud), rest boards
4. Add as new / Update / Both + unique field (duplicates) - compare board
5. Map fields, Auto Map, Replace Empty, Default Value, post-import options - flow2 board
6. Limits by edition (new vs classic tool) - dates/stat board; read the limit on your own screen
7. Check the result + Import History - board
8. Convert one lead: Convert button, account/contact, optional deal - boards + REAL crm/leads_list ("Lead Name" to open a lead)
9. What happens after (irreversible, account only with Company Name, notes) + Lead Conversion Mapping + Mass Convert - checklist
10. Recap 0:30

## Real screens
- crm/leads_list (India sample org): targets Create Lead, Filter, Sort, Lead Name, Company, Email, Phone, Deals, Contacts. No Import menu, no Convert page, no import wizard, no mapping screen -> boards.

## Not verified -> not used
- Any "Import Leads" dropdown screenshot; exact position of the arrow (help says "down arrow next to Create Lead") -> said, not shown.
- Exact label of the skip-empty-values option in the new tool (page gives none) -> "skip empty values", no quote.
- Lead Source / Assign Lead Source option (new-tool page silent; third-party/community only) -> not used.
- Third-party claims (Overwrite needs Enterprise, "15% risk", row caps of guides) -> not used.
- Whether your org uses new or classic import -> tell viewers to check their screen.
- Trigger-automation limit (10,000 rows, classic) -> only mentioned as classic.
- Deal checkbox label (conflict F16) -> say "deal is optional", do not quote the label.
- Email-duplication edge case when converting (subordinate users) -> not used.

## Script plan
- Structure: before-after-demo (fits a feature demo: painful 2,000-row retyping -> one import -> convert). Hook type: result-first (answer in first 15 s). Rotation checked by the brain; other parallel scripts use step-by-step-tutorial and myth-vs-fact.
- Doubts answered: import how-to (ch 2), duplicates (ch 3 + FAQ email tip), limits new vs classic (ch 5), mapping (ch 4), convert + optional deal (ch 6), undo (ch 7).
- Real screens: 3 PODCAST scenes on crm/leads_list (Create Lead/Lead Name/Company; Filter/Sort/Email; Lead Name/Phone/Create Lead). Wizard, mapping, Convert page = boards. Mid-video re-hook = s10 (limits). Next video: CRM web forms long.
