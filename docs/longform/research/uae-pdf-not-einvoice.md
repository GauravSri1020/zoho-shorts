# Research: "A PDF Is Not an E-Invoice" (UAE, Peppol, PINT AE) - checked 2026-12-10

Rule: only rows below may be used in the script. "Opened" = page text was read this session. The two MoF PDFs (Guidelines v2.0, MD 197/2026)
come back as compressed binary in WebFetch and could NOT be read; so rows that depend on them are marked accordingly.
Reuses rows from research/uae-einvoicing.md (13 Nov) and uae-einvoicing-countdown.md (5 Dec); no contradiction found with them.
doubts_bank.yaml has no UAE e-invoicing entry (only a Zoho Sign UAE question) - nothing to reconcile.

## Verified facts
| fact | value | source URL | official/secondary | checked 2026-12-10 |
|---|---|---|---|---|
| e-invoice definition | "a structured form of an invoice data that is issued and exchanged electronically between a supplier and a buyer" | https://mof.gov.ae/en/about-us/initiatives/einvoicing/ | official (opened) | yes |
| PDF/Word/images/scans/emails | "unstructured invoice formats such as pdf, word document, images, scanned copies and emails are not eInvoices" | https://mof.gov.ae/en/about-us/initiatives/einvoicing/ | official (opened) | yes |
| Excel / paper | MoF line does NOT name Excel or paper. Paper/PDF "will not qualify" = Vertex and ClearTax only | https://www.vertexinc.com/index.php/en-gb/node/8087 ; https://www.cleartax.com/ae/pint-format-uae-e-invoicing | secondary x2 (opened) | yes |
| PINT AE | Supplier sends "eInvoice data (PINT AE)" to its ASP; receiving ASP converts if needed to the "UAE standard eInvoice xml format" | https://mof.gov.ae/en/about-us/initiatives/einvoicing/ | official (opened) | yes |
| PINT AE = XML samples | MoF released PINT AE specs "provide comprehensive guidance on the structure of e-invoices and credit notes", XML samples | https://www.deloitte.com/middle-east/en/services/tax/perspectives/mof-publishes-pint-ae-specifications-for-e-invoicing.html | secondary (opened) | yes |
| UBL 2.1 | "All e-invoices must comply with PINT AE, based on UBL 2.1" (Vertex); ClearTax: built on EN 16931 / Peppol BIS 3.0, UBL-compliant XML schema. No MoF page opened that says "UBL 2.1" | https://www.vertexinc.com/index.php/en-gb/node/8087 | secondary x2 (opened); official NOT confirmed | yes |
| Model | DCTCE, corners 1-5; C2 and C3 = supplier's and buyer's ASP; C5 = tax authority | https://mof.gov.ae/en/about-us/initiatives/einvoicing/ | official (opened) | yes |
| Peppol 5-corner | Zoho: DCTCE "adopts Peppol's 5-corner model"; Zoho product page: "decentralized five-corner model" | https://www.zoho.com/ae/books/academy/taxes-and-compliance/einvoicing-uae.html ; https://www.zoho.com/ae/books/e-invoicing/ | Zoho (opened) | yes |
| ASP role | "eInvoicing mandates the reporting of invoice tax data to the FTA through UAE Accredited Service Providers"; ASP status updated to "Full Accreditation" | https://mof.gov.ae/en/about-us/initiatives/einvoicing/ | official (opened) | yes |
| Near real-time | ASPs "deliver invoices to the buyers in near real-time" (no seconds/hours rule) | https://mof.gov.ae/en/about-us/initiatives/einvoicing/ | official (opened) | yes |
| Dates, AED 50M+ | Appoint ASP by 30 Oct 2026; implement by 1 Jan 2027 | https://tax.gov.ae/en/media.centre/news/federal.tax.authority.calls.on.persons.subject.to.einvoicing.to.comply.wit.the.prescribed.legal.deadlines.and.avoid.administrative.penalties.aspx | official FTA (opened) | yes |
| Dates, below AED 50M | Appoint ASP by 31 Mar 2027; implement by 1 Jul 2027 | same FTA page | official FTA (opened) | yes |
| Government entities | ASP by 31 Mar 2027; mandatory 1 Oct 2027 | https://www.zoho.com/ae/books/e-invoicing/ ; https://www.zoho.com/ae/books/academy/taxes-and-compliance/uae-einvoicing-readiness-implementation-guide.html | Zoho x2 (opened); MoF Guidelines row from 13 Nov file, not re-opened | yes |
| ASP deadline moved | 31 Jul 2026 -> 30 Oct 2026, go-live unchanged (1 Jan 2027); published 10 May 2026, applies to AED 50M+ revenue persons | https://mof.gov.ae/en/news/ministry-of-finance-announces-targeted-amendments-to-einvoicing-system-decisions/ | official (opened) | yes |
| Pilot / voluntary | Open since 1 Jul 2026 | https://www.zoho.com/ae/books/academy/taxes-and-compliance/uae-einvoicing-readiness-implementation-guide.html (+ MoF pilot news, 13 Nov file) | Zoho (opened) | yes |
| Legal instruments in force | MD 243/2025, MD 244/2025, MR 66/2026, MD 197/2026, MD 168/2026 (ASP accreditation), CD 173/2026 (penalties). Repealed: CD 106/2025, MR 56/2026, MD 64/2025 | https://mof.gov.ae/en/about-us/initiatives/einvoicing/ | official (opened) | yes |
| MD 197/2026 effective | In effect from 1 Oct 2026 (Khaleej Times, published 19 Oct 2026) | https://www.khaleejtimes.com/business/uae-amends-e-invoicing-regulations-to-reduce-operational-burden-on-businesses | secondary (opened) | yes |
| System-failure rule | 2-business-day notification of system failure repealed by MD 197/2026 (Khaleej Times quotes it as the repealed rule; the web search summary says repealed) | same Khaleej Times URL | secondary | yes |
| Who is in scope | FTA: "persons subject to the e-Invoicing System", split by AED 50M annual revenue; each Tax Group member uses its own TIN (Tax Group TIN cannot be used) | FTA URL above | official (opened) | yes |
| B2B/B2G scope | "Mandatory for B2B and B2G"; B2C "currently excluded until a later phase" | https://www.vertexinc.com/index.php/en-gb/node/8087 ; Zoho: "primarily covers B2B and B2G ... some transaction types may be excluded" https://www.zoho.com/ae/books/e-invoicing/ | secondary + Zoho (opened); MoF Guidelines wording from 13 Nov file, not re-opened | yes |
| Penalty, no ASP / late | AED 5,000 for each month or part of a month of delay in implementing (incl. failing to appoint an ASP) | FTA URL above | official FTA (opened) | yes |
| Zoho accredited | "Zoho is a Ministry of Finance-accredited eInvoicing Service Provider (ASP)"; MoF list entry "Zoho Software Trading LLC", #91, accreditation no. 121988; list footer "Last updated on 09/12/2026 at 15:24" | https://www.zoho.com/ae/books/e-invoicing/ ; https://mof.gov.ae/en/about-us/initiatives/einvoicing/pre-approved-einvoicing-service-providers/ | Zoho + official (opened) | yes |
| Zoho Books features | PINT-AE XML, send via Peppol, UUID auto-generated, e-credit notes, fetch vendor e-invoices as bills, approval workflows, API | https://www.zoho.com/ae/books/e-invoicing/ | Zoho (opened) | yes |
| Zoho Books pricing | First 100 transactions/year free on Professional and higher; packs from AED 41 per 100; each invoice/credit note sent or vendor bill fetched = 1 transaction | https://www.zoho.com/ae/books/e-invoicing/ | Zoho (opened) | yes (price may change; re-check before upload) |
| Peppol ID | Scheme 0235 + 10-digit TIN; TIN = first 10 digits of 15-digit TRN | https://www.zoho.com/ae/books/academy/taxes-and-compliance/uae-einvoicing-readiness-implementation-guide.html | Zoho (opened) | yes |

