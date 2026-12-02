"""Story-order lint: no planted element appears in a prompt before the beat that introduces it.

Backs check SO2 (../checks/story-order.md). Runs on every image and video prompt
BEFORE it is sent, so a leak costs nothing. Also flags locked text (style prefix,
wardrobe phrases) that names a beat-bound element: those leak into every shot and
only the person can change locked text.

Inputs
  setups.csv   element,keywords,intro_beat,payoff_beat   (keywords separated by ;)
  prompts.json list of {"beat": "02-01", "prompt": "..."}; a shotlist/shots.json
               (with body.prompt) is accepted too
  locked.json  optional: the film's locked text

  python story_order_lint.py films/<film>/setups.csv films/<film>/shotlist/shots.json --locked films/<film>/locked.json
"""
import argparse, csv, json, re, datetime

def beat_key(b): return tuple(int(x) for x in b.split("-"))

def strings(obj, path=""):
    if isinstance(obj, str): yield path, obj
    elif isinstance(obj, dict):
        for k, v in obj.items(): yield from strings(v, f"{path}.{k}" if path else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj): yield from strings(v, f"{path}[{i}]")

def hits(text, kws):
    return [k for k in kws if re.search(r"\b" + re.escape(k) + r"\b", text, re.I)]

def verdict(target, ok, note, value=None):
    print(json.dumps({"stage": "shot-plan", "target": target, "check_id": "SO2", "method": "CODE",
        "severity": "BLOCK", "pass": ok, "value": value, "threshold": 0, "evidence": [target], "note": note,
        "time": datetime.datetime.now().astimezone().isoformat(timespec="seconds")}))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("setups"); ap.add_argument("prompts"); ap.add_argument("--locked")
    ap.add_argument("--exempt", default="props.", help="comma-separated locked-text paths that define an element (not a leak)")
    a = ap.parse_args()
    els = [dict(r, keywords=[k.strip() for k in r["keywords"].split(";") if k.strip()]) for r in csv.DictReader(open(a.setups))]
    if a.locked:
        ex = [x for x in a.exempt.split(",") if x]
        for path, text in strings(json.load(open(a.locked))):
            if any(path.startswith(x) for x in ex): continue
            for e in els:
                h = hits(text, e["keywords"])
                if h: verdict(f"locked:{path}", False, f"locked text names '{e['element']}' ({', '.join(h)}), introduced at {e['intro_beat']}: it will leak into every earlier shot. Only the person can change locked text.", len(h))
    shots = json.load(open(a.prompts))
    for s in shots:
        prompt = s.get("prompt") or s["body"]["prompt"]
        early = [(e, hits(prompt, e["keywords"])) for e in els if beat_key(s["beat"]) < beat_key(e["intro_beat"])]
        early = [(e, h) for e, h in early if h]
        if early:
            verdict(s["beat"], False, "; ".join(f"names '{e['element']}' ({', '.join(h)}) before its intro beat {e['intro_beat']} - even a 'no X' line primes the model; describe what IS there instead" for e, h in early), len(early))
        else:
            verdict(s["beat"], True, "no element appears before its intro beat", 0)

if __name__ == "__main__":
    main()
