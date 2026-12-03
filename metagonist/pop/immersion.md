---
id: "3lq8nwd4yzmq"
title: "Pop: Immersion"
author: "thunder9861"
source: "https://thunder9861.itch.io/juice-oracle"
ai: "none"
---

```lonelog
tbl: Pop: Immersion (gen)
  Sense: Pop: Immersion Sense
  Location: Pop: Immersion Location
  Emotion: Pop: Immersion Emotion
  Reason: Pop: Immersion Reason
  => You {Sense} {Location} and it causes {Emotion} because {Reason}.
```

```lonelog
tbl: Pop: Immersion Sense (gen-axis)
  1-3: see something {Pop: Sight}
  4-6: hear something {Pop: Sound}
  7-8: smell something {Pop: Smell}
  9-10: feel something {Pop: Touch}
```

```lonelog
tbl: Pop: Sight (gen-axis)
  1: Broken
  2: Colorful
  3: Discarded
  4: Edible
  5: Liquid
  6: Natural
  7: Odd
  8: Round
  9: Shiny
  10: Written
```

```lonelog
tbl: Pop: Sound (gen-axis)
  1: Dripping
  2: Fire
  3: Footsteps
  4: Growling
  5: Laughter
  6: Music
  7: Scratching
  8: Silence
  9: Talking
  10: Wind
```

```lonelog
tbl: Pop: Smell (gen-axis)
  1: Alcohol
  2: Blood
  3: Smoke
  4: Cooking
  5: Decay
  6: Dust
  7: Flowers
  8: Leather
  9: Oil
  10: Soil
```

```lonelog
tbl: Pop: Touch (gen-axis)
  1: Cold
  2: Damp
  3: Flexible
  4: Furry
  5: Rough
  6: Sharp
  7: Slippery
  8: Smooth
  9: Sticky
  10: Warm
```

```lonelog
tbl: Pop: Immersion Location (gen-axis)
  1: Above
  2: Behind
  3: In Front
  4: In The Air
  5: In The Distance
  6: In Next Room
  7: In The Shadows
  8: Next To You
  9: On The Ground
  10: Under
```

```lonelog
tbl: Pop: Immersion Emotion (gen-axis)
  1: Anger
  2: Clarity
  3: Confusion
  4: Deja Vu
  5: Desire
  6: Fear
  7: Hope
  8: Joy
  9: Nostalgia
  10: Panic
```

```lonelog
tbl: Pop: Immersion Reason (gen-axis)
  1: help is on the way
  2: it is getting closer
  3: it may be valuable
  4: of a childhood event
  5: of a recent memory
  6: the source is unknown
  7: then it is suddenly gone
  8: you recognize it
  9: you were warned about it
  10: you weren't expecting it
```

## How to roll

- `tbl: Pop: Immersion =?`: what your character sees, hears, smells or feels

## Immersion

Immerse yourself in your character; see what they see, feel what they feel. You can roll on this at almost any time to add flavor to the scene.

```lonelog
tbl: Pop: Immersion
  Sense: 1d10[4] -> hear something Fire
  Sound: 1d10[2] -> Fire
  Location: 1d10[2] -> Behind
  Emotion: 1d10[1] -> Anger
  Reason: 1d10[9] -> you were warned about it
=> You hear something Fire Behind and it causes Anger because you were warned about it.
```
