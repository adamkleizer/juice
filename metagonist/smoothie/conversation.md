---
id: "1601jp7fsi5x"
title: "Smoothie: Conversation"
author: "thunder9861"
source: "https://thunder9861.itch.io/juice-oracle"
ai: "none"
---

```lonelog
tbl: Smoothie: Conversation (gen)
  Information: Smoothie: Conversation Information
  Subject: Smoothie: Conversation Subject
  => They are talking about {Information} {Subject}.
```

```lonelog
tbl: Smoothie: Conversation Information (gen-axis)
  1: a financial gain involving
  2: a financial loss involving
  3: a gain of influence involving
  4: a link between an NPC and
  5: a link between the PC and
  6: a link between the villain and
  7: a loss of influence involving
  8: a material gain involving
  9: a material loss involving
  10: a negative change in
  11: a positive change in
  12: an ambush concerning
  13: historical knowledge regarding
  14: negative news regarding
  15: positive news regarding
  16: the family of
  17: the identity of
  18: the location of
  19: the reputation of
  20: the weaknesses of
```

```lonelog
tbl: Smoothie: Conversation Subject (gen-axis)
  1: a dangerous place
  2: a distant location
  3: a historical event
  4: a PC
  5: a safe location
  6: a sidequest
  7: a traitor
  8: a world truth
  9: an allied faction
  10: an allied npc
  11: an artifact
  12: an enemy hideout
  13: an enemy npc
  14: an important npc
  15: the current location
  16: the current quest
  17: the destination
  18: the enemy's plan
  19: the party
  20: the villain
```

## How to roll

- `tbl: Smoothie: Conversation =?`: what an NPC is talking about

## Dialog

Again, 2d20 to see what that NPC is talking about. Could be your companion or anyone else.

```lonelog
tbl: Smoothie: Conversation
  Information: 1d20[14] -> negative news regarding
  Subject: 1d20[10] -> an allied npc
=> They are talking about negative news regarding an allied npc.
```
