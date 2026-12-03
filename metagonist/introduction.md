---
id: "67gfvzd81rkc"
title: "Juice Oracle"
author: "thunder9861"
source: "https://thunder9861.itch.io/juice-oracle"
ai: "none"
---

# Juice Oracle

Juice is an oracle I have been iterating on for a long time. It is intended to be travel friendly and minimal,
yet versatile and complete. It is a dense collection of generic tables from various sources that can be used
to enhance your roleplaying experience. There is a large focus on immersion and NPC interaction, because
I find that this is where I get the most enjoyment out of a solo session.
If you are familiar with the Mythic system, this oracle will be easy to use.

## Differences between Pop and Smoothie

The previous Juice Oracle version was jam-packed, but this made it a bit hard to read and a bit hard to use. After my work with the Nimble Solo community, I decided to revise, simplify, and streamline Juice a bit. I couldn't get all the ideas I wanted into one cohesive page, so I decided "why not two?"

And thus we have Juice Pop and Juice Smoothie.

Juice Pop is closer in spirit to what Juice has always been; a set of generic modular tables that can be applied to many different situations. A toolbox of sorts. It contains the essence of what I use for solo play, and follows the philosophy of "Less is More".

I would say that Juice Pop is a bit more structured but requires a bit more interpretation, while Juice Smoothie is intended to be more freeflow, spitting out fully flavored prompts. They are both meant to be standalone as well as complement each other.

## How to roll

Every table and generator of this pack is rolled with a `tbl:` line:

- `tbl: Pop: Quest =?` rolls a table or a generator. A table entry that rolls on other tables
  (`Pop: Name`, `Pop: Treasure`) rolls them too.
- `tbl: Pop: Random Event 1d20 =?` rolls one die and writes the entry as it is.
- `tbl: Pop: Wilderness Encounter 2d10kh1 =?` rolls with advantage, `2d10kl1` with disadvantage.
- `tbl: Pop: Yes/No =?` asks a neutral question. In Juice Pop, follow it with `d: Doubles 1d6 =?`:
  the same number twice is doubles, and a Random Event.
- An entry such as `Immersion (roll Pop: Immersion)` names a generator to roll next.

Each article lists its own rolls.

## Flow

The basic flow of play for both Juice Pop and Juice Smoothie is:

- Start in a settlement
- Generate a quest; the objective will be in a dungeon
- Explore the wilderness to find the dungeon
- Explore the dungeon to find the objective

Of course, this can expand into sandbox play. Wilderness exploration will lead you to more settlements, which may lead to more quests, and it spirals out from there.

## Contents

### Juice Pop

- [[Pop: Yes/No & Next Scene]]
- [[Pop: Random Event]]
- [[Pop: Name]]
- [[Pop: Inspiration]]
- [[Pop: Color]]
- [[Pop: Immersion]]
- [[Pop: Dialogue]]
- [[Pop: Challenge]]
- [[Pop: Consequence]]
- [[Pop: Person]]
- [[Pop: Location]]
- [[Pop: Quest]]
- [[Pop: Settlement]]
- [[Pop: Wilderness]]
- [[Pop: Dungeon]]
- [[Pop: Treasure]]

### Juice Smoothie

- [[Smoothie: Yes/No]]
- [[Smoothie: Inspiration]]
- [[Smoothie: Name]]
- [[Smoothie: Color]]
- [[Smoothie: Situation]]
- [[Smoothie: Quest]]
- [[Smoothie: Exploration]]
- [[Smoothie: Conversation]]

## Use of AI

Every word on Juice was hand picked, and every word of this document was hand written.

AI was used to help me with CSS (because I am really bad at CSS, especially in homebrewery), to write the python scripts for testing templates and exploration procedures, and to help brainstorm some things.

I will say, the thesarus was more helpful than AI for getting candidate words.

## Credits

Juice Oracle is by thunder9861 (https://thunder9861.itch.io/juice-oracle).

This Oracle is based heavily off of:

- Mythic GM Emulator (MGME)
- Mythic Variations 2 (MV2)
- The Adventure Crafter (TAC)
- The Location Crafter
- The Creature Crafter
- Mythic Magazines (MM)
- Mythic-Style Hex Flower Chaos Emulator (HF)
- DM Yourself
- Freeform Universal (FU)
- GameMaster's Apprentice (GMA)
- Ironsworn / Delve
- Elminster's Guide to Solo Adventuring
- Toki Pona
- MUNE
- Motif Story Engine
- Recluse
- The Black Hack
- UNE
- Donjon
- Blog of Holding
- CDD#4
- CR Formula
- XP Formula
- Tome of Adventure Design
- Solo Adventurer's Toolbox 1 and 2
- Worlds without Number
- GM's Miscellany - Urban Dressing
- Game Icons
- Kismet's Name Compendium
- Rationalized DCs
- Pocket Lands
- TOFU
- Character Lifepath
- Pathfinder Background Generator
- Lazy DM
- Kibbles Reasonable Weather Effects
- Random Item Generator

Credits go to:

- Tana Pigeon
- Goblin's Henchman
- Tom Scutt
- Nathan Russell
- Nathan Rockwood
- Shawn Tomkin
- Paul Bimler
- Matthew Finch
- Kevin Crawford
- Raging Swan Press
- Druuples
- Wes Merrill
- Oliver Gibson
- BionicleFanatic
- Ultharian
- Maybe0a0robot
- Zach Best
- Diamondwolfjeb
- Kellri
- Gobelure
- SlyFlourish
- Tom Dunn
- Justin Alexander
- The Welsh Piper
- CptClyde
- Necropraxis
- Alexey
- Evandro_Novel
- ReverendUncleBastard
- JayEmVe
- LemFliggity
- LateNightZen
- Jeansen Vaars
- Michael Shea
- KibblesTasty

As well as everyone on Reddit / Itch / Discord who has used Juice or provided feedback. Thank you!

And I am sure there is more. I did my best to keep track of sources, but it is inevitable that I missed some. Sorry!

## License

Juice Oracle is licensed under the Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International
licence (CC BY-NC-SA 4.0): https://creativecommons.org/licenses/by-nc-sa/4.0/. This pack is an adaptation and is shared under the same licence.

## Changes in this conversion

The tables were converted from the Juice sources for Metagonist. CC BY-NC-SA asks to indicate changes:

- Each printed table is split into one table per column, prefixed with `Pop:` or `Smoothie:`. Columns that
  only make sense together are rolled by generators.
- Generators were added for the Juice templates (Quest, Dialogue, Challenge, Immersion, …), and for the
  side quest, quest with complication, NPC, location, inspiration, color + symbol and settlement name.
- Pop's Name pattern method and Pop's Treasure are written as entries that roll on other tables.
- Italic cross-references (*Passage*, *Feature*, *Artisan*, *Treasure*) roll the table they name;
  italic generator names (*Immersion*, *Challenge*, …) are written as `roll <generator>`.
- Next Scene's Alter and Interrupt entries name what to roll next.
- Neutral Yes/No questions in Pop roll one die and a follow-up die for doubles.
- The colour swatches are listed as hex codes instead of printed cells.
- Juice's examples are rewritten as Metagonist illustrations with the same dice. Where the tables
  changed since an example was written, the illustration shows what the dice give today.
- The Homebrewery layout (page breaks, columns, folding and printing instructions) is dropped.
