---
id: "3laryhr0ka1s"
title: "Smoothie: Exploration"
author: "thunder9861"
source: "https://thunder9861.itch.io/juice-oracle"
ai: "none"
---

```lonelog
tbl: Smoothie: Wilderness (gen)
  Description: Smoothie: Wilderness Description
  Environment: Smoothie: Wilderness Environment
  => You enter {Description} {Environment}.
```

```lonelog
tbl: Smoothie: Dungeon (gen)
  Description: Smoothie: Dungeon Description
  Area: Smoothie: Dungeon Area
  => You find {Description} {Area}.
```

```lonelog
tbl: Smoothie: Wilderness Description (gen-axis)
  1: a desolate
  2: a familiar
  3: a forgotten
  4: a frigid
  5: a haunted
  6: a hazy
  7: a luminous
  8: a rugged
  9: a sacred
  10: a scorched
  11: a serene
  12: a shadowed
  13: a treacherous
  14: a vast
  15: a vibrant
  16: a weathered
  17: a wild
  18: an exotic
  19: an overgrown
  20: an unexplored
```

```lonelog
tbl: Smoothie: Wilderness Environment (gen-axis)
  1: frozen tundra
  2: chilly expanse
  3: snowcapped ridge
  4: rocky mountain range
  5: alpine meadow
  6: deep valley
  7: rolling hillside
  8: open plain
  9: scattered woodlands
  10: dark forest
  11: flooded woods
  12: bubbling swamp
  13: misty grove
  14: tropical jungle
  15: ashen wasteland
  16: volcanic field
  17: rocky shore
  18: sandy beach
  19: coastal scrubland
  20: arid desert
```

```lonelog
tbl: Smoothie: Dungeon Description (gen-axis)
  1: a branching
  2: a circular
  3: a cluttered
  4: a cold
  5: a cramped
  6: a damaged
  7: a dark
  8: a decorated
  9: a domed
  10: a dusty
  11: a flooded
  12: a long
  13: a mossy
  14: a narrow
  15: a sealed
  16: a sloped
  17: a torch-lit
  18: a webbed
  19: an echoing
  20: an overgrown
```

```lonelog
tbl: Smoothie: Dungeon Area (gen-axis)
  1: atrium with 3 exits
  2: bridge
  3: connection to a previous area
  4: chamber with 2 exits
  5: crawlspace
  6: dead end
  7: exit from the dungeon
  8: chamber with 2 exits
  9: passage with a 4-way intersection
  10: passage with a locked side door
  11: passage with a right-angle turn
  12: chamber with 2 exits. One is locked
  13: passage with a T-shaped intersection
  14: passage with an alcove
  15: room with a ladder
  16: chamber with 3 exits
  17: rotunda with 4 exits. One is locked
  18: staircase
  19: vault with a large, locked door
  20: chamber with 3 exits. One is locked
```

## How to roll

- `tbl: Smoothie: Wilderness =?`: the wilderness area you enter
- `tbl: Smoothie: Dungeon =?`: the dungeon area you find

## Exploration

For both Wilderness and Dungeon, you just roll 2d20 and what you get is what you get. The Wilderness Environment column _is_ ordered like a ladder if you choose, but the intent is pure random.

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
