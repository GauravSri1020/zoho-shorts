"""5 Dec 2026 - top-5 trending Shorts, 2 Flow clips each (Gaurav: few Flow clips). Builds d05.json (Flow prompts)."""
import json, re, sys
sys.path.insert(0, "/home/claude/zoho-shorts")
from autopilot import flow
LOOKS = [
 ("a charcoal grey suit with a light blue shirt, no tie", "in a high-rise boardroom with floor-to-ceiling windows softly blurred behind him", "a trimmed beard", "black rectangular glasses", "thick dark hair in a clean side part with volume"),
 ("a crisp white linen shirt with the top button open", "in a bright modern office in Dubai with the city skyline softly blurred behind him", "a neat short beard", "no glasses", "thick dark hair slicked back neatly"),
 ("a navy crew-neck sweater over a white collared shirt", "in a modern tech campus library with soft green plants blurred behind him", "light stubble", "thin gold-rim glasses", "thick dark hair in a neat side part"),
 ("a light grey blazer over a black t-shirt", "in a calm finance office with warm lamps and wooden shelves softly blurred behind him", "a short full beard", "no glasses", "thick dark hair combed up with volume"),
 ("a black bomber jacket over a grey t-shirt", "in a dark trading room with soft blue screens blurred behind him", "a short beard", "no glasses", "thick wavy dark hair pushed back"),
]
G = [("he leans forward slightly with a serious face, then opens one hand toward the camera",
      "he counts on his fingers, one, two, then points at the camera"),
     ("he holds up one finger as if giving an important warning",
      "he spreads both hands, then gestures toward the camera with an open palm, asking a question"),
     ("he raises both eyebrows, surprised, and tilts his head",
      "he shrugs with open palms, then smiles and points down toward the comments"),
     ("he taps his wrist as if pointing at a watch, with an urgent look",
      "he makes a small checklist gesture in the air with one finger, then nods firmly"),
     ("he lowers one flat hand quickly like a falling chart, with a serious face",
      "he makes a calming gesture with both palms down, then nods")]
SH = [
 dict(id="d05-nvidia-10q", title="Nvidia Stock Falls 7% After Jensen Huang's Senate Hearing and Filing Delay #Shorts",
  lines=["Nvidia's stock just fell about seven percent in one day. Here is what happened in Washington.",
         "A tough Senate hearing, then reports of a delayed quarterly filing. And more hearings may follow."]),
 dict(id="d05-uae-einvoicing-27days", title="UAE E-Invoicing Starts 1 January 2027: Less Than 4 Weeks Left #Shorts",
  lines=["UAE e-invoicing becomes mandatory on January first, twenty twenty seven. That is less than four weeks away.",
         "Big businesses go first. Everyone else must appoint a provider by March thirty first. Are you ready?"]),
 dict(id="d05-zoho-schools", title="Zoho Schools Stops New Software Training: Is Coding Still Worth It? #Shorts",
  lines=["Zoho has stopped taking new students for software development training. Its founder says job prospects are poor.",
         "The school is shifting to hardware, chip design and robotics. Is coding still worth learning? Comment below."]),
 dict(id="d05-uae-vat-credits", title="UAE VAT: Claim Old VAT Credits by 31 December 2026 or Lose Them #Shorts",
  lines=["UAE businesses could lose old VAT credits for good if they do not act before December thirty first.",
         "Claim a refund or an offset with the tax authority by then. Check your EmaraTax balance today."]),
 dict(id="d05-bitcoin-ai-encryption", title="Bitcoin Falls Below $50,000: Why AI Encryption Fears Hit Crypto #Shorts",
  lines=["Bitcoin just fell below fifty thousand dollars for the first time in about two years. The reason is surprising.",
         "Investors fear future AI and quantum computers could break today's encryption. Officials say there is no immediate threat."]),
]
out = []
for k, s in enumerate(SH):
    cloth, place, beard, glasses, hair = LOOKS[k]
    look = (f"wearing {cloth}, {place}; in this whole video he has {hair}, {beard}, {glasses} - "
            f"exactly the same in every shot of this video")
    s["look"] = look; s["clips"] = []
    for i, t in enumerate(s["lines"]):
        g = G[k][i]
        p = flow.prompt(t, ["HOOK", "END"][i], look=look, angle=i % 3)
        p = re.sub(r"not stiff; .*?\. Vertical", f"not stiff; {g}. Vertical", p, count=1)
        assert g in p and t in p and "Huang" not in t and "Trump" not in t and "Vembu" not in t
        s["clips"].append({"text": t, "gesture": g, "prompt": p, "words": len(t.split())})
    out.append(s)
json.dump(out, open("d05.json", "w"), ensure_ascii=False, indent=1)
for s in out: print(s["id"], [c["words"] for c in s["clips"]])
