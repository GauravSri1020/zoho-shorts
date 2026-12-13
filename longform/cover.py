"""Shorts cover (5 Dec 2026, Gaurav): the first few frames (~0.13 s) of every Short = its thumbnail.

  python -m longform.cover short.mp4 [--at 0.6] [--thumb out-thumb.jpg]

Takes the frame at --at seconds (the hook card is fully on screen there), writes it as <name>-thumb.jpg (uploaded by
longform-upload as the custom thumbnail) and lays the same still over the first 4 frames of the Short, so the Shorts
feed / channel grid shows it. Audio, length and lip sync do not change. Re-encodes video only; the file is replaced.
"""
import subprocess
import sys
from pathlib import Path

FRAMES = 15  # 13 Dec 2026 (Gaurav: "Short kholo to thumbnail dikhta hi nahi"): 4 frames (0.13 s) was too short to see -> 0.5 s, tested: no black frames


def add_cover(mp4, at=0.6, thumb=None):
    mp4 = Path(mp4)
    thumb = Path(thumb) if thumb else mp4.with_name(mp4.stem + "-thumb.jpg")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{at:.2f}", "-i", str(mp4), "-frames:v", "1", "-q:v", "2",
                    str(thumb)], check=True)
    tmp = mp4.with_name(mp4.stem + ".cover.mp4")
    fps = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate",
                          "-of", "csv=p=0", str(mp4)], capture_output=True, text=True, check=True).stdout.strip() or "30"
    fc = (f"[1:v]fps={fps},format=yuva420p,trim=end_frame={FRAMES}[cv];[0:v][cv]overlay=0:0:eof_action=pass,"
          f"format=yuv420p[v]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(mp4), "-loop", "1", "-framerate", fps, "-t", "1",
                    "-i", str(thumb), "-filter_complex", fc, "-map", "[v]", "-map", "0:a?", "-c:v", "libx264",
                    "-preset", "veryfast", "-crf", "18", "-c:a", "copy", "-movflags", "+faststart", str(tmp)], check=True)
    tmp.replace(mp4)
    print(f"[cover] {mp4.name}: first {FRAMES} frames = {thumb.name}")
    return thumb


if __name__ == "__main__":
    a = sys.argv[1:]
    at = float(a[a.index("--at") + 1]) if "--at" in a else 0.6
    th = a[a.index("--thumb") + 1] if "--thumb" in a else None
    add_cover(a[0], at, th)
