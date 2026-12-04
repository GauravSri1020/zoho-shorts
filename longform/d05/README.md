# 5 Dec 2026 - top-5 trending Shorts (2 Flow clips each)
Gaurav: restart after 30 Nov-4 Dec (brain token on free plan), make Shorts from the highest-scoring trending topics
(docs/longform/research/trending-2026-12-05.md), few Flow clips.
- scripts.py -> d05.json (Flow prompts, uses autopilot/flow.py from main). mkspec.py -> spec.json (cards, anchors).
- build.py <id> clip0.mp4 clip1.mp4 [--test t ...] = jh24 builder for N clips. Anchor words in spec must be UNIQUE words of
  that clip ("Is" / "The" matched earlier lowercase words and cut the card short).
- Clips: branch flow-clips, flow/2026-12-05/. Bitcoin clip 2 = d05-bitcoin-ai-encryption_1c.mp4 (3rd try, first two had a tilak).
- meta/: YouTube title / description / tags. Upload: previews/<id>.mp4 + meta on longform-previews, then
  docs/longform/upload-requests/<id>.json on long-videos -> longform-upload schedules it.
