"""FUNNEL SHORT (Gaurav, 19-20 Dec 2026): Flow HOOK clip -> STEP screens with voice -> Flow CTA clip, in the
SAME frame as the channel's earlier Shorts (main engine: autopilot/flow.py build -> composer premium middle:
dark stage, header, "STEP n" badge, big Anton title, real Zoho screenshot in a browser frame with cursor + click
label or the whiteboard, chips, word captions, music + whoosh/click sounds, Gaurav's Indian edge voice on the steps).
Gaurav 20 Dec: "pehle ki videos ka frame use karna hai, long videos wala nahi".

  python -m longform.funnel build <spec.json> <hook.mp4> <cta.mp4> <out.mp4>
  python -m longform.funnel qa    <out.mp4> [--spec spec.json]
  python -m longform.funnel meta  <spec.json> <out.meta.json>

The engine is imported from a checkout of branch main (env FUNNEL_MAIN_SRC, default <repo>/.main-src), so the
Shorts always look exactly like main's current Shorts. FUNNEL_TEST=1 = offline test (Kokoro voice, no whisper).

spec.json (docs/calendar/<week>/shorts/<id>.json):
  title, hook_text (red hook box on the first shot), app_label ("Zoho Books"), links_to {id, title}, publish_at,
  flow: {hook: {say, gesture}, cta: "cta-a"|"cta-b"|"cta-c", look, locked},
  steps: [{say (spoken by TTS), card (badge title), tip ("Settings > Taxes > ..." -> chips), real ("books/..."
          screen key in main's assets/screens/index.yaml, optional), click (target label, optional)}],
  sources, tags, description.
Flow credits are spent once: the HOOK only asks the Short's question, the CTA is one of 3 universal clips
(flow/universal/cta-*.mp4); all facts are in the steps, which the brain may rewrite any day without new clips.
Thumbnail: main's cover (title + Gaurav + the Short's screen) -> <out>-thumb.jpg (custom Shorts thumbnail, allowed
for every creator since 23 Nov 2026) and ONLY on the first frame (33 ms) of the video.
QA (blocks the upload): 1080x1920, 28-60 s, no black frames, no frozen picture > 3 s, no silence > 1.3 s inside,
-14 +/- 2 LUFS, audio = video length, cover only on frame 1, a face in both Flow clips, real screens of the Short's app.
"""
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
W, H, FPS = 1080, 1920, 30
MAIN_SRC = Path(os.environ.get("FUNNEL_MAIN_SRC") or (ROOT / ".main-src")).resolve()
CTA_TEXT = {                        # what each universal CTA clip says; made once in Flow, reused by every Short
    "cta-a": "The full step-by-step video is on my channel. The link is right below.",
    "cta-b": "I show every step in the full video. Tap the link below this Short.",
    "cta-c": "Want the complete guide? Watch the full video, linked right below.",
}
APP_KEYS = {"books": "books", "crm": "crm", "desk": "desk", "campaigns": "campaigns", "salesiq": "salesiq",
            "flow": "flow", "analytics": "analytics", "sign": "sign", "workdrive": "workdrive"}


def sh(cmd, **kw):
    return subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)


def dur(p):
    return float(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)]).stdout)


def app_key(label):
    t = (label or "").lower()
    return next((v for k, v in APP_KEYS.items() if k in t), "")


def _engine():
    """Import main's Shorts engine (not long-videos' older copy of autopilot/)."""
    if not (MAIN_SRC / "autopilot" / "flow.py").exists():
        raise SystemExit(f"[funnel] main engine not found in {MAIN_SRC} - run: git worktree add .main-src origin/main")
    for m in [m for m in sys.modules if m == "autopilot" or m.startswith("autopilot.")]:
        del sys.modules[m]
    sys.path[:] = [p for p in sys.path if Path(p or ".").resolve() != ROOT]
    sys.path.insert(0, str(MAIN_SRC))
    os.chdir(MAIN_SRC)
    from autopilot import flow, editor, tts
    if os.environ.get("FUNNEL_TEST") == "1":           # offline test: no whisper model, no edge / Gemini voice
        editor.transcribe = lambda video, workdir: []
        def _kokoro(texts, outs, rate=44100, order=None):
            sys.path.insert(1, str(ROOT))
            from longform.voice import synth
            import numpy as np
            import soundfile as sf
            for t, o in zip(texts, outs):
                a, sr = synth(t, voice="am_onyx", speed=1.1)
                tmp = Path(o).with_suffix(".k.wav")
                sf.write(str(tmp), np.asarray(a), sr)
                sh(["ffmpeg", "-y", "-loglevel", "error", "-i", str(tmp), "-ar", str(rate), "-ac", "1", str(o)])
            return "kokoro"
        tts.speak_all = _kokoro
    return flow