## Not verified -> not used
- **14 business days.** I could not read MD 197/2026 (PDF is binary to WebFetch). Only a web-search summary that says it quotes MD 197: issuer must issue and transmit "within fourteen Business Days of the Date of Business Transaction" (Art. 6), previously 14 calendar days; VAT registrants follow the VAT-law timeline under Art. 6(4) (commentary). Khaleej Times, MoF amendments news, Crowe (403), Vertex and the Zoho pages do not state it. Earlier file (13 Nov) lists it as official from the MD text. Treat as "official per 13 Nov file, not re-opened"; if used, say "within 14 business days of the transaction date, for transactions outside the VAT invoice timeline" only after a human opens the PDF. Safest: do not state who it applies to.
- "UBL 2.1" as an official MoF statement (only Vertex/ClearTax/vendors).
- That Excel files are named as non-e-invoices by MoF (only vendor wording in search snippet; MoF names pdf, word, images, scans, emails).
- Penalty cap AED 50,000/12 months and AED 100 per invoice (secondary only; official CD 173 PDF unread).
- Whether "near real-time" has a number of seconds/hours; how AED 50M revenue is measured; whether a late (after 30 Oct) ASP appointment is accepted.
- Zoho Academy article contradicts itself (says mandatory July 2026 in text, table says 2027) and says "real time", "XML or JSON", "scope not defined by the UAE government": do NOT cite that article for dates or scope.
- Mondaq "51 mandatory fields" (vendor claim, not opened).
- "Phase 1 / Phase 2 / Phase 3" naming (only on Zoho Academy; not MoF).

