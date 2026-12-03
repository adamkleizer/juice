---
id: "5nusx92bn2lk"
title: "Pop: Settlement"
author: "thunder9861"
source: "https://thunder9861.itch.io/juice-oracle"
ai: "none"
---

Settlements have 1d6 establishments. Name each establishment with `tbl: Pop: Color + Symbol =?`, and roll the news when you enter a settlement.

```lonelog
tbl: Pop: Settlement Name (gen)
  First: Pop: Settlement Name First
  Second: Pop: Settlement Name Second
  => {First}{Second}
```

```lonelog
tbl: Pop: Establishment (1d10)
  1: Stable
  2: Tavern
  3: Inn
  4: Entertainment
  5: General Store
  6: Artisan: {Pop: Artisan}
  7: Courier
  8: Temple
  9: Guild Hall
  10: Magic Shop
```

```lonelog
tbl: Pop: Artisan (1d10)
  1: Artist
  2: Baker
  3: Tailor
  4: Tanner
  5: Archer
  6: Blacksmith
  7: Carpenter
  8: Apothecary
  9: Jeweler
  10: Scribe
```

```lonelog
tbl: Pop: News (1d10)
  1: War
  2: Sickness
  3: Natural Disaster
  4: Crime
  5: Succession
  6: Remote Event
  7: Arrival
  8: Mail
  9: Sale
  10: Celebration
```

```lonelog
tbl: Pop: Settlement Name First (gen-axis)
  1: Frost
  2: High
  3: Lost
  4: Moon
  5: Raven
  6: Shield
  7: Storm
  8: Sword
  9: Thorn
  10: Wolf
```

```lonelog
tbl: Pop: Settlement Name Second (gen-axis)
  1: crest
  2: fall
  3: glen
  4: haven
  5: hollow
  6: ridge
  7: rock
  8: stead
  9: vale
  10: wood
```

## How to roll

- `tbl: Pop: Settlement Name =?`: a settlement's name
- `tbl: Pop: Establishment =?`: an establishment (an Artisan rolls the artisan too)
- `tbl: Pop: Artisan =?`: an artisan
- `tbl: Pop: News =?`: the news when you arrive
- `d: Establishments 1d6 =?`: how many establishments the settlement has
- `tbl: Pop: Color + Symbol =?`: a name for each establishment

## Settlement

I treat settlements as safe havens. Give them a name, some places to interact with, and treat them as a source of information. The quest hub if you will.

```lonelog
tbl: Pop: Settlement Name
  First: 1d10[3] -> Lost
  Second: 1d10[10] -> wood
=> Lostwood

d: Establishments 1d6[2]

tbl: Pop: Establishment 1d10[8] -> Temple

tbl: Pop: Color + Symbol
  Color: 1d20[14] -> Midnight Shade
  Symbol: 1d20[19] -> Snake
=> Midnight Shade Snake

tbl: Pop: Establishment 1d10[7] -> Courier

tbl: Pop: Color + Symbol
  Color: 1d20[6] -> Electric Lime
  Symbol: 1d20[8] -> Dragon
=> Electric Lime Dragon

tbl: Pop: News 1d10[5] -> Succession
```

> Lostwood has a Temple of the Midnight Snake and the Electric Dragon Messenging Service.

So perhaps here, upon arrival we learn from the newspaper boy outside The Electric Dragon that the leader of the Temple of the Midnight Snake has just stepped down, causing rumors to spread around town as people wonder why.