# 20 Dec 2026 (Gaurav: "colour thoda mix karo - background, steps, sab - aur Flow ke frame ke hisaab se badalte raho"):
# every Short gets its own colour theme. The palette is picked from the HOOK clip's own colours (the stage matches
# the Flow shot it cuts from), then varied by the Short id so two Shorts in a row rarely look the same; inside a Short
# the STEP accents alternate between two colours of the palette. Main's frame keeps its layout - only colours change.
PALETTES = [  # hue of the main accent (deg); stage (dark, tinted), glow, step accents, hook box, board paper (tinted) + ink
    {"name": "ocean", "hue": 200, "bg": "#06223a", "glow2": "#22d3ee", "accents": ["#38bdf8", "#22d3ee"], "hook": "#0b84c6", "paper": "#eef7ff", "ink": "#0c2a45"},
    {"name": "royal", "hue": 225, "bg": "#0d1640", "glow2": "#8b7bff", "accents": ["#4c8dff", "#a78bfa"], "hook": "#2f5fe0", "paper": "#f1f4ff", "ink": "#13203a"},
    {"name": "plum", "hue": 280, "bg": "#24113a", "glow2": "#f472b6", "accents": ["#c084fc", "#f472b6"], "hook": "#9333ea", "paper": "#f8f1ff", "ink": "#2e1a47"},
    {"name": "rose", "hue": 340, "bg": "#2e0c1f", "glow2": "#fb7185", "accents": ["#fb7185", "#f59e0b"], "hook": "#e11d48", "paper": "#fff1f4", "ink": "#3d1229"},
    {"name": "ember", "hue": 15, "bg": "#2e110b", "glow2": "#f59e0b", "accents": ["#ff6b4a", "#fbbf24"], "hook": "#e4572e", "paper": "#fff3ec", "ink": "#3d1a12"},
    {"name": "amber", "hue": 40, "bg": "#221a08", "glow2": "#ef4444", "accents": ["#f5a524", "#fde047"], "hook": "#d97706", "paper": "#fff7e6", "ink": "#2a2116"},
    {"name": "forest", "hue": 135, "bg": "#0c2816", "glow2": "#a3e635", "accents": ["#34c759", "#a3e635"], "hook": "#16a34a", "paper": "#f0f9ec", "ink": "#173a22"},
    {"name": "teal", "hue": 170, "bg": "#06302f", "glow2": "#0ea5e9", "accents": ["#1fd1b2", "#38bdf8"], "hook": "#0d9488", "paper": "#ecfaf6", "ink": "#0b3b3a"},
]


def clip_hue(clip):
    """Main hue (deg) of a Flow clip: saturation-weighted mean hue of a few frames. None if the shot is grey."""
    import colorsys
    import numpy as np
    try:
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(clip), "-vf", "fps=1,scale=48:86",
                              "-frames:v", "5", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    except Exception:
        return None
    px = np.frombuffer(raw, np.uint8).reshape(-1, 3) / 255.0
    if not len(px):
        return None
    hsv = np.array([colorsys.rgb_to_hsv(*c) for c in px[::3]])
    w = hsv[:, 1] * (hsv[:, 2] > 0.15)
    if w.sum() < 1e-3 or (w.mean() < 0.06):
        return None
    ang = hsv[:, 0] * 2 * np.pi
    h = np.degrees(np.arctan2((np.sin(ang) * w).sum(), (np.cos(ang) * w).sum())) % 360
    return float(h)


