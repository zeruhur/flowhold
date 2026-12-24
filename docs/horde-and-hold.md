---
title: "Horde and Hold"
subtitle: "A Fantasy Flavor for Flowhold"
author: "Roberto Bisceglie"
version: "0.1, for Core Engine v0.2"
lang: en
license: "CC BY-SA 4.0"
cover-logo: assets/logo.svg
format:
  html:
    title-block-banner: "#5E1B2B"
    body-classes: horde-and-hold
  typst:
    toc: true
    toc-depth: 2
    font-paths: ../assets/fonts
    template: ../_extensions/typst-template.typ
    template-partials:
      - ../_extensions/typst-show.typ
  docx:
    toc: true
  odt:
    toc: true
  epub:
    toc: true
---

The mountain has one gate, two armies, and not enough room for both. Horde and Hold is a fantasy flavor for [Set 0](set-0.md), the universal set: new names, art, and mood for the same cards.

Every number and effect is identical to the universal set, so its test results also apply here. Do not mix cards from different flavors in the same deck: the same card would have two names, and that breaks the limit of 3 copies.

## Horde

**Stronghold:** The Goblin Camp (Press). The fast side. Goblins and orcs attack early and spend their Flow every turn. When their Integrity is low, the Surge effects switch on.

| Code | Qty | Name | Type | Cost | Flow | S/R | Traits | Rules |
|-----------------|-----|--------------|------------|------|------|------|-----------|-----------------------|
| HH-1-001 | 3 | Goblin Runner | Persistent | 1 | 1 | 2/1 | Goblin |  |
| HH-1-002 | 3 | Orc Raider | Persistent | 2 | 1 | 3/2 | Orc |  |
| HH-1-003 | 3 | Ember Shaman | Persistent | 2 | 1 | 2/2 | Orc | Echo: Deal 1 damage to a Persistent. |
| HH-1-004 | 3 | Goblin Stalker | Persistent | 3 | 1 | 3/3 | Goblin | Anchor. |
| HH-1-005 | 3 | Blood Captain | Persistent | 3 | 1 | 3/3 | Orc | Surge [10]: Draw one card. |
| HH-1-006 | 3 | Bone Catapult | Persistent | 4 | 2 | 5/3 | Construct |  |
| HH-1-007 | 3 | Orc Warlord | Persistent | 5 | 1 | 5/5 | Orc | Brace [1]. |
| HH-1-008 | 2 | Last Berserker | Persistent | 6 | 1 | 7/5 | Orc | Volatile. |
| HH-1-009 | 3 | Burning Arrow | Event | 1 | 2 |  | Tactic | Swift. Deal 2 damage to a Persistent. |
| HH-1-010 | 3 | War Horn | Event | 1 | 2 |  | Tactic | Swift. Play only during a Conflict. Your side's total Strength gets +3 in this Conflict. |
| HH-1-011 | 3 | Raven Scouts | Event | 2 | 1 |  | Omen | Draw two cards. |
| HH-1-012 | 3 | Jagged Blade | Modifier | 1 | 1 |  | Gear | Linked [Orc]. Attached Persistent gets +2 Strength. |
| HH-1-013 | 2 | Dragonfire | Event | 2 | 2 |  | Magic | Deal 2 damage to the opponent's Stronghold. Surge [10]: Deal 2 more. |
| HH-1-014 | 3 | Blood Frenzy | Event | 1 | 1 |  | Magic | Ready one Committed Persistent you control. |

## Hold

**Stronghold:** The Mountain Gate (Fortify). The slow side. Dwarves block with Guards, keep some Flow for reactions, and win with large Persistents. Tunnel Fighter can enter play in the middle of a Conflict and defend at once.

| Code | Qty | Name | Type | Cost | Flow | S/R | Traits | Rules |
|-----------------|-----|--------------|------------|------|------|------|-----------|-----------------------|
| HH-1-015 | 3 | Gatekeeper | Persistent | 1 | 1 | 1/3 | Dwarf | Guard. |
| HH-1-016 | 3 | Axe Veteran | Persistent | 2 | 1 | 2/3 | Dwarf |  |
| HH-1-017 | 3 | Rune Obelisk | Persistent | 2 | 1 | 0/4 | Construct | Reaction, Commit this card: The attackers' total Strength gets -2 in this Conflict. |
| HH-1-018 | 3 | Forge Healer | Persistent | 3 | 2 | 2/4 | Dwarf | 1 Flow, Commit this card: Remove up to 2 damage from a Persistent you control. |
| HH-1-019 | 3 | Oath Shield | Persistent | 3 | 2 | 2/4 | Dwarf | Guard. Brace [1]. |
| HH-1-020 | 3 | Watchtower | Persistent | 4 | 2 | 3/6 | Construct | Guard. |
| HH-1-021 | 3 | Tunnel Fighter | Persistent | 4 | 1 | 3/4 | Dwarf | Swift. |
| HH-1-022 | 3 | Elder Thane | Persistent | 5 | 1 | 4/6 | Dwarf | Anchor. Brace [1]. |
| HH-1-023 | 2 | Stone Golem | Persistent | 6 | 1 | 6/8 | Construct |  |
| HH-1-024 | 3 | Rockfall | Event | 2 | 2 |  | Tactic | Swift. Deal 3 damage to a Persistent. |
| HH-1-025 | 3 | Shield Wall | Event | 1 | 2 |  | Tactic | Swift. Play only during a Conflict. Your side's total Strength gets +3 in this Conflict. |
| HH-1-026 | 3 | Ancestral Tome | Event | 2 | 0 |  | Lore | Draw one card. Echo: Draw one card. |
| HH-1-027 | 3 | Rune Armor | Modifier | 1 | 1 |  | Gear | Linked [Dwarf]. Attached Persistent gets +3 Resilience. |
| HH-1-028 | 2 | Cave-In | Event | 4 | 2 |  | Tactic | Volatile. Deal 5 damage to a Persistent. |

