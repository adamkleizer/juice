---
ai: generated
ai_tool: Claude Code
---

# Juice converter

Goal: a script that turns the Juice Oracle tables (Juice Pop and Juice Smoothie) into a Metagonist pack, so any world can
link the pack and roll every Juice table and generator as a signed roll.

**Where it lives.** The converter is `scripts/metagonist/convert.py` in this repository, next to its test
`scripts/metagonist/test_convert.py`. It writes the pack into the `metagonist/` folder at the repository root (`make
metagonist`), and that folder is what gets pushed to the pack repository. This plan holds everything the implementer
needs about Metagonist. The platform features it depends on are in the Metagonist repository, under "Generators" in
`docs/specs/rolls-and-tables.md`.

## Inputs

From the Juice repository:

- `pop/tables/index.json`, `smoothie/tables/index.json`: the table ids, in order.
- `<version>/tables/<id>/<id>.json` (meta): `header`, `template`, `dice`, `columns`, `rows`, and optional `colspans`
  and `aliases`.
  - `rows[i]` belongs to `columns[i]`. It is `"*"` (row numbers 1..N), a list (a printed number column, or a
    single-column table's own values), or a file name in `json/` (a content column, `{"header", "rows"}`).
  - In a number column, `**0**` means 10 (d10 style). A second `#` column numbers the second half (11–20).
  - `^` rows (Treasure) mark a hierarchical table.
- `<version>/tables/name/roll.py`: Pop's Name pattern method.
- `instructions/homebrewery/instructions.md`: the prose for each table, the credits and the licence.

## Output

One pack, **Juice Oracle**, as a folder ready to be pushed to the default branch of a pack repository:

```
metagonist/
.meta.yaml                 default_article: introduction.md
introduction.md            the pack's introduction
pop/.meta.yaml             title: Juice Pop
pop/<table>.md             one article per Juice table (or group, see the mapping)
smoothie/.meta.yaml        title: Juice Smoothie
smoothie/<table>.md
```

- **Creating the pack.** Create it on Metagonist with "Create a pack", with the licence **CC-BY-NC-SA-4.0** (catalog
  id `CC-BY-NC-SA-4.0`). Then push the converter output to its default branch. Every article falls under the pack's
  licence. Articles carry no `license` key (it would be ignored, with the lint warning `license_field_ignored`).
- **Front matter**, every value quoted:

  ```yaml
  ---
  id: "k3f9a2m1q8zx"
  title: "Pop: Quest"
  author: "<the Juice author's credited name>"
  source: "<link to the Juice Oracle page>"
  ai: "none"
  ---
  ```

  - **`id`** is 12 lowercase letters or digits. Take it from a hash of the output path (for example the first 12
    base-36 characters of SHA-256), so a rerun keeps every id and the update becomes a normal pack upgrade.
  - **`ai: "none"`**: the Juice text is hand-written, and a converter is not AI. A pack refuses to be opened to others
    while any article lacks `ai`.
  - **`title`** carries the version prefix, so wiki links (`[[Pop: Quest]]`) are unique.
- **`introduction.md`**:
  - what Juice is (from the instructions' Introduction and "Differences between Pop and Smoothie");
  - the credits;
  - the licence with a link to the deed;
  - the list of changes the conversion made: tables split into one table per column, colour swatches dropped, Name
    and Treasure written as entries that roll, generators added for the templates. CC BY-NC-SA asks to indicate
    changes.
  - "How to roll": `tbl: <Table> =?` rolls a table or a generator, `tbl: <Table> 2d10kh1 =?` rolls with advantage,
    `kl1` with disadvantage.
- **Articles** are named after the Juice table id, and some Juice tables share one: `pop/oracle.md` holds Yes/No and
  Next Scene (one instructions section), `pop/immersion.md` both Immersion tables, `smoothie/quest.md` Quest Start and
  Quest, and `smoothie/exploration.md` Wilderness and Dungeon (one "Exploration" section). Smoothie's "Examples" go
  to the articles of the generators they show.
- **Rerun.** The converter writes the whole folder. Deleting a file that is no longer produced is the implementer's
  choice, but ids and paths must stay stable for files that are. `convert.py` removes `.md` files in `pop/` and
  `smoothie/` that it no longer produces.

## Metagonist notation the converter writes

Everything rollable goes inside a fenced block whose info string is exactly `lonelog`. Every table and every generator
gets its own block, and a block that only defines one renders as an oracle card. The prose (instructions, examples) goes outside the block, as Markdown.

**Table.** An indented entry per row. Entries must cover the base expression without gaps or overlaps.

```lonelog
tbl: Pop: Quest Objective (1d10)
  1: Attain power from
  2: Destroy
  ...
  10: Survive
```

- Name: `<Version>: <Name>`, where Version is `Pop` or `Smoothie`. Names are unique across every pack a world links,
  so the prefix is required. The name must not contain dice (`2d`, `d6`), `(`, `)`, `{`, `}` or ` -> `, and must not
  end in the word `draw` (`tbl: X draw=?` is a card draw).
- Base expression: `1d6`, `1d10` or `1d20`, written exactly like that.
- Entry text is plain: strip `**` and `*`, replace `<br>` with a space, collapse whitespace, trim. Keep the text's
  case: Juice's own roller fills templates without changing case.
- An entry may roll on other tables: `{Table Name}` or `{Table Name <expr>}`, for example `{Pop: Name 3 1d10+10}`.
  These are rolled only by a generator request (`tbl: Pop: Name =?`). A plain table request writes the braces as they
  are. At most 4 levels deep, and a generator may produce at most 63 rolls.

**Generator.**

```lonelog
tbl: Pop: Quest (gen)
  Trait: Pop: Person Trait
  Person: Pop: Person
  ...
  Complication: Pop: Quest Complication
  => A {Trait} {Person}, concerned about {Motive}, asks you to {Objective} the {Description} {Focus} in the {Dungeon} of {Adjective} {Noun}, {Complication}.
```

- `Axis: Table` lines, at most 20, rolled in order. An optional last word overrides the expression:
  `Encounter: Pop: Wilderness Encounter 2d10kl1`.
- The axis name may not contain `:`, `{` or `}`. It is usually the Juice column header.
- `=> template`: Juice's `[**X**]` and `**X**` markers become `{X}`. Each `{X}` must name an axis. A Juice `aliases`
  entry (`Motive` → `Motive / Topic`) means the axis is called `Motive`. Markdown line breaks (two spaces and a newline)
  become one space, and the template is one line.
- A generator and a table may not share a name.

**What a player writes**, documented in each article:

| Juice | Metagonist |
|---|---|
| roll a table | `tbl: Pop: Random Event =?` (rolls entries that roll, too), or `tbl: Pop: Random Event 1d20 =?` (one die, the entry as written) |
| roll a generator | `tbl: Pop: Quest =?` |
| advantage / disadvantage | `tbl: Pop: Wilderness Encounter 2d10kh1 =?` / `2d10kl1` |
| a narrower die (Random Event without a companion) | `tbl: Pop: Random Event 1d10 =?` |
| likely / unlikely Yes/No | `tbl: Pop: Yes/No 2d6kh1 =?` / `2d6kl1` |

## Mapping

General rules:

- **Content columns.** Each content column becomes one table, named `<Version>: <Juice header> <column header>`
  unless the table below names it. Its die is the meta's `dice`. A row's number comes from the number column: `**N**`
  gives N, and `**0**` gives 10. With `*`, row i is number i.
- **Axis tables.** A table that only makes sense as part of a generator or a reference (a quest column, a name
  syllable, a treasure sub-column) gets `(gen-axis)` instead of its die: `tbl: Pop: Quest Objective (gen-axis)`. It is
  rolled with `1dN` (N its highest entry), or write the die first when it is not `1dN`: `(2d6 gen-axis)`. It stays
  out of the journal's table list and the palette, so players see the generator, not its parts. Tables that are useful
  alone (Color, Yes/No, Random Event) keep a plain die.
- **Two `#` columns** (Pop Color, Pop Challenge) split one d20 over two column pairs. The first pair is 1–10, the second
  11–20. Join them into one 1d20 table where the table below says so.
- **`colspans`** only shape the printed layout. Ignore them.
- **Italics as cross-references.** An italic entry that names a column of the same Juice table (`*Passage*`,
  `*Feature*`, `*Artisan*`), or a table that rolls on its own (`*Treasure*`), becomes a reference to that table,
  written `Passage: {Pop: Dungeon Passage}`. An italic entry that names a generator (`*Immersion*`, `*Challenge*`,
  `*Settlement*`, `*Dungeon*`) names it without resolving it: `Immersion (roll Pop: Immersion)`. The player rolls it
  next, as a consequence of the entry ([Decisions](#decisions)). Any other italics are plain text.
- **Colour swatches.** HTML `<span style="background-color:#C700C7">` cells are not table text. Drop them from the
  entries, and list the hex codes in a Markdown table in the article's prose.
- **Templates.** A meta template whose markers all name columns (of this table, or by `aliases`) becomes a generator.
  A template that is instructions (Dungeon, Wilderness, Settlement) becomes prose.

### Juice Pop

| Juice table | Tables | Generators and notes |
|---|---|---|
| `oracle` (2d6) | `Pop: Yes/No (1d6)`: 6 Yes, and … / 5 Yes, because … / 4 Yes, but … / 3 No, but … / 2 No, because … / 1 No, and … (the printed Roll column runs 6 to 1) | Likely `2d6kh1`, unlikely `2d6kl1`: their brackets list both dice, so doubles show. Neutral is `1d6` plus a follow-up `d: Doubles 1d6 =?`: when it equals the Yes/No die, that is doubles and a Random Event ([Decisions](#decisions)) |
| `next_scene` (1d6) | `Pop: Next Scene (1d6)` from the single list, in order. The Alter and Interrupt entries name what to roll next, without resolving it: `Alter (Add): add a symbol (roll Pop: Symbol)`, `Interrupt (Favorable): roll Pop: Random Event and Pop: Inspiration` | Prose: the Flow section |
| `random_event` (1d20) | `Pop: Random Event (1d20)` | Prose: doubles on a Yes/No trigger it; 11–20 are the companion; `1d10` without a companion |
| `name` (1d20) | `Pop: Name 1 Start (gen-axis)`: column 1 without the bracketed consonant, capitalized (`A`, `E`, `I`, `O`, `U`, `De`, …). `Pop: Name 1 (gen-axis)`: with it (`fa`, `pe`, `vi`, `no`, `su`, `de`, …). `Pop: Name 2 Start (gen-axis)`: column 2 capitalized. `Pop: Name 2 (gen-axis)`, `Pop: Name 3 (gen-axis)`. The names say `Start`, not `(start)`: a name may not contain parentheses | `Pop: Name (1d20)`: one entry per Template row, built from its pattern (see below). Roll with `tbl: Pop: Name =?` |
| `inspiration` (1d20) | `Pop: Inspiration Word 1`, `Pop: Inspiration Word 2` (the column with the empty header), `Pop: Symbol` | `Pop: Inspiration (gen)`: `First`, `Second`, `=> {First} {Second}` |
| `color` (1d20) | `Pop: Color (1d20)`: color_2 as 1–10, color_4 as 11–20 | Hex codes in the prose. `Pop: Color + Symbol (gen)`: `Color: Pop: Color`, `Symbol: Pop: Symbol`, `=> {Color} {Symbol}` (naming establishments) |
| `immersion_senses` + `immersion_context` (1d10) | `Pop: Sight`, `Pop: Sound`, `Pop: Smell`, `Pop: Touch` (the four sense columns), `Pop: Immersion Location`, `Pop: Immersion Emotion`, `Pop: Immersion Reason`. `Pop: Immersion Sense (1d10)`: `1-3: see something {Pop: Sight}`, `4-6: hear something {Pop: Sound}`, `7-8: smell something {Pop: Smell}`, `9-10: feel something {Pop: Touch}` | `Pop: Immersion (gen)`: `Sense`, `Location`, `Emotion`, `Reason`, `=> You {Sense} {Location} and it causes {Emotion} because {Reason}.` One article for both Juice tables |
| `dialogue` (1d10) | `Pop: Dialogue Tone`, `… Response`, `… Subject`, `… Subtext` | `Pop: Dialogue (gen)` with the meta template |
| `challenge` (1d10) | `Pop: Physical Skill (1d10)`, `Pop: Mental Skill (1d10)`, `Pop: Skill (1d20)` (physical 1–10, mental 11–20), `Pop: Challenge Obstacle`, `… Action`, `… Target` | `Pop: Challenge (gen)`: axes `Skill`, `Obstacle`, `Action`, `Target`, and the meta template without its last sentence ("If you fail …", which names Consequence). `Pop: Physical Challenge (gen)` and `Pop: Mental Challenge (gen)` swap the `Skill` axis for the d10 tables. Prose: the two-challenge method |
| `consequence` (1d20) | `Pop: Consequence (1d20)` | |
| `quest` (1d10) | `Pop: Quest Objective`, `… Description`, `… Focus`, `… Complication` | `Pop: Side Quest (gen)`: Objective, Description, Focus, `=> {Objective} the {Description} {Focus}.` `Pop: Quest with Complication (gen)`: adds `, {Complication}.` `Pop: Quest (gen)`: the meta template with ten axes from Quest, Person and Location (the "full quest") |
| `person` (1d10) | `Pop: Person Trait`, `Pop: Person`, `Pop: Person Motive` (header `Motive / Topic`, alias `Motive`) | `Pop: NPC (gen)`: `=> A {Trait} {Person}, concerned about {Motive}` |
| `location` (1d10) | `Pop: Dungeon Type` (header `Dungeon`), `Pop: Location Adjective`, `Pop: Location Noun` | `Pop: Location (gen)`: `=> {Dungeon} of {Adjective} {Noun}` |
| `settlement` (1d10) | `Pop: Settlement Name First`, `Pop: Settlement Name Second` (the column with the empty header, lowercased: Juice's example joins "Lost" and "wood" into "Lostwood"), `Pop: Establishment`, `Pop: Artisan`, `Pop: News` | `Pop: Settlement Name (gen)`: `=> {First}{Second}`. Prose: the meta template (1d6 establishments, each named with Color + Symbol, News on arrival). The establishment count stays a separate `d: Establishments 1d6 =?` |
| `wilderness` (1d10) | `Pop: Wilderness Description`, `Pop: Environment` (keep the order: it is the ladder), `Pop: Wilderness Encounter` (`*Feature*` → `Feature: {Pop: Wilderness Feature}`), `Pop: Wilderness Feature`, `Pop: Ladder` | `Pop: Wilderness Start (gen)`: Description, Environment, `=> {Description} {Environment}`. `Pop: Next Wilderness Area Early (gen)`: Ladder, Description, `Encounter: Pop: Wilderness Encounter 2d10kl1`. `Pop: Next Wilderness Area Late (gen)`: the same with `2d10kh1`. Both fill `=> {Ladder}, {Description}. Encounter: {Encounter}.`. Prose: the ladder (the player moves along the Environment table), doubles switch early to late |
| `dungeon` (1d10) | `Pop: Next Area` (`*Passage*` → `Passage: {Pop: Dungeon Passage}`), `Pop: Dungeon Passage`, `Pop: Dungeon Encounter` (`*Feature*` → `Feature: {Pop: Dungeon Feature}`), `Pop: Dungeon Feature` | `Pop: Dungeon Early (gen)`: `Next Area: Pop: Next Area 2d10kl1`, `Encounter: Pop: Dungeon Encounter 2d10kl1`, `=> {Next Area}. Encounter: {Encounter}.` `Pop: Dungeon Late (gen)`: `kh1`. Prose: the meta template, doubles, the objective and keys note |
| `treasure` (1d6, `^` rows) | Per category C (Trinket, Treasure, Document, Accessory, Weapon, Armor), one 1d6 table for each of its three sub-columns, named `Pop: <C> <sub-header>` (`Pop: Trinket Quality`, `Pop: Trinket Material`, `Pop: Trinket Type`, `Pop: Treasure Container`, …). Category k is rows 7k–7k+6 of the column files: the first row is the bold sub-header, then six entries | `Pop: Treasure (1d6)`: `k: <C>: {Pop: <C> <h1>} {Pop: <C> <h2>} {Pop: <C> <h3>}`. Roll with `tbl: Pop: Treasure =?` (4d6 in all) |

**Pop Name patterns.** A Template cell (`` `123-i` ``, without its backticks and spaces) becomes an entry built from
references, following `pop/tables/name/roll.py`:

- **Digits**, in order: the first digit uses the `Start` table of its column (`Pop: Name 1 Start` or
  `Pop: Name 2 Start`). The later digits use `Pop: Name 1`, `Pop: Name 2` and `Pop: Name 3`. Column 3 never starts a
  pattern.
- **A trailing `-` on the last 3**: `{Pop: Name 3 1d10}`, the top half.
- **A trailing `+` on the last 3**: `{Pop: Name 3 1d10+10}`, the bottom half.
- **A trailing letter** `o`, `a` or `i` is written after the references.

| Template | Entry |
|---|---|
| `12o` | `{Pop: Name 1 Start}{Pop: Name 2}o` |
| `23-` | `{Pop: Name 2 Start}{Pop: Name 3 1d10}` |
| `111` | `{Pop: Name 1 Start}{Pop: Name 1}{Pop: Name 1}` |
| `123+` | `{Pop: Name 1 Start}{Pop: Name 2}{Pop: Name 3 1d10+10}` |

Juice's roller capitalizes the first letter. The `Start` tables do that, so the generated name needs no case change.
The `(f)a` rule (the consonant only when the chunk does not start the name) is what the split between `Pop: Name 1`
and `Pop: Name 1 Start` expresses.

### Juice Smoothie

Every Smoothie table except Oracle, Inspiration and Color has a template that names its columns exactly, so it maps
directly: one table per column, and a generator with the meta template.

| Juice table | Tables | Generator |
|---|---|---|
| `oracle` (2d6) | `Smoothie: Yes/No (1d6)` as Pop's | none. Likely `2d6kh1`, unlikely `2d6kl1`, neutral `1d6`. Smoothie has no random events |
| `inspiration` (1d20) | `Smoothie: Inspiration` | |
| `color` (1d20) | `Smoothie: Color` | hex codes in the prose |
| `name` (1d20) | `Smoothie: Name 1`, `Smoothie: Name 2`, `Smoothie: Name 3` | `Smoothie: Name (gen)`: axes `First`, `Second`, `Third`, `=> {First}{Second}{Third}` (the meta template `[**1**][**2**][**3**]` with the axes renamed: names that are only digits are allowed, but read badly in results) |
| `situation` (1d20) | `Smoothie: Atmosphere`, `Smoothie: Situation Location`, `… Action`, `… Subject`, and `Smoothie: Situation Prompt` for the `Situation` column (`Smoothie: Situation` is the generator) | `Smoothie: Situation (gen)`, meta template |
| `quest_start` (1d6) | one per column, `Smoothie: Start <column>` | `Smoothie: Quest Start (gen)`, meta template |
| `quest_offer` (1d10) | one per column, `Smoothie: Quest <column>` | `Smoothie: Quest (gen)`, meta template |
| `wilderness` (1d20) | `Smoothie: Wilderness Description`, `Smoothie: Wilderness Environment` | `Smoothie: Wilderness (gen)`, meta template |
| `dungeon` (1d20) | `Smoothie: Dungeon Description`, `Smoothie: Dungeon Area` | `Smoothie: Dungeon (gen)`, meta template |
| `conversation` (1d20) | `Smoothie: Conversation Information`, `Smoothie: Conversation Subject` | `Smoothie: Conversation (gen)`, meta template |

### Article prose

Each article starts with the matching section of `instructions.md`: the text under its `####` heading up to the next
heading. Drop the Homebrewery syntax (`{{wide`, `}}`, `:`, `::`, `\page`, `<style>` blocks).

**Examples are illustrations, never requests.** A `=?` line in a pack article is a real request: the platform would
roll it with fresh dice, and the example would no longer show what the text describes. Rewrite each Juice example
(`d: 2d6 -> 1 6 -> No, And...`) in a second `lonelog` block as an illustration: the Metagonist expression with the
example's own dice in brackets and **no `=` total**. An illustration is never resolved, signed or checked as a
hand-written result; the notepad draws the dice with their flags
("Illustrations" in the Metagonist repository's `docs/specs/rolls-and-tables.md`).

- **One table.** The table name, the expression, every die in roll order with its add-on flag, and the entry:

  ```lonelog
  tbl: Pop: Yes/No 2d6kl1[1, 6d] -> No, And...
  ```

  `kh1`/`kl1` mark the die they drop with `d` (`2d6kl1[1, 6d]` keeps the 1). Write every die of the expression: a
  missing or extra result shows a question mark and the warning `illustration_mismatch`.
- **A generator.** The hand-written Lonelog generator form: the header with only the name (no `->`), one indented line
  per axis with its die and entry, and the filled template as a `=>` line:

  ```lonelog
  tbl: Pop: Quest
    Objective: 1d10[9] -> Rescue
    Description: 1d10[1] -> abandoned
    Focus: 1d10[10] -> villain
  => Rescue the abandoned villain.
  ```

  The axis label may not contain `:`, so a nested roll (Treasure's sub-tables, Name's syllables) is labelled with its
  column header (`Quality: 1d6[1] -> Dusty`), not the prefixed table name.
- **Dice from the example.** Use the numbers Juice's example shows. When it shows only the result, pick the dice that
  give it, in the table's own expression. Never invent a result the dice cannot give.
- The "How to roll" lines of `introduction.md` stay inline code in prose (`` `tbl: Pop: Quest =?` ``), outside any
  `lonelog` block, so nothing is rolled when the pack is read.

## Validation

The converter checks its own output before writing:

- **Tables.**
  - Every table's entries cover 1..N of its die exactly.
  - Every name is unique across both versions and has the prefix.
  - No name breaks the naming rules above.
- **Generators.**
  - Every axis names a table the converter wrote.
  - Every `{X}` in a template names an axis.
  - At most 20 axes, and at most 63 rolls in the worst case.
- **References.** Every reference names a table the converter wrote, at most 4 levels deep.
- **No requests.** No `lonelog` block of the output holds `=?`, and every bracketed example has as many results as its
  expression has dice and no `=` total.
- **Coverage.** A test rolls each generator with Juice's own `roll.py` semantics and compares the shape: the same
  columns are rolled, and the template fills.

After pushing, the pack's lint and a world that links it should show no `invalid_block` for any Juice table.

## Decisions

- **Neutral Yes/No.** Juice reads the left die of 2d6, so doubles can trigger a Random Event on every question. Dice
  notation has no "keep the first die", so a neutral question is `tbl: Pop: Yes/No =?` (`1d6`) followed by
  `d: Doubles 1d6 =?`. When the second die equals the first, that is doubles: roll `tbl: Pop: Random Event =?`. The
  odds are Juice's (1 in 6). Likely and unlikely questions (`2d6kh1`, `2d6kl1`) show both dice, so they need no
  follow-up. Smoothie has no Random Events and no follow-up.
- **Generators that roll generators.** References (`{…}`) name tables only. An entry that leads to a generator names it
  in plain text instead, and the player rolls it next: `Immersion (roll Pop: Immersion)` in an encounter, `roll Pop:
  Random Event and Pop: Inspiration` in Next Scene's Interrupt.