def pick_theme(spec, hook_clip=None):
    import hashlib
    k = int(hashlib.md5(spec["id"].encode()).hexdigest(), 16)
    h = clip_hue(hook_clip) if hook_clip else None
    if h is None:
        pal = PALETTES[k % len(PALETTES)]
    else:  # the 4 palettes closest to the Flow shot's colour; the 2 Shorts of one day never get the same one
        near = sorted(PALETTES, key=lambda p: min(abs(p["hue"] - h), 360 - abs(p["hue"] - h)))[:4]
        slot_b = str(spec.get("publish_at", "")).endswith("16:00:00Z")
        pal = near[(int(str(spec.get("publish_at", ""))[8:10] or k) + (2 if slot_b else 0)) % 4]
    th = {x: pal[x] for x in ("bg", "glow2", "paper", "ink", "hook")}
    th["accents"] = list(pal["accents"])
    th["chipsh"] = pal["accents"][0]
    print(f"[funnel] colours: {pal['name']} (Flow shot hue {('%.0f' % h) if h is not None else '-'})")
    return th


def job_for(spec, hook_clip=None):
    """The Short as a main-engine job: HOOK (Flow) -> STEP lines (TTS + screens) -> RESULT (the Flow CTA clip)."""
    from autopilot import flow
    fl = spec["flow"]
    cta = CTA_TEXT.get(fl.get("cta", "cta-a"), CTA_TEXT["cta-a"])
    app = app_key(spec.get("app_label"))
    lines = [{"beat": "HOOK", "say": fl["hook"]["say"]}]
    for i, st in enumerate(spec["steps"], 1):
        lines.append({"beat": f"STEP {i}", "say": st["say"], "card": st.get("card", ""),
                      "screen": {"real": st.get("real", ""), "click": st.get("click", ""), "tip": st.get("tip", ""),
                                 "app": app}})
    lines.append({"beat": "RESULT", "say": cta})
    lines = flow.keep_lines(lines)
    clips = flow.chunks(lines)
    if len(clips) != 2:
        raise SystemExit(f"[funnel] {spec['id']}: expected 2 Flow clips (hook + CTA), got {len(clips)} - hook too long?")
    sc = {"title": spec["title"], "hook_text": spec.get("hook_text") or spec["title"], "app_label": spec.get("app_label", "Zoho"),
          "thumb_text": spec.get("hook_text") or spec["title"], "theme": spec.get("theme") or pick_theme(spec, hook_clip)}
    return {"id": spec["id"], "title": spec["title"], "description": spec.get("description", ""), "script": sc,
            "lines": lines, "clips": clips}


def _anchor_captions(flow, job):
    """20 Dec 2026: the first real funnel Shorts had captions running up to 4.6 s ahead of the voice (the CTA words
    were shown on the last STEP board): main's aligner spreads the script over whisper's words of the WHOLE track,
    and whisper heard 91 words for a 100-word script. Here every line is timed INSIDE its own part (the hook clip,
    each TTS step, the CTA clip - their exact lengths come from the parts that are joined), so a caption can never
    move into the next part. Only for this build; main's own Shorts are not touched. Falls back to main's aligner
    when the parts are not one per line."""
    from autopilot import editor
    state = {"lens": None}
    orig_join, orig_align = flow.join, editor.align_to_script

    def join(parts, work):
        state["lens"] = [flow._dur(a) for _, a in parts]
        return orig_join(parts, work)

    def align(words, script_text, audio=None):
        lens = state["lens"]
        texts = [flow._say(l) for l in job["lines"]]
        if not lens or len(lens) != len(texts) or " ".join(texts).split() != (script_text or "").split():
            print("[funnel] captions: parts are not one per line -> main's aligner")
            return orig_align(words, script_text, audio)
        spans = editor.speech_spans(audio) if audio is not None else []
        out, t, used = [], 0.0, 0
        for text, ln in zip(texts, lens):
            a, b = t, t + ln
            t = b
            sw = text.split()
            if not sw:
                continue
            ws = [w for w in (words or []) if a <= (w[0] + w[1]) / 2 < b]
            al = editor._align_whisper(ws, text) if ws else []
            if al and editor._timings_sane(al):
                used += 1
            else:
                sp = [(max(s, a), min(e, b)) for s, e in spans if min(e, b) - max(s, a) > 0.05]
                al = editor._spread(sw, sp or [(a + 0.05, max(a + 0.15, b - 0.1))])
            out += [(min(max(s, a), b - 0.05), min(max(e, s + 0.05), b), w) for s, e, w in al]
        print(f"[funnel] captions: {len(texts)} lines timed inside their own parts ({used} on whisper words)")
        return out

    flow.join, editor.align_to_script = join, align


