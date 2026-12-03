---
id: "42hr1ix2kobu"
title: "Pop: Location"
author: "thunder9861"
source: "https://thunder9861.itch.io/juice-oracle"
ai: "none"
---

The Location columns of the Quest table, split off: they are useful on their own. The full quest (`tbl: Pop: Quest =?`) rolls them too.

```lonelog
tbl: Pop: Location (gen)
  Dungeon: Pop: Dungeon Type
  Adjective: Pop: Location Adjective
  Noun: Pop: Location Noun
  => {Dungeon} of {Adjective} {Noun}
```

```lonelog
tbl: Pop: Dungeon Type (gen-axis)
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
tbl: Pop: Location Adjective (gen-axis)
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
tbl: Pop: Location Noun (gen-axis)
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

## How to roll

- `tbl: Pop: Location =?`: a dungeon and its name
