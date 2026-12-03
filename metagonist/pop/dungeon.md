---
id: "3kirq6rdwdxn"
title: "Pop: Dungeon"
author: "thunder9861"
source: "https://thunder9861.itch.io/juice-oracle"
ai: "none"
---

**Early**: Roll **NA** & **Encounter** @ Disadv. | **Late**: Roll **NA** & **Encounter** @ Adv. Doubles on **NA**: **Early** ➜ **Late** | Doubles on **Encounter**: **Random Event**

```lonelog
tbl: Pop: Dungeon Early (gen)
  Next Area: Pop: Next Area 2d10kl1
  Encounter: Pop: Dungeon Encounter 2d10kl1
  => {Next Area}. Encounter: {Encounter}.
```

```lonelog
tbl: Pop: Dungeon Late (gen)
  Next Area: Pop: Next Area 2d10kh1
  Encounter: Pop: Dungeon Encounter 2d10kh1
  => {Next Area}. Encounter: {Encounter}.
```

```lonelog
tbl: Pop: Next Area (1d10)
  1: Passage: {Pop: Dungeon Passage}
  2: Small Chamber w/ 3 Exits
  3: Large Chamber w/ 3 Exits
  4: Small Chamber w/ 2 Exits
  5: Circular Chamber w/ 2 Exits
  6: Locked Door
  7: Small Chamber w/ 1 Exit
  8: Secret Exit / Stairs
  9: Connection to Previous Area
  10: Passage: {Pop: Dungeon Passage}
```

```lonelog
tbl: Pop: Dungeon Encounter (1d10)
  1: Natural Hazard
  2: Safety
  3: Immersion (roll Pop: Immersion)
  4: Monster
  5: Key
  6: Trap
  7: Challenge (roll Pop: Challenge)
  8: Feature: {Pop: Dungeon Feature}
  9: Treasure: {Pop: Treasure}
  10: Objective / Clue
```

```lonelog
tbl: Pop: Dungeon Passage (gen-axis)
  1: 4-way Intersection
  2: T Intersection
  3: Side Passage
  4: Right Angle Turn
  5: Side Alcove
  6: Long / Winding
  7: Narrow
  8: Sloped
  9: Small Crawlspace
  10: Bridge
```

```lonelog
tbl: Pop: Dungeon Feature (gen-axis)
  1: Armory
  2: Fountain
  3: Glyphs
  4: Known
  5: Library
  6: Mural
  7: Prison
  8: Shrine
  9: Throne
  10: Vault
```

## How to roll

- `tbl: Pop: Dungeon Early =?`: the next area, until the next area rolls doubles
- `tbl: Pop: Dungeon Late =?`: the next area, after the next area rolled doubles
- `tbl: Pop: Next Area =?`: the next area (add `2d10kl1` early, `2d10kh1` late)
- `tbl: Pop: Dungeon Encounter =?`: an encounter (add `2d10kl1` early, `2d10kh1` late)

## Dungeon Exploration

Dungeon Exploration does the same "Disadvantage -> Doubles -> Advantage" pattern, but applied to both the Next Area and Encounter.

For this reason, I named them "Early" and "Late". In "Early", you roll Disadvantage on both columns. Doubles on the Next Area will transition from Early to Late, and from that point on you roll Advantage on both columns. Doubles on Encounter should be treated as a Random Event.

This has the effect of creating a sprawling dungeon with lots of exploration opportunities early on, but as you get deeper things get more dangerous, until you find the objective. At that point, the "Next Area" tends to be creating connections and exits so you can get back out easily.

> There is only one objective, if you don't roll it then the last reachable area is the objective. If you roll a second objective, treat it as a Key. Keys are like Zelda-style keys in that they are one use only, but can open any locked door.