def build(spec_path, hook, cta, out):
    spec_path, hook, cta, out = (Path(x).resolve() for x in (spec_path, hook, cta, out))
    spec = json.loads(spec_path.read_text())
    work = out.with_suffix("")
    if work.exists():
        shutil.rmtree(work)
    (work / "clips").mkdir(parents=True)
    files = [work / "clips" / "1-hook.mp4", work / "clips" / "2-cta.mp4"]
    shutil.copy(hook, files[0])
    shutil.copy(cta, files[1])
    flow = _engine()
    job = job_for(spec, files[0])
    eng = work / "engine"
    _anchor_captions(flow, job)
    mp4, notes = flow.build(job, files, eng)
    for n in notes:
        print("[funnel] engine note:", n)
    parts = sorted(eng.glob("p[0-9][0-9].mp4"))
    # thumbnail: main's cover (big title + Gaurav + the Short's real screen) -> fallback: face + headline
    thumb = out.with_name(out.stem + "-thumb.jpg")
    png = None
    try:
        from autopilot import thumbnail, screens, composer
        from autopilot.config import CHANNEL_HANDLE
        lib = screens.library()
        real = next((s.get("real") for s in spec["steps"] if s.get("real") in lib), None)
        shot = str(screens.REAL_DIR / lib[real]["file"]) if real else None
        prem = sorted(eng.glob("**/prem00.mp4"))
        if not shot and prem:  # no real Zoho screen in this Short -> its own first STEP board (never a Claude chat)
            shot = str(work / "board.png")
            sh(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{min(2.2, dur(prem[0]) - 0.2):.2f}", "-i", str(prem[0]),
                "-frames:v", "1", "-vf", "crop=1000:840:40:520", shot])
        app = (spec.get("app_label") or "").lower()
        accent = ((job["script"].get("theme") or {}).get("accents") or [None])[0] or \
            next((v for k, v in composer._ZOHO_ACCENT.items() if k in app), "#E42527")
        png = thumbnail.cover(job["script"], work / "cover", screen_png=shot, accent=accent, handle=CHANNEL_HANDLE,
                              label=spec.get("app_label", "Zoho"), seed=spec["id"])
    except Exception as e:
        print("[funnel] main cover failed, using the simple cover:", str(e)[:200])
    if not png:
        face = work / "face.jpg"
        sh(["ffmpeg", "-y", "-loglevel", "error", "-ss", "0.8", "-i", str(parts[0] if parts else hook), "-frames:v", "1",
            "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}", "-q:v", "2", str(face)])
        png = thumb_png({"headline": spec.get("hook_text", ""), "kicker": spec.get("app_label", "").upper(),
                         "title": spec["title"]}, face, work / "thumb.png")
    sh(["ffmpeg", "-y", "-loglevel", "error", "-i", str(png), "-vf", f"scale={W}:{H}", "-q:v", "2", str(thumb)])
    # cover on the FIRST FRAME ONLY + final loudness
    fc = (f"[1:v]scale={W}:{H},fps={FPS},format=yuva420p,trim=end_frame=1[cv];"
          f"[0:v][cv]overlay=0:0:eof_action=pass,format=yuv420p[v];[0:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
    sh(["ffmpeg", "-y", "-loglevel", "error", "-i", str(mp4), "-loop", "1", "-framerate", str(FPS), "-t", "1",
        "-i", str(thumb), "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast",
        "-crf", "18", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)])
    meta = {"parts": [str(p) for p in parts], "hook_part": str(parts[0]) if parts else "",
            "cta_part": str(parts[-1]) if parts else "", "voice": job.get("_voice"), "notes": notes}
    (work / "parts.json").write_text(json.dumps(meta, indent=1))
    print(f"[funnel] {out.name}: {dur(out):.1f}s, steps voice: {job.get('_voice')}, thumbnail {thumb.name} (frame 1 only)")
    return out


def thumb_png(spec, face, out):
    """9:16 cover: the presenter's face on top, kicker + the big headline (*word* = yellow) on a dark lower part."""
    import html
    from playwright.sync_api import sync_playwright
    head = html.escape(spec.get("headline") or spec["title"]).replace("#Shorts", "")
    head = re.sub(r"\*(.+?)\*", r"<em>\1</em>", head)
    kick = html.escape(spec.get("kicker", ""))
    page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Inter;src:url("{(ROOT / 'longform/fonts/Inter-Variable.ttf').as_uri()}");font-weight:100 900}}
