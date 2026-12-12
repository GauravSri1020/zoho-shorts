# Research: UAE E-Invoicing FAQ - 15 questions (calendar long 16 Dec 2026), checked 2026-12-12

Built ONLY from rows already opened and verified in research/uae-einvoicing.md, uae-einvoicing-countdown.md, uae-pdf-not-einvoice.md
(checked 10 Dec) and uae-einvoicing-penalties.md (CD 173/2026 official PDF read), plus 3 pages opened today (12 Dec): EY tax news 25 Feb 2026,
Zoho Books e-invoicing page, FTA news 25 Oct 2026 (via earlier file). No newer UAE rule change found on 12 Dec (search: newest items 26-30 Oct 2026).
Real-question sources: Google result titles / FAQ pages (Zoho, Tally, RSM, Khaleej Times) 10-12 Dec 2026; PAA boxes not scrapable by this tool - confirm.

## The 15 questions and verified answers (script may use ONLY these)
| # | question | answer | source | status |
|---|---|---|---|---|
| 1 | When does UAE e-invoicing start? | 1 Jan 2027 for revenue AED 50M+ (ASP appointed by 30 Oct 2026); 1 Jul 2027 below AED 50M (ASP by 31 Mar 2027); government 1 Oct 2027 (ASP 31 Mar 2027) | FTA news 25 Oct 2026 (official); gov dates Zoho e-invoicing page | official / Zoho |
| 2 | Is a PDF invoice an e-invoice? | No. MoF: pdf, word, images, scanned copies, emails are not eInvoices; structured data | mof.gov.ae/en/about-us/initiatives/einvoicing/ | official |
| 3 | What is an ASP and do I need one? | Invoice data reaches the FTA through an Accredited Service Provider; FTA tells in-scope persons to appoint one | MoF + FTA | official |
| 4 | Is Zoho an accredited ASP? | Zoho Software Trading LLC on MoF list (#91, accreditation 121988; list updated 09/12/2026) | MoF list + Zoho page | official + Zoho |
| 5 | What is PINT AE / Peppol? | UAE Peppol international spec; XML for e-invoices and credit notes; 5-corner (DCTCE) model, C2/C3 = ASPs, C5 = tax authority | MoF; Deloitte | official / secondary |
| 6 | Does it apply to B2C? | Mandatory scope B2B and B2G; B2C currently excluded until a later phase (Vertex); Zoho: "primarily B2B and B2G", some types may be excluded | Vertex; Zoho | secondary + Zoho |
| 7 | What is the fine for not appointing an ASP? | AED 5,000 first instance + AED 5,000 each further month or part month; max AED 50,000 in 12 consecutive months | CD 173/2026 PDF annex row 1 | official |
| 8 | Is there a per-invoice fine? | AED 100 per e-invoice (and per e-credit note) not issued/transmitted, max AED 5,000 per calendar month | CD 173/2026 annex rows 2-3 | official |
| 9 | Is there a fine for not updating registered data? | AED 250 per day of delay, max AED 5,000 per calendar month (notify your ASP of changes) | CD 173/2026 annex row 4 | official |
| 10 | What happened to the system-failure fine? | Removed (was AED 1,000/day under CD 106/2025, repealed) | MoF press release 30 Oct 2026; CD 173 Art. 4 | official |
| 11 | Can I be fined before my mandatory date / if I joined voluntarily? | Voluntary users excepted (Art. 2.2); fines only after your mandatory date (RSM summary) ; pilot/voluntary open since 1 Jul 2026 | CD 173 PDF; RSM | official + secondary |
| 12 | Do invoices between VAT group members count? | EY (25 Feb 2026): temporary 24-month grace 1 Jan 2027 - 31 Dec 2028, VAT group members need not issue e-invoices to one another; timing only, still in scope. SINGLE secondary source -> say "EY reports", no promise | https://taxnews.ey.com/news/2026-0512-uae-ministry-of-finance-releases-e-invoicing-guidelines | secondary (opened 12 Dec) |
| 13 | Does a Tax Group use one TIN? | No: each Tax Group member uses its own TIN (group TIN cannot be used) | FTA news | official |
| 14 | What does it cost in Zoho Books? | First 100 eInvoicing transactions free on Professional and higher; packs from AED 41 per 100, do not expire; each e-invoice/credit note pushed or vendor bill fetched = 1 transaction; plans below Professional have no e-invoicing. Price checked 12 Dec 2026 | https://www.zoho.com/ae/books/e-invoicing/ | Zoho |
| 15 | How do I set it up in Zoho Books? | Settings > E-Invoicing (Taxes & Compliance) > Setup Now; business name, TIN, TRN, address, FTA email; EmaraTax > E-Invoicing > list of ASPs > Zoho Software Trading LLC; back in Books Verify & Complete Setup. Peppol ID = 0235 + 10-digit TIN (TIN = first 10 digits of 15-digit TRN). Statuses Yet To Be Pushed / Pushed / Failed; pushed docs can't be edited, fix with credit note | zoho.com/ae/books/help/e-invoicing/ ; Zoho readiness guide | Zoho (confirm on screen; NO UAE screen in assets/screens/index.yaml -> board scenes only) |

## Extra verified
- ASP deadline for AED 50M+ moved 31 Jul -> 30 Oct 2026, go-live unchanged (MoF news 10 May 2026, official).
- Near real-time delivery by ASPs (no number of seconds).
- Legal instruments: MD 243/2025, MD 244/2025, MR 66/2026, MD 197/2026, MD 168/2026, CD 173/2026.

## Not verified -> NOT used
- 14-business-day issuing rule (MD 197 PDF unreadable; EY page does not mention it). Do not state start of clock.
- Gazette date / effective date of CD 173; how "first instance" is counted; whether a late ASP appointment is accepted; how AED 50M is measured.
- UBL 2.1 as an MoF statement; Excel/paper named by MoF; Zoho Academy article (self-contradicting); "Phase 1/2/3" naming; unseen forum threads.
- Any UAE e-invoicing Zoho Books screen detail beyond the help page (customer TIN/Buyer ID fields, unit codes).
- ZATCA Wave 25 is a different video (23 Dec); not in this FAQ.

## Script plan
Structure: rapid-faq (last used 25 Nov; last 4 longs were deadline-countdown, step-by-step, teardown, myth-vs-fact). Hook: question (last long was contrarian). WHY: 15 searchable questions, each answered on one card; hook answers Q1 in 10 s; mid-video re-hook at chapter 3 (the fines); no podcast scenes (no UAE screen).
