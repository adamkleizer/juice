---
id: "22us8daqj2zg"
title: "Pop: Quest"
author: "thunder9861"
source: "https://thunder9861.itch.io/juice-oracle"
ai: "none"
---

```lonelog
tbl: Pop: Quest (gen)
  Trait: Pop: Person Trait
  Person: Pop: Person
  Motive: Pop: Person Motive
  Objective: Pop: Quest Objective
  Description: Pop: Quest Description
  Focus: Pop: Quest Focus
  Dungeon: Pop: Dungeon Type
  Adjective: Pop: Location Adjective
  Noun: Pop: Location Noun
  Complication: Pop: Quest Complication
  => A {Trait} {Person}, concerned about {Motive}, asks you to {Objective} the {Description} {Focus} in the {Dungeon} of {Adjective} {Noun}, {Complication}.
```

```lonelog
tbl: Pop: Side Quest (gen)
  Objective: Pop: Quest Objective
  Description: Pop: Quest Description
  Focus: Pop: Quest Focus
  => {Objective} the {Description} {Focus}.
```

```lonelog
tbl: Pop: Quest with Complication (gen)
  Objective: Pop: Quest Objective
  Description: Pop: Quest Description
  Focus: Pop: Quest Focus
  Complication: Pop: Quest Complication
  => {Objective} the {Description} {Focus}, {Complication}.
```

```lonelog
tbl: Pop: Quest Objective (gen-axis)
  1: Attain power from
  2: Destroy
  3: Escape from
  4: Escort someone to
  5: Infiltrate
  6: Investigate
  7: Negotiate with
  8: Protect
  9: Rescue someone from
  10: Steal something from
```

```lonelog
tbl: Pop: Quest Description (gen-axis)
  1: Abandoned
  2: Artificial
  3: Astral
  4: Connected
  5: Decayed
  6: Defended
  7: Elemental
  8: Hidden
  9: Strange
  10: Toxic
```

```lonelog
tbl: Pop: Quest Focus (gen-axis)
  1: Anomaly
  2: Faction
  3: Information
  4: Monster
  5: Seal
  6: NPC
  7: Object / Treasure
  8: Remains
  9: Plant
  10: Villain
```

```lonelog
tbl: Pop: Quest Complication (gen-axis)
  1: before time expires
  2: before the ritual completes
  3: before they escape
  4: while outmatched
  5: while being hunted
  6: against a rival faction
  7: amid betrayal
  8: though nothing is as it seems
  9: under false pretenses
  10: while enemies converge
```

## How to roll

- `tbl: Pop: Quest =?`: a quest giver, a quest and a destination (10 dice)
- `tbl: Pop: Side Quest =?`: a simple side quest (3 dice)
- `tbl: Pop: Quest with Complication =?`: a quest with a complication (4 dice)

## Quest

With the main building blocks covered, its time to create a quest and set off on the adventure.

I like this table, because it can be used 3 ways:

- 3d10 for a simple side quest
- 4d10 for an added complication
- 10d10 for a full quest giver and destination

The Person and Location tables are split off and useful on their own as well.

```lonelog
tbl: Pop: Side Quest
  Objective: 1d10[9] -> Rescue someone from
  Description: 1d10[1] -> Abandoned
  Focus: 1d10[10] -> Villain
=> Rescue someone from the Abandoned Villain.
```

```lonelog
tbl: Pop: Quest with Complication
  Objective: 1d10[7] -> Negotiate with
  Description: 1d10[5] -> Decayed
  Focus: 1d10[1] -> Anomaly
  Complication: 1d10[8] -> though nothing is as it seems
=> Negotiate with the Decayed Anomaly, though nothing is as it seems.
```

```lonelog
tbl: Pop: Quest
  Trait: 1d10[10] -> Wounded
  Person: 1d10[7] -> Priest
  Motive: 1d10[2] -> Experience
  Objective: 1d10[3] -> Escape from
  Description: 1d10[1] -> Abandoned
  Focus: 1d10[9] -> Plant
  Dungeon: 1d10[3] -> Crypt
  Adjective: 1d10[6] -> Forgotten
  Noun: 1d10[4] -> Fury
  Complication: 1d10[3] -> before they escape
=> A Wounded Priest, concerned about Experience, asks you to Escape from the Abandoned Plant in the Crypt of Forgotten Fury, before they escape.
```

Normally I like to start my quests in a settlement, however things like this make me feel like the start of the quest is that the Priest and I are already deep in the dungeon and need to get out. Nothing wrong with the quest changing your assumptions.
