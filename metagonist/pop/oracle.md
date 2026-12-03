---
id: "6d9gi5sqt191"
title: "Pop: Yes/No & Next Scene"
author: "thunder9861"
source: "https://thunder9861.itch.io/juice-oracle"
ai: "none"
---

```lonelog
tbl: Pop: Yes/No (1d6)
  1: No, and ...
  2: No, because ...
  3: No, but ...
  4: Yes, but ...
  5: Yes, because ...
  6: Yes, and ...
```

```lonelog
tbl: Pop: Next Scene (1d6)
  1: Alter (Add): add a symbol (roll Pop: Symbol)
  2: Normal (Expected)
  3: Alter (Remove): remove a symbol (roll Pop: Symbol)
  4: Next Most Expected
  5: Interrupt (Favorable): roll Pop: Random Event and Pop: Inspiration
  6: Interrupt (Unfavorable): roll Pop: Random Event and Pop: Inspiration
```

## How to roll

- `tbl: Pop: Yes/No =?`: a neutral question (one die)
- `tbl: Pop: Next Scene =?`: does something change the scene you expect?
- `tbl: Pop: Yes/No 2d6kh1 =?`: a likely question (the higher of two dice)
- `tbl: Pop: Yes/No 2d6kl1 =?`: an unlikely question (the lower of two dice)
- `d: Doubles 1d6 =?`: after a neutral question: the same number as the Yes/No die means doubles, so roll `tbl: Pop: Random Event =?`

## Yes/No & Next Scene

The main Yes/No mechanic. Simple, you have likely already used this before. Juice Pop has you roll 2d6 every time, so doubles can trigger random events. Normally you look at the leftmost die for the result, but can use highest/lowest number based on if the odds are likely/unlikely.

*Is the tavern busy?* A neutral question: one die, and the follow-up die for doubles.

```lonelog
tbl: Pop: Yes/No 1d6[1] -> No, and ...

d: Doubles 1d6[6]
```

> Nope, you are the only one here. The barkeep was considering closing for the night.

Also here is the main game loop for scenes, and a table that can change the expected scene to keep things interesting.

Metagonist has no "read the left die" roll, so a neutral question is one die,
`tbl: Pop: Yes/No =?`, followed by `d: Doubles 1d6 =?`. When the second die shows the
same number as the first, you rolled doubles: roll a Random Event
(`tbl: Pop: Random Event =?`). The odds are the same as Juice's 2d6. Likely
(`2d6kh1`) and unlikely (`2d6kl1`) questions roll both dice and list them, so their
doubles show without a follow-up.

As for individual scenes, the basic flow in Juice Pop is this:

- Determine the next Expected Scene, whatever you think will logically happen next.
- Roll 1d6 on **Next Scene** table to see if something changes your expectations
  - Alter: Add or Remove a **Symbol**, interpret it to be a character, object, or event that changes your expected scene.
  - Interrupt: Roll **RE** + **Inspiration** to completely change the scene you were anticipating.
- Set up a **Challenge**; Each scene should have something for your character to do.
- At the end of the scene, update your thread/character lists (I use notecards)
