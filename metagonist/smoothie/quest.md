---
id: "v3kp6sqty4um"
title: "Smoothie: Quest"
author: "thunder9861"
source: "https://thunder9861.itch.io/juice-oracle"
ai: "none"
---

```lonelog
tbl: Smoothie: Quest Start (gen)
  Description: Smoothie: Start Description
  Settlement: Smoothie: Start Settlement
  Location: Smoothie: Start Location
  Feature: Smoothie: Start Feature
  Event: Smoothie: Start Event
  Time: Smoothie: Start Time
  Emotion: Smoothie: Start Emotion
  => You start your adventure in a {Description} {Settlement} {Location} {Feature}. {Event} {Time}, causing {Emotion}.
```

```lonelog
tbl: Smoothie: Quest (gen)
  Trait: Smoothie: Quest Trait
  Person: Smoothie: Quest Person
  Motive: Smoothie: Quest Motive
  Objective: Smoothie: Quest Objective
  Description: Smoothie: Quest Description
  Focus: Smoothie: Quest Focus
  Dungeon: Smoothie: Quest Dungeon
  Adjective: Smoothie: Quest Adjective
  Noun: Smoothie: Quest Noun
  Complication: Smoothie: Quest Complication
  => A {Trait} {Person}, concerned about {Motive}, asks you to {Objective} the {Description} {Focus} in the {Dungeon} of {Adjective} {Noun}, {Complication}.
```

```lonelog
tbl: Smoothie: Start Description (gen-axis)
  1: Deserted
  2: Exotic
  3: Fortified
  4: Remote
  5: Rustic
  6: Well Known
```

```lonelog
tbl: Smoothie: Start Settlement (gen-axis)
  1: Campsite
  2: Ruin
  3: Outpost
  4: Village
  5: Small Town
  6: Large City
```

```lonelog
tbl: Smoothie: Start Location (gen-axis)
  1: atop
  2: near
  3: on the side of
  4: overlooking
  5: surrounding
  6: under
```

```lonelog
tbl: Smoothie: Start Feature (gen-axis)
  1: a deep pit
  2: a great tree
  3: a monument
  4: a tower
  5: a waterfall
  6: the wall
```

```lonelog
tbl: Smoothie: Start Event (gen-axis)
  1: A battle
  2: A celebration
  3: A death
  4: A journey
  5: A sickness
  6: A theft
```

```lonelog
tbl: Smoothie: Start Time (gen-axis)
  1: happened a long time ago
  2: is anticipated
  3: is happening tomorrow
  4: occurred today
  5: recently ended
  6: recently started
```

```lonelog
tbl: Smoothie: Start Emotion (gen-axis)
  1: Anger
  2: Fear
  3: Hope
  4: Joy
  5: Nostalgia
  6: Panic
```

```lonelog
tbl: Smoothie: Quest Trait (gen-axis)
  1: Deceiving
  2: Guarding
  3: Guiding
  4: Hunting
  5: Lost
  6: Spying
  7: Tasked
  8: Trading
  9: Trapped
  10: Wounded
```

```lonelog
tbl: Smoothie: Quest Person (gen-axis)
  1: Criminal
  2: Entertainer
  3: Expert
  4: Mage
  5: Mercenary
  6: Noble
  7: Priest
  8: Ranger
  9: Soldier
  10: Transporter
```

```lonelog
tbl: Smoothie: Quest Motive (gen-axis)
  1: Equipment
  2: Experience
  3: Family
  4: Flaws
  5: History
  6: Quest
  7: Reputation
  8: Superiors
  9: Treasure
  10: Wealth
```

```lonelog
tbl: Smoothie: Quest Objective (gen-axis)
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
tbl: Smoothie: Quest Description (gen-axis)
  1: Abandoned
  2: Astral
  3: Decayed
  4: Defended
  5: Hidden
  6: Elemental
  7: Connected
  8: Strange
  9: Toxic
  10: Artificial
```

```lonelog
tbl: Smoothie: Quest Focus (gen-axis)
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
tbl: Smoothie: Quest Dungeon (gen-axis)
  1: Catacombs
  2: Cavern
  3: Crypt
  4: Fortress
  5: Hideout
  6: Lair
  7: Mine
  8: Depths
  9: Sanctuary
  10: Temple
```

```lonelog
tbl: Smoothie: Quest Adjective (gen-axis)
  1: Bloodstained
  2: Chaotic
  3: Endless
  4: Fallen
  5: Forbidden
  6: Forgotten
  7: Shattered
  8: Shrouded
  9: Silent
  10: Unknown
```

```lonelog
tbl: Smoothie: Quest Noun (gen-axis)
  1: Blades
  2: Blight
  3: Darkness
  4: Fury
  5: Lies
  6: Madness
  7: Mist
  8: Prophecy
  9: Runes
  10: Terror
```

```lonelog
tbl: Smoothie: Quest Complication (gen-axis)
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

- `tbl: Smoothie: Quest Start =?`: where your adventure starts
- `tbl: Smoothie: Quest =?`: a quest giver, a quest and a destination

## Quest

This gives you your starting spot and uses the same quest pattern as Pop.

```lonelog
tbl: Smoothie: Quest Start
  Description: 1d6[3] -> Fortified
  Settlement: 1d6[5] -> Small Town
  Location: 1d6[2] -> near
  Feature: 1d6[2] -> a great tree
  Event: 1d6[4] -> A journey
  Time: 1d6[4] -> occurred today
  Emotion: 1d6[3] -> Hope
=> You start your adventure in a Fortified Small Town near a great tree. A journey occurred today, causing Hope.
```

```lonelog
tbl: Smoothie: Quest
  Trait: 1d10[5] -> Lost
  Person: 1d10[4] -> Mage
  Motive: 1d10[9] -> Treasure
  Objective: 1d10[3] -> Escape from
  Description: 1d10[9] -> Toxic
  Focus: 1d10[8] -> Remains
  Dungeon: 1d10[3] -> Crypt
  Adjective: 1d10[8] -> Shrouded
  Noun: 1d10[4] -> Fury
  Complication: 1d10[9] -> under false pretenses
=> A Lost Mage, concerned about Treasure, asks you to Escape from the Toxic Remains in the Crypt of Shrouded Fury, under false pretenses.
```
