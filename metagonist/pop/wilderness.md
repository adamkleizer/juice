---
id: "u1qjn95891ps"
title: "Pop: Wilderness"
author: "thunder9861"
source: "https://thunder9861.itch.io/juice-oracle"
ai: "none"
---

```lonelog
tbl: Pop: Wilderness Start (gen)
  Description: Pop: Wilderness Description
  Environment: Pop: Environment
  => {Description} {Environment}
```

```lonelog
tbl: Pop: Next Wilderness Area Early (gen)
  Ladder: Pop: Ladder
  Description: Pop: Wilderness Description
  Encounter: Pop: Wilderness Encounter 2d10kl1
  => {Ladder}, {Description}. Encounter: {Encounter}.
```

```lonelog
tbl: Pop: Next Wilderness Area Late (gen)
  Ladder: Pop: Ladder
  Description: Pop: Wilderness Description
  Encounter: Pop: Wilderness Encounter 2d10kh1
  => {Ladder}, {Description}. Encounter: {Encounter}.
```

```lonelog
tbl: Pop: Environment (1d10)
  1: Arctic
  2: Mountains
  3: Cavern
  4: Hills
  5: Grassland
  6: Forest
  7: Swamp
  8: Water Feature
  9: Coast
  10: Desert
```

```lonelog
tbl: Pop: Wilderness Encounter (1d10)
  1: Natural Hazard
  2: Weather
  3: Immersion (roll Pop: Immersion)
  4: Road / River
  5: Monster
  6: Challenge (roll Pop: Challenge)
  7: Feature: {Pop: Wilderness Feature}
  8: Settlement (roll Pop: Settlement Name) / Camp
  9: Destination / Dungeon (roll Pop: Dungeon Early)
  10: Advance Plot
```

```lonelog
tbl: Pop: Wilderness Description (gen-axis)
  1: Exotic
  2: Haunted
  3: Luminous
  4: Pristine
  5: Sacred
  6: Shadowed
  7: Vast
  8: Verdant
  9: Dying
  10: Weathered
```

```lonelog
tbl: Pop: Wilderness Feature (gen-axis)
  1: Bones
  2: Bridge
  3: Cairn
  4: Circle
  5: Monument
  6: Ruins
  7: Smoke
  8: Spring
  9: Tracks
  10: Well
```

```lonelog
tbl: Pop: Ladder (gen-axis)
  1: Move Up 2
  2: Move Up 1
  3: Move Up 1
  4: Move Up 1
  5: Same Env
  6: Same Env
  7: Move Down 1
  8: Move Down 1
  9: Move Down 1
  10: Move Down 2
```

## How to roll

- `tbl: Pop: Wilderness Start =?`: the area you start in
- `tbl: Pop: Next Wilderness Area Early =?`: the next area, until the encounter rolls doubles
- `tbl: Pop: Next Wilderness Area Late =?`: the next area, after the encounter rolled doubles
- `tbl: Pop: Environment =?`: an environment; the table is the ladder, in order
- `tbl: Pop: Wilderness Encounter =?`: an encounter (add `2d10kl1` early, `2d10kh1` late)

## Wilderness Exploration

I recommend starting your adventure in a Settlement in the Grassland. Roll a description. Each time you transition to a new area, roll on the Ladder and move up or down to the new environment.

Lets say we start in the "Haunted Grassland". When we enter the next area, we roll an 8 on the ladder table, and a 9 on the description table. This means we are moving from the "Haunted Grassland" to the "Dying Forest".

For encounter, you roll with Disadvantage each time, until you get doubles, then roll with Advantage from that point on.

This mechanism does two things: first, you get somewhat realistic biome transitions, and second you get somewhat realistic danger levels. When travelling from the settlement, early encounters will typically be less dangerous things as you are still close to civilization. As you travel, things will get more difficult, but you will get closer to your destination.

Example:

```lonelog
tbl: Pop: Wilderness Start
  Description: 1d10[2] -> Haunted
  Environment: 1d10[5] -> Grassland
=> Haunted Grassland

tbl: Pop: Next Wilderness Area Early
  Ladder: 1d10[8] -> Move Down 1
  Description: 1d10[9] -> Dying
  Encounter: 2d10kl1[4, 7d] -> Road / River
=> Move Down 1, Dying. Encounter: Road / River.

tbl: Pop: Next Wilderness Area Early
  Ladder: 1d10[1] -> Move Up 2
  Description: 1d10[6] -> Shadowed
  Encounter: 2d10kl1[2, 5d] -> Weather
=> Move Up 2, Shadowed. Encounter: Weather.

tbl: Pop: Next Wilderness Area Early
  Ladder: 1d10[6] -> Same Env
  Description: 1d10[8] -> Verdant
  Encounter: 2d10kl1[3, 3d] -> Immersion (roll Pop: Immersion)
=> Same Env, Verdant. Encounter: Immersion (roll Pop: Immersion).

tbl: Pop: Next Wilderness Area Late
  Ladder: 1d10[4] -> Move Up 1
  Description: 1d10[7] -> Vast
  Encounter: 2d10kh1[1d, 5] -> Monster
=> Move Up 1, Vast. Encounter: Monster.

tbl: Pop: Next Wilderness Area Late
  Ladder: 1d10[2] -> Move Up 1
  Description: 1d10[3] -> Luminous
  Encounter: 2d10kh1[8d, 9] -> Destination / Dungeon (roll Pop: Dungeon Early)
=> Move Up 1, Luminous. Encounter: Destination / Dungeon (roll Pop: Dungeon Early).
```

> Haunted Grassland, then Dying Forest (down 1), Shadowed Hills (up 2), Verdant Hills (same), Vast Cavern (up 1) and Luminous Mountains (up 1). The third encounter rolled doubles, so the last two areas roll with advantage.

> Where is the weather table? There isn't one this time around. I personally found that weather essentially boiled down to either its nice out, or there is rain/snow/storm. So I personally just treat "Weather" as something specific to whatever environment I am in now; Snow if in the arctic, Blistering Sun in the desert, rain in the swamps, etc.