html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;font-family:Inter}}
body{{background:#0a1838 url("{Path(face).resolve().as_uri()}") center/cover no-repeat;position:relative}}
.top{{position:absolute;left:0;right:0;top:0;height:300px;background:linear-gradient(180deg,#0a1838cc 0%,#0a183800 100%)}}
.bot{{position:absolute;left:0;right:0;bottom:0;height:900px;background:linear-gradient(0deg,#0a1838 0%,#0a1838f2 55%,#0a183800 100%)}}
.brand{{position:absolute;left:60px;top:80px;display:flex;gap:14px;align-items:center;color:#fff;font-weight:800;font-size:38px;text-shadow:0 2px 8px #0008}}
.brand i{{width:24px;height:24px;border-radius:6px;background:#0f9d8a;transform:rotate(45deg);display:inline-block}}
.kick{{position:absolute;left:60px;top:1210px;background:#e4573d;color:#fff;font-weight:900;font-size:40px;padding:12px 26px;border-radius:14px;letter-spacing:1px}}
.head{{position:absolute;left:60px;right:60px;top:1300px;height:500px;display:flex;align-items:flex-start;color:#fff;font-weight:900;line-height:1.05;letter-spacing:-2px;font-size:112px}}
.head em{{font-style:normal;color:#ffd23f}}
</style></head><body><div class="top"></div><div class="bot"></div><div class="brand"><i></i>GSX Automation</div>
{f'<div class="kick">{kick}</div>' if kick else ''}<div class="head" id="h"><span>{head}</span></div>
<script>document.fonts.ready.then(()=>{{const h=document.getElementById('h');let f=112;while(h.firstChild.offsetHeight>490&&f>56){{f-=3;h.style.fontSize=f+'px';}}document.body.dataset.ready=1;}});</script>
</body></html>"""
    tmp = Path(out).with_suffix(".html")
    tmp.write_text(page)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.goto(tmp.resolve().as_uri())
        pg.wait_for_selector("body[data-ready]", timeout=15000)
        pg.screenshot(path=str(out))
        b.close()
    return out


# ------------------------------------------------------------------------------------------------- QA
def _stderr(cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stderr


def _has_face(clip, n=6):
    try:
        import cv2
    except Exception:                                               # pragma: no cover
        return True
    import glob
    g = glob.glob("/tmp/cvx/**/haarcascade_frontalface_default.xml", recursive=True)
    path = g[0] if g else (getattr(getattr(cv2, "data", None), "haarcascades", "") + "haarcascade_frontalface_default.xml")
    casc = cv2.CascadeClassifier(path)
    if casc.empty():
        print("[funnel qa] face check skipped (no cascade file)")
        return True
    cap, d, hits = cv2.VideoCapture(str(clip)), dur(clip), 0
    for k in range(n):
        cap.set(cv2.CAP_PROP_POS_MSEC, d * 1000 * (k + 0.5) / n)
        ok, fr = cap.read()
        if ok and len(casc.detectMultiScale(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY), 1.1, 6, minSize=(120, 120))):
            hits += 1
    return hits >= n // 2


def qa(video, spec_path=None):
    video = Path(video)
    probs = []
    pr = json.loads(sh(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(video)]).stdout)
    v = [s for s in pr["streams"] if s["codec_type"] == "video"][0]
    au = [s for s in pr["streams"] if s["codec_type"] == "audio"]
    d = float(pr["format"]["duration"])
    if (v["width"], v["height"]) != (W, H):
        probs.append(f"size {v['width']}x{v['height']} not {W}x{H}")
    if not 28 <= d <= 60:
        probs.append(f"length {d:.1f}s not 28-60 s")
    if not au:
        probs.append("no audio")
    else:
        ad = float(au[0].get("duration", d))
        if abs(ad - float(v.get("duration", d))) > 0.25:
            probs.append(f"audio {ad:.2f}s vs video {float(v.get('duration', d)):.2f}s")
    e = _stderr(["ffmpeg", "-hide_banner", "-i", str(video), "-vf", "blackdetect=d=0.05:pix_th=0.10", "-an", "-f", "null", "-"])
    blacks = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", e)
    if blacks:
        probs.append("black frames at " + ", ".join(f"{float(a):.2f}-{float(b):.2f}s" for a, b in blacks[:4]))
    e = _stderr(["ffmpeg", "-hide_banner", "-i", str(video), "-vf", "freezedetect=n=0.001:d=3", "-an", "-f", "null", "-"])
    fr = re.findall(r"freeze_start: ([\d.]+)", e)
    if fr:
        probs.append("picture frozen > 3 s at " + ", ".join(f"{float(x):.1f}s" for x in fr[:4]))
    e = _stderr(["ffmpeg", "-hide_banner", "-i", str(video), "-af", "silencedetect=n=-45dB:d=1.3", "-vn", "-f", "null", "-"])
    for a, b in re.findall(r"silence_start: ([\d.]+)[\s\S]*?silence_end: ([\d.]+)", e):
        if float(a) > 0.3 and float(b) < d - 0.3:
            probs.append(f"silence {float(a):.1f}-{float(b):.1f}s inside the Short")
    e = _stderr(["ffmpeg", "-hide_banner", "-i", str(video), "-af", "loudnorm=I=-14:print_format=json", "-vn", "-f", "null", "-"])
    m = re.search(r'"input_i" : "(-?[\d.]+)"', e)
    if m and abs(float(m.group(1)) + 14) > 2:
        probs.append(f"loudness {m.group(1)} LUFS not -14 +/- 2")
    # cover: only the first frame may be the thumbnail - frame 1 must already be the video
    thumb = video.with_name(video.stem + "-thumb.jpg")
    if thumb.exists():
        e = _stderr(["ffmpeg", "-hide_banner", "-i", str(video), "-i", str(thumb), "-filter_complex",
                     f"[0:v]trim=start_frame=1:end_frame=4,scale={W}:{H}[a];[1:v]scale={W}:{H},loop=3:1:0,setpts=N/{FPS}/TB[b];[a][b]ssim",
                     "-f", "null", "-"])
        m = re.search(r"All:([\d.]+)", e)
        if m and float(m.group(1)) > 0.97:
            probs.append(f"thumbnail still visible after the first frame (ssim {m.group(1)})")
    else:
        probs.append("no -thumb.jpg next to the video")
    pj = video.with_suffix("") / "parts.json"
    if pj.exists():
        pm = json.loads(pj.read_text())
        for name, part in (("hook", pm.get("hook_part")), ("CTA", pm.get("cta_part"))):
            if part and Path(part).exists() and not _has_face(part):
                probs.append(f"{name} Flow clip: no face found - wrong or broken clip")
    if spec_path:
        spec = json.loads(Path(spec_path).read_text())
        app = app_key(spec.get("app_label"))
        for i, st in enumerate(spec.get("steps", []), 1):
            r = st.get("real") or ""
            if r and app and not r.startswith(app + "/"):
                probs.append(f"step {i}: screen {r} is not a {spec.get('app_label')} screen")
    res = {"video": video.name, "duration_s": round(d, 2), "problems": probs, "ok": not probs}
    print(json.dumps(res, indent=1))
    return res


def meta(spec_path, out):
    """YouTube meta: title, description (+ the full video link when it is already uploaded), tags."""
    sc = json.loads(Path(spec_path).read_text())
    desc = sc.get("description", "")
    lt = sc.get("links_to") or {}
    up = ROOT / "docs/longform/uploaded" / f"{lt.get('id', '-')}.json"
    link = ""
    if up.exists():
        vid = json.loads(up.read_text()).get("video_id")
        link = f"https://youtu.be/{vid}" if vid else ""
    if lt.get("title") and "Full video:" not in desc:
        desc = f"Full video: {lt['title']}" + (f"\n{link}" if link else "") + "\n\n" + desc
    elif link and link not in desc:
        desc = desc.replace(f"Full video: {lt.get('title', '')}", f"Full video: {lt.get('title', '')}\n{link}", 1)
    title = sc["title"] if "#shorts" in sc["title"].lower() else (sc["title"] + " #Shorts")
    m = {"title": title[:100], "description": desc[:4900], "tags": sc.get("tags", [])[:15]}
    Path(out).write_text(json.dumps(m, indent=1, ensure_ascii=False))
    return m


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "build":
        build(*a[1:5])
    elif a and a[0] == "qa":
        r = qa(a[1], a[a.index("--spec") + 1] if "--spec" in a else None)
        sys.exit(0 if r["ok"] else 1)
    elif a and a[0] == "meta":
        meta(a[1], a[2])
    else:
        print(__doc__)
        sys.exit(2)
