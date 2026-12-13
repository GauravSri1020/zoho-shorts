# Research: Zoho Sign - is it legally binding, secure, free? + the Dec 2026 link reset (checked 13 Dec 2026)
Topic: answers open doubts "Is Zoho Sign legally binding (India / UAE / KSA)?", "Is Zoho Sign free?", "Is Zoho Sign trustworthy / secure?" (doubts_bank zoho_sign).
No real Zoho Sign screens exist in assets/screens -> boards only (flow2 / checklist / compare), never invent a Sign screen.

| fact | value | source URL | kind |
|---|---|---|---|
| Zoho replaced existing signing/document links (email, SMS, WhatsApp) for all existing envelopes, any status, and all existing SignForm public URLs, "effective immediately" | yes | https://help.zoho.com/portal/en/community/topic/important-invalidation-and-regeneration-of-all-signing-and-document-links-in-zoho-sign | official |
| Reason: URL-security vulnerability reported by an independent researcher via bug bounty; Zoho says no security impact on customer data observed so far | yes | same | official |
| Not affected: links inside the Zoho Sign app, embedded API/SDK integrations, envelopes and SignForms created after the update | yes | same | official |
| Recipients opening an old link see an expired message + button to generate a new link, sent only to them via the delivery method the sender set | yes | same | official |
| SignForm owners must act: old public URLs show "Outdated" label on the SignForms page with a button to generate a new public URL; replace old URL everywhere it was shared / embedded | yes (button label not given) | same | official |
| Outdated SignForm URLs auto-invalidated at 23:59 UTC on 7 December 2026 whether or not new URL generated (deadline already passed on 13 Dec) | yes | same | official |
| Mobile apps must be updated: 7.1.2 iOS/iPadOS/macOS, 4.10.2 Android | yes | same | official |
| Zoho recommends recipient authentication (OTP 2FA); unexpected activity -> check audit trail, write to support@zohosign.com (non-EU) / support@eu.zohosign.com (EU) | yes | same | official |
| Admin-controlled signing link expiration announced ("soon"); request stays active when a link expires; no date/default/plan given | yes | https://help.zoho.com/portal/en/community/topic/signing-link-expiration-in-zoho-sign | official |
| Enable recipient authentication: Settings > Account settings > Sending options > Recipient authentication > tick "Enforce Authentication" > choose code delivery mode (SMS via third-party providers). Other options: EU eID (EU), Dynamic KBA (US) | yes | https://help.zoho.com/portal/en/kb/zoho-sign/admin-guide/account-settings/sending-options/articles/recipient-authentication | official |
| Security: AES-256 at rest, SSL/TLS in transit; hash encrypted with private key in FIPS-compliant HSM; SOC 2 Type II, ISO/IEC 27001 (+27017, 27018, 27701), ISO 9001, GDPR listed; open bug bounty | yes | https://www.zoho.com/sign/security.html | official |
| Pricing page (no amounts shown, checked 13 Dec 2026): Free = 1 user, 5 envelopes/user/month, audit trail, Zoho-issued digital signature certificates; Standard = 25 envelopes/user/month; Professional = unlimited envelopes/templates; Enterprise adds bulk send, SignForms, in-person signing, APIs; credits needed for SMS, WhatsApp, timestamping, stamp duty, QES; 14-day trial, no card, limits 10 users/50 envelopes | yes | https://www.zoho.com/sign/pricing/ | official |
| UAE: Zoho cites Federal Decree-Law No. 46 of 2021 (Electronic Transactions and Trust Services), Cabinet Resolution 28 of 2023, DIFC law No. 2 of 2017; types Electronic / Advanced / Qualified; qualified = same authenticity as handwritten; law permits e-form "unless specified otherwise by law"; page is general info not legal advice | yes (Zoho's own reading; numbering on page inconsistent -> say only Decree-Law 46 of 2021) | https://www.zoho.com/sign/electronic-signatures/legality/united-arab-emirates.html | official (vendor) |
| UAE: Zoho partners with GlobalSign and Seiko as timestamping authorities (page does not call them QTSPs) | yes | same | official (vendor) |
| India: IT Act 2000 Section 3A; reliability + second-schedule authentication (Aadhaar eSign / e-KYC); Zoho Sign integrates Aadhaar eSign + eMudhra eKYC; DSC (USB token) supported, only CCA-recognised CAs | yes | https://www.zoho.com/sign/electronic-signatures/legality/india.html | official (vendor) |
| India exceptions (e-signature not allowed): negotiable instruments (s.13 NI Act 1881), powers of attorney (s.1A PoA Act 1882), trusts (s.3 Indian Trusts Act 1882), wills (s.2(h) Indian Succession Act 1925) | yes | same | official (vendor) |
| US: ESIGN + UETA (49 states, NY exception); EU: eIDAS levels | yes | zoho.com/sign/electronic-signatures/legality/* (search snippet only for US/EU) | vendor, light use only |

NOT VERIFIED -> NOT USED: Saudi Arabia / KSA e-signature law (no page opened) - say "check KSA separately"; any claim that a court in a given country accepted Zoho Sign; any price amounts; link-expiration default values; the exact "generate new URL" button label; "3 wrong OTP tries" rule (only a search snippet).
Disclaimer needed: general information, not legal advice; vendor pages are Zoho's own statements. Independent channel, not affiliated with Zoho.

## Script plan
Structure: news-impact-action (last long use 19 Nov; last 4 longs were rapid-faq, before-after-demo, teardown-explained, myth-vs-fact). Hook: news (last long hook was question). WHY: the signing-link reset is fresh news; the video goes what happened -> is it secure -> who must act -> legal (UAE / India, KSA = check separately) -> free plan limits -> verdict + what to watch.
Doubts answered on screen (doubts_bank zoho_sign): "Is Zoho Sign legally binding (India / UAE / KSA)?" (chapter 4, KSA not verified), "Is Zoho Sign free to use?" (chapter 5), "Is Zoho Sign trustworthy / secure?" (chapters 1-2 + verdict). NOT answered: "Is Zoho Sign like DocuSign?" (no verified comparison facts).
Title options: (1) Is Zoho Sign Legally Binding and Secure? UAE, India, Free Plan, Link Reset (chosen); (2) Zoho Sign Links Reset: What to Do Now + Is It Secure?; (3) Is Zoho Sign Free? Limits, Legal Status and the December 2026 Reset. Thumbnail: LEGAL? SECURE? LINKS RESET.
No PODCAST scenes (no real Zoho Sign screens); boards only.
