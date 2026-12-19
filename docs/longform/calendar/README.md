> **19 Dec 2026: replaced from 20 Dec by the weekly content calendar (docs/calendar/README.md).** Items dated 20 Dec
> or later have status "superseded: weekly calendar" - the brain's calendar step must not make them.

# CALENDAR LANE (Gaurav, 5 Dec 2026) - planned content, kept apart from the daily research lane

Source of truth: the Sheet "GSX 30-Day Content Calendar" (https://claude.ai/artifact/Truj1gN6jskARcPchpy9HS), copied to
`calendar.json` here (one item per video: date, slot_ist, format long|short, title, keyword, playlist, length, links_to,
hook, status, facts_to_check). A Claude chat with Gaurav re-exports the Sheet here when the plan changes.

Slots: calendar LONG videos 18:30 IST, calendar SHORTS 17:30 IST, on their dates. The daily lane never takes these
slots (on a date with a calendar long video, the daily lane's long video goes to queue/long and the keeper puts it on the
next free day; breaking news only: 21:00 IST).

## 1. Long videos - made automatically, so the calendar never stops (daily brain, separate step)
Every brain run, AFTER the daily lane: for each item with format "long", status "Idea" and a date in the next 4 days:
1. Research `facts_to_check` + the open questions in docs/longform/doubts_bank.yaml for that app (official Zoho /
   government pages first). Fact table -> docs/longform/research/<id>.md. Facts fail -> status "blocked: <why>" and
   say so in the Daily report (never invent).
2. Script by the script-writer agent (title = calendar title, hook = calendar hook, 10-15 min, structure + visual
   rotation, PODCAST on real screens for Books/CRM/Desk), validate, test render, look at the stills.
3. docs/longform/daily/<id>.json with publish_at = the calendar date at 13:00Z (18:30 IST), dispatch longform-daily.
4. In calendar.json: status "Scheduled", "id": "<id>". (The Sheet is updated by the next Claude chat.)

## 2. Shorts - spec now, clips on a FLOW DAY
Every brain run: for each item with format "short", status "Idea" and a date in the next 10 days, write a Flow spec
`docs/longform/calendar/flow-specs/<date>-<slug>.json` (format of docs/longform/flow-specs/README.md, 4 clips = 30-34 s,
or 2 clips + real-screen steps for the engine), facts from research, set status "Spec ready".
FLOW DAY (Gaurav sits once, Claude in his Chrome): make the clips of every "Spec ready" item in one go (Flow, avatar
"Me", 9:16, Veo Fast; check look / tilak / lips), clips -> branch flow-clips `flow/calendar/<id>/` (max 2 files per
commit), build with longform/news_short.py (adds the cover frames + <id>-thumb.jpg), push previews + an upload-request
with publish_at = date 17:30 IST (12:00Z), set status "Scheduled" in calendar.json and the Sheet.
Gaurav after upload: set each Short's "Related video" to its links_to long video in YouTube Studio.

## 3. Never
The brain never deletes or rewrites calendar items, titles or dates, and never moves a calendar video to another day.
Changes to the plan come from Gaurav (Sheet) -> Claude chat -> calendar.json.
