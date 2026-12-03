---
id: "2zzygjsnn7s1"
title: "Smoothie: Situation"
author: "thunder9861"
source: "https://thunder9861.itch.io/juice-oracle"
ai: "none"
---

```lonelog
tbl: Smoothie: Situation (gen)
  Atmosphere: Smoothie: Atmosphere
  Location: Smoothie: Situation Location
  Action: Smoothie: Situation Action
  Subject: Smoothie: Situation Subject
  Situation: Smoothie: Situation Prompt
  => {Atmosphere} {Location}, {Action} {Subject} {Situation}
```

```lonelog
tbl: Smoothie: Atmosphere (gen-axis)
  1: A colorful glow pulses
  2: A faint movement catches your eye
  3: A sticky film covers everything
  4: Blood drips
  5: Cold moisture beads on stone
  6: Creatures laugh
  7: Deafening noise fills the area
  8: Embers crackle
  9: Flames flicker
  10: Fog hovers
  11: Insects buzz
  12: Mushroom spores float
  13: Rouch scraping fills the air
  14: Scratching sounds echo
  15: Smoke billows
  16: The smell of decay rises
  17: Thorns protrude
  18: Water pools
  19: Webs cling to every surface
  20: Whispers are heard
```

```lonelog
tbl: Smoothie: Situation Location (gen-axis)
  1: around the corner
  2: at the edge
  3: behind you
  4: below
  5: beside you
  6: beyond reach
  7: everywhere
  8: far away
  9: high above
  10: in the air
  11: in the area ahead
  12: in the distance
  13: in the shadows
  14: just out of sight
  15: near the walls
  16: nearby
  17: on the ground
  18: to the side
  19: where you came from
  20: within arms reach
```

```lonelog
tbl: Smoothie: Situation Action (gen-axis)
  1: barring access to
  2: concealing
  3: disclosing
  4: drawing attention to
  5: encircling
  6: guarding
  7: hiding
  8: highlighting
  9: hinting at
  10: implying
  11: leading to
  12: masking
  13: obscuring
  14: pointing toward
  15: protecting
  16: revealing
  17: shrouding
  18: suggesting
  19: uncovering
  20: warning of
```

```lonelog
tbl: Smoothie: Situation Subject (gen-axis)
  1: a beckoning passage.
  2: a cairn.
  3: a dark cave.
  4: a deep pit.
  5: a glinting treasure.
  6: a grave.
  7: a large tree.
  8: a magical ward.
  9: a monument.
  10: a stranger.
  11: a territorial beast.
  12: a well.
  13: creature tracks.
  14: fresh water.
  15: mushrooms.
  16: ruins.
  17: scavengers.
  18: signs of pursuit.
  19: smoke rising.
  20: unstable ground.
```

```lonelog
tbl: Smoothie: Situation Prompt (gen-axis)
  1: A chase begins.
  2: A shorcut is offered, will you take it?
  3: An assumption proves false.
  4: Are you being followed?
  5: Backup will arrive soon.
  6: Can you pass without being noticed?
  7: Can you use this to your advantage?
  8: For the moment, it is safe to rest.
  9: Is this the way forward?
  10: It's quiet. Too quiet...
  11: Someone is exposed to danger.
  12: Something calls to you, do you answer?
  13: The enemy gains new allies.
  14: The silence is suddenly broken.
  15: The way forward becomes clear.
  16: What are you willing to sacrifice?
  17: Will you reveal yourself?
  18: Your approach draws unwanted attention.
  19: Your fear is realized.
  20: Your past catches up to you.
```

## How to roll

- `tbl: Smoothie: Situation =?`: the current situation

## Situation

The core of Smoothie. Roll across each column to generate a detailed sentence describing the current situation. This incorporates Immersion, Encounters, Features, and Challenges all in one.

```lonelog
tbl: Smoothie: Wilderness
  Description: 1d20[7] -> a luminous
  Environment: 1d20[4] -> rocky mountain range
=> You enter a luminous rocky mountain range.

tbl: Smoothie: Situation
  Atmosphere: 1d20[10] -> Fog hovers
  Location: 1d20[14] -> just out of sight
  Action: 1d20[3] -> disclosing
  Subject: 1d20[12] -> a well.
  Situation: 1d20[14] -> The silence is suddenly broken.
=> Fog hovers just out of sight, disclosing a well. The silence is suddenly broken.
```

```lonelog
tbl: Smoothie: Dungeon
  Description: 1d20[14] -> a narrow
  Area: 1d20[10] -> passage with a locked side door
=> You find a narrow passage with a locked side door.

tbl: Smoothie: Situation
  Atmosphere: 1d20[19] -> Webs cling to every surface
  Location: 1d20[6] -> beyond reach
  Action: 1d20[7] -> hiding
  Subject: 1d20[16] -> ruins.
  Situation: 1d20[11] -> Someone is exposed to danger.
=> Webs cling to every surface beyond reach, hiding ruins. Someone is exposed to danger.
```

For Juice Smoothie, its a little more freeflow.
As you explore, you roll a **Situation** and deal with it however you wish. "Scenes" are more fluid.

This is based off the "Fluid Scene Structure" in Mythic Magazine 34.
