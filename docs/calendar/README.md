# WEEKLY CONTENT CALENDAR (Gaurav, 19 Dec 2026) - read this first

Goal: monetization. Long videos bring search traffic and watch hours; Shorts are the FUNNEL that sends people to them.
Every day: **1 long video (18:30 IST) + 2 Shorts (19:30 and 21:30 IST)**. Both Shorts of a day answer one doubt each
and point to that day's long video ("Full video: ..." in the description + Related video).

Everything lives here in GitHub and runs on GitHub, so nothing stops when a Claude chat ends.

## 1. Files

```
docs/calendar/<week start, a Sunday>/
  plan.json        the week: 7 days x (1 long + 2 Shorts), statuses - read by the dispatcher and the brain
  PLAN.md          the same as a table for Gaurav
  FLOW-CLIPS.md    every Flow clip of the week with its exact prompt and upload path
  shorts/<id>.json one funnel Short each (longform/funnel.py format)
```
Long scripts stay in `docs/longform/scripts/<id>.json` (+ research in `docs/longform/research/<id>.md`).

## 2. A funnel Short = Flow HOOK -> STEP screens + voice -> Flow CTA (longform/funnel.py)

Same frame as the channel's earlier Shorts (Gaurav 20 Dec: "pehle ki videos ka frame", NOT the long-video boards):
longform/funnel.py turns the Short into a job for main's engine (autopilot/flow.py build -> composer premium middle).
- **HOOK** (Flow clip, max 18 words): the avatar asks the Short's question. Red hook box (`hook_text`) on top.
- **STEPS** (made automatically, 4-5 steps, ~25 s): dark stage, "STEP n" badge, big Anton `card` title, the `tip`
  path as chips, a REAL Zoho screenshot in a browser frame with cursor + click (`real` + `click`, keys of main's
  assets/screens/index.yaml) or the whiteboard; word captions; voice = the Indian edge voice (Gemini as backup).
  All facts live here, so the brain can rewrite the steps any day without new clips.
- **CTA** (Flow clip): one of 3 universal clips (`flow/universal/cta-a|b|c.mp4`, made once): "full video below".
- ONE fixed look for every funnel clip (light-blue oxford shirt, bright office - see any shorts/<id>.json "look"):
  the universal CTA clips are reused with every hook, so the look never rotates for funnel Shorts.
- Thumbnail: main's cover (big title + Gaurav + the Short's screen), uploaded as the custom Shorts thumbnail
  (allowed for every creator since 23 Nov 2026) and only on the FIRST frame (33 ms) of the video.
- QA blocks the upload on: black frames, frozen picture > 3 s, silence > 1.3 s, loudness off, wrong size or length
  (28-60 s), cover visible after frame 1, no face in a Flow clip, a real screen of another app.

Making the clips (tested 20 Dec 2026): Flow on Golu Sri (flow.google.com/u/1) -> new project -> prompt box "+" -> Avatars -> "Me" -> Add to prompt (it falls off after every send - add it again each time) -> paste the prompt -> settings Video / Ingredients / 9:16 / Omni 1.2 Flash / 720p / 8 s / x1 (24 credits; Veo 3.1 Fast is gone). Several clips can render at once. Before uploading, look at each clip: burned-in captions, a thread / bracelet / ring, a different shirt or room, a cut line -> retake that one clip. Upload through the GitHub web page at most 3 clips per commit (a 14-clip commit failed: "file is too large").

Flow credits are spent once: a clip is never remade because a script changed. When a hook clip exists, set
`"flow": {"locked": true}` in the Short's json; from then on only the steps may change.

## 3. Who does what, when (all times IST; clock = .github/workflows/timer.yml on main)

The timer keeps itself going: every run does one tick, waits 25 minutes (job "clock") and starts the next run
(GitHub's own schedule dropped every run on 20 Dec morning; it is now only a spare wheel every 2 h that restarts
the chain). Each tick starts what is DUE and not yet started today, so the times below are "from" times: a late tick
only makes a job a little later, never skips it, and a job that failed is tried once more. Manual: Actions > timer >
Run workflow (auto = tick + keep the clock going; brain / planner / keeper / dispatch = start only that, now).

| When | Who | What |
|---|---|---|
| 05:17 daily | brain (daily-robot) | Fact-check every video of the next 3 days in the current plan: open the sources again; if a fact changed, fix the long script or the Short's middle and write `"checked": "<date>"` on the item. If a Short's HOOK became wrong, set its status `blocked: <why>` and say it in the Daily report. Write the long scripts with status `to write` that are due within 4 days (script-writer agent, validate, test render, look at stills), then set `script ready`. Never dispatch calendar videos yourself. |
| 05:17 Saturday | brain (planner) | Everything above, plus plan NEXT week (Sunday-Saturday) in a new folder: 7 long topics (search-intent Zoho how-tos and Gulf compliance first - the channel's best video is a 6-min "UAE e-invoicing in Zoho Books step-by-step"), each with 2 Short doubts that link to it; no topic of the last 30 days (topics-used.md); doubts from doubts_bank.yaml. Write plan.json, PLAN.md, shorts/<id>.json (validated), FLOW-CLIPS.md, the first 3 long scripts, and open the issue "Flow day: <n> clips for week <date>" assigned to Gaurav. |
| Friday night - Sunday | Gaurav (+ a Claude chat in his Chrome) | FLOW DAY: make the week's hook clips (FLOW-CLIPS.md) in one sitting, upload them to branch flow-clips at the given paths. |
| 08:37, 12:37, 16:37, 20:37 | weekly-dispatch | For tomorrow (and anything late up to 2 days): long video -> longform-daily; each Short whose clips are uploaded -> funnel-shorts. Missing clips -> issue "Flow clips missing". |
| 05:53, 15:07 | keeper | Queue (docs/longform/queue) -> production only for days WITHOUT a calendar long video. |

After a Short is live: set its Related video to the day's long video in YouTube Studio (the API cannot do it).

## 4. Rules

- One long video per day. The brain's own daily-lane long videos go to `docs/longform/queue/long/` (the keeper uses
  them on free days); breaking news that cannot wait: 21:00 IST only.
- Never move or retitle a calendar item after its clips exist. Never delete a plan; mark items `blocked: <why>`.
- Facts: official source or 2 reputable outlets, opened (not a search snippet), as in docs/longform/DAILY.md.
- Long videos: a 7-12 min how-to on real screens works best on this channel (titles = what people type). Stop when
  the doubt is answered - do not stretch to 15 min (Studio 19 Dec: the 6-min setup guide = 56% of all watch time,
  the 11-min explainers got 8-10 views).
- The old 30-day calendar (docs/longform/calendar/) is replaced from 20 Dec 2026 by these weekly plans.
