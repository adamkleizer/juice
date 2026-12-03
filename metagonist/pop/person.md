---
id: "3uk7qw79xnfq"
title: "Pop: Person"
author: "thunder9861"
source: "https://thunder9861.itch.io/juice-oracle"
ai: "none"
---

The Person columns of the Quest table, split off: they are useful on their own. The full quest (`tbl: Pop: Quest =?`) rolls them too.

```lonelog
tbl: Pop: NPC (gen)
  Trait: Pop: Person Trait
  Person: Pop: Person
  Motive: Pop: Person Motive
  => A {Trait} {Person}, concerned about {Motive}
```

```lonelog
tbl: Pop: Person Trait (gen-axis)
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
tbl: Pop: Person (gen-axis)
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
tbl: Pop: Person Motive (gen-axis)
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

## How to roll

- `tbl: Pop: NPC =?`: a person and what concerns them
