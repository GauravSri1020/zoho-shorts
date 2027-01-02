# Project history and current status

## 2 Jan 2027 - manual planner run (backup branch backup-2027-01-02-daily-planner-run, from main)
- Planned week 3-9 Jan in docs/calendar/2027-01-03/: plan.json, PLAN.md, FLOW-CLIPS.md (14 hook clips = 336 Flow credits; CTA clips exist),
  14 funnel Shorts in shorts/. Topics: 3 Books Autoscan, 4 CRM import + convert leads, 5 Books Quotes (Estimates renamed), 6 Books bank reconciliation,
  7 Saudi VAT return (no ZATCA Wave 26 announced on 2 Jan), 8 Zoho One worth it, 9 Zoho Flow. Research files for all 7 + Voice in docs/longform/research/.
- Long scripts written (validator OK, no render - stalls on the runner): 3 Jan 7.4 min, 4 Jan 9.5 min, 5 Jan 7.2 min, 6 Jan 9.0 min. 7-9 Jan = to write.
- Daily-lane long: zoho-voice-crm-click-to-call (rapid-faq, 9.5 min) -> queue/long (5 evergreen). No Gulf promise (Zoho pages do not name UAE / KSA).
- Open for Gaurav: Flow day for 14 clips; Zoho One prices were only readable as US$ (re-open from a Gulf / India browser before 8 Jan or drop numbers).
- doubts_bank +7.

## 1 Jan 2027 - daily brain run (backup branch backup-2027-01-01-daily-run, from main)
- Fact-check 1-2 Jan (plan week 2026-12-27): Zoho AE e-invoicing page re-opened + search, no change -> checked 2027-01-01 in plan.json.
  No long scripts "to write" (2 Jan ready; week 3 Jan is planned by the Saturday planner on 2 Jan). Nothing dispatched by the brain.
- Daily-lane long: zoho-books-uae-einvoicing-transactions-cost (comparison-verdict, 7.1 min validator, boards only) -> queue/long (5 evergreen now).
  Validator + thumbnail only (full renders stall). doubts_bank +5 (3 answered by it, 2 open).

## 29 Dec 2026 - daily brain run (backup branch backup-2026-12-29-daily-run, from main)
- Fact-check 30 Dec / 31 Dec / 1 Jan (UAE e-invoicing dates, VAT return filing steps, Books UAE plans, transaction locking): unchanged -> checked 2026-12-29.
  MoF e-invoicing page and help.zoho.com vat-return-filing path (old URL) returned 404; used Zoho AE e-invoicing page + Clyde & Co (Dec 2026) for the date.
- Calendar long written: zoho-crm-workflow-rules-vs-blueprint (2 Jan, rapid-faq, 9.2 min) -> plan status script ready.
- Daily-lane long: zoho-books-crm-integration-sync (mistakes-to-avoid, 8.5 min) -> queue/long. Validator only; no voice/plan render (stalls earlier).
- doubts_bank +5. No new Flow specs: the weekly calendar Shorts replace them (week 3 Jan is planned by the Saturday planner, 2 Jan).

## 26 Dec 2026 - manual planner run (backup branch backup-2026-12-25-planner-run, from main)
- Planned week 27 Dec - 2 Jan in docs/calendar/2026-12-27/: plan.json, PLAN.md, FLOW-CLIPS.md (14 hook clips = 336 Flow credits; the
  3 universal CTA clips already exist), 14 funnel Shorts in shorts/ (checked: keys, real-screen targets against index.yaml, word counts).
- Topics: 27 Books payment reminders, 28 CRM web forms, 29 Books first invoice (3 long scripts written, validator OK, 7.6 / 9.3 / 9.0 min),
  30 UAE VAT return, 31 Books year-end, 1 Jan UAE e-invoicing go-live, 2 Jan CRM workflow rules vs Blueprint (research files ready, scripts to write).
- structures-used.md now sorted by date (the validator counts the last 4 LINES, not dates). Plan-only test renders of the 3 longs stalled
  (voice/plan build >8 min) - validator + voice timing used; thumbnails looked at.
- UAE finding for the 1 Jan long: earlier videos' "revenue definition not verified" is now verified (MD 244/2025); MD 269/2026 adds exclusions.
- Gaurav: Flow day needed (issue "Flow day: 14 clips for week 2026-12-27"). Daily lane of 25 Dec was done earlier (issue 293).

## 21 Dec 2026 05:35 IST - daily brain run (backup branch backup-2026-12-21-daily-run, from main)
- Fact-check: Zoho Books KSA Phase 2 help, ZATCA Wave 25 page, Zoho Analytics pricing + Books connector page re-opened; Shorts
  w1223a, w1224a/b, w1225a/b and the 24 Dec long unchanged -> `checked: 2026-12-21`. 22 Dec items rely on the 20 Dec check.
- Calendar long written: zatca-phase2-books-steps (25 Dec, step-by-step-tutorial, 7.2 min, 4 real-screen scenes, no GST screens;
  plan status = script ready). Honest gap in the script: Zoho's help gives no menu path for typing the OTP.
- Daily-lane long: zoho-books-recurring-not-sent (before-after-demo, 7.5 min) -> queue/long (with zoho-books-wrong-invoice-fix).
  Full --plan-only render of this one stalled in the audio mix (killed); validator OK, timing from voice track.
- doubts_bank +5. 26 Dec long (workdrive) is written on 22 Dec. Not dispatched by the brain (weekly-dispatch does it).

## 20 Dec 2026 19:05-19:50 IST (same chat) - robot Short #281 clips, health check, Flow credits
- #281 (main robot's daily Short 20261220-0715-2, 3 Flow clips): made on Golu Sri (72 credits), checked, uploaded to main
  (732bcca) -> GSX #445 QA 95, xZN8L8bry74 scheduled 22 Dec 07:30 IST. #261 / #266 (skipped by the robot) closed.
- All good: 20 Dec longs live, w1220a live, w1220b scheduled 21:30, timer ticking, dispatch windows ran.
- FLOW CREDITS LOW: Golu Sri 310 (resets 13 Jan), gauravsri069 60. Next week's calendar needs 14 hooks = 336 credits and
  each robot daily Short needs 72 -> both will not fit; Gaurav decides (robot Shorts pause / more credits / fewer Shorts).

## 20 Dec 2026 07:05-08:00 IST (same chat) - the clock did not tick; fixed
Gaurav 07:05: "aage ki cheezein banana shuru kar". Found: NO timer run at 05:17 (brain) or 05:53 (keeper) - GitHub
dropped the new schedule (the GSX Shorts schedule also ran 35 min - 2 h 18 min late or not at all). And a brain started
by the timer stops after 51 s: claude-code-action refuses an "actor github-actions (Bot)".
- main cfb719c + 2ccdae8 (uploaded through the web page, checked identical): timer.yml ticks at :17 and :47 every hour,
  each tick starts what is due and not started yet today (brain from 05:17, keeper from 05:53 and 15:07, weekly-dispatch
  once per window from 08:37 / 12:37 / 16:37 / 20:37 IST); a failed job is tried once more, never more. daily-robot.yml:
  run-name "daily-robot brain|keeper" (so the timer can see what ran) + allowed_bots: "github-actions".
- Tested offline (fake gh) and live: timer #3 started brain #151 (failed: bot actor) + keeper #152; after the fix timer #4
  started brain #154 - Claude Code running (claude-sonnet-5-5). Issue #279 closed with the reason.
