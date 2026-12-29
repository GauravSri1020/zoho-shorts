# Research: Zoho Books + Zoho CRM integration (evergreen long, queue) - checked 2026-12-29
Sources opened with WebFetch on 2026-12-29: Zoho Books help "Zoho CRM integration" and "Zoho Books integration in Zoho CRM". Anything not in this table is NOT used.
Doubts (derived from what the pages leave unclear + a Zoho Community thread title seen in search, not confirmed PAA): invoices not syncing; duplicates; how often sync runs; delete in CRM; disable vs delete.

## Script plan
Structure: `mistakes-to-avoid` (last 4 longs: myth-vs-fact, deadline-countdown, timeline-update, case-story). Why: the topic is full of traps (connect != invoices sync). Hook: contrarian ("connecting syncs only 3 modules"). Packaging: title keyword first "Zoho Books + Zoho CRM Integration"; thumbnail "WHAT SYNCS? 5 MISTAKES".

| # | Fact | Value | Source | Type |
|---|---|---|---|---|
| 1 | Connect | Books Settings > Zoho Apps (Integrations) > Connect next to Zoho CRM > Select Organization > pick org > Save; default two-way sync | https://www.zoho.com/books/help/integrations/crm-integration.html | Zoho |
| 2 | Shared at setup | org name, email, country, all Books users' details | same | Zoho |
| 3 | Currency | multi-currency in CRM: CRM base currency must match Books | same | Zoho |
| 4 | Multi-org | several Books orgs to one CRM org: one-way CRM to Books only | same | Zoho |
| 5 | Modules | Customers, Vendors, Items (= CRM Products); Settings > Zoho Apps > Show Details > Configure Module to be Synced > Configure Now | same | Zoho |
| 6 | Customers | Accounts = Business, Contacts = Individual, or Accounts + Contacts; Fetch from CRM or Sync both ways; duplicates by Account Name vs Customer Display Name: Clone / Overwrite / Skip; view; field mapping; Save and Sync / Later | same | Zoho |
| 7 | Transactions | not synced at integration; Sync Transaction Modules > Enable; Quotes/Invoices/SO/PO appear in CRM Zoho Finance module; only Zoho Finance module transactions sync; CRM native modules do not (custom function option, CRM support) | same + crm-books-integration.html | Zoho |
| 8 | Owner | CRM Record Owner = Books Salesperson | same | Zoho |
| 9 | Timing | new records every 2 hours after first sync; transactions instant; Instant Sync, Show Sync History, Pause/Resume, Edit; More > Re-sync Contact from Zoho CRM; CRM delete does not delete in Books | same | Zoho |
| 10 | View in Books | Sales > Customers > All Customers filter > CRM Customers; Advanced Customer Search in Customer Name > Zoho CRM > Search | same | Zoho |
| 11 | Associate Potential | invoice > Associate Potential field; needs Finance modules enabled and deal linked to account | same | Zoho |
| 12 | Automation | Show Details > Change Preference (Automate): Create Quote (Draft), Approve Quote (+ invoice per preference), Decline on Closed Lost; invoice on won, voided on lost; data carried: customer from Account/Contact, Salesperson = Deal Owner, item name = Deal Name, rate = Deal Amount; once Sent, no more triggers | same | Zoho |
| 13 | Create in CRM | Zoho Finance module > type > Create Invoice > Save and Send; or Account > Overview > Invoices > New | crm-books-integration.html | Zoho |
| 14 | Disable | Show Details > Disable Integration > Confirm; with transaction modules synced deletes custom reports, comments, attachments in CRM Finance module; Books transactions remain; Enable Integration to resume | crm-integration.html | Zoho |
| 15 | Delete | disable first; convert all, or only records with transactions; mappings removed, cannot be undone | same | Zoho |

## Not verified -> NOT used
CRM edition requirement (a search snippet said Professional; neither opened page states an edition), pricing, Zoho Community thread resolution, the marketing page's "ZSC key" setup, profile permission steps, one-way sync item details.

## Screens (index.yaml): books/integrations (Zoho Apps sidebar, Zoho CRM Connect), books/customers_list, books/invoice_new, books/invoices_list. CRM and Finance-module steps are boards. Sample org is not connected: said on screen.
Related channel video for outro: zoho-crm-web-forms-lead-capture.
