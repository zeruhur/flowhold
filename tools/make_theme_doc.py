"""Write docs/horde-and-hold.md from data/horde-and-hold.json and its base set."""
import os
from sets import ROOT, load

INTRO = {
    "Horde": "The fast deck. Goblins and orcs attack early and spend their Flow every turn. When their Integrity is low, the Surge effects switch on.",
    "Hold": "The slow deck. Dwarves block with Guards, keep some Flow for reactions, and win with large Persistents. Tunnel Fighter can enter play in the middle of a Conflict and defend at once.",
}


def render():
    s = load("horde-and-hold")
    front = open(os.path.join(ROOT, "docs/set-0.md"), encoding="utf-8").read().split("---\n")[1]
    front = front.replace("Flowhold Set 0", "Horde and Hold").replace("The Starter Set", "The Fantasy Version of Flowhold Set 0")
    front = front.replace("  html: {}\n", "  html:\n    title-block-banner: \"#5E1B2B\"\n    body-classes: fantasy\n")
    out = ["---\n" + front + "---\n",
           "The mountain has one gate, two armies, and not enough room for both. Horde and Hold is [Set 0](set-0.md) with a fantasy flavor: ten sheets of nine cards, ready to print.\n",
           "Every number and effect is identical to Set 0, so the test results of Set 0 also apply here. Use one version or the other, and do not mix their cards in the same deck: the same card would have two names, and that breaks the limit of 3 copies.\n"]
    for i, (deck, intro) in enumerate(INTRO.items()):
        sh = s["strongholds"][i]
        out += [f"## {deck}\n", f"**Stronghold:** {sh['name']} ({sh['ability']}). {intro}\n",
                "| Code | Qty | Name | Type | Cost | Flow | S/R | Traits | Rules |",
                "|" + "|".join("-" * n for n in (17, 5, 14, 12, 6, 6, 6, 11, 23)) + "|"]
        for c in s["cards"]:
            if c["deck"] == deck:
                sr = f"{c['strength']}/{c['resilience']}" if c["type"] == "Persistent" else ""
                out.append(f"| {c['code']} | {c['copies']} | {c['name']} | {c['type']} | {c['cost']} | {c['flow']} | {sr} | {c['traits']} | {c['text']} |")
        out.append("")
    out += ["## Strongholds\n", "Each has 20 Integrity and one ability from Core Engine Section 10.1.\n", "| Code | Name | Ability |", "|---|---|---|"]
    out += [f"| {s['code']}-{101 + i} | {c['name']} | {c['ability']} |" for i, c in enumerate(s["strongholds"])]
    out += ["", "## Icon credits\n",
            "The icons come from [game-icons.net](https://game-icons.net) and are used under the [Creative Commons Attribution 3.0 license](https://creativecommons.org/licenses/by/3.0/). They were changed to grey fill with a black outline. The quick rules cover uses the Dragonfire icon.\n",
            "| Card | Icon | Author |", "|---|---|---|"]
    for c in s["cards"] + s["strongholds"]:
        author, name = c["icon"].split("/")
        out.append(f"| {c['name']} | [{name}](https://game-icons.net/1x1/{author}/{name}.html) | {s['authors'][author]} |")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    with open(os.path.join(ROOT, "docs/horde-and-hold.md"), "w", encoding="utf-8") as f:
        f.write(render())
