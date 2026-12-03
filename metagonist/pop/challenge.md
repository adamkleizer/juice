---
id: "gx75b4kdiijt"
title: "Pop: Challenge"
author: "thunder9861"
source: "https://thunder9861.itch.io/juice-oracle"
ai: "none"
---

```lonelog
tbl: Pop: Challenge (gen)
  Skill: Pop: Skill
  Obstacle: Pop: Challenge Obstacle
  Action: Pop: Challenge Action
  Target: Pop: Challenge Target
  => Use {Skill} to overcome {Obstacle} in order to {Action} {Target}.
```

```lonelog
tbl: Pop: Physical Challenge (gen)
  Skill: Pop: Physical Skill
  Obstacle: Pop: Challenge Obstacle
  Action: Pop: Challenge Action
  Target: Pop: Challenge Target
  => Use {Skill} to overcome {Obstacle} in order to {Action} {Target}.
```

```lonelog
tbl: Pop: Mental Challenge (gen)
  Skill: Pop: Mental Skill
  Obstacle: Pop: Challenge Obstacle
  Action: Pop: Challenge Action
  Target: Pop: Challenge Target
  => Use {Skill} to overcome {Obstacle} in order to {Action} {Target}.
```

```lonelog
tbl: Pop: Skill (1d20)
  1: Medicine
  2: Survival
  3: Animal Handling
  4: Performance
  5: Intimidation
  6: Perception
  7: Sleight of Hand
  8: Stealth
  9: Acrobatics
  10: Athletics
  11: Tool
  12: Nature
  13: Investigate
  14: Persuasion
  15: Deception
  16: Language
  17: Religion
  18: Arcana
  19: History
  20: Insight
```

```lonelog
tbl: Pop: Physical Skill (1d10)
  1: Medicine
  2: Survival
  3: Animal Handling
  4: Performance
  5: Intimidation
  6: Perception
  7: Sleight of Hand
  8: Stealth
  9: Acrobatics
  10: Athletics
```

```lonelog
tbl: Pop: Mental Skill (1d10)
  1: Tool
  2: Nature
  3: Investigate
  4: Persuasion
  5: Deception
  6: Language
  7: Religion
  8: Arcana
  9: History
  10: Insight
```

```lonelog
tbl: Pop: Challenge Obstacle (gen-axis)
  1: a barrier
  2: a cipher
  3: a device
  4: a foe
  5: a guard
  6: a hazard
  7: a lever
  8: the terrain
  9: a trap
  10: a vital link
```

```lonelog
tbl: Pop: Challenge Action (gen-axis)
  1: alter
  2: bypass
  3: destroy
  4: protect
  5: redirect
  6: reveal
  7: sabotage
  8: secure
  9: seize
  10: weaken
```

```lonelog
tbl: Pop: Challenge Target (gen-axis)
  1: an advantage
  2: the area
  3: the artifact
  4: the captive
  5: a resource
  6: a retreat
  7: the ritual
  8: a secret
  9: the source
  10: the threat
```

## How to roll

- `tbl: Pop: Challenge =?`: a challenge with any skill
- `tbl: Pop: Physical Challenge =?`: a challenge with a physical skill
- `tbl: Pop: Mental Challenge =?`: a challenge with a mental skill
- `tbl: Pop: Skill =?`: any skill: physical 1-10, mental 11-20
- `tbl: Pop: Physical Skill =?`: a physical skill
- `tbl: Pop: Mental Skill =?`: a mental skill

## Challenge

Adventures are more fun where there is a challenge to overcome. You can use this to create a challenge during a scene.

You can use 1d20 to pick a skill, but I personally like to roll up _two_ challenges; one physical and one mental. This gives me two success paths, and if I fail both challenges then I roll the consequence.

```lonelog
tbl: Pop: Physical Challenge
  Skill: 1d10[6] -> Perception
  Obstacle: 1d10[4] -> a foe
  Action: 1d10[8] -> secure
  Target: 1d10[6] -> a retreat
=> Use Perception to overcome a foe in order to secure a retreat.

tbl: Pop: Mental Challenge
  Skill: 1d10[7] -> Religion
  Obstacle: 1d10[10] -> a vital link
  Action: 1d10[6] -> reveal
  Target: 1d10[7] -> the ritual
=> Use Religion to overcome a vital link in order to reveal the ritual.
```