- The brain writes the 22 Dec long (zoho-crm-whatsapp-automation, due within 4 days); 25 + 26 Dec on the next days.
- 08:00-08:30: still NO scheduled run of any workflow here since 23:58 UTC (timer :17/:47 ticks, GSX 00:40 + 01:47,
  dedupe 01:15 all missing). main ccd9aeb: the timer keeps ITSELF going - job "tick", then job "clock" sleeps 25 min and
  starts the next timer run (concurrency timer-clock: one clock at a time, so the chain cannot multiply); the GitHub
  schedule is now only a spare wheel every 2 h. Started by hand once (timer #5, 08:27 IST: brain + keeper already done).
- Brain #154 (07:28-07:58 IST) did its run: 22 Dec long zoho-crm-whatsapp-automation "script ready", fact-check
  21-23 Dec (w1222b middle lines corrected, hooks untouched), evergreen zoho-books-wrong-invoice-fix in queue/long.
- DECIDED 11:23 IST (Gaurav: "NHI"): the 4 scheduled Shorts with drifting captions stay as they are - do NOT delete or
  rebuild them. From 22 Dec on every funnel Short is built with the caption fix. Clock alive: timer #11 at 11:20 IST.

## 20 Dec 2026 05:17 IST - daily brain run (backup branch backup-2026-12-20-daily-run, from main)
- Fact-check of 21-23 Dec (weekly plan): Zoho Sign pricing/legal pages, ZATCA Wave 25 page (SAR 187,500, 1 Feb 2027; no Wave 26
  found) and Zoho CRM WhatsApp help re-opened. Fixes: w1222a/b "Full video" line now the 22 Dec long title; w1222b wording
  (Zoho: only the customer starts a chat; Meta charges -> rate card). Hooks and CTAs untouched. `checked: 2026-12-20` set.
- Calendar long written: zoho-crm-whatsapp-automation (22 Dec, rapid-faq, 7.7 min, plan status = script ready). Unconfirmed: exact
  WhatsApp action label in workflow rules, Blueprint / Journey Builder steps (script says so).
- Daily-lane long: zoho-books-wrong-invoice-fix (mistakes-to-avoid, 8.1 min, 4 real-screen scenes) -> queue/long (every day of
  the week has a calendar long, so the keeper uses it on a free day). Not dispatched.
- doubts_bank: +4 questions (recurring invoices not sent / Unable to send / Next Invoice Date passed / WorkDrive vs Drive), 2 marked answered.
- No Flow queue written: Flow clips now come from the weekly Flow day (docs/calendar/README.md).

## 20 Dec 2026 01:50-03:10 IST (same chat) - FLOW DAY done by Claude, first 4 funnel Shorts scheduled, caption fix
Gaurav 01:49: "clips bana ke Flow". Chat: docs/sessions/2026-12-19-weekly-funnel-system.md.
- Flow on Golu Sri (flow.google.com/u/1), project "Dec 20 - 01:50": Video / Ingredients / 9:16 / Omni 1.2 Flash / 720p / 8 s
  / x1 = 24 credits (Veo 3.1 Fast is no longer offered). 17 clips + 2 retakes = 456 credits (838 -> 382, reset 13 Jan).
  Retakes: w1220b red thread on the wrist, w1221a burned-in captions. All looked at (9 frames each), 720x1280, 8.04 s.
- Upload: blob in the Flow tab -> postMessage -> GitHub upload page -> branch flow-clips (6ed392a ... 72e40d9), max 3 clips per
  commit (14 in one commit failed "file is too large"), SHA-256 of every file checked. The 14 Shorts json: flow.locked = true.
- timer (what=dispatch) -> weekly-dispatch #3 -> funnel-shorts #2-#5, all QA ok + uploaded + scheduled:
  w1220a 9m8UE3JrtbM (20 Dec 19:30 IST), w1220b kfsJ-LX2WE4 (20 Dec 21:30), w1221a qgFDVsQOQXQ (21 Dec 19:30),
  w1221b rVSWEPjDtsU (21 Dec 21:30). Whisper text match hook 0.94, CTA 1.00 (w1220a). Steps voice = edge (Gemini TTS out).
- BUG found in the previews: captions ran up to 4.6 s AHEAD of the voice (CTA words shown on the last STEP board; picture and
  voice were in sync). Cause: main's align_to_script spreads the script over whisper's words of the whole track (91 heard
  vs 100 script words). FIX (longform/funnel.py _anchor_captions, funnel builds only, main untouched): every line is timed
  inside its own part (exact part lengths from the join). Tested locally: every caption inside its part.
- The 4 Shorts above were built before the fix (captions drift). Gaurav 20 Dec 11:23: keep them (no delete / rebuild).

## 19 Dec 2026 night (Claude chat in Gaurav's Chrome side panel, 21:10-23:00 IST) - WEEKLY CONTENT CALENDAR + FUNNEL SHORTS
Full chat + decisions: docs/sessions/2026-12-19-weekly-funnel-system.md. Backups: backup-2026-12-19-long-videos-before-weekly-calendar
(long-videos) and backup-2026-12-19-main-before-timer (main).
- Earlier chat lost (no saved data); rebuilt from git. Status 19 Dec: zoho-books-beginners-faq uploaded (2-rJlO-SLWA); run #49
  uae-einvoicing-small-business running; #50 zoho-sign-legal-secure waiting; #48 zoho-crm-whatsapp-setup CANCELLED by GitHub
  (one shared concurrency group keeps only one waiting run) -> concurrency is now per request (longform-daily, cal-shorts).
- Why no videos 14-18 Dec: brain token revoked ("OAuth token revoked", issues #263-#271); keeper blocked because results were
  never recorded (fixed 21:00 IST be83640 + keeper 1316048); Shorts waited for Flow clips.
- Studio (28 days to 18 Dec): 4,467 views, 27.0 h, +9 subs (23 total); Earn page (data 14 Dec) 15 of 3,000 h, 2.3K of 3M Shorts views.
  "UAE E-Invoicing 2027 in Zoho Books: Step-by-Step Setup Guide" (5:55) = 15 h = 56% of watch time, CTR 12.6%; Dec 11-min explainers
  8-10 views; Nvidia Shorts ~250 views, 0 subs; traffic Shorts feed 46% / search 46%; 93% of returning viewers watch both formats.
- NEW: docs/calendar/ (README = the system). Week 20-26 Dec planned: 7 longs + 14 funnel Shorts (Flow HOOK -> STEP screens in the
  EARLIER Shorts' frame = main's engine, edge voice -> universal Flow CTA; Gaurav 20 Dec: not the long-video boards), longform/funnel.py (build + strict QA + thumbnail on frame 1 only), longform/weekly.py (dispatcher),
  workflows funnel-shorts + weekly-dispatch (long-videos) and timer (main = the only clock; daily-robot has no cron any more).
  Shorts cover 15 frames -> 1 frame (custom Shorts thumbnails allowed for all creators since 23 Nov 2026). keeper skips calendar days.
  Old 30-day calendar items from 20 Dec = "superseded". queue/long: sign + analytics moved into the week plan.
- Night 19->20 Dec (checked in Studio): uae-einvoicing-small-business ZXwWySrs6mE (20 Dec 18:30), zoho-crm-whatsapp-setup
  hMFbeu6eNjk (re-made, 20 Dec 12:30), zoho-sign-legal-secure LaFAxJb_mFo (21 Dec), zatca-wave25-explained 3GI6zOb4sZw (23 Dec).
  22 Dec got a new long (zoho-crm-whatsapp-automation, brain writes it). Funnel Shorts got a colour theme per Short (picked from the
  Flow hook clip's colours, the 2 Shorts of a day differ) - main's premium.py / composer.py take an optional sc["theme"].
- Unused one-off folders longform/d05, jh24, nvidia24, prototype, trend -> branch archive-unused-2026-12 (docs/ARCHIVE.md).
- OPEN: Gaurav makes 3 universal CTA clips + 14 hook clips (docs/calendar/2026-12-20/FLOW-CLIPS.md) -> branch flow-clips; set each
  Short's Related video in Studio; brain token must stay valid (else no fact-checks / no new long scripts); longs 25 + 26 Dec
  still "to write" (brain by 23/24 Dec).

## 19 Dec 2026 (daily brain run, manual) - 2 calendar longs + 1 evergreen long + 3 Flow specs, NO longform-daily dispatched
Backup: backup-2026-12-19-daily-run. Gaurav's rule this run: no longform-daily dispatch; the 3 queued longs were moved by hand.
- Scripts (validated, plan-only render + stills looked at; no black/cut frames): uae-einvoicing-small-business (13.2 min, calendar 20 Dec),
  zatca-wave25-explained (10.3 min, calendar 23 Dec), zoho-analytics-beginners-faq (11.4 min, queue/long). The two calendar ones have
  daily/<id>.json with publish_at but were NOT dispatched -> dispatch them (20 Dec 13:00Z is tomorrow!).
- Flow specs: calendar/flow-specs 24 Dec ZATCA Books, 26 Dec WorkDrive, 28 Dec UAE 4 days. Calendar 18 Dec VAT-credits long was never made (missed, VAT-credit facts had no official source).
- Doubts bank: +5. Unverified (said aloud in scripts): ZATCA Phase 2 penalty amounts, Wave 26, Zoho Analytics paid prices, Tableau, B2C scope.
- Old daily/ files with no uploaded/failed result: nvidia-huang-u-turn, uae-einvoicing, uae-einvoicing-countdown, uae-einvoicing-faq, uae-einvoicing-penalties, uae-pdf-not-einvoice, zoho-analytics-claude, zoho-books-bill-approval, zoho-books-credit-notes, zoho-books-beginners-faq (running now).

Is file ko har session ke end pe update karo, taaki agla chat yahin se shuru kare.

## 22 Nov 2026 raat (22:00-23:00 IST) - whiteboard / cartoon news Shorts wapas (bina Flow), Nvidia pehla

- Gaurav: "Nvidia wale videos whiteboard pe cartoon wali cheezein laga ke, bina Flow, free mein; trending news" -> yes.
  (20 Nov ko unhone cartoon Shorts band karwaye the - ab trending-NEWS Shorts ke liye wapas, Zoho how-to Flow engine pe.)
- Pipeline pehle se thi: docs/longform/shorts/<id>.json -> shorts-daily (Kokoro, render, vshort 9:16, QA --short, upload).
- s20261122-nvidia-worst-week: Reuters ki SEC accounting probe report (2 sources se), -12% Friday, -23% week (2008 ke baad
  sabse kharab), $115.8B Q3. Local render + QA pehle (45.5 s, no black / dead air, -14.9 LUFS), phir push.
  YouTube qZqLdG7DKM8, 23 Nov 13:30 IST (pehle 07:30 laga tha = Desk Short se clash -> fix request se shift).
- Fixes: vshort.pick_slot main ke state.json slots bhi ginta hai (naya upload playlist mein der se aata hai);
  fix_video.py "publish_at" se scheduled video ka time badal sakta hai (fix-requests/*.json push = longform-fix).
- DAILY.md: roz 1-2 trending news whiteboard Shorts (brain likhega - token chahiye).

## RULE: pehle backup, phir kaam (Gaurav ka standing order)

Gaurav jab bhi kuch bhi change karne bole: SABSE PEHLE backup - `backup-YYYY-MM-DD-<kya-badal-rahe-ho>` branch main se banao (aur agar video ka kaam hai to latest Short ka artifact download karo). Tabhi code chhuo. Kuch bigde to us branch se purana code wapas lo.

## 22 Nov 2026 subah (10:47 IST scheduled "Flow Shorts daily") - KUCH NAHI BANA, sirf check (2nd din)

Backup: `backup-2026-11-22-flow-daily` (long-videos se). Phir cloud-only run (Claude-in-Chrome nahi) -> Flow / Studio /
schedule NAHI, 0 Flow credits. Task abhi bhi 20 Nov raat ke order ("Shorts = main engine only") se takrata hai
(task 19 Nov ke baad update nahi hua) -> naye Flow specs NAHI likhe. Gaurav: task band karo ya naye order ke hisaab se badlo.
- CHANNEL KHAALI: last Short 21 Nov 07:30 (_PWbItoyYAA), last long video 21 Nov 18:30 (EhSLe1zlEzI). main state:
  scheduled=0, 2 jobs waiting_for_clips (Flow clips = Gaurav ka Chrome chahiye). queue/long = 0.
- DHYAN, dono waiting jobs REPEAT topics hain: 20261121-0854-1 Zoho Desk Blended AI Agents (n0N5Z1lMJxc 19 Nov ko ja chuka)
  aur 20261121-0908-3 Mappls + Arattai (10 Nov ko skip hua tha) -> inke clips banane se pehle check karo / skip.
- Actions chal rahe. daily-robot brain 22 Nov 03:30Z phir fail: HAS_TOKEN true par "Claude execution failed: result
  is_error:true" (~1 min) -> CLAUDE_CODE_OAUTH_TOKEN galat/expire lagta hai: `claude setup-token` dobara + secret update.
  Keeper (dispatch 03:31Z) OK par queue khaali. GSX Automation Shorts runs 21 Nov 07:38/08:51/10:59/16:55/23:33Z success.

## 21 Nov 2026 subah (10:48 IST scheduled "Flow Shorts daily") - KUCH NAHI BANA, sirf check

Backup: `backup-2026-11-21-flow-daily` (long-videos se). Run phir cloud-only tha (Claude-in-Chrome nahi) -> Flow clips /
Studio upload / schedule NAHI hue, 0 Flow credits. Aur ye task ab Gaurav ke 20/21 Nov raat ke order se TAKRATA hai
("Shorts = main engine only, Flow wali video schedule se pehle dikhana") -> isliye naye Flow specs bhi NAHI likhe.
Gaurav decide kare: task band karo / naye order ke hisaab se badlo.
- Actions ab chal rahe (repo public). daily-robot brain 21 Nov 04:19Z: token ab hai (HAS_TOKEN true) par Claude step
  2 s / 1 turn / $0 mein is_error:true -> token galat / expire / usage limit lagta hai (output hidden). Keeper OK.
- GSX Automation Shorts ke 07:17 + 08:43 IST cron runs AAJ CHALE HI NAHI (GitHub ne drop kiye; sirf 00:09Z comments run).
  state: scheduled=1, next=21 Nov 07:30 (Campaigns) -> aaj ke baad koi Short scheduled nahi. Long video EhSLe1zlEzI aaj 18:30.
  Claude ne engine khud dispatch NAHI kiya (kal purane waiting jobs ke duplicate bane the) - Gaurav ka faisla.

## 20 Nov 2026 subah (10:47 IST scheduled "Flow Shorts daily") - research + 2 specs, Flow/YouTube NAHI hua

Backup: `backup-2026-11-20-flow-daily` (long-videos se). Run cloud-only tha: Claude-in-Chrome / desktop tools the hi nahi
-> Flow clips, YouTube Studio upload aur schedule NAHI hue. Fix (sirf Gaurav): Claude desktop app mein task
"Flow Shorts daily" kholke "Require this computer" on karo (Chrome khula rahe).
- Actions: daily-robot brain 20 Nov 04:22Z phir 3 s mein fail (billing / spending limit, reset ~1 Dec). Gemini robot bhi fail.
- Specs ready (prompts andar, har clip mein no-tilak/no-bracelet line): flow-specs/flow-20261120-anthropic-ipo.json
  (news: IPO $83, ~$81B, SpaceX $75B se aage, ~$1.5T, open ~+34%; closing number unverified -> nahi bola) +
  flow-20261120-zoho-campaigns-whatsapp.json (Zoho Campaigns rebuild 29 Oct: native WhatsApp, MCP, 4x faster emails;
  zoho.com: naya version abhi sirf new users). Research files docs/longform/research/flow-20261120-*.md, queue flow-queue/2026-11-20.md.
- Flow credits: 0 use hue.

## 13/14 Nov 2026 raat (scheduled run) - pehli LONG video ka sample (branch long-videos)

Gaurav so rahe the; scheduled run ne bina browser ke kiya. Backup: `backup-2026-11-14-before-longform-build`. main / Shorts pipeline chhuye NAHI. (13 Nov shaam wala section main branch ki HISTORY mein hai.)
- Research (docs/longform/research/uae-einvoicing.md, har number ka source): BADLAAV - AED 50M+ ka ASP deadline ab **30 Oct 2026** (MD 66/2026, pehle 31 Jul), go-live 1 Jan 2027; <50M: ASP 31 Mar 2027, live 1 Jul 2027; govt live 1 Oct 2027. Penalties ab **Cabinet Decision 173/2026** (106/2025 ki jagah): AED 5,000/maheena (cap AED 50,000 / 12 maheene), AED 100 / e-invoice (max 5,000/maheena). "System failure 2 din" rule hata. Zoho Software Trading LLC = MoF accredited ASP list pe. Har e-invoice 14 business days mein.
- Tools licence (docs/longform/TOOLS.md): voice abhi Kokoro (Apache) am_michael; clone baad mein Chatterbox / OpenVoice V2 (MIT); XTTS-v2 / F5 nahi. Lip-sync: koi licence-OK CPU wala nahi (Wav2Lip / LatentSync / LivePortrait = InsightFace non-commercial) -> kone mein photo + mic + breathing, nakli honth NAHI.
- Code longform/: voice.py, render.py (HTML/SVG scenes -> Playwright -> ffmpeg, captions, music + sfx, 2-pass loudnorm), scenes/ (HOOK, CHAPTER, CARTOON geometric banda, BOARD, PODCAST, OUTRO), qa.py, glitch.py, preview.py; fonts Inter / Kalam / Caveat (OFL); .github/workflows/longform.yml (sirf manual).
- Sample: 7:36, 1440p (2-core box pe 4K ~3 h lagta), QA pass. Preview branch `longform-previews`. YouTube pe kuch NAHI gaya.
- SEEKH: Chromium kabhi-kabhi aadha-paint frame deta hai -> render() 2 requestAnimationFrame ke baad screenshot + glitch.py check.
- Open: docs/longform/STATUS.md (Gaurav se: review, awaaz ka sample, reference link, UAE demo org, Flow podcast clips).

## 12 Nov 2026 raat - UAE e-invoicing series (3 Shorts, haath se jobs) + channel audit

Gaurav: "kal ke liye news dhoondh (US / Middle East), jo keywords search hote hain wahi pakdo, monetize karna hai". Backup: backup-2026-11-12-before-manual-einvoicing-jobs.

- Channel audit (Studio, 28 din): 1,559 views, 3.1 h watch, 74% YouTube SEARCH, 17.6% Shorts feed (39% viewed). Top: UAE E-Invoicing setup (172), Payment Reminders (105), ZATCA Phase 2 (103) = Gulf compliance how-to jeet raha hai. Monetization: abhi 1K subs + 4K h ya 10M Shorts views/90d; 1 Feb 2027 se naye applicants 8K h ya 20M.
- Robot mein topic input nahi -> Claude ne 3 job.json haath se banaye (0904-2 jaisa schema, issue null): 20261112-2045-1 (Jan 1 2027 go-live + Zoho = MoF ASP + Books setup), -2 (AED 50M se kam: ASP 31 Mar 2027, live 1 Jul 2027), -3 (penalties AED 5,000/month, AED 100/invoice). Facts: Zoho TechBizz 28 Oct 2026, Zoho blog, Zoho Books UAE setup article.
- Flow main account project "Nov 12 - 19:42": 9 clips (3 looks). Clips -> GitHub: editor ka Download -> 720p fetch wrap + anchor click block (kuch save nahi hota), clips outfit ke rang / contact sheet se job mein baante.
- BUG mila: YouTube description mein "<" ya ">" = 400 "invalid video description" -> upload fail, job qa_failed. Fix: description mein "›". DHYAN: state save (-X theirs) ne pehla fix overwrite kar diya tha -> dobara lagaya + status waiting_for_clips + Run workflow task assemble.
- Scheduled: qJyJzgDmXr8 (SME deadline, 13 Nov 21:30 IST), EWP-iKwLy60 (penalties, 14 Nov), aHYXCihA-UM (Jan 1 setup, 14 Nov). QA 93 / 92 / 91.6. Screen voice = edge (Gemini TTS quota khatam).
- TODO code: writer/build_description mein < > hatao; workflow input "topic" (Claude ka haath ka job band ho); long-video branch (Gaurav strategy chunega).

## 12 Nov 2026 shaam - #159 script theek karke upload, #160 skip (fake/galat news)

Gaurav: "Flow se videos bana ke sab YouTube pe upload karo; fake news nahi daalni - theek ho sake to theek karo, warna skip". Backup: backup-2026-11-12-before-fix-159-skip-160.

- #160 (20261112-0917-4, Zoho Analytics): story = NewsBytes "Zoho Analytics ~20% annual growth target" = revenue news, koi naya feature nahi; hook ise "launch" bata raha tha. Analytics AI agents Short 11 Nov ko already gaya. -> status skip (+ skip_reason), issue close. Koi clip nahi bana.
- #159 (20261112-0904-2, Optiven): news asli (TV47 11 Nov: Optiven ne Zoho One - Mail/WorkDrive/Cliq/Desk/Forms/Campaigns/Creator - liya, Head of ICT: software cost 40% kam) par CRM/Books article mein nahi. Script mein galat: "today", "up to 40%" sabke liye promise, "under three minutes", "Closed Won pe auto draft invoice" (native nahi). Claude ne job.json haath se theek kiya: hook "Optiven cut its software costs forty percent by moving its teams onto one Zoho stack", steps Zoho Books help doc se (Settings > Integrations & Marketplace > Zoho Apps > Zoho CRM; customers + items sync; CRM deal se estimates/invoices), RESULT bina number. Title "Stop Paying Twice: Connect Zoho CRM and Zoho Books".
- Flow main account (gauravsri069), project "Nov 12 - 19:42", Veo 3.1 Fast x3 = 60 credits. Naya Flow UI: prompt box + -> "Me" (Avatar) -> Add to prompt; settings chip Video 720p 8s 9:16 x1. Clip URL: editor kholne pe performance entries mein flow-content.google/video/<id> (signed) -> fetch blob -> button -> window.open(upload page) -> postMessage -> DataTransfer -> Commit.
- Run 43236091873 -> https://youtube.com/shorts/FJdJEHMpdQw, public 13 Nov 07:30 IST.
- Seekh: scout ab bhi revenue/growth news utha raha hai aur writer case-study ka number sabke liye promise bana deta hai. Fix (code mein abhi NAHI kiya): QA rule - case study number sirf us company ke naam se, "today" sirf <24h news pe, revenue/growth-target news = skip.
- Open: 13 Nov 21:30 slot khaali (#160 skip). Agla: replacement Short (Run workflow daily count 1) ya kal ka 07:17 run.

## 11-12 Nov 2026 raat - Books Short mein Flow screens (galti) -> asli screenshots; CRM Short

Gaurav: "Zoho Books ke video mein Zoho Flow ki screen laga ke QA pass kar diya; mere diye screenshots use karo".
Backup: `backup-2026-11-11-before-real-screens-guard`.
- Galti: writer rule (mera, 10 Nov) "naye feature ke liye flow chain" -> har Short mein Zoho Flow logo wali screens;
  QA product check nahi karta tha.
- Fix: `composer._product_screen` (doosre app / Flow chain wali screen -> Short ke product ka best-match ASLI
  screenshot assets/screens, warna usi product ka page); writer: sirf Short ke product ki screens, real pehle, Flow
  chain sirf Zoho Flow Short mein; script QA + video QA: wrong-product screen = blocker (zoho_screens < 40).
- `job.replaces`: rebuild upload se pehle purani video PRIVATE (delete nahi) + uska slot free.
- Hotelogix Short dobara (Books invoices list / integrations / GST settings real): QA 94 ->
  https://youtube.com/shorts/4JwXRwzbq28, 12 Nov 07:30 IST; purana IKAd19yW0lE private.
- Naya: job 20261111-1800-1 "Zoho CRM Now Sets Itself Up From One Sentence" (official Zoho post: 5 native
  customization agents, Setup > Zia > Models > Zoho Hosted LLM, "Customize with Agent", "Authorize Agent"), 3 Flow
  clips (main account) -> QA 92 -> https://youtube.com/shorts/louAaBoyLT4, 12 Nov 21:30 IST.
- Credits aaj: 6 clips = 120. 12 Nov ke dono slots bhar gaye; 13 Nov ke scripts 12 Nov 07:17 ka run banayega.
- Agla topic idea: Zoho CRM Cadences WhatsApp follow-ups (official post) - facts abhi padhne baaki.

## 11 Nov 2026 (3) - Hotelogix Short SCHEDULED + avatar voice rule

- Flow (main account, project "Nov 11 - 22:32"): 3 clips #153 -> assemble. QA 65/70: sirf awaaz ka farq (avatar "Me" =
  Gaurav ki Indian English awaaz; screen parts Gemini Achird ya edge en-IN-PrabhatNeural dono ko QA "American / doosra
  aadmi" kehta). Gaurav: "awaaz change hai to rehne de, upload kar" + aage "farq chalega".
- Code: avatar Shorts mein screen voice order edge (en-IN-PrabhatNeural) -> gemini -> piper; QA ko voice ka naam milta
  hai -> awaaz ka farq blocker NAHI (baaki sab strict). Faceless Shorts: Gemini pehle, one-voice rule strict.
- Job 20261111-1633-1 `owner_approved` -> https://youtube.com/shorts/IKAd19yW0lE, public 12 Nov 07:30 IST.
  Credits aaj: 3 clips = 60 (sab isi video mein lage).
- Gaurav naraz: bahut time laga (apt mirror + Gemini overload + QA voice rebuilds). Agla: 12 Nov 07:17 run 2 scripts
  banayega -> Gaurav Flow tab khole -> Claude clips + upload -> schedule; ab awaaz se rebuild nahi hoga.

## 11 Nov 2026 (2) - raat: apt mirror down, Gemini overload, Hotelogix avatar job

- GitHub ke Ubuntu apt mirror ghanton down: ffmpeg + browser install steps ab `continue-on-error` (apt errors log
  mein dikhte hain, update fail ho to bhi install try). Script / Flow prompts bina ffmpeg ke bante hain; video bina
  ffmpeg ke khud fail hoti hai (kuch kharab upload nahi). GitHub release se static ffmpeg wala fix permission check
  ne roka - nahi lagaya.
- Run 43048656552 ~90 min: Gemini 503 high demand + 504 (5 min each) -> har script QA round ~6 min; facts step
  (Google Search grounding) free key pe hamesha 429 -> facts nahi milte -> QA ne bane-banaye CRM fields reject kiye
  (sahi). Cancel kiya. Fix: Gemini timeout 5 -> 2 min. OPEN: facts ke liye grounding ke bina raasta chahiye (article
  text khud fetch karna).
- Scout ab integrations / partnerships / customer stories bhi le sakta hai (pehle 0 angles).
- Claude ne khud: job 20261111-1633-1 "Hotelogix + Zoho Books: Hotel Accounts on Autopilot" (issue #153), facts =
  Hotelogix marketplace ka official Zoho Books page; 3 avatar clips, look naye generator se. Flow clips abhi
  BAAKI - Chrome panel ne jawab nahi diya. Agla step: Flow (main account gauravsri069, ~930 credits) mein #153 ke 3
  prompts -> clips -> upload link -> assemble. Agar clips nahi bane to kal subah ka run ise faceless bana dega.

## 11 Nov 2026 - SUBAH script, din mein Flow avatar (Claude), warna faceless + har Short ka naya HULIYA

Backup: `backup-2026-11-11-before-morning-avatar-looks`.
- 10 Nov ka "0 9" cron 11 Nov ko GitHub ne chalaya hi nahi (11 Nov ke saare runs sirf comments) -> koi faceless Short
  nahi bana. Ab cron `47 1` (07:17 IST) + backup `13 3` (08:43 IST), full hour se door.
- Gaurav ka naya flow: subah research + script + Flow prompts (issue). Default = AVATAR (`flow.faceless: false`).
  Gaurav din mein ek baar Flow tab kholta hai -> Claude clips bana ke upload -> GitHub assemble + schedule.
  Flow credit nahi / clips nahi aaye -> `flow.fallback()`: agle subah ke run mein (20 h) ya Run workflow task
  `fallback`, hours 0 -> wahi script FACELESS (photo cards + screens + Gemini voice) + issue comment. 4 din se purana
  waiting job = stale -> skip. Run workflow face `no` = seedha faceless. 20261025-0920-1 (Oct) -> skip.
- Huliya (`flow.look_parts`): outfit = rang (18) x kapda (14), kabhi repeat nahi (state used_outfits); jagah 36 (outdoor
  flag), sab use hone tak repeat nahi (used_places); beard (5) x hair (6) x chashma (5, sunglasses sirf outdoor),
  pichhle Short se alag (last_grooming). Prompt: "in this whole video he has ... - exactly the same in every shot".
  `flow.body`: face / skin / height / build avatar jaisa (hair + beard ab look se); NO tilak, mala, beads, thread,
  religious cheez, earrings, bracelets - professional.

## 10 Nov 2026 (8) - SAB GITHUB MEIN: roz faceless Shorts + avatar jab chahiye

Gaurav: "mujhe ye git me chahiye, Claude pe kuch nahi rakhna". Flow ka API nahi -> avatar clips GitHub se nahi ban
sakte. Gaurav ka faisla: "Dono: free roz + avatar jab main chahu". Backup: `backup-2026-11-10-before-zoho-faceless`.
- `niches/zoho.yaml`: `flow.faceless: true`, `flow.per_day 2`, `scripts.per_day 2`. Daily run (14:30 IST) = research
  -> facts -> script -> QA -> screens + Gaurav ki photo wale cards + cover + Gemini voice -> video QA -> YouTube
  schedule. Koi Flow credit, koi Claude nahi.
- Avatar Short: Actions -> GSX Automation Shorts -> Run workflow -> task daily, face `yes`, upload `yes` -> issue mein
  Flow prompts -> Gaurav Flow mein clips banaye -> issue ke upload link se daale -> assemble + schedule. (workflow
  input `face` wapas.)
- `screens._presenter_page` (view "presenter"): HOOK / PROBLEM / RESULT bina screen ke = Gaurav ki cut-out photo
  (assets/presenter, pose title ke hash se) + line ka card caption + chip NEW / THE PROBLEM / THE RESULT.
- `writer.news_facts`: Gemini + Google Search grounding se news ke asli facts (feature names, menu path sirf agar
  official doc mein) -> writer + QA dono ko. Writer + QA rule: naye feature ka menu facts mein nahi to settings page
  nahi, flow chain / AI chat screen.
- Duplicate story fix: `state.covered_titles` + `research._story_terms/_same_story` (zoho / generic shabd hata ke,
  plural fold, >=2 common + 50%) -> pichhle 30 Shorts ki story dobara nahi.
- Test runs (upload=no): 42838749565 faceless Short ban gaya (cover, photo cards, QA 94.5) - par menus bane-banaye
  aur topic duplicate tha -> upar wale fix. 42842538728: dedupe OK (2 skip), lekin Gemini daily quota khatam (429)
  -> facts nahi chale, QA ne dono scripts reject kiye (sahi). Facts step pehli baar 11 Nov 14:30 run mein chalega.
- Dhyan: jis din achhi Zoho news nahi, us din Short nahi banta (run "no Short prepared" - jaan-boojh ke). Bahut
  testing se Gemini free quota jaldi khatam hota hai.

## 10 Nov 2026 (7) - 2nd Short + har Short pe COVER + har Short ka naya LOOK

Backups: `backup-2026-11-10-before-apt-retry`, `backup-2026-11-10-before-zoho-cover-looks`.
- Daily run (count 2): 20261110-1149-2 (Zoho Analytics AI agents) facts se dobara likha (Ask Zia ke 6 agents,
  semantic layer, Analytics MCP server, AI observability, prices unchanged); 20261110-1209-4 (Arattai + MapmyIndia,
  consumer news, galat SalesIQ screens, 7 clips) skip + issue #146 close. Flow main account, project "Nov 10 - 17:43",
  3 clips -> QA 95/70 -> https://youtube.com/shorts/JiV57TU0m98, public 11 Nov 21:30 IST (Gemini voice, no backup).
- Workflow: ffmpeg/fonts apt install 2 baar 8 min pe atka -> ab 3 short tries (timeout 150/240 s, Acquire retries).
- COVER (Gaurav: "Shorts ke shuru mein meri photo + problem caption, bas starting mein"): `autopilot/thumbnail.py`
  wapas (Zoho-only cleanup mein hata tha). Zoho Shorts ka pehla ~1 s = cover (Gaurav cut-out + bada caption +
  Short ki apni screen + arrow), phir fade. Rang Zoho product se (`composer._ZOHO_ACCENT`), label = app_label.
  Writer ab `thumb_text` deta hai (3-6 words, *key words*). QA ko cover note Zoho pe bhi. cover.jpg custom thumbnail
  bhi try hota hai (channel verified nahi to sirf log). Fix: cover pe screen sides se kat'ti thi -> full width.
- LOOK (Gaurav: "har video ka look alag" = sirf outfit + jagah): `flow.outfits` (20) x `flow.places` (20) in
  niches/zoho.yaml; `flow.pick_look` = kabhi use na hua combination (state `used_looks`), pichhli video se na same
  outfit na same jagah, kam use hue pehle. Aaj ke 2 looks seed kiye. Test: 30 looks unique.

## 10 Nov 2026 (6) - Gemini screen voice FIX

Backup: branch `backup-2026-11-10-before-tts-fix`.
- Asli wajah: google-genai 3.0.0 (requirements `>=1.0` -> runner latest leta hai) ka default API ab `v1` hai; `v1` mein
  speechConfig field hi nahi -> 400 "Unknown name speechConfig" -> har Short ki screen lines backup voice (edge).
  Quota ki problem nahi thi.
- Fix `tts.py`: TTS client `http_options=HttpOptions(api_version="v1beta")`. Models: 2.5 flash/pro preview (pehle
  wali Achird awaaz) pehle, phir Gemini 3.8 Flash / Flash-Lite TTS + 3.1 Interactions API (`client.interactions
  .create`, style = speech_metadata annotation) fallback. (Interactions pe 3.8 abhi "model not found" deta hai.)
- `python -m autopilot.main ttstest` (Run workflow -> task `ttstest`): Short banaye bina voice check. Run 42805726805:
  OK, Achird 6.4 s via gemini-2.5-flash-preview-tts.
- Scheduled Short q4Fsi7ctYDY (11 Nov 07:30) abhi bhi edge voice wala hai - Gaurav decide kare: rakhe ya rebuild.

## 10 Nov 2026 (5) - pehla Zoho trending Short scheduled (Zoho Campaigns AI agents)

Gaurav: "check karke video bana ke upload kar do, dono Flow accounts mein se jo marzi".
- Job 20261110-1008-2 ki script news ke asli facts se dobara likhi (IT Brief 30 Oct / Techeconomy 5 Nov: Campaigns
  mein MCP se AI agent workflows - build / schedule / analyse, permissions + approval; native WhatsApp campaigns;
  frequency capping email + SMS + WhatsApp; paid plans $4/month). Menu naam news mein nahi -> steps general (AI chat
  + flow screens). 141 words. Issue #142 update (REST API; gh GraphQL is session se blocked).
- Flow: Golu Sri (/u/1) pe sirf 55 credits (reset 13 Nov) -> MAIN account gauravsri069 (1,050 credits) use kiya.
  Project "Nov 10 - 16:16" (flow.google.com/u/0/project/3eae42b3-bb38-434e-9b4e-1075a0e7c30f), Veo 3.1 Fast x3 = 60.
  Avatar "Me": har clip pe dobara; dhyan - naya video list mein upar aata hai aur list khisakti hai.
- Clips -> GitHub bina download: fetch + createObjectURL wrap (blob pakdo) + HTMLAnchorElement.click block (Gaurav
  ke computer pe koi file save nahi) -> button -> window.open(upload page) -> listener -> postMessage -> DataTransfer
  -> Commit (918603a). Text match 1.00 / 1.00 / 0.85.
- Run 42803008520: QA 95/70 -> YouTube https://youtube.com/shorts/q4Fsi7ctYDY, public 11 Nov 07:30 IST, titles
  ar/de/fr/es/hi.
- BUG (open): Gemini TTS 400 INVALID_ARGUMENT "Unknown name speechConfig" (quota nahi!) on
  gemini-2.5-flash/pro-preview-tts -> screen lines backup voice edge (avatar se alag awaaz). Fix: current Gemini TTS
  model / API format check karo (tts.py MODELS + speech_config), google-genai 3.0.0.

## 10 Nov 2026 (4) - pehla Zoho-trending run + QA ko news dikhana

Run 42792655507 (count 2): research ne asli Zoho news pakdi (Vembu AI jobs 5 publishers, Zoho Analytics AI agents
3, Zoho Campaigns WhatsApp + AI agents 3). Gemini bahut 503 / 504 / 429 (quota khatam) -> ~55 min.
4 angles: 3 script QA mein fail (galat Analytics API endpoint, Campaigns ka "Zia" engine nahi, Zoho ka restaurant POS
nahi - QA ne sahi pakda). 1 bana: job 20261110-1008-2 "Automate WhatsApp Marketing with Zoho AI Agents" (issue #142).
- Lekin usme news Zoho CAMPAIGNS ki thi, script mein "Zoho Marketing Automation", shayad bane-banaye menus
  ("AI Agent Assistant -> Enable AI Agent") aur "40% engagement" jo kisi source mein nahi -> status `skip`
  (CLAUDE.md rule 3: galat Zoho steps upload nahi). Gaurav is ke clips na banaye.
- Fix: `writer._news_qa_rules` - trending mode mein QA agent ko news (title + summary) milti hai; reject agar
  product news se alag, koi number / % / price news mein nahi, naye feature ke menu ka naam pakka nahi, ya hook
  mein news nahi. (Pehle QA ko story bheji hi nahi jaati thi.)
- Agla: daily run 14:30 IST (Gemini quota reset ~13:30 IST) naye QA ke saath. Zoho Campaigns news (30 Oct - 5 Nov)
  ab bhi 7 din window mein hai.

## 10 Nov 2026 (3) - sirf ZOHO ki trending news

Gaurav: "zoho ki trending news ko pakadna hai". Pehle run (cancel kiya, kuch commit nahi hua) mein top 8 news
saari ek hi Claude Fable 5.2 launch ki copies thi - Zoho ki ek bhi nahi.
- `sources.news_must_mention: ["zoho"]` - news mein "zoho" na ho to topic nahi. Feeds ab sirf Zoho news: Google
  News "Zoho" (US / IN / AE / GB), Zoho launches / announces, Zia / Zoho MCP / Zoho AI, Zoho CRM / One / Books /
  Desk, partnership / integration / pricing, India (Arattai, Zoho Mail, Vembu, GST, Zoho Payments), Gulf (ZATCA /
  UAE e-invoicing), HN "Zoho", Google Trends IN / US / AE. `news_max_age_hours: 168`.
- `research._cluster`: ek hi story ke kai publishers = EK item, `publishers` = kitne chhaap rahe (asli trend).
  Score = (publishers-1) x3 + min(trend,10) + freshness (24h +4 ... 120h +1).
- Scout HARD RULE ab "TRENDING ZOHO NEWS": launch / feature / integration / pricing / compliance / Zoho viral;
  revenue / funding / awards jaisi news skip jab tak usme user ke kaam ka feature na ho.
- Mock test: Claude news drop, 3 copies -> 1 item (3 publishers, top), 9 din purani drop.

## 10 Nov 2026 (2) - SIRF TRENDING NEWS pe Shorts (research + scout)

Backup: branch `backup-2026-11-10-before-trending-research`.
Gaurav: "mujhe trending news per hi chahiye, niche research aur acchi karo, agent sirf trending chizein uthaye".
- `niches/zoho.yaml -> sources`: `trending_only: true`, `news_max_age_hours: 96`, `evergreen_fallback: false`.
  `feeds` = sirf news (Zoho launches, OpenAI / Anthropic / Gemini launches, AI agents, MCP, Salesforce / HubSpot AI,
  WhatsApp / Meta lead ads, e-invoicing UAE / Saudi / Europe / India, TechCrunch AI, The Verge AI, HN front page,
  Google Trends US / AE / IN / DE). `community_feeds` = reddit / stackoverflow (sirf proof, kabhi topic nahi).
  `trending` pillar weight 10.
- `research.py`: trending mode mein news ka score = (kitne alag sources wahi story chala rahe) x2 + freshness
  (24h +4, 48h +2, 72h +1). Bina date wali news nahi. Google News title se publisher alag. Problem bank band.
  Log mein top 8 news score + age ke saath dikhti hain.
- `writer.py` scout: upar HARD RULE - har angle ek NEWS item pe, hook mein news ka naam, sirf news ke facts;
  community / evergreen / story_index -1 wale angles code mein drop. Script writer ko bhi "TRENDING NEWS (x hours
  old)" source milta hai aur hook news se khulta hai. Fresh news na mile to us din Short nahi banta (run fail
  "no Short prepared") - random topic se behtar.
- Mock test: 6 din purani news drop, publisher parse, community + evergreen angle drop - sab sahi.

## 10 Nov 2026 - SIRF ZOHO NICHE (Claude-wealth niche hata diya)

Backup: branch `backup-2026-11-10-before-zoho-only` (change se pehle ka main - Claude niche wapas chahiye to yahin se).
Gaurav: aage se sirf Zoho wala niche chalega, baaki niches nahi chahiye; sirf Zoho ki videos bane aur upload hon.
- `channel.yaml`: `active_niche: zoho`, niches list mein sirf `zoho`. Koi aur niche (env NICHE) ab error deta hai.
- Hataye: `niches/claude_wealth.yaml`, `research/claude_wealth_bank.yaml`, `autopilot/niche_claude_wealth.py`,
  `autopilot/thumbnail.py` (cover sirf Claude niche ka tha), `state/benchmark_claude_wealth.json`.
- Workflow "Run workflow" se `niche`, `face`, `topic` inputs hataye (sirf Claude niche ke the).
- Claude ke 2 jobs jo clips ka wait kar rahe the (20261027-1000-1, 20261028-1047-1) -> status `skip`. Zaroori tha:
  Zoho ka daily run 2 waiting Shorts pe ruk jaata hai (flow.max_waiting 2), aur ye dono bhi gine ja rahe the.
  Ab sirf Zoho ka 20261025-0920-1 wait kar raha hai.
- Code ke `if not IS_ZOHO` branches waise hi chhode (ab kabhi nahi chalte) - Zoho path ek line bhi nahi badla.
  Test: saare autopilot modules Zoho settings pe import hote hain.
- YouTube pe pehle se scheduled Claude Short (6-nZhetyLJ4, 10 Nov 21:30 IST) repo se nahi rukta - YouTube Studio
  mein private / delete karna hai agar nahi chahiye.
- Zoho niche = roz 1 Short (flow.per_day 1), jisme Gaurav ke Flow clips lagte hain (jaise 27 Oct se pehle).

## 2 Nov 2026 raat - Shorts ka THUMBNAIL / cover (Gaurav ka chehra + title + Claude screen)

Backup: branch `backup-2026-11-02-before-shorts-thumbnail` (change se pehle ka main).
Gaurav: Shorts feed mein jo pehla frame dikhta hai wahi "thumbnail" hai - wo ek plain screen card tha, koi rukta nahi.
Chahiye: title likha ho + meri photo + main Claude screen dikha raha hoon (jaise "WhatsApp automation on real estate").
- Naya `autopilot/thumbnail.py`: 1080x1920 cover - bada uppercase title (key words yellow marker pe), Gaurav ka
  cut-out (neeche, ek side), Short ki apni Claude screen tilted card mein (chat > code > chain > pehli screen),
  yellow arrow, aur "$2,000 PER MONTH" sticker jab title / SELL / MATH card mein price ho. Rang = segment accent.
- Photos: `assets/presenter/` (5 poses: point_up, point_you, wow, open_hands, arms_crossed) - uske apne Flow avatar
  clips se frame nikaal ke rembg (u2net_human_seg) se background hataya, Veo watermark crop. index.yaml = side.
  Nayi pose: transparent PNG + ek line index.yaml mein. Pose title ke hash se rotate hoti hai.
- composer.py (sirf Claude niche, Zoho waisa hi): Short ka pehla ~1 s = cover (halka zoom-in, hook voice neeche chal
  rahi, phir 0.2 s fade) -> feed / grid mein pehla frame hi thumbnail. Length / voice sync same. Cover fail ho to
  Short bina cover ke banta hai (kabhi block nahi).
- Upload ke baad `g.set_thumbnail` cover.jpg ko custom thumbnail bhi lagata hai (best effort; channel phone-verified
  na ho ya Shorts ignore kare to sirf log). cover.jpg artifacts + previews branch mein bhi.
- Writer (Claude niche) ab `thumb_text` deta hai (3-6 words, *key words* stars mein). Purane scripts: title se
  chhota text (":" / "that" pe kaat, max 7 words, "with Claude" hata ke).
- QA prompt: pehla ~1 s cover jaan-boojh ke hai - frozen frame nahi.
- Test (local): 3 purane scripts se covers + ek poora render (24.9 s = voice length, cover 0-1 s, phir Short).
- Pehla asli Short with cover: agla daily run (14:30 IST). Jo Shorts pehle se YouTube pe schedule hain unpe cover nahi.
- 2/3 Nov raat: Gaurav ke kehne pe bacha Short 20261101-1640-6 (E-commerce Inventory Tools) cover ke saath assemble
  (run 41500013914): QA 89/70, scheduled 6 Nov 09:30 PM IST (jIzVVIZkDg8). Custom thumbnail API ne 403 diya
  ("doesn't have permissions to upload and set custom video thumbnails") = channel custom thumbnails ke liye
  verified nahi -> Gaurav youtube.com/verify (phone) kare; tab tak Short ka pehla frame hi cover hai.
- Us cover mein 2 kami dikhi, aage ke liye fix: "E-" / "COMMERCE" hyphen pe toota (ab hyphen wale shabd nahi tootte)
  aur khaali code screen ("// your code here") chuni gayi (ab chat > Claude Code command > code > chain > numbers,
  khaali screen kabhi nahi). Uploaded video mein purana cover hi hai.

## 1 Nov 2026 raat (21:00+) - v4: faceless 2/day + audience segments + YouTube schedule

Gaurav: dono Claude Shorts YouTube pe schedule karo; wealth niche B2B (CEO / business owner) + salaried investor
(IPO, gold/silver Diwali, insurance) + 3-6 lakh wale free tools se kamaayein + sirf phone wale (simple) + developers;
roz 2 videos, poore hafte ka stock; credits na ho to bhi video jaaye (bina chehra); Zoho niche alag file mein rahe.
- Scheduled (owner_approved): video editing 1303-1 -> 1 Nov 9:30 PM IST (XlQM0Y3s8Ls, QA 95 Gemini voice);
  podcast clips 1430-1 -> 2 Nov 7:30 AM (nvndlkV21F8, QA 58, Gaurav approved).
- `niches/claude_wealth.yaml`: `niche.segments` (beginner_free, b2b_ceo, investor_research, developer_side,
  simple_phone, claude_tips) - har ek ka audience, about (safety ke saath), accent, format (money recipe ya apna).
  Rotation `state.rotation.claude_wealth_segment`. `flow.faceless: true` + `flow.per_day 2` + `scripts.per_day 2`.
- Faceless: FACE_BEATS khaali -> koi Flow clip nahi, har line screen + ek hi TTS voice (voice-change problem khatam);
  job status "ready"; daily run hi build + QA + schedule karta hai (workflow daily pe bhi ffmpeg / browser install).
  Run workflow input `face: yes` = chehre wala Short (HOOK clip) jaise pehle.
- Fix: same run mein bane faceless job ko `_still_pending` "already finished" samajhta tha -> upload nahi hota tha.
- Research (Gaurav ke channels): Patrick Dang "laziest way to make money with Claude at night" (AI ad studio,
  ~$2K/month/client, Meta Ad Library), Mark Tilbury "laziest way with AI" 8.4M, Ishan Sharma "start a business with
  Claude Code 2026", Easy AI Coding (websites with Claude Code). 3 recipes bank mein + benchmark references.
- Gaurav ko bataya (policy): investing = sirf "Claude se research", kabhi buy/sell tip nahi; doosron ke podcasts /
  kathas re-upload = copyright + reused content - nahi; original Krishna kahaniyan (public domain) alag channel pe
  behtar. Face clips sirf jab Claude session open ho (Flow Chrome mein chalta hai).
- Batches: daily count 4 (2 QA pass, 2 QA fail -> rebuild) + count 6 queued.
- Batch result (1 Nov raat): 10 Shorts scheduled 1-6 Nov (07:30 + 21:30 IST) - list in state.json slots. QA noisy
  (same video 92 / 63) -> Claude niche `benchmark.publish_floor: 55`: technically clean Shorts schedule even under 70.
- Limits hit: YouTube "exceeded the number of videos they may upload" (~10-11 uploads / day for this channel) -
  1640-6 retries in the next run; Gemini free quota 429 by night -> daily cron moved 10:00 -> 14:30 IST ("0 9 * * *"),
  after the quota reset (~13:30 IST). Pending runs in the "autopilot" group get cancelled when another run queues
  (one pending max) - re-dispatch after the running one finishes.

## 1 Nov 2026 raat - Claude niche v3 "money recipe" (Gaurav ne v2 reject kiya)

Backup: branch `backup-2026-11-01-before-money-format`.
Gaurav ka feedback (v2 video-editing Short): "samajh nahi aaya kya hai / kyun; wealth se related nahi; Claude Project se
koi wealth nahi banta; screens bekaar, Claude jaisi nahi lagti; crop / grey kharab; credits waste". Chahiye: jo video
dekhe woh paise kamaye - 60 s ke andar.
- Script (niche_claude_wealth.py MONEY_SHAPE + _MONEY_RULES): HOOK (face: kaun kitna pay karta hai kis cheez ke liye) ->
  SELL (kya becho, kisko, price range + named source) -> CLIENTS (pehla client kahan + Claude DM likhe) -> STEP 1 (Claude
  asli kaam, exact prompt) -> STEP 2 (delivery chain) -> MATH (example month, source ke low end pe, "not a promise")
  -> RESULT (catch + is hafte kya karo). 110-150 words. Scout: "wealth" = koi paid service / product jo viewer bech sake.
- Screens v3 (screens.py _chat_page_v3 / _money_page, sirf Claude niche): Claude app jaisa cream chat (serif answer,
  beige user bubble, "Reply to Claude..." box), bada bold money card (total green), chain bada; highlight = yellow
  marker (grey dim + red box + cursor hata diye); composer zoom ~1.04 (crop nahi); labels WHAT TO SELL / FIRST CLIENT /
  STEP / THE MONEY / THE CATCH.
- Presenter shot pe dark lower band (composer._lower_band): Veo ne hook clip mein garbled subtitles jala diye the
  ("500s$000 Cladess a morth") - band unhe chhupata hai, captions us par.
- Topic order (Gaurav): video editing -> local business services (healthcare admin, real estate, restaurants) -> free
  GitHub Claude Skills (open_source_skills weight 4) -> trading tools (no tips).
- Job 20261101-1430-1 (issue #94) "Sell Podcast Clips with Claude: $500 a Month per Client": hook / MATH / STEP 1 haath se
  theek kiye (AI ne "$1,500 according to ClipSpeed" aur "< 6 hours" gadha tha). Source: ClipSpeed rate guide 2026
  ($500-$2,000/month). Hook clip main ID se (20 credits; main pe ab 10 bache, reset 2 Nov 3:45 PM). Video 34 s,
  Gaurav ko bheja. QA 60-67 (voice: Gemini TTS quota khatam -> edge voice; "presenter sirf hook mein"). upload=false.
- Rejected v2 job 20261101-1303-1 -> status skip.
- Next: Gemini TTS quota wapas aane par (kal) 20261101-1430-1 dobara assemble (status qa_failed -> rebuild hota hai) ->
  voice match behtar. Gaurav haan bole to owner_approved + upload true.

## 1 Nov 2026 - Claude niche v2 (1 clip + industry screens, 1.5x) + Zoho #66 from existing clip

Backup: branch `backup-2026-11-01-before-zoho-and-claude-clips` (main jaisa tha, v1).

Gaurav ne maanga: ab har Short mein sirf EK Flow clip (tera chehra, max 2), baaki Claude screens + text; pace 1.5x;
zyada professional - alag jagah / background; har industry (video editing, marketing, healthcare, trading,
logistics...) mein Claude se wealth / automation; real news / trending free Claude Skills GitHub repos; kuch fake,
rumour ya illegal nahi. Zoho niche alag hi rahega (settings same).

- Pipeline 28 Oct se ruka tha: 4 Shorts clips ka wait (Zoho #66 #73, Claude #82 #84) -> daily run skip.
- `niches/claude_wealth.yaml` v2: `flow.face_beats: [HOOK]` (1 clip), `speed 1.5` + naya `tts_speed 1.5`
  (screen voice bhi same pace), `max_waiting 4`, 8 outfits; `niche.industries` = 13 fields (id, name, accent
  colour, about + safety, place). Naya pillar `open_source_skills` (trending free Claude Skills / MCP repos on
  GitHub), trending weight 3, skip mein rumours / fake screenshots / illegal; nayi feeds (GitHub skills, industries).
- flow.py: SPEED cap 1.6, TTS_SPEED (Zoho = 1.0, untouched), look = outfit + industry place (Claude niche),
  env TOPIC (workflow input "topic") = us din ka hand-picked topic, industry rotation `state.rotation.claude_wealth_industry`.
- niche_claude_wealth.py: scout ko industry order + topic; script mein sirf HOOK face, PROBLEM / FIX / STEP / RESULT
  sab screens (PROBLEM = numbers / client chat card, RESULT = before/after + catch); mix of screen types.
- composer.py `_layers_v2` (sirf Claude niche): dark navy card, industry colour glow + grid, industry naam upar.
  Zoho card unchanged. Local render test: /tmp frame theek dikha.
- Jobs: #66 #73 #82 #84 ab sirf HOOK clip maangte hain. #66 ke paas hook clip pehle se tha (Golu Sri) -> assemble
  (upload=false, Gaurav pehle dekhe). 
- Naya Short: run "daily" + topic "video editing with Claude" -> job 20261101-1303-1, issue #86 "How Video Editors
  Automate Repurposing Retainers With Claude" (upload=false). Hook clip main ID (gauravsri069, flow.google.com
  bina /u/1) se Veo 3.1 Fast (20 credits), project "Nov 01 - 18:40". Clip GitHub pe: page mein
  performance entries se flow-content /video/ URL fetch -> blob -> button -> window.open(upload page) ->
  postMessage(blob) -> DataTransfer -> Commit (koi download nahi hua).
- Flow UI (1 Nov): naye project mein right side "Agent" panel khulta hai - band karo, prompt box mein "Agent" chip
  off karo, tab settings chip (Video | 9:16 | model | x1) dikhta hai. Default model Omni 1.1 Flash + x2 - Veo 3.1 Fast
  + x1 chuno.
- Analytics (Oct 4-31): 1.4K views, 433 engaged, 12 likes, +12 subs (total 12), 2.8 watch hours; traffic 70.5%
  YouTube search, sirf 17.2% Shorts feed; 52.9% stayed / 47.1% swiped away. Top: UAE e-invoicing (157), ZATCA (91).
  YPP: 1,000 subs + 10M Shorts views / 90 din (1 Feb 2027 se naye applicants: 20M Shorts views ya 8,000 hrs).
- Results: #66 (sirf hook clip) QA 58 - voice change 0:05 (avatar Indian accent -> narrator) -> status "skip" +
  "parked" note (Gaurav run 41309204763 ka artifact dekhe; theek ho to owner_approved). Video-editing Short
  20261101-1303-1: QA 66 -> fixes (Claude niche: TTS style + Flow accent Indian English, backup voice
  en-IN-PrabhatNeural, gentle zoom 1.18 taaki text na kate, music 0.34) -> QA 65 (36 s). Gemini TTS quota aaj khatam
  tha -> screen voice edge. Bacha blocker: avatar voice vs TTS voice (1-clip design mein hamesha switch hota hai).
  Video Gaurav ko chat mein bheja; status qa_failed, upload=false. Haan bole to job.json owner_approved + upload true
  -> assemble.
- Naya: workflow har assemble ke baad Shorts ko branch `previews` pe copy karta hai (newest 6) - artifacts Claude
  session se download nahi hote (blob host 403), previews branch se `git show origin/previews:<job>/short.mp4`.
- Script mein ek number "Up to 50% reported by agency studies" - source naam nahi hai (rule todta hai). Agle scripts
  ke liye QA ko "named source" pe aur strict karna hai.
- Open: Gaurav PDF (exhibitors promote) - link "Missing files" deta hai, chat mein attach karna hai.

## 27 Oct 2026 raat - pehla Claude-wealth Short end-to-end TEST (pass)

- Gaurav: Claude ka koi scheduled task / artifact nahi chahiye; sab GitHub se chale; paid kuch nahi; Flow theek hai. "GSX Flow clips autopilot" task kabhi save hi nahi hua (computer approval nahi) - koi Claude scheduled task active nahi.
- Run #141 (manual daily, niche claude_wealth, upload=no) -> job 20261026-1943-1, issue #78 "Turn Your Weekly Routine into Claude Skills You Can Sell" (bank order 1). Scout ne rotation sahi follow kiya.
- Flow: Golu Sri (/u/1, srig9056) 65 credits; main gauravsri069 50 credits. Project "Oct 27 - 01:16" (flow.google.com/u/1/project/108da973-e1d6-47ba-907e-7c0c7f951eec). 3 clips x Veo 3.1 Fast (20) = 60 credits, 5 bache.
- Flow UI (Oct 2026): New project -> prompt box ka settings chip: Video | Ingredients | 9:16 | model | x1. Models: Omni 1.1 Flash (12 credits / 8s 720p - naya, sasta, abhi test nahi), Veo 3.1 Lite / Fast (20) / Quality. Avatar: prompt box "+" -> asset list -> "Me" (Avatar) -> Add to prompt. Har send ke baad avatar hat jaata hai - har clip pe dobara lagao, aur list mein naye videos upar aate hain: naam dekh ke "Me" chuno (ek baar galti se video lag gaya tha, send se pehle pakda).
- Clips -> GitHub: editor page pe fetch-hook (window.fetch wrap, video blobs), Download -> 720p; Flow page pe button -> window.open(upload page) -> us tab mein message listener + DataTransfer -> Commit to main. Teeno clips ek commit -> run #142 assemble -> QA PASS ("Short ready", upload=no isliye YouTube pe nahi gaya). Video: run 40390928994 artifact.
- Clips ka contact sheet: ek hi look (navy blazer + skyline), koi burned-in subtitle nahi, gestures alag (stop-hand, hands, thumbs up).
- #66 (Zoho) PROBLEM clip mein Veo ne garbled subtitles jala diye the - retake chahiye.
- Open: Gaurav video dekhe (run 40390928994 -> Artifacts). Theek ho to us job ko upload karwana (job.json "upload": true + re-assemble, ya agle Shorts upload=yes). Daily 10:00 run script banata hai; clips abhi bhi browser se (Gaurav ya Claude in Chrome) - koi auto scheduler nahi, Gaurav ke kehne pe.

## 27 Oct 2026 - NICHE SWITCH: Zoho -> "Claude se wealth" (Zoho code waisa hi)

Backup: branch `backup-2026-10-27-zoho-before-claude-wealth` (commit 2ad7606) + repo mein `backups/2026-10-27_ZOHO_BACKUP/` (README + "ZOHO BACKUP" logo + code + settings copy). Git tags proxy block karta hai, isliye tag nahi bana. Short artifacts (runs 24 Oct) is session se download nahi hue (GitHub ka blob storage host blocked) - videos YouTube pe already hain.

- `channel.yaml` ab sirf SWITCH hai: `active_niche: claude_wealth`. Wapas Zoho = `active_niche: zoho` -> Commit. Ek run ke liye: Actions -> Run workflow -> niche.
- `niches/zoho.yaml` = purana channel.yaml, ek line nahi badli. `niches/claude_wealth.yaml` `extends: zoho` (presenter, looks, gestures, schedule, QA limits wahi), apna niche/feeds/pillars/benchmark.
- Code: har jagah `if not IS_ZOHO` switch; naya niche ka dimaag `autopilot/niche_claude_wealth.py`. Test: purane code vs naye code (NICHE=zoho) ke saare prompts, titles, descriptions, screens HTML, QA prompts byte-identical.
- Har job.json mein `"niche"`; purane jobs = zoho. Assemble pehle active niche ke jobs banata hai, phir baaki niche ke jobs child run mein unki apni settings se (#66, #73 Zoho hi rahenge). Claude niche mein sirf apne waiting jobs gine jaate hain (Zoho ke 2 waiting jobs Claude ko nahi rokte).
- Rotation: 4 wealth -> 1 problems (state.json `rotation.claude_wealth`). Pehle 5 bank mein `order` 1-5: Claude Skills bechna, Claude Code se "finish my app" service, local business AI intake automation, Claude Project se social media service, phir problems #1 = YouTube inauthentic-content / AI persona demonetization.
- Research bank: `research/claude_wealth_bank.yaml` (har number ke saath source; trading sirf myth-busting).
- Naya screen "notes" (numbers / checklist card). Claude niche mein Zoho app pages nahi banti.
- Benchmark rubric alag file: `state/benchmark_claude_wealth.json`; workflow ab `state/*.json` commit karta hai.
- Scheduled task "GSX Flow clips autopilot" (roz 11:05 IST, auto approval): Chrome mein Flow /u/1 -> clips -> GitHub upload. ABHI computer se bound NAHI hai -> Claude desktop app mein us task pe "Require this computer" on karna hai, warna cloud mein chalega aur Chrome nahi milega.
- Galti: local dry-run ne asli issue #77 bana diya ("Sell your know-how as Claude Skills") - test hai, Gaurav close kare (Claude ko close karne ki permission nahi mili).
- YouTube rule (support.google.com/youtube/answer/1311392): AI persona se health / legal / financial advice = monetization nahi. Isliye niche "kaise kamate hain" (business + tools) hai, kabhi stock/crypto/trading tip nahi. QA isko block karta hai.

## 24 Oct 2026 (shaam) - #47 + #46 scheduled, clips seedha git push se

Backup: branch `backup-2026-10-24-before-47-clips`.

- Gaurav ne 6 downloaded clips chat mein diye = 3 unique (baaki byte-same duplicates), teeno #47 (20261015-2229-3). Claude ne seedha `git push` se jobs/20261015-2229-3/clips/ mein daale (koi manual upload nahi) -> run #125.
- Run #125: #47 scheduled 25 Oct 09:30 PM IST (8Dqrvvh7n2I), #46 scheduled 25 Oct 07:30 AM IST (zQZbqqgF6IM) - #46 pe clips nahi badle, sirf re-assemble se QA pass (screen part backup voice 'edge', Gemini quota khatam). #53 scheduled 24 Oct 09:30 PM IST (KkEUyae9-RI).
- Flow: Golu Sri = srig9056 = Flow URL `/u/1/` (bina /u/1 kholo to main account khulta hai - Gaurav ko ye pasand nahi, hamesha /u/1). Golu Sri pe ~55 credits, avatar "Me". Ek extra #47 Clip 1 galti se generate hua (20 credits).
- #66 (20261024-0903-1): Golu Sri pe clip 1 + 2 bane (project "Oct 24 - 16:04", flow.google.com/u/1/project/e7b427c3-3b2d-4fba-bb62-6bd562ddb222) aur Flow page se seedha GitHub upload (fetch-wrap + window.open + postMessage + DataTransfer). Open: clip 3 (RESULT, "Cut ticket resolution time in half...", smiles + opens both arms) - Golu Sri pe ~15 credits bache, kal +50 aane pe banao. Screen-part voice change ka asli wajah (tts.py) abhi bhi check nahi kiya.

## 24 Oct 2026 - YouTube token + #53 owner-approved

Backup: branch `backup-2026-10-24-before-owner-approve-override` (change se pehle ka main).

- YT_REFRESH_TOKEN expire / revoke ho gaya tha (runs #119, #120: `invalid_grant`). Gaurav ne OAuth Playground se naya token banake secret update kiya (Google Cloud project `gsx-shorts-511217`, "Web client 1", app already "In production"). Test: run #123 (comments) bina error.
- #53 (20261017-0845-1): clips Flow se bane (2 gauravsri069 pe, 1 srig9056 pe), run #121 -> QA 58/70 (voice change 0:12-0:41, screen part). Gaurav ne video dekh ke bola upload karo.
- Naya: job.json mein `"owner_approved": true` -> sirf us job pe QA block skip (flow.finish). Baaki sab Shorts pe QA utna hi strict. Ye flag tabhi lagao jab Gaurav ne khud video dekh ke haan bola ho.
- Open: #47 (20261015-2229-3) clips nahi bane; #46 (20261015-2228-2) qa_failed, retakes chahiye; #66 (20261024-0903-1) clips ka wait. Screen-part voice change ka asli wajah (tts.py) abhi check nahi kiya.

## 14 Oct 2026 - Flow account switch + presenter variety

Backup: branch `backup-2026-10-14-before-presenter-variety` (change se pehle ka main).

Clips kyun nahi ban rahi thi: robot theek tha (research + script + issue roz ban rahe the). Clips Flow mein haath se / Claude in Chrome se banti hain - kisi ne banayi nahi + purane account (gauravsri069) mein credits khatam (~90 -> ab ~30). Naya Flow account: srig9056 (920 credits, project "Oct 13 - 22:36"). GEMINI_API_KEY badalni ho to: repo Settings -> Secrets and variables -> Actions -> GEMINI_API_KEY -> Update (abhi zaroorat nahi, purani key chal rahi hai).

#17 (20261014-0941-1, Stuck CRM deals): purane account se 3 clips -> run #53 -> scheduled 15 Oct 07:30 IST (A3r_WPRLf_U). Outfit avatar wala grey blazer aaya (look wala nahi) - teeno clips same.

Gaurav ka feedback (presenter): har clip mein same chalna / dekhna; body kabhi patli kabhi theek; location hamesha office; kapde ek jaise. Chahiye: alag gesture + body language har baar, alag jagah (office ke bahar campus/park, street, terrace, lounge), body bilkul reference photos jaisi, kapde smart-casual mix (na Gen-Z, na stiff formal).

Kya badla (sirf prompt text, editor/QA/pipeline code nahi chhua):
- channel.yaml flow.looks: 12 naye smart-casual looks, kai outdoor (corporate campus walkway, city sidewalk, rooftop, cafe terrace, office park courtyard, lounge, lobby).
- channel.yaml flow.body: chehra, skin tone, baal, beard, height, build reference photos jaise - "never slimmer, never heavier" har prompt mein.
- channel.yaml flow.gestures: beat-wise pools (HOOK/PROBLEM/FIX/STEP/RESULT/CTA/ANY). Research: presenter kabhi poora still nahi, walk-in, weight shift, ek dost se baat jaisa tone, ~15% zyada energy.
- flow.py prompt(): har line ke liye pool se gesture (line text se seed, isliye clips mein alag). "walk" wale gesture pe camera = smooth gimbal (warna static). Tone: "confident, friendly business tech explainer, smart and natural, not stiff".

Open / next:
- #15 (20261013-1228-3, Sort Inbound Emails) - naye account ke project mein email/inbox wale clips dikh rahe hain ("Man talking about inbox assistant", "Man explaining email sorting AI") - check karke upload karna hai; agent ne "six video generations" bhi queue kiye the.
- Gestures abhi fixed pool se aate hain. Agla step (Gaurav ne maanga): research agent roz trending Shorts presenters ka body language / hook style dekh ke pool update kare.
- Naye prompts ka pehla test: kal 10 baje wala issue.

## 13 Oct 2026 shaam - voice + black screen fix, editor/QA tight

Backup: branch `backup-2026-10-13-before-voice-blackscreen-fix` (fix se pehle ka pura code). Latest 4 Shorts ke artifacts (runs #39, #41, #42, #43) Gaurav ke browser mein download kiye.

Problem 1 - black screen 3-5 s (YouTube pe gaya): screen lines ke neeche flow.py ek KAALA placeholder video rakhta hai; composer whisper word-timings se decide karta tha kab presenter / kab screen. Sabse sambhav wajah: timing 1-2 s galat -> presenter shot placeholder mein chala gaya = kaala screen. Purana check (blackdetect d=1.0, default pic_th) captions wale kaale frame ko pakad hi nahi paata tha.
Fix: flow.build har part ki EXACT length (clip / TTS line) ka timeline banata hai -> composer.plan_parts() shots wahi se lagata hai (word timings sirf captions ke liye). composer final edit pe black_spans() chalata hai - 0.1 s bhi kaala (captions ke neeche bhi, pic_th 0.85) = build fail, upload nahi. editor.check_media bhi wahi strict check. Veo clip ke start/end ka black fade prep_clip mein kat jaata hai.

Problem 2 - awaaz badalna: tts.py har 429 ko "quota khatam" maan leta tha (asal mein aksar sirf per-MINUTE limit hota hai) aur line-by-line fallback karta tha -> ek hi Short mein lines alag-alag awaaz mein.
Fix: per-minute 429 -> retryDelay wait karke wahi Gemini voice (Achird). Backup voice (edge / Piper) SIRF jab har Gemini TTS model ka DAILY quota khatam ho. tts.speak_all(): Short ki saari screen lines EK hi provider se - kabhi mix nahi. Har line whisper se suni jaati hai (Gemini kabhi style-instruction bol deta hai / shabd kaat deta hai) -> galat ho to dobara. Backup voice laga to issue comment mein likha aata hai.

Editor tight: har part ki loudness same (loudnorm per part) -> clip aur screen voice mein volume jump nahi. Andar 1.2 s+ dead air = note (upload block).
QA tight (benchmark.py): editor checklist - black frames, voice change, same outfit/background, lips, screens, captions, music, ending. Naye criteria "continuity" + "voice". black_frames / voice_changes (jab Gemini voice tha) = blocker. Koi bhi criterion < 55 = blocker. min_score 65 -> 70 (channel.yaml).

Issue #2 (Bill approvals, job 20261011-1326-1) = uploaded_manually (TuYUCh3cP6o) - kuch karna baaki nahi, issue close kar sakte ho. Agla pending: #15 (20261013-1228-3, Sort Inbound Emails) clips ka wait.

## Niche v2: "AI + Zoho automation" (12 Oct 2026, dopahar)

Backup: git branch `backup-2026-10-12-before-ai-niche` (purana code + jobs, sab kuch). Wapas jaana ho to us branch se files le lo.

Naya niche (channel.yaml -> niche): har Short ek real business problem, ideally is hafte ka trending topic, aur fix Zoho ke andar, jahan ho sake AI kaam kare. 5 pillars (weights):
- trending (3): is hafte ki AI / tech / deadline news -> "aaj hi Zoho mein kaise use karo"
- ai_agent (3): Claude / ChatGPT via Zoho MCP, Zia Agent Studio agents, Zoho Flow AI step, Deluge -> AI API
- lead_flow (2): Facebook/Instagram ads (Zoho Social) / WhatsApp / website form / email -> Zoho CRM, AI scoring + routing
- dev_api (2): API endpoint, scope, credits/limits, custom API, webhooks, widgets, Catalyst, Zoho Sign API - exact call dikhao
- problem_fix (1): classic Zoho fixes, AI twist ke saath

Research (autopilot/research.py): naye feeds - AI news (Google News), MCP / AI agent (Hacker News), r/CRM, r/automation, r/smallbusiness, UAE + Europe business news, Google Trends (US, AE, DE). Har item ko "trend" score milta hai (kitne alag sources same baat kar rahe hain) - trending pehle.
Problem bank: `research/problem_bank.yaml` - 27 real problems with verified facts (Zoho MCP setup, Zia Agent Studio, Zoho Social lead ads -> CRM steps, CRM API credits/concurrency, UAE e-invoicing timeline, ...). Gaurav apni Zoho problems yahin add kare (format file mein likha hai). Scout har din bank + feeds dono dekhta hai, koi problem repeat nahi hoti.

Script (writer.py): ab sirf Zoho Books nahi - koi bhi Zoho app + AI chat + API call + code + Flow chain. Global English (Middle East, Europe, US, India). Description mein "API / tool used" block.

Screens (screens.py): har Zoho app ka apna look (CRM, Books, Desk, Creator, Social, Flow, Analytics, Sign, Catalyst, SalesIQ, Inventory) + naye views: AI chat (Claude/ChatGPT + "Zoho connected" + MCP tool), API call (method, URL, headers, body, response), code editor (Deluge / JS, line highlight), Zoho Flow chain. Asli screenshots: `assets/screens/index.yaml` mein add karo -> writer unhe prefer karta hai ("real" key). Abhi library khaali hai - Gaurav Zoho mein login kare, phir Claude screenshots le ke add karega (account banana / password daalna Claude nahi kar sakta).

Global targeting:
- Flow prompt accent: channel.yaml -> flow.accent ("a clear, neutral international accent"); TTS style + backup voice (en-GB-RyanNeural) same.
- Har upload pe title + description Arabic, German, French, Spanish, Hindi mein bhi (YouTube localizations; viewer ki language mein dikhta hai). Fail ho to upload bina translations ke ho jaata hai.
- Publish windows (IST): 17:30-18:30 (UAE 16:00, Europe lunch) aur 21:30-22:30 (UAE 20:00 prime, Europe 18:00).
- Looks: 6 outfits + offices rotate (skyline office, startup office, meeting room, home office, co-working, purana grey blazer).

Safety fixes: assemble ab closed issue wale job ko kabhi dobara build/upload nahi karta (12 Oct ko 1812-5 aur 1816-7 ke folders reh gaye the - duplicate upload ka risk tha; dono "done" mark kiye).

12 Oct ke clips: Flow project mein bane 12 clips GitHub pe upload kiye - 1824-11 (#12), 1823-10 (#11), 1807-3 (#5); 1813-6 (#8) baaki tha jab browser connection toota. Bache hue jobs jinke clips bane hi nahi: 1827-12 RESULT (1), 1809-4 (6), 1821-9 (6), 1828-13 (4) = 17 clips (~340 credits). Ye purane niche ke Shorts hain - banana hai ya band karna, Gaurav decide kare.

## 12-13 Oct raat (Claude akela, Gaurav bahar) - kya hua

- Niche v2 code push (5 commits) + test: run #33 ne 1807-3 (13 Oct 18:09, oSE8KY9KftE) aur 1823-10 (13 Oct 22:01, i5NMCCIRXio) schedule kiye. #34: 1813-6 Creator PDF (13 Oct 17:32, V_2WpXtoCsk), QA 94/65.
- TTS: Gemini free quota 429 + edge-tts 403 (Microsoft ne GitHub runners block kiye) -> 0 Shorts ban rahe the. tts.py ab Gemini -> edge -> Piper (offline, default en_US-ryan-high; badalna ho to channel.yaml flow.piper_voice) - ek baar fail hua provider us run mein dobara try nahi hota. requirements: piper-tts.
- Bug: push-run purana trigger commit checkout karta tha -> state save pe git conflict, state.json mein #34 ka upload missing tha (haath se jod diya). Workflow ab `checkout ref: main` + conflict pe `-X theirs`.
- Asli Zoho screenshots (Gaurav ka CRM org60046315185, sirf sample data): assets/screens/crm/ mcp_server, leads_list, workflow_rules, webforms, mcp_for_ai_agents (Install menu: VS Code/Cursor/Other IDEs + link icon = server URL), api_names (Meetings = Events), catalyst_solutions. index.yaml mein click targets. Ye CRM edition: Functions/Blueprint/Zia setup nahi dikhte. Zoho Social account activate nahi hai (signup Claude nahi karta) - Social/Flow/Creator screens tab, jab Gaurav un apps ko on kare.
- Screenshot ka tareeka: Claude in Chrome `zoom` + save_to_disk (full-res PNG, scale ~1.05 of CSS px), JS se element rects -> targets; /home/claude/shots/add.py jaisa script.
- Flow clips: 1813-6 (3), 1827-12 (3), 1821-9 (6), 1828-13 (4), 1809-4 (6) - sab purane Shorts ke clips GitHub pe (robot assemble + schedule karta hai, ek push = ek run). Flow credits ~13 Oct 2:45 AM pe ~40 bache (month mein reset) - naye AI niche Shorts ke liye credits chahiye honge.
- Flow agent tip: prompt type karne ke baad pehla send click aksar register nahi hota - agent state check karo (Start generation vs Stop) aur dobara click; Stop kabhi mat dabao (request cancel ho jaati hai). Kuch clips mein gale ki chain aa jaati hai (Veo variance).

## Channel branding (12 Oct 2026)

YouTube channel ab "GSX Automation", handle @GSXAutomation (youtube.com/@GSXAutomation). Naya logo (GSX, navy/blue/yellow) + banner ("One real business problem. One quick automation fix.") + professional description (AI presenter disclosure + "not affiliated with Zoho" line) publish ho gaye. Channel name/logo mein "Zoho" jaan-boojh ke nahi (trademark). Purane 4 videos delete nahi kiye, sab Private. Duplicate robot upload MOwTQ0Q8qC4 bhi Private.

## 12 Oct 2026, raat ~1:45 IST (purana status)

YouTube pe scheduled: (1) Bill approvals - TuYUCh3cP6o, 12 Oct 7:30 AM (manual upload). (2) "Stop copying CRM/Books data to Excel" - Y1THCzxhr_Y, 12 Oct 7:35 AM (robot, naya editor v2 - QA pass). Baad mein: #7 duplicate leads (13 Oct 07:02), #9 Desk tickets (13 Oct 20:41).

Rukawat: Flow tab background mein ho to video file load nahi hoti (player sirf visible tab mein chalta hai).

Gemini free quota 11 Oct raat khatam hua (429) - scripts/TTS ke liye; din mein reset hota hai. TTS backup edge-tts laga diya.

Dashboard: https://claude.ai/artifact/8AcEp5wihXYFshpEPw4zJW . Scheduled task "GSX Shorts health check" roz 8:17, 11:17, 21:17 IST (push + e-mail on problem).

## Editor v2 (11 Oct raat) - user feedback ke baad

Presenter full-screen 9:16 dikhta hai (pura frame, body + haath), face pe tight crop / punch-in zoom nahi (composer.py).

Chehra sirf HOOK, PROBLEM, RESULT pe. FIX + STEP lines screens pe, awaaz Gemini TTS se (voice "Achird", wahi jo Flow avatar ki hai) - autopilot/tts.py.

CTA / "Follow" line hata di (writer prompt + flow.keep_lines). PROBLEM aur RESULT ek-ek chhoti line.

Shuru ki slowness: har clip ki speech loudness se tight trim + pace 1.1x (flow.speed). Flow prompts ab "medium-wide shot, knees up, hands visible, brisk pace, speak from first frame".

Screen sync: screen sirf us line pe jiski baat ho rahi hai; pehle pura screen, phir line ke end ki taraf button pe zoom.

QA min_score 75 -> 65. flow.max_batch 14 (manual run ek saath hafte ke Shorts bana sakta hai). Daily 10 AM run skip karta hai agar 2+ Shorts already clips ka wait kar rahe hain.

## Flow setup

Flow project "Oct 11 - 18:12" (labs.google/fx/tools/flow/project/9df382d1-38eb-402f-89ca-b98784c9192b). Character "Gaurav" = office blazer photo + voice "Achird custom". Agent settings: 9:16, Veo 3.1 Fast, x1, confirm = Never.

Credits: 11 Oct raat ~890 bache the. Veo 3.1 Fast = 20 credits / 8s clip, Lite = 10. Pro plan +50/din.

Clips GitHub tak kaise jaate hain: Flow grid mein thumbnail id = video media id. Editor page pe download -> 720p click karo, page ka fetch (flow-content.google/video/<id>?signed) blob deta hai (fetch wrap karke pakdo). Phir page pe ek button banao jo window.open se GitHub upload page khole (user click chahiye, warna popup block), us tab mein message listener + DataTransfer se file input, phir Commit. Ek Short ek commit - har run ek Short banata hai (ek run mein 3 Shorts = 90 min timeout ka risk).

## Timeline

Shuru mein: SadTalker / photo motion avatar, Gemini TTS, research/script/QA agents, screens.py Zoho UI screens.

11 Oct subah: Kaggle free GPU LatentSync lip-sync try kiya.

11 Oct dopahar: Kaggle/SadTalker/Veo/photo agent hata diye. Google Flow mode aaya.

11 Oct shaam: Flow avatar bana, 8 clips, run #20 assemble (QA 68/75), user ne video approve kiya, manual upload.

11 Oct raat: editor v2, batch of 12, dashboard, health-check task.

12 Oct: backup branch, niche v2 (AI + Zoho, global), research problem bank, multi-app screens, translations, closed-issue guard.

## Kaam ki files

channel.yaml - NICHE SWITCH (active_niche). niches/<niche>.yaml - us niche ki saari settings. research/problem_bank.yaml - real problems (yahan apni add karo). autopilot/flow.py - prompts, clip matching, face/TTS timeline. autopilot/composer.py - final layout. autopilot/tts.py - screen-part voice. autopilot/screens.py - Zoho / AI chat / API / code screens. assets/screens/index.yaml - asli Zoho screenshots. autopilot/writer.py - script agents + translations. autopilot/research.py - feeds + trend score + problem bank. state/state.json - robot ka state. .github/workflows/autopilot.yml - daily 10 AM IST + assemble on clip upload.

## 26 Nov 2026 - daily run (brain)
- News check: no topic passed the fact rules (Nvidia 25 Nov selloff: 1 source; Axios models-safety: second-hand). Made evergreen long video
  `zoho-books-credit-notes` (research from Zoho help pages, structure mistakes-to-avoid, 7.1 min, validated, plan + thumbnail checked),
  longform-daily dispatched, publish 27 Nov 18:30 IST (26 Nov slot = zoho-crm-vibe). Flow spec flow-20261126-books-credit-notes + flow-queue/2026-11-26.md.
- Next: check longform-daily result; Flow session for the credit-notes Short; news topics once 2 sources exist.

## 29 Nov 2026 - daily run (brain)
- 27 + 28 Nov runs left an empty queue (see issues 230/231). Today: no news passed the fact rules (Zoho/UAE FTA/ZATCA newest items Oct 2026; tech news undated). Made evergreen long `zoho-books-bill-approval` (script-writer, comparison-verdict, 7.8 min, plan + thumbnail checked), longform-daily dispatched (run 46223770585), publish 29 Nov 13:00Z.
- Flow spec flow-20261129-books-bill-approval + flow-queue/2026-11-29.md (not test-built; spec has extra `pinned_comment` field, clip 5 ~18 words).
- Backup branch backup-2026-11-29-daily-run from main.

## 2026-12-10 daily run (brain)
Made: calendar longs uae-pdf-not-einvoice (11 Dec) + uae-einvoicing-penalties (13 Dec), evergreen zoho-books-beginners-faq (queue/long), 6 calendar Flow specs (17 Dec blocked), doubts bank +10. Local plan-only renders hung >30 min (3 in parallel) - killed; only validator run. First dispatch raced a rejected push -> failed; pull --rebase before dispatching. Report: issue #255.

## 2026-12-12 daily run (brain)
Backup: backup-2026-12-12-daily-run. No fresh news passed the fact rules. Made: calendar long uae-einvoicing-faq (16 Dec, rapid-faq, 11.9 min, research/uae-einvoicing-faq.md), evergreen zoho-crm-whatsapp-setup (queue/long, before-after-demo, 4 PODCAST on real CRM screens; Business Messaging has no screenshot -> said so on screen), Flow spec flow-20261221-zatca-wave25 (EY + KPMG; zatca.gov.sa timed out). Doubts bank +5. No local renders (hung last time); validator only. Fixed an unbacked "most owners get it wrong" line. Open: EY VAT-group grace is single-source; 14-business-day rule still unverified.

## 2026-12-13 daily run (brain)
Backup: backup-2026-12-13-daily-run (from origin/main; no local main in the runner). No calendar long due (next: 18 Dec VAT credits, picked up 14 Dec run). Made: long zoho-sign-legal-secure (news-impact-action, 11.1 min, boards only, no Sign screens; research from Zoho Sign help/legality/security/pricing pages; KSA law not verified -> said "check separately") in queue/long; Flow spec flow-20261213-zoho-sign-links; doubts bank +5. 17 Dec VAT-credits Short still blocked (no official FTA page, advisers disagree on periods 2018-2020/2021). No local renders (hung before). Queue/long now 3.

## 2026-12-24 daily run (brain)
Backup: backup-2026-12-24-daily-run (from origin/main; an earlier hung backup of 23 Dec may exist too). Found the 24 Dec calendar long (zoho-analytics-beginners-faq) failed: run 51236952959 was CANCELLED at the 3 "render 1440p" step after 44 min (cause not visible in the log; no timeout). Re-dispatched run 51468954593 at 00:01Z (publish 13:00Z). Wrote 26 Dec long zoho-workdrive-explained (myth-vs-fact, 8.5 min, boards + 3 CRM podcast scenes; no WorkDrive screens exist). Fact-checked 24-26 Dec on official pages: unchanged. Doubts bank +5. Open: CRM-WorkDrive availability differs between two Zoho pages (script tells viewers to check their Attach menu). No own daily-lane long today (queue/long still has 2). 

## 2026-12-25 daily run (brain)
- Fact-check 26 Dec (WorkDrive long + 2 Shorts): unchanged; plan.json checked 2026-12-25. 25 Dec items already uploaded.
- New evergreen long in queue/long: bigin-vs-zoho-crm (research file, script validated, 7.7 min plan, stills + thumbnail looked at). Queue now 3 long.
- doubts_bank: 2 open Bigin doubts marked long, 5 new added (2 still open).
- Not done: no backup branch (daily run, no request from Gaurav); no flow-queue file (replaced by weekly calendar); next week plan (27 Dec-2 Jan) is the Saturday planner's job - nothing planned past 26 Dec yet.

## 2026-12-26/27 daily run
Planner had already made week 27 Dec-2 Jan. Brain wrote 30 Dec long (uae-vat-return-zoho-books, rapid-faq, 8.8 min) and an evergreen queue long (zoho-books-items-setup, myth-vs-fact, 7.9 min); 3 doubts added. Open: Books help pages 403 for WebFetch (draft-vs-send not re-checked); UAE long uses sample India settings screen for 3 podcast scenes (validator rule) - consider relaxing for UAE; 31 Dec and 1-2 Jan longs still to write.

## 2026-12-27/28 daily run
Backup branch backup-2026-12-27-daily-run (from main, created via API). Wrote via script-writer: 31 Dec long (year-end checklist, deadline-countdown 8.0 min), 1 Jan long (UAE e-invoicing go-live, timeline-update 9.2 min), evergreen queue long zoho-books-bills-record-and-pay (7.6 min); queue/long now 3. Fixed overlapping compare columns in the stills (short items). Plan-only render (audio mix) hangs/slow when 3 run in parallel on the 4-core runner -> run one at a time, or use render.plan() + longform.preview for stills. Fact-check 29-30 Dec unchanged. Open: 2 Jan long (workflow rules vs Blueprint) to write next run; MD 269/2026 gazette date unconfirmed (1 Jan script says so); Flow hook clips for the week still Gaurav's Flow day.

## 2026-12-30 daily run (brain)
- 29 Dec longform-daily for the calendar long uae-vat-return-zoho-books FAILED at validate (structure rapid-faq in last 4 longs; the 2 Jan CRM video also rapid-faq). Script rewritten as before-after-demo (9.1 min), re-dispatched 30 Dec 00:38Z via docs/longform/daily/<id>.json (note: `request` must be that request file, not the script path). Publish 30 Dec 13:00Z.
- Fact-check 31 Dec - 2 Jan: Zoho AE e-invoicing dates + Books Transaction Locking page unchanged. 4 new doubts added.
- Queue/long: 4 evergreen videos waiting. No new daily-lane video today (calendar long day; queue full).

## 2026-12-31 daily run (brain)
Fact-check of 1-2 Jan (UAE e-invoicing go-live long + 2 Shorts, CRM workflow-vs-Blueprint long + 2 Shorts): unchanged, plan.json checked 2026-12-31. 31 Dec long zoho-books-year-end-checklist uploaded (rUeaOMuScmM). Funnel Short w1230b FAILED on 30 Dec: runner had no `ffprobe` in the QA step (infra flake, not content) -> not uploaded, failed/ marker exists; weekly-dispatch should retry (brain never dispatches calendar videos). Queue/long 4 evergreen, so no new daily long. Doubts bank +4. Week 3-9 Jan has no plan yet: Saturday 2 Jan planner run must make it. No backup branch (daily run).
