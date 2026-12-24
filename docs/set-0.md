---
title: "Flowhold Set 0"
subtitle: "The Universal Set"
author: "Roberto Bisceglie"
version: "0.1, for Core Engine v0.2"
lang: en
license: "CC BY-SA 4.0"
cover-logo: assets/logo.svg
format:
  html: {}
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

Set 0 is the universal set: everything two players need, with no setting. Flavors such as [Horde and Hold](horde-and-hold.md) give the same cards new names, art, and mood.

The set has a fast 40-card deck, a slow 40-card deck, and eight Strongholds. With the Escalation Track and a turn summary card, the set is exactly 90 cards: ten sheets of nine.

## Vanguard

**Stronghold:** The Open Road (Press). A fast deck. Play cheap Persistents, attack early, and spend your Flow every turn. Falling behind on Integrity switches on your Surge effects.

| Code | Qty | Name | Type | Cost | Flow | S/R | Traits | Rules |
|-----------------|-----|--------------|------------|------|------|------|-----------|-----------------------|
| CORE-0-001 | 3 | Eager Runner | Persistent | 1 | 1 | 2/1 | Runner |  |
| CORE-0-002 | 3 | Line Breaker | Persistent | 2 | 1 | 3/2 | Soldier |  |
| CORE-0-003 | 3 | Torchbearer | Persistent | 2 | 1 | 2/2 | Soldier | Echo: Deal 1 damage to a Persistent. |
| CORE-0-004 | 3 | Pathfinder | Persistent | 3 | 1 | 3/3 | Runner | Anchor. |
| CORE-0-005 | 3 | Siege Captain | Persistent | 3 | 1 | 3/3 | Soldier | Surge [10]: Draw one card. |
| CORE-0-006 | 3 | Battering Ram | Persistent | 4 | 2 | 5/3 | Structure |  |
| CORE-0-007 | 3 | Banner Champion | Persistent | 5 | 1 | 5/5 | Soldier | Brace [1]. |
| CORE-0-008 | 2 | Last Charge | Persistent | 6 | 1 | 7/5 | Soldier | Volatile. |
| CORE-0-009 | 3 | Quick Strike | Event | 1 | 2 |  | Tactic | Swift. Deal 2 damage to a Persistent. |
| CORE-0-010 | 3 | Battle Cry | Event | 1 | 2 |  | Tactic | Swift. Play only during a Conflict. Your side's total Strength gets +3 in this Conflict. |
| CORE-0-011 | 3 | Field Report | Event | 2 | 1 |  | Order | Draw two cards. |
| CORE-0-012 | 3 | Sharpened Edge | Modifier | 1 | 1 |  | Gear | Linked [Soldier]. Attached Persistent gets +2 Strength. |
| CORE-0-013 | 2 | Breach | Event | 2 | 2 |  | Tactic | Deal 2 damage to the opponent's Stronghold. Surge [10]: Deal 2 more. |
| CORE-0-014 | 3 | Second Wind | Event | 1 | 1 |  | Order | Ready one Committed Persistent you control. |

## Bastion

**Stronghold:** The Long Wall (Fortify). A slow deck. Block with Guards, keep some Flow for reactions during the opponent's turn, and win with large Persistents. Night Watch can enter play in the middle of a Conflict and defend at once.

| Code | Qty | Name | Type | Cost | Flow | S/R | Traits | Rules |
|-----------------|-----|--------------|------------|------|------|------|-----------|-----------------------|
| CORE-0-015 | 3 | Gate Warden | Persistent | 1 | 1 | 1/3 | Keeper | Guard. |
| CORE-0-016 | 3 | Watchman | Persistent | 2 | 1 | 2/3 | Keeper |  |
| CORE-0-017 | 3 | Signal Tower | Persistent | 2 | 1 | 0/4 | Structure | Reaction, Commit this card: The attackers' total Strength gets -2 in this Conflict. |
| CORE-0-018 | 3 | Mason | Persistent | 3 | 2 | 2/4 | Keeper | 1 Flow, Commit this card: Remove up to 2 damage from a Persistent you control. |
| CORE-0-019 | 3 | Shield Bearer | Persistent | 3 | 2 | 2/4 | Keeper | Guard. Brace [1]. |
| CORE-0-020 | 3 | Stone Tower | Persistent | 4 | 2 | 3/6 | Structure | Guard. |
| CORE-0-021 | 3 | Night Watch | Persistent | 4 | 1 | 3/4 | Keeper | Swift. |
| CORE-0-022 | 3 | Old Guardian | Persistent | 5 | 1 | 4/6 | Keeper | Anchor. Brace [1]. |
| CORE-0-023 | 2 | Colossus | Persistent | 6 | 1 | 6/8 | Structure |  |
| CORE-0-024 | 3 | Falling Stones | Event | 2 | 2 |  | Tactic | Swift. Deal 3 damage to a Persistent. |
| CORE-0-025 | 3 | Hold the Line | Event | 1 | 2 |  | Tactic | Swift. Play only during a Conflict. Your side's total Strength gets +3 in this Conflict. |
| CORE-0-026 | 3 | Old Records | Event | 2 | 0 |  | Order | Draw one card. Echo: Draw one card. |
| CORE-0-027 | 3 | Reinforced Plate | Modifier | 1 | 1 |  | Gear | Linked [Keeper]. Attached Persistent gets +3 Resilience. |
| CORE-0-028 | 2 | Collapse | Event | 4 | 2 |  | Tactic | Volatile. Deal 5 damage to a Persistent. |

## Strongholds

Each has 20 Integrity and one ability from Core Engine Section 10.1.

| Code | Name | Ability |
|---|---|---|
| CORE-0-101 | The Open Road | Press |
| CORE-0-102 | The Long Wall | Fortify |
| CORE-0-103 | The Quiet Library | Insight |
| CORE-0-104 | The Deep Spring | Flow Surge |
| CORE-0-105 | The Drill Yard | Rally |
| CORE-0-106 | The Lost Archive | Recall |
| CORE-0-107 | The Listening Post | Disrupt |
| CORE-0-108 | The Healing House | Mend |

## Test notes

Results of 4000 simulated games, Vanguard against Bastion:

- Vanguard wins 47%, Bastion 53%.
- The first player wins 49%.
- The median game lasts 16 turns, counting both players. One game in ten lasts 27 turns or more.

Limits of the test:

- The bots are simple and look only one action ahead.
- The bot uses Fortify after seeing the defenders, later than the rule allows. This slightly favors Bastion.
- Only Press and Fortify were simulated. The other six Strongholds are untested.
- Bastion against Bastion is slow: a median of 34 turns in a smaller test of 1000 games, run before two small cost changes to Vanguard cards.

Questions for human playtests:

1. Do you ever choose to keep Flow for the opponent's turn? Does it feel worthwhile?
2. Is dividing damage quick and clear at the table?
3. Do Quick Strike, Second Wind, and Hold the Line earn their place? The bots play them least.
