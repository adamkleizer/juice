---
id: "2802syvgrqpz"
title: "Pop: Name"
author: "thunder9861"
source: "https://thunder9861.itch.io/juice-oracle"
ai: "none"
---

```lonelog
tbl: Pop: Name (1d20)
  1: {Pop: Name 1 Start}{Pop: Name 2}o
  2: {Pop: Name 1 Start}{Pop: Name 2}
  3: {Pop: Name 1 Start}{Pop: Name 2}
  4: {Pop: Name 2 Start}{Pop: Name 3 1d10}o
  5: {Pop: Name 2 Start}{Pop: Name 3 1d10}
  6: {Pop: Name 2 Start}{Pop: Name 3 1d10}
  7: {Pop: Name 1 Start}{Pop: Name 2}{Pop: Name 3 1d10}o
  8: {Pop: Name 1 Start}{Pop: Name 2}{Pop: Name 3 1d10}
  9: {Pop: Name 1 Start}{Pop: Name 2}{Pop: Name 3 1d10}
  10: {Pop: Name 1 Start}{Pop: Name 1}{Pop: Name 1}
  11: {Pop: Name 1 Start}{Pop: Name 1}{Pop: Name 1}
  12: {Pop: Name 1 Start}{Pop: Name 2}{Pop: Name 3}
  13: {Pop: Name 1 Start}{Pop: Name 2}a
  14: {Pop: Name 1 Start}{Pop: Name 2}i
  15: {Pop: Name 2 Start}{Pop: Name 3 1d10}a
  16: {Pop: Name 2 Start}{Pop: Name 3 1d10}i
  17: {Pop: Name 2 Start}{Pop: Name 3 1d10+10}
  18: {Pop: Name 1 Start}{Pop: Name 2}{Pop: Name 3 1d10}a
  19: {Pop: Name 1 Start}{Pop: Name 2}{Pop: Name 3 1d10}i
  20: {Pop: Name 1 Start}{Pop: Name 2}{Pop: Name 3 1d10+10}
```

```lonelog
tbl: Pop: Name 1 Start (gen-axis)
  1: A
  2: E
  3: I
  4: O
  5: U
  6: De
  7: Ka
  8: Li
  9: Ma
  10: Ro
  11: Be
  12: Da
  13: Ki
  14: Le
  15: Mi
  16: Ne
  17: Ru
  18: Si
  19: Ta
  20: To
```

```lonelog
tbl: Pop: Name 1 (gen-axis)
  1: fa
  2: pe
  3: vi
  4: no
  5: su
  6: de
  7: ka
  8: li
  9: ma
  10: ro
  11: be
  12: da
  13: ki
  14: le
  15: mi
  16: ne
  17: ru
  18: si
  19: ta
  20: to
```

```lonelog
tbl: Pop: Name 2 Start (gen-axis)
  1: Hal
  2: Ris
  3: Del
  4: Mor
  5: Bar
  6: Net
  7: Kel
  8: Lim
  9: Tur
  10: Pen
  11: Rond
  12: Kay
  13: Jam
  14: Vash
  15: Zab
  16: Yos
  17: Gran
  18: Ched
  19: Sark
  20: Kic
```

```lonelog
tbl: Pop: Name 2 (gen-axis)
  1: hal
  2: ris
  3: del
  4: mor
  5: bar
  6: net
  7: kel
  8: lim
  9: tur
  10: pen
  11: rond
  12: kay
  13: jam
  14: vash
  15: zab
  16: yos
  17: gran
  18: ched
  19: sark
  20: kic
```

```lonelog
tbl: Pop: Name 3 (gen-axis)
  1: an
  2: ar
  3: er
  4: ian
  5: ic
  6: in
  7: o
  8: on
  9: or
  10: us
  11: a
  12: aea
  13: aya
  14: elle
  15: ene
  16: ess
  17: ette
  18: ice
  19: id
  20: osa
```

## How to roll

- `tbl: Pop: Name =?`: a name: the row picks the pattern, then each syllable is rolled

## Name

Every toolkit needs a name generator. Pop comes with one that is a bit more sophisticated than Smoothie.

You get a template that tells you _how_ to roll on columns 1/2/3. The `+/-` on column 3 means roll 1d10 on the high/low values, while the `o/a/i` means append that letter.

The `(x)` on rows 1-5 of column 1 are used to add constanants when using column 1 multiple times.

Row 19 is the pattern `123-i`:

```lonelog
tbl: Pop: Name
  Name: 1d20[19] -> Anetani
  1: 1d20[1] -> A
  2: 1d20[6] -> net
  3: 1d10[1] -> an
=> Anetani
```

Row 11 is the pattern `111`:

```lonelog
tbl: Pop: Name
  Name: 1d20[11] -> Emasu
  1: 1d20[2] -> E
  1: 1d20[9] -> ma
  1: 1d20[5] -> su
=> Emasu
```
