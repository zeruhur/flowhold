"""Write the document of each flavor from its data file and the universal set."""
import os
from sets import ROOT, flavors, load


def path(name):
    return os.path.join(ROOT, "docs", name + ".md")


def render(name):
    s = load(name)
    front = open(path("set-0"), encoding="utf-8").read().split("---\n")[1]
    front = front.replace("Flowhold Set 0", s["title"]).replace("The Universal Set", f"A {s['genre'].capitalize()} Flavor for Flowhold")
    front = front.replace("  html: {}\n", f"  html:\n    title-block-banner: \"{s['color']}\"\n    body-classes: {name}\n")
    out = ["---\n" + front + "---\n",
           f"{s['intro']} {s['title']} is a {s['genre']} flavor for [Set 0](set-0.md), the universal set: new names, art, and mood for the same cards.\n",
           "Every number and effect is identical to the universal set, so its test results also apply here. Do not mix cards from different flavors in the same deck: the same card would have two names, and that breaks the limit of 3 copies.\n"]
    for i, (deck, intro) in enumerate(s["deck_intros"].items()):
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
            f"The icons come from [game-icons.net](https://game-icons.net) and are used under the [Creative Commons Attribution 3.0 license](https://creativecommons.org/licenses/by/3.0/). They were changed to grey fill with a black outline. The quick rules cover uses [{s['cover'].split('/')[1]}](https://game-icons.net/1x1/{s['cover']}.html) by {s['authors'][s['cover'].split('/')[0]]}.\n",
            "| Card | Icon | Author |", "|---|---|---|"]
    for c in s["cards"] + s["strongholds"]:
        author, name = c["icon"].split("/")
        out.append(f"| {c['name']} | [{name}](https://game-icons.net/1x1/{author}/{name}.html) | {s['authors'][author]} |")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    for name in flavors():
        with open(path(name), "w", encoding="utf-8") as f:
            f.write(render(name))