## Strongholds

Each has 20 Integrity and one ability from Core Engine Section 10.1.

| Code | Name | Ability |
|---|---|---|
| HH-1-101 | The Goblin Camp | Press |
| HH-1-102 | The Mountain Gate | Fortify |
| HH-1-103 | The Wizard's Study | Insight |
| HH-1-104 | The Silver Well | Flow Surge |
| HH-1-105 | The Fighting Pit | Rally |
| HH-1-106 | The Old Graveyard | Recall |
| HH-1-107 | The Thieves' Den | Disrupt |
| HH-1-108 | The Sacred Grove | Mend |

## Icon credits

The icons come from [game-icons.net](https://game-icons.net) and are used under the [Creative Commons Attribution 3.0 license](https://creativecommons.org/licenses/by/3.0/). They were changed to grey fill with a black outline. The quick rules cover uses [spiked-dragon-head](https://game-icons.net/1x1/delapouite/spiked-dragon-head.html) by Delapouite.

| Card | Icon | Author |
|---|---|---|
| Goblin Runner | [goblin](https://game-icons.net/1x1/caro-asercion/goblin.html) | Caro Asercion |
| Orc Raider | [orc-head](https://game-icons.net/1x1/delapouite/orc-head.html) | Delapouite |
| Ember Shaman | [fire-bowl](https://game-icons.net/1x1/lorc/fire-bowl.html) | Lorc |
| Goblin Stalker | [hooded-assassin](https://game-icons.net/1x1/darkzaitzev/hooded-assassin.html) | DarkZaitzev |
| Blood Captain | [crossed-axes](https://game-icons.net/1x1/lorc/crossed-axes.html) | Lorc |
| Bone Catapult | [catapult](https://game-icons.net/1x1/heavenly-dog/catapult.html) | HeavenlyDog |
| Orc Warlord | [horned-helm](https://game-icons.net/1x1/lorc/horned-helm.html) | Lorc |
| Last Berserker | [barbarian](https://game-icons.net/1x1/delapouite/barbarian.html) | Delapouite |
| Burning Arrow | [flaming-arrow](https://game-icons.net/1x1/lorc/flaming-arrow.html) | Lorc |
| War Horn | [hunting-horn](https://game-icons.net/1x1/lorc/hunting-horn.html) | Lorc |
| Raven Scouts | [raven](https://game-icons.net/1x1/lorc/raven.html) | Lorc |
| Jagged Blade | [croc-sword](https://game-icons.net/1x1/lorc/croc-sword.html) | Lorc |
| Dragonfire | [spiked-dragon-head](https://game-icons.net/1x1/delapouite/spiked-dragon-head.html) | Delapouite |
| Blood Frenzy | [enrage](https://game-icons.net/1x1/delapouite/enrage.html) | Delapouite |
| Gatekeeper | [dwarf-face](https://game-icons.net/1x1/delapouite/dwarf-face.html) | Delapouite |
| Axe Veteran | [battle-axe](https://game-icons.net/1x1/lorc/battle-axe.html) | Lorc |
| Rune Obelisk | [obelisk](https://game-icons.net/1x1/delapouite/obelisk.html) | Delapouite |
| Forge Healer | [anvil-impact](https://game-icons.net/1x1/lorc/anvil-impact.html) | Lorc |
| Oath Shield | [bordered-shield](https://game-icons.net/1x1/lorc/bordered-shield.html) | Lorc |
| Watchtower | [watchtower](https://game-icons.net/1x1/delapouite/watchtower.html) | Delapouite |
| Tunnel Fighter | [mining](https://game-icons.net/1x1/lorc/mining.html) | Lorc |
| Elder Thane | [throne-king](https://game-icons.net/1x1/delapouite/throne-king.html) | Delapouite |
| Stone Golem | [rock-golem](https://game-icons.net/1x1/delapouite/rock-golem.html) | Delapouite |
| Rockfall | [falling-rocks](https://game-icons.net/1x1/delapouite/falling-rocks.html) | Delapouite |
| Shield Wall | [vibrating-shield](https://game-icons.net/1x1/delapouite/vibrating-shield.html) | Delapouite |
| Ancestral Tome | [spell-book](https://game-icons.net/1x1/delapouite/spell-book.html) | Delapouite |
| Rune Armor | [breastplate](https://game-icons.net/1x1/lorc/breastplate.html) | Lorc |
| Cave-In | [earth-crack](https://game-icons.net/1x1/lorc/earth-crack.html) | Lorc |
| The Goblin Camp | [goblin-camp](https://game-icons.net/1x1/delapouite/goblin-camp.html) | Delapouite |
| The Mountain Gate | [dungeon-gate](https://game-icons.net/1x1/delapouite/dungeon-gate.html) | Delapouite |
| The Wizard's Study | [wizard-face](https://game-icons.net/1x1/delapouite/wizard-face.html) | Delapouite |
| The Silver Well | [well](https://game-icons.net/1x1/delapouite/well.html) | Delapouite |
| The Fighting Pit | [sword-clash](https://game-icons.net/1x1/lorc/sword-clash.html) | Lorc |
| The Old Graveyard | [graveyard](https://game-icons.net/1x1/delapouite/graveyard.html) | Delapouite |
| The Thieves' Den | [cloak-dagger](https://game-icons.net/1x1/lorc/cloak-dagger.html) | Lorc |
| The Sacred Grove | [holy-oak](https://game-icons.net/1x1/cathelineau/holy-oak.html) | Cathelineau |
