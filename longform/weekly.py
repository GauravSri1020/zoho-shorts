"""WEEKLY CONTENT CALENDAR - dispatcher (Gaurav, 19 Dec 2026). No AI: reads docs/calendar/<week>/plan.json.

  python -m longform.weekly due      -> decides what to make now, writes the long-video requests and out/weekly.json
  python -m longform.weekly find ID  -> spec / clip paths / publish time of one Short (for funnel-shorts.yml)
  python -m longform.weekly status   -> one line per item

Rules:
- Every day has 1 long video (18:30 IST) and 2 funnel Shorts (19:30, 21:30 IST) - see docs/calendar/README.md.
- A video is made THE DAY BEFORE it goes out (after the morning brain run fact-checked it), or later the same day
  if it is still missing (a late Short is better than none). Items up to 2 days late are still made.
- Long video: script must exist; request docs/longform/daily/<id>.json (publish 13:00Z) -> longform-daily.
  Not again while a run may still be busy (dispatched < 7 h ago, or any longform-daily run still in progress:
  env LONG_RUNS_ACTIVE) and never after a result exists.
- Short: both Flow clips must be on branch flow-clips (hook: flow/week/<id>_hook.mp4, CTA: flow/universal/<cta>.mp4);
  -> funnel-shorts. Missing clips -> listed in out/weekly.json "missing" (the workflow opens / updates an issue).
- Blocked items ("status": "blocked: ...") are skipped. The dispatcher never changes titles, dates or scripts.
"""
import datetime as dt
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CAL = ROOT / "docs/calendar"
LF = ROOT / "docs/longform"
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
LONG_BUSY_H = 7
SHORT_BUSY_H = 2


def now():
    return dt.datetime.now(dt.timezone.utc)


def _t(s):
    return dt.datetime.fromisoformat(str(s).replace("Z", "+00:00"))


def plans():
    out = []
    for p in sorted(CAL.glob("*/plan.json")):
        try:
            out.append((p, json.loads(p.read_text())))
        except Exception as e:
            print(f"[weekly] {p}: bad json ({e})")
    return out


def result(vid):
    for d in ("uploaded", "failed", "tested"):
        f = LF / d / f"{vid}.json"
        if f.exists():
            return d
    return None


def clip_on_branch(path, ref="origin/flow-clips"):
    """Tree lookup only (the branch is fetched with --filter=blob:none, the videos are not downloaded)."""
    r = subprocess.run(["git", "ls-tree", "--name-only", ref, "--", path], cwd=ROOT, capture_output=True, text=True)
    return r.returncode == 0 and r.stdout.strip() == path


def window(item_date, t):
    """True when the item's day is tomorrow, today or up to 2 days ago (IST)."""
    today = t.astimezone(IST).date()
    d = dt.date.fromisoformat(item_date)
    return today - dt.timedelta(days=2) <= d <= today + dt.timedelta(days=1)


def due(t=None, check_clips=True):
    t = t or now()
    res = {"long": [], "shorts": [], "missing": [], "notes": [], "when": t.strftime("%Y-%m-%dT%H:%M:%SZ")}
    for path, plan in plans():
        changed = False
        for day in plan.get("days", []):
            if not window(day["date"], t):
                continue
            lg = day.get("long") or {}
            st = str(lg.get("status", ""))
            if lg and not st.startswith("blocked"):
                r = result(lg["id"])
                if r:
                    if st != r:
                        lg["status"] = r
                        changed = True
                elif lg.get("dispatched") and t - _t(lg["dispatched"]) < dt.timedelta(hours=LONG_BUSY_H):
                    res["notes"].append(f"{lg['id']}: still being made (dispatched {lg['dispatched']})")
                elif not (ROOT / lg["script"]).exists():
                    res["notes"].append(f"{lg['id']}: NO SCRIPT yet ({lg['script']}) - the brain must write it")
                elif lg.get("dispatched") and int(os.environ.get("LONG_RUNS_ACTIVE", "0") or 0) > 0:
                    # a longform-daily run is still going: it may be this video -> never risk a double upload
                    res["notes"].append(f"{lg['id']}: no result yet, but longform-daily is still running - wait")
                else:
                    if lg.get("dispatched"):
                        lg["tries"] = int(lg.get("tries", 1)) + 1
                        if lg["tries"] > 3:
                            lg["status"] = "blocked: 3 runs gave no result - check longform-daily"
                            res["notes"].append(f"{lg['id']}: blocked after 3 tries")
                            changed = True
                            continue
                    req = LF / "daily" / f"{lg['id']}.json"
                    req.write_text(json.dumps({"id": lg["id"], "script": lg["script"], "publish_at": lg["publish_at"]},
                                              indent=1) + "\n")
                    lg["dispatched"] = res["when"]
                    lg["status"] = "in production"
                    res["long"].append(str(req.relative_to(ROOT)))
                    changed = True
            for s in day.get("shorts", []):
                st = str(s.get("status", ""))
                if st.startswith("blocked"):
                    continue
                r = result(s["id"])
                if r:
                    if st != r:
                        s["status"] = r
                        changed = True
                    continue
                if s.get("dispatched") and t - _t(s["dispatched"]) < dt.timedelta(hours=SHORT_BUSY_H):
                    res["notes"].append(f"{s['id']}: still being made")
                    continue
                have = (not check_clips) or (clip_on_branch(s["hook_clip"]) and clip_on_branch(s["cta_clip"]))
                if not have:
                    res["missing"].append({"id": s["id"], "date": day["date"], "hook": s["hook_clip"], "cta": s["cta_clip"]})
                    if st != "needs clips":
                        s["status"] = "needs clips"
                        changed = True
                    continue
                if s.get("dispatched"):
                    s["tries"] = int(s.get("tries", 1)) + 1
                    if s["tries"] > 3:
                        s["status"] = "blocked: 3 runs gave no result - check funnel-shorts"
                        changed = True
                        continue
                s["dispatched"] = res["when"]
                s["status"] = "in production"
                res["shorts"].append(s["id"])
                changed = True
        if changed:
            path.write_text(json.dumps(plan, indent=1, ensure_ascii=False) + "\n")
    out = ROOT / "out"
    out.mkdir(exist_ok=True)
    (out / "weekly.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))
    return res


def find(sid):
    for _, plan in plans():
        for day in plan.get("days", []):
            for s in day.get("shorts", []):
                if s["id"] == sid:
                    print(f"SPEC={s['spec']}\nHOOK={s['hook_clip']}\nCTA={s['cta_clip']}\nPUB={s['publish_at']}")
                    return s
    raise SystemExit(f"[weekly] Short {sid} is in no plan")


def status():
    for _, plan in plans():
        print(f"== {plan.get('name')}")
        for day in plan.get("days", []):
            lg = day.get("long") or {}
            print(f"{day['date']}  LONG  {lg.get('status', '-'):<16} {lg.get('id')}")
            for s in day.get("shorts", []):
                print(f"{day['date']}  SHORT {s.get('status', '-'):<16} {s['id']}")


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["due"]:
        due()
    elif a[:1] == ["find"]:
        find(a[1])
    elif a[:1] == ["status"]:
        status()
    else:
        print(__doc__)
        sys.exit(2)
