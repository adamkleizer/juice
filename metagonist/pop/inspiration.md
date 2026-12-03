---
id: "1s2ntdudyad5"
title: "Pop: Inspiration"
author: "thunder9861"
source: "https://thunder9861.itch.io/juice-oracle"
ai: "none"
---

```lonelog
tbl: Pop: Inspiration (gen)
  First: Pop: Inspiration Word 1
  Second: Pop: Inspiration Word 2
  => {First} {Second}
```

```lonelog
tbl: Pop: Symbol (1d20)
  1: Arrow
  2: Beetle
  3: Blade
  4: Bottle
  5: Candle
  6: Cauldron
  7: Chain
  8: Dragon
  9: Eye
  10: Fang
  11: Hammer
  12: Hook
  13: Hourglass
  14: Key
  15: Lizard
  16: Quill
  17: Rose
  18: Skull
  19: Snake
  20: Spider
```

```lonelog
tbl: Pop: Inspiration Word 1 (gen-axis)
  1: Ancient
  2: Artificial
  3: Communicate
  4: Conceal
  5: Dangerous
  6: Extreme
  7: Familiar
  8: Helpful
  9: Looming
  10: Missing
  11: Mundane
  12: Mysterious
  13: Oppose
  14: Peaceful
  15: Persistent
  16: Powerful
  17: Reveal
  18: Specialized
  19: Transform
  20: Weakened
```

```lonelog
tbl: Pop: Inspiration Word 2 (gen-axis)
  1: Assistance
  2: Attention
  3: Blood
  4: Comfort
  5: Command
  6: Complexity
  7: Connection
  8: Control
  9: Delay
  10: Direction
  11: Element
  12: Home
  13: Memory
  14: Resource
  15: Rumor
  16: Secret
  17: Shadow
  18: Threshold
  19: Trust
  20: Vow
```

## How to roll

- `tbl: Pop: Inspiration =?`: a pair of words when you are stuck
- `tbl: Pop: Symbol =?`: a noun open to interpretation: an establishment, a monster, an omen

## Inspiration

A generic pair of words for giving a bit more detail. Roll this whenever you are stuck to help trigger some ideas.

```lonelog
tbl: Pop: Inspiration
  First: 1d20[8] -> Helpful
  Second: 1d20[17] -> Shadow
=> Helpful Shadow
```

There is also a Symbol table, a set of nouns that are open for interpretation in any scenario. Use it for establishments, monsters, omens, etc.

*What is the name of the tavern?*

```lonelog
tbl: Pop: Color + Symbol
  Color: 1d20[10] -> Clear Frost
  Symbol: 1d20[3] -> Blade
=> Clear Frost Blade
```

> The Frosted Dagger
