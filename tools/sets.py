"""Load a card set. A flavor takes numbers and effects from the universal set
(its base) and changes only names, traits, icons, and flavor text."""
import json, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")


def read(name):
    with open(os.path.join(ROOT, "data", name + ".json"), encoding="utf-8") as f:
        return json.load(f)


def flavors():
    names = sorted(f[:-5] for f in os.listdir(os.path.join(ROOT, "data")) if f.endswith(".json"))
    return [n for n in names if "base" in read(n)]


def load(name):
    raw = read(name)
    if "base" not in raw:
        return {"title": "Set 0", "code": "CORE-0", "authors": {}, **raw,
                "strongholds": [{"name": n, "ability": a} for n, a in raw["strongholds"]]}
    base = read(raw["base"].removesuffix(".json"))
    assert len(raw["cards"]) == len(base["cards"]) and len(raw["strongholds"]) == len(base["strongholds"])
    cards = []
    for i, (b, t) in enumerate(zip(base["cards"], raw["cards"]), 1):
        text = b["text"]
        for old, new in raw["traits"].items():
            text = re.sub(rf"\[{old}\]", f"[{new}]", text)
        cards.append({**b, "text": text, "traits": raw["traits"].get(b["traits"], b["traits"]), **t,
                      "deck": raw["decks"][b["deck"]], "code": f"{raw['code']}-{i:03d}"})
    strongholds = [{**t, "ability": b[1]} for b, t in zip(base["strongholds"], raw["strongholds"])]
    return {**raw, "cards": cards, "strongholds": strongholds}
