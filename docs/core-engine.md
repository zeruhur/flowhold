---
title: "Flowhold Core Engine"
subtitle: "An Open Expandable Card Game Engine"
author: "Roberto Bisceglie"
version: "0.2, draft"
lang: en
license: "CC BY-SA 4.0"
cover-logo: assets/logo.svg
format:
  html:
    title-block-banner: "#F5B32B"
    title-block-banner-color: "#0E2A30"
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

*Released under Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0). You are free to share and adapt this material for any purpose, provided you credit the original authors and release derivatives under the same license.*

## 1. Design Principles

Flowhold is a modular, expandable card game engine for two players, designed for community development and print-and-play accessibility. It has three layers:

- **Core Engine** (this document). The universal, genre-neutral rules. It is a complete game system and governs every interaction in multi-module games.
- **Module Spec** (separate document). The design contract a community expansion must fulfill. Modules add themes, card types, keywords, and optional rules within the bounds set here.
- **Releases.** Community-created card sets designed against a declared Module Spec.

### Governing principles

- The Core Engine does not dictate genre, tone, or setting.
- Every mechanic in the Core Engine appears at least once in Set 0, the universal set.
- Module content is additive. A Module overrides a Core rule only through a formal Core amendment or where this document explicitly allows it.
- Any two sets that comply with the Core Engine and their Module Specs can be combined in play.
- All official templates are released in open formats. Every card set includes an ink-light version (black and white, minimal fill areas) for home printing.

## 2. Glossary

### 2.1 State terms

**Ready.** The default, upright state of a Persistent. A Ready Persistent may attack, defend, and activate abilities with a Commit cost.

**Committed.** The state of a Persistent that has been used, shown by rotating the card 90 degrees. A Committed Persistent cannot attack, defend, or activate abilities with a Commit cost. It becomes Ready during its controller's next Upkeep.

**Active player.** The player whose turn it is.

### 2.2 Ability keywords

**Anchor.** This card cannot be chosen as the target of an opponent's card effect or ability. Anchor does not prevent Conflict damage.

**Brace [N].** Prevent the first N damage assigned to this card in each Conflict. If a card has more than one Brace, only the highest N applies.

**Echo.** When this card is put into the Discard from anywhere, you may resolve the effect printed in its Echo line. Echo does not trigger if the card goes to the Void.

**Guard.** If you assign any defenders, all your Ready Guard Persistents must be among them.

**Linked [Type or Trait].** This Modifier may only be attached to a Persistent with the stated Type or Trait. Example: Linked [Soldier].

**Surge [N].** When this card or ability resolves, if your Stronghold's Integrity is N or lower, also resolve the effect in its Surge line.

**Swift.** This card may be played as a reaction in any Reaction Window. You pay its Cost normally.

**Volatile.** If this card would be put into the Discard for any reason, put it into the Void instead.

## 3. Zones

Each player has their own Field, Hand, Archive, Discard, and Stronghold Zone. The Void is shared.

**Field.** Holds Persistents in play and the Modifiers attached to them.

**Hand.** Hidden from the opponent.

**Archive.** The draw deck, face-down. For each card you must draw but cannot because your Archive is empty, your Stronghold loses 1 Integrity.

**Discard.** A face-up pile, visible to all. It receives Persistents that leave play, resolved Events, and pitched cards.

**Stronghold Zone.** Holds the player's Stronghold.

**Void.** Holds cards removed from the game, face-up. Its cards interact with nothing unless an effect names the Void.

Each Module may add one zone of its own. In games where that Module is not Primary, the zone does not exist.

## 4. Card Types

**Persistent.** Played to the Field, Ready. It stays until something removes it. It has Strength and Resilience.

**Event.** Resolves when played, then goes to the Discard.

**Modifier.** Attached to a card in play, chosen when the Modifier is played. It goes to the Discard when its host leaves play.

**Module Type.** Each Module may define one additional card type of its own. In Core-only games this type is not used. See Section 13.

Modules may define subtypes freely. A further base type requires a Core amendment.

## 5. Card Anatomy

| Field | Required for | Notes |
|---|---|---|
| Name | All cards | Unique within a set |
| Cost | All cards | Flow required to play the card |
| Flow Value | All cards | Flow provided when the card is pitched |
| Type | All cards | Base type and any subtype |
| Traits | All cards | Comma-separated; may be empty |
| Rules Text | All cards | May be blank |
| Strength | Persistents | Damage dealt in a Conflict |
| Resilience | Persistents | Damage needed to remove the card |
| Set Code | All cards | [Module ID]-[Set Number]-[Card Number] |
| Designer Credit | All cards | Mandatory on community sets |
| License Block | All cards | CC BY-SA 4.0 or a compatible open license |

**Flow Value limit.** A Persistent's Flow Value cannot exceed half its Cost, rounded up. Events and Modifiers may have a Flow Value up to 2 regardless of Cost, or up to half their Cost, rounded up, if that is higher.

