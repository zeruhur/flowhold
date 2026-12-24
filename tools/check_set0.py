"""Check data/set-0.json against the Core Engine limits and docs/set-0.md.
Also check that the document of each flavor is up to date."""
import json, os
from make_flavor_docs import path, render
from sets import flavors
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
data = json.load(open("data/set-0.json", encoding="utf-8"))
doc = open("docs/set-0.md", encoding="utf-8").read()
errors, decks = [], {}
for c in data["cards"]:
    decks[c["deck"]] = decks.get(c["deck"], 0) + c["copies"]
    half = (c["cost"] + 1) // 2
    limit = half if c["type"] == "Persistent" else max(2, half)
    if c["flow"] > limit:
        errors.append(f"{c['name']}: Flow Value {c['flow']} is over the limit of {limit}")
    if c["copies"] > 3:
        errors.append(f"{c['name']}: more than 3 copies")
    stats = f"{c['strength']}/{c['resilience']}" if c["type"] == "Persistent" else ""
    row = f"| {c['code']} | {c['copies']} | {c['name']} | {c['type']} | {c['cost']} | {c['flow']} | {stats} | {c['traits']} | {c['text']} |"
    if row not in doc:
        errors.append(f"{c['name']}: the row in docs/set-0.md does not match")
for name, n in decks.items():
    if not 40 <= n <= 60:
        errors.append(f"{name}: {n} cards")
for name in flavors():
    if open(path(name), encoding="utf-8").read() != render(name):
        errors.append(f"docs/{name}.md is out of date: run tools/make_flavor_docs.py")
print("\n".join(errors) or f"OK: {len(data['cards'])} cards, decks {decks}")
raise SystemExit(bool(errors))