## Real questions people ask
Note: this run's search tool does not expose live PAA boxes or forum threads; the questions below are phrased from real search results/titles seen today. Mark "where found" accordingly; confirm in Google PAA before upload.
1. Is a PDF invoice valid as an e-invoice in the UAE? (found: ClearTax / Vertex result text, search 10 Dec 2026). Answer: No. MoF says pdf, word, images, scans and emails are not eInvoices; an e-invoice is structured data (PINT AE, XML) sent via an ASP.
2. What is PINT AE? (Deloitte, ClearTax results). Answer: the UAE Peppol International specification (data dictionary / XML samples) for e-invoices and credit notes released by MoF.
3. When does UAE e-invoicing become mandatory? (Zoho/FTA pages). Answer: 1 Jan 2027 if revenue AED 50M or more (ASP by 30 Oct 2026); 1 Jul 2027 if below (ASP by 31 Mar 2027); government 1 Oct 2027 (Zoho).
4. What is an Accredited Service Provider (ASP) and do I need one? (MoF page, FTA news). Answer: invoice data must reach the FTA through an ASP; FTA tells in-scope persons to appoint one.
5. Does UAE e-invoicing apply to B2C? (Vertex result). Answer: currently excluded until a later phase (Vertex); mandatory scope is B2B and B2G.
6. What is the penalty for not appointing an ASP? (FTA 25 Oct 2026). Answer: AED 5,000 for each month or part of a month of delay. Do not quote a cap.
7. Is Zoho Books an accredited ASP for UAE e-invoicing? (Zoho result, MoF list). Answer: yes, Zoho Software Trading LLC is on the MoF list; Zoho Books sends PINT-AE XML over Peppol.
8. Do I need a separate Peppol provider with Zoho Books? (Zoho page). Answer: Zoho says Zoho Books can connect you to the network without a separate ASP; you select Zoho Software Trading LLC in EmaraTax.

## Zoho Books menus confirmed on an official page
Source (opened 10 Dec 2026): https://www.zoho.com/ae/books/help/e-invoicing/ (Zoho's own help). Still confirm on screen in a demo org before upload.
- Prerequisite: enable taxes in the organisation and enter your TRN.
- Settings > E-Invoicing (under Taxes & Compliance) > Setup Now; fields: registered business name, TIN, TRN, org address, FTA-registered email; accept T&C; Save & Continue.
- Go to EmaraTax > pick taxable person > verify email/mobile > Proceed > left sidebar E-Invoicing > confirm and submit > "List of ASPs for onboarding" > select Zoho Software Trading LLC > enter applicant details, verify, confirm entity details, submit > "Got it, Close Tab".
- Back in Zoho Books: E-Invoicing Setup page > Verify & Complete Setup (status should show ACTIVE per Zoho China page; not on the help page, do not use).
- Statuses on the help page: Yet To Be Pushed (draft, not sent via Peppol), Pushed (sent, UUID generated), Failed (fix and retry). "Push Initiated" is NOT on the help page.
- Pushed transactions can't be edited or deleted; correct with a credit note created against the invoice (same send-and-validate flow). No menu path given for credit notes.
- Received vendor invoices/credit notes arrive as bills/vendor credits with Draft status; review under Purchases > Bills or Vendor Credits.
- NOT on the official page: customer Other Details fields (TIN, Buyer ID, Peppol status) and item unit-code steps (SAIF Audit blog only), e-invoice report path.