**Set Code.** Core cards use CORE as their Module ID. Example: CORE-0-001 is card 1 of Set 0.

## 6. Resource System

### Flow

Flow pays card Costs and ability costs. At the start of your Upkeep you lose any Flow you still have, then gain Flow equal to the current **Base Flow**.

Your Flow therefore lasts through your turn and your opponent's next turn. Spend it now to develop, or keep some to act and react while your opponent is active.

Base Flow starts at 3 and cannot exceed 7.

### Escalation Track

The Escalation Track is a shared card with four notches. Each Stronghold has three thresholds: **15, 10, and 5 Integrity**. The first time a Stronghold's Integrity drops to or below one of its thresholds, mark one notch. Each notch raises Base Flow by 1 for both players.

- Each Stronghold's thresholds count separately, so both Strongholds crossing 15 marks two notches.
- One hit that crosses two thresholds marks two notches.
- After the fourth notch, further crossings have no effect. Notches are never unmarked.
- The new Base Flow applies from each player's next Upkeep.

### Pitching

When you pay a Flow cost, you may discard any number of other cards from your Hand. Each pitched card contributes its Flow Value to that payment. Flow from pitching that exceeds the cost is lost.

## 7. Setup and Turn Structure

### Setup

1. Each player places their Stronghold in the Stronghold Zone and sets its Integrity counter.
2. Each player shuffles their deck to form their Archive and draws **5 cards**.
3. Each player may once shuffle their whole Hand back into the Archive and draw 5 new cards.
4. Choose the first player at random. The second player draws **two additional cards** during their first Upkeep.

Players then alternate turns. Each turn has three phases.

### Upkeep

The active player, in order:

1. Readies all their Committed Persistents.
2. Loses unspent Flow and gains Base Flow.
3. Draws two cards.
4. Resolves start-of-turn effects in the order they choose.

### Action Window

Starting with the active player, players alternate taking one action each:

- **Play a card.** Pay its Cost, then resolve it.
- **Activate an ability.** Pay its cost, then resolve it.
- **Declare a Conflict.** Active player only. See Section 8.
- **Pass.** Passing does not prevent you from acting later in the same window.

When both players pass consecutively, the Action Window ends.

### End Phase

1. End-of-turn effects resolve in the order the active player chooses.
2. If the active player has more than 7 cards in Hand, they discard down to 7.

## 8. Conflict

### 1. Declare attackers

Choose one or more Ready Persistents you control and Commit them. **A Persistent cannot attack during the turn it entered play.** The target is always the opponent's Stronghold.

A Reaction Window opens. If no attackers remain when it closes, the Conflict ends.

### 2. Assign defenders

The defending player assigns any number of their Ready Persistents as defenders, or none. A Persistent may defend on the turn it entered play. Defending does not Commit a Persistent, so it may defend in several Conflicts in the same turn.

### 3. Compare Strength

Add up the total Strength of each side.

- **No defenders:** the Stronghold loses Integrity equal to the attackers' total. The Conflict ends.
- **With defenders:** if the attackers' total is higher, the Stronghold loses Integrity equal to the difference.

### 4. Deal damage

If there are defenders, both sides deal damage at the same time, whoever has the higher total. The attacking player divides damage equal to the attackers' total among the defenders as they choose. The defending player divides damage equal to the defenders' total among the attackers as they choose.

After all damage is dealt, check Resilience and the Escalation Track.

### Damage

Damage on a Persistent accumulates and does not go away at the end of the turn. When a Persistent's damage equals or exceeds its Resilience, put it into the Discard immediately.

### Example

Ada attacks with a 3/3 and a 4/4. Bruno defends with a 2/5. The totals are 7 and 2, so Bruno's Stronghold loses 5 Integrity. Ada deals 7 damage to the 2/5, which is discarded. Bruno divides 2 damage and puts both on the 3/3. It survives with 2 damage, one short of its Resilience.

## 9. Reaction Windows

A Reaction Window opens after a player plays a card, activates an ability, or declares a Conflict, and before that action resolves.

- A reaction is a Swift card or an ability marked **Reaction**. Its cost is paid normally.
- The opponent of the acting player may react first. Players then alternate, reacting or declining, until both decline consecutively.
- You cannot react directly to your own action. Once your opponent has reacted, you may respond.
- Reactions do not open further windows. They are added to the current one.
- When the window closes, reactions resolve from last to first. The original action then resolves.

A Module may add a second Reaction Window to Conflicts, between assigning defenders and comparing Strength.

## 10. Strongholds

A Stronghold is not part of the deck. It cannot be Committed, moved, or targeted unless an effect names Strongholds.

It carries a Name, starting Integrity, one or two abilities, a Set Code, and a license block. It has no Cost or Flow Value.

**Starting Integrity.** 20 with one Standard ability. 17 with two abilities or with any Strong ability.

### 10.1 Core ability templates

