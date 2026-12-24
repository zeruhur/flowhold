# Flowhold

*An Open Expandable Card Game Engine*

Flowhold is a modular card game engine for two players. The Core Engine has no setting. Community modules can add themes, factions, card types, and keywords, and cards from different modules can be played together. Everything is designed to be printed at home.

Website: [zeruhur.icu/flowhold](https://zeruhur.icu/flowhold/)

This is a draft for playtesting. Core Engine v0.2, Set 0 v0.1.

## Play it

1. Print [the cards](dist/Flowhold_Set_0_Print_and_Play.pdf): ten A4 sheets, single-sided, at 100% scale. Cut along the grey borders.
2. Print [the quick rules](dist/Flowhold_Quick_Rules_Pocketmod.pdf): one A4 sheet, single-sided, at 100% scale.
3. Find some small counters, such as coins, for Flow, damage, and Integrity.

This is the universal set, with no setting. For goblins and dwarves, print the Horde and Hold flavor instead: [the cards](dist/Flowhold_Horde_and_Hold_Print_and_Play.pdf) and [the quick rules](dist/Flowhold_Horde_and_Hold_Quick_Rules_Pocketmod.pdf).

The [print and play page](https://zeruhur.icu/flowhold/docs/print-and-play.html) explains how to fold the booklet and prepare the cards.

## Read it

- [Core Engine](docs/core-engine.md): the complete rules.
- [Set 0](docs/set-0.md): the universal set, with every card, test notes, and questions for playtesters.
- [Horde and Hold](docs/horde-and-hold.md): the first flavor, fantasy, with the same numbers and effects.

## Feedback

Open an issue and say which decks you used, who went first, who won, and how many turns the game took. The most useful question right now: did anyone choose to keep Flow for the opponent's turn, and did it feel worthwhile?

## Repository

| Path | Contents |
|---|---|
| `docs/` | Rules, card lists, and the print and play page |
| `index.qmd`, `_quarto.yml` | Website home page and configuration |
| `assets/`, `_extensions/` | Website style, fonts, and PDF template |
| `data/set-0.json` | Card data, used by the simulator and the print files |
| `data/horde-and-hold.json` | The Horde and Hold flavor: names, traits, icons, and flavor text |
| `dist/` | PDFs ready to print |
| `print/` | Script that builds the PDFs |
| `sim/` | Bot simulators and their results |
| `tools/` | Consistency check and document generator |

If you change a card, edit `data/set-0.json` and its row in `docs/set-0.md`, then run the check. The `m` field holds the card's effect for the simulator.

```
python3 tools/check_set0.py
node sim/set0.js 1000
```

`sim/core_rules.js` compares rule variants with placeholder cards. It predates the empty Archive penalty. The bots are simple, so use the results to compare versions, not as proof of balance.

To rebuild the PDFs you need Python, Node, and Chrome or Chromium:

```
pip install playwright pillow
playwright install chromium
npm install --prefix print
python3 print/build.py
```

The script also updates the card images of the website in `docs/assets/cards/`.

To use a browser that is already installed, skip the second command and set `CHROME` to its path.

## Flavors

Set 0 is the universal set. A flavor changes its names, traits, icons, and flavor text, and takes every number and effect from Set 0.

To add one, copy `data/horde-and-hold.json` with a new file name and edit it. The cards must stay in the order of Set 0. Give the flavor its own `code`, `color`, and `fonts` (names of [Fontsource](https://fontsource.org) packages, which you install in `print/`), and put its icons in `assets/icons/`, in one folder for each author. Then run:

```
python3 tools/make_flavor_docs.py
python3 print/build.py
python3 tools/check_set0.py
```

The scripts write the document, the PDFs, and the card images. Add the flavor to `docs/flavors.qmd` and `docs/print-and-play.qmd` by hand.

## Website

The site uses [Quarto](https://quarto.org) and the [quarto_website](https://github.com/zeruhur/quarto_website) template. Each push to `main` rebuilds it and publishes it to the `gh-pages` branch. The rules and Set 0 are also exported as PDF, Word, OpenDocument, and EPUB files. To preview it on your computer, run `quarto preview`.

## License

The icons in Horde and Hold come from [game-icons.net](https://game-icons.net) and are used under [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). They were changed to grey fill with a black outline. Icons made by Lorc, Delapouite, Caro Asercion, DarkZaitzev, HeavenlyDog, and Cathelineau. The [full list](docs/horde-and-hold.md#icon-credits) names the author of each icon.

Rules, cards, and documents are released under [CC BY-SA 4.0](LICENSE). The code in `print/`, `sim/`, and `tools/` is released under the [MIT License](LICENSE-CODE). The typefaces have their own license, the [SIL Open Font License](assets/fonts/OFL.txt): Barlow for the site and Set 0, Almendra and Alegreya for Horde and Hold.

Design: Roberto Bisceglie, Zotiquest Games.
