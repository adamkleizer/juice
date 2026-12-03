---
id: "4eoh91i6vzyf"
title: "Pop: Dialogue"
author: "thunder9861"
source: "https://thunder9861.itch.io/juice-oracle"
ai: "none"
---

```lonelog
tbl: Pop: Dialogue (gen)
  Tone: Pop: Dialogue Tone
  Response: Pop: Dialogue Response
  Subject: Pop: Dialogue Subject
  Subtext: Pop: Dialogue Subtext
  => Their {Tone} {Response} concerns {Subject} and suggests {Subtext}.
```

```lonelog
tbl: Pop: Dialogue Tone (gen-axis)
  1: Hostile
  2: Suspicious
  3: Guarded
  4: Distant
  5: Calm
  6: Curious
  7: Open
  8: Warm
  9: Eager
  10: Trusting
```

```lonelog
tbl: Pop: Dialogue Response (gen-axis)
  1: Threat
  2: Refusal
  3: Deflection
  4: Question
  5: Statement
  6: Inquiry
  7: Discussion
  8: Offer
  9: Agreement
  10: Revelation
```

```lonelog
tbl: Pop: Dialogue Subject (gen-axis)
  1: Your weakness
  2: A danger
  3: The past
  4: An obstacle
  5: The situation
  6: Themselves
  7: Your actions
  8: The relationship
  9: An opportunity
  10: Your goal
```

```lonelog
tbl: Pop: Dialogue Subtext (gen-axis)
  1: Malice
  2: Distrust
  3: Secrecy
  4: Uncertainty
  5: Neutrality
  6: Interest
  7: Consideration
  8: Goodwill
  9: Enthusiasm
  10: Alliance
```

## How to roll

- `tbl: Pop: Dialogue =?`: what an NPC says

## Dialog

Dialog with NPCs is a great way to get more information about the world to your character. But what do they say?

"Hey, what do you think of the war?"

```lonelog
tbl: Pop: Dialogue
  Tone: 1d10[4] -> Distant
  Response: 1d10[2] -> Refusal
  Subject: 1d10[3] -> The past
  Subtext: 1d10[5] -> Neutrality
=> Their Distant Refusal concerns The past and suggests Neutrality.
```

"I'm tired of everyone talking about the war, leave me out of it."
