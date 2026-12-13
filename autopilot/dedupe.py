"""Duplicate cleaner (13 Dec 2026, Gaurav: "videos 5-6 baar schedule ho rahi hain").

  python -m autopilot.dedupe            set extra copies private (keeps one per title)
  python -m autopilot.dedupe --dry      only report

Looks at the newest 200 uploads. Videos with the same title (ignoring case, punctuation and #shorts) that are public,
unlisted or scheduled (private + publishAt) are one group. Keeps ONE per group:
  the public copy with the most views, else the scheduled copy that goes out first.
Every other copy is set PRIVATE with no publish time (reversible in Studio - nothing is deleted).
Writes out/dedupe.json; the workflow puts the report in the job summary.
"""
import json
import sys
from pathlib import Path

from . import google_apis as g


def live(v):
    return v["privacy"] in ("public", "unlisted") or (v["privacy"] == "private" and v.get("publishAt"))


def main(dry=False):
    yt = g.youtube()
    ups = [v for v in g.my_uploads(yt, fresh=True) if live(v) and v.get("uploadStatus") not in ("failed", "rejected")]
    views = {}
    ids = [v["id"] for v in ups]
    for k in range(0, len(ids), 50):
        r = yt.videos().list(part="statistics", id=",".join(ids[k:k + 50])).execute()
        for it in r.get("items", []):
            views[it["id"]] = int(it.get("statistics", {}).get("viewCount", 0) or 0)
    groups = {}
    for v in ups:
        groups.setdefault(g._norm_title(v["title"]), []).append(v)
    report = []
    for key, vs in groups.items():
        if not key or len(vs) < 2:
            continue
        pub = [v for v in vs if v["privacy"] in ("public", "unlisted")]
        if pub:
            keep = max(pub, key=lambda v: (views.get(v["id"], 0), -(len(v.get("publishedAt") or ""))))
        else:
            keep = min(vs, key=lambda v: v.get("publishAt") or "9999")
        extra = [v for v in vs if v["id"] != keep["id"]]
        item = {"title": keep["title"], "kept": keep["id"], "hidden": []}
        for v in extra:
            if not dry:
                cur = yt.videos().list(part="status", id=v["id"]).execute()["items"][0]["status"]
                st = {k: cur[k] for k in ("embeddable", "license", "publicStatsViewable", "selfDeclaredMadeForKids",
                                          "containsSyntheticMedia") if k in cur}
                st["privacyStatus"] = "private"
                yt.videos().update(part="status", body={"id": v["id"], "status": st}).execute()
            item["hidden"].append({"id": v["id"], "was": v["privacy"], "publishAt": v.get("publishAt"),
                                   "views": views.get(v["id"], 0)})
        report.append(item)
        print(f"[dedupe] '{keep['title'][:70]}': keep {keep['id']}, "
              f"{'would hide' if dry else 'hid'} {', '.join(x['id'] for x in item['hidden'])}")
    Path("out").mkdir(exist_ok=True)
    Path("out/dedupe.json").write_text(json.dumps({"dry": dry, "groups": report}, indent=1))
    print(f"[dedupe] {len(report)} duplicate titles, {sum(len(r['hidden']) for r in report)} copies "
          f"{'to hide' if dry else 'set private'}")


if __name__ == "__main__":
    main(dry="--dry" in sys.argv)