| Template | When | Cost | Effect |
|---|---|---|---|
| Insight | Once per turn, as an action | Commit a Ready Persistent you control | Draw one card |
| Flow Surge | Once per turn, as an action | Commit a Ready Persistent you control | Gain 2 Flow |
| Fortify | Reaction, once per Conflict, when a Conflict is declared against you | Discard one card | Reduce damage to your Stronghold in this Conflict by 2 |
| Rally | Once per turn, as an action | 3 Flow | Ready one Committed Persistent you control |
| Recall | Once per turn, as an action | 4 Flow | Return one card from your Discard to your Hand |
| Press | Once per Conflict, as you declare attackers | Commit a Ready Persistent that is not attacking | Your attackers' total Strength gets +2 in this Conflict |
| Disrupt | Once per turn, as an action during the opponent's turn | 3 Flow | The opponent discards one card of their choice |
| Mend | Once per turn, as an action | 1 Flow | Remove 1 damage from one Persistent you control |

### 10.2 Power bands

One **unit** is one card, or up to 2 points of Flow, Strength, or damage.

- **Standard.** Affects one unit, has a cost, and can be used at most once per turn or once per Conflict. All Core templates are Standard.
- **Strong.** Affects two units, or has no cost.

Modules may create new templates in either band. Anything beyond Strong requires a Core amendment.

## 11. Win Conditions

When a Stronghold reaches 0 Integrity, its owner loses and the game ends immediately. If both reach 0 at the same time, the game is a draw.

In a multi-module game, the Primary Module may supplement or replace this condition.

## 12. Deckbuilding

- A deck has 40 to 60 cards. The Stronghold is not counted.
- A deck has at most 3 copies of a card, identified by name.
- Core cards may be included in any deck.
- Factions and other restrictions belong to Modules.

## 13. Cross-Module Rules

Before the game, both players agree on one **Primary Module**, which governs win conditions, Module zones, and timing additions. In a Core-only game, the Core Engine is the Primary Module. Each player may also use cards from any **Secondary Modules**.

- Up to one quarter of a deck, rounded down, may come from Secondary Modules combined.
- A Module's own deckbuilding restrictions apply only to that Module's cards.
- Core properties and Core keywords work in every game.
- A Secondary Module's keywords are inactive unless the Primary Module also defines them.
- A Secondary Module's special card type is treated as a Persistent, unless its Module Spec names a different fallback type.

## Appendix A: Escalation Track

| Notches marked | Base Flow |
|---|---|
| 0 | 3 |
| 1 | 4 |
| 2 | 5 |
| 3 | 6 |
| 4 | 7 (maximum) |

Mark one notch the first time each Stronghold drops to or below 15, 10, and 5.

## Appendix B: Turn Summary

**Upkeep.** Ready your Persistents. Lose old Flow, gain Base Flow. Draw 2. Resolve start-of-turn effects.

**Action Window.** Alternate: play a card, activate an ability, declare a Conflict (active player only), or pass. Two consecutive passes end the window.

**End Phase.** Resolve end-of-turn effects. Discard down to 7.

**Conflict.** Declare and Commit attackers. Reactions. Assign defenders. The difference hits the Stronghold. Both sides divide their damage.

## Appendix C: Keywords

| Keyword | Summary |
|---|---|
| Anchor | Cannot be targeted by the opponent's effects |
| Brace [N] | Prevent the first N damage in each Conflict |
| Echo | Extra effect when put into the Discard |
| Guard | Must defend if you assign any defenders |
| Linked [X] | Attaches only to a Persistent with Type or Trait X |
| Surge [N] | Extra effect if your Integrity is N or lower |
| Swift | Can be played as a reaction |
| Volatile | Goes to the Void instead of the Discard |

## Appendix D: Changes from v0.1

- **Name:** the working title Universal LCG System is now Flowhold. The type of game is an expandable card game (ECG).
- **Attacks:** a Persistent cannot attack on the turn it entered play.
- **Conflict:** both sides deal damage, and each player divides it. In v0.1 only the losing side took damage, in full on every card.
- **Flow:** it lasts until your next Upkeep, not until the End Phase.
- **Setup:** defined opening Hand (5) and a single redraw. The second player draws two extra cards, not one.
- **Escalation:** each Stronghold's thresholds count separately. The appendix table now agrees with the rule.
- **Empty Archive:** your Stronghold loses 1 Integrity for each card you cannot draw. In v0.1 there was no penalty, and some games never ended.
- **Reactions:** limited to Swift cards and Reaction abilities, with a defined order. The optional second window is now a Module matter.
- **Strongholds:** Surge of Flow is now Flow Surge, to avoid confusion with the Surge keyword. Flow Surge and Mend have costs. Insight and Rally are limited to once per turn. Power bands have a defined unit.
- **Clarified:** surplus Flow from pitching, Guard, Brace, the Stronghold Zone, and section references.

