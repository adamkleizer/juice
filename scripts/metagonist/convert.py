#!/usr/bin/env python3
"""convert.py — turn the Juice Oracle tables into a Metagonist pack.

  python3 scripts/metagonist/convert.py            # writes metagonist/
  python3 scripts/metagonist/convert.py --check    # validates, writes nothing

Reads pop/ and smoothie/ (table metas and columns) and
instructions/homebrewery/instructions.md (the prose), and writes the pack
folder metagonist/ at the repository root: introduction.md, pop/*.md and
smoothie/*.md, each with front matter, a `lonelog` block that defines the
tables and generators, the rolls a player writes, and the Juice prose with
its examples rewritten as illustrations.

The mapping, the notation and the validation rules are described in
scripts/metagonist/juice-converter.md. Everything is checked before a file
is written; any problem stops the run with a list of errors.
"""

import argparse
import hashlib
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "metagonist"
INSTRUCTIONS = ROOT / "instructions" / "homebrewery" / "instructions.md"

AUTHOR = "thunder9861"
SOURCE = "https://thunder9861.itch.io/juice-oracle"
DEED = "https://creativecommons.org/licenses/by-nc-sa/4.0/"

MAX_AXES = 20
MAX_ROLLS = 63
MAX_DEPTH = 4

EXPR = re.compile(r"^(\d*)d(\d+)(?:k([hl])1)?([+-]\d+)?$")
REF = re.compile(r"\{([^{}]+)\}")


class ConvertError(Exception):
    pass


# --------------------------------------------------------------------------
# model


@dataclass
class Table:
    name: str
    die: int                      # the base expression is 1d<die>
    entries: list                 # [(lo, hi, text)]
    axis: bool = False            # (gen-axis): out of the table list and palette
    label: str = ""               # axis label when rolled as a nested reference
    desc: str = ""                # "How to roll" text (plain tables only)

    def header(self):
        return f"tbl: {self.name} ({'gen-axis' if self.axis else f'1d{self.die}'})"

    def lookup(self, n):
        for lo, hi, text in self.entries:
            if lo <= n <= hi:
                return text
        raise ConvertError(f"{self.name}: no entry for {n}")

    def find(self, text):
        """The number of the entry whose text is `text` (case ignored)."""
        for lo, _, t in self.entries:
            if t.lower() == text.lower():
                return lo
        raise ConvertError(f"{self.name}: no entry reads {text!r}")


@dataclass
class Gen:
    name: str
    axes: list                    # [(axis, table name, expression or None)]
    template: str
    desc: str = ""


@dataclass
class Il:
    """An illustration block: rendered from dice, never rolled."""
    items: list                   # ("gen", name, dice) | ("tbl", name, expr, dice) | ("d", label, expr, dice)
    before: str = ""              # prose before the block
    after: str = ""               # prose after the block


@dataclass
class Article:
    path: str                     # relative to OUT, e.g. "pop/quest.md"
    title: str
    defs: list                    # Table and Gen, in card order
    intro: str = ""               # prose before the card
    sections: list = field(default_factory=list)   # [(instructions section path, [Il|None], text replacements)]
    extra: str = ""               # prose after the Juice sections
    rolls: list = field(default_factory=list)      # extra (request, description) lines


# --------------------------------------------------------------------------
# reading Juice


def load_meta(version, tid):
    return json.loads((ROOT / version / "tables" / tid / f"{tid}.json").read_text(encoding="utf-8"))


def is_number_column(rows):
    return rows == "*" or (isinstance(rows, list)
                           and all(re.fullmatch(r"\*\*\d+\*\*", r) for r in rows))


def col(version, tid, idx):
    """A content column as [(number, raw text)]: the number comes from the
    nearest number column to its left (`**0**` is 10, `*` is 1..N)."""
    meta = load_meta(version, tid)
    ref = meta["rows"][idx]
    if isinstance(ref, list):     # a single-column table's own values
        return list(enumerate(ref, 1))
    data = json.loads((ROOT / version / "tables" / tid / "json" / ref).read_text(encoding="utf-8"))
    values = data["rows"]
    nums = list(range(1, len(values) + 1))
    for j in range(idx - 1, -1, -1):
        rows = meta["rows"][j]
        if is_number_column(rows):
            if isinstance(rows, list):
                nums = [int(r.strip("*")) or 10 for r in rows]
            break
    if len(nums) != len(values):
        raise ConvertError(f"{version}/{tid} column {idx}: {len(values)} rows, {len(nums)} numbers")
    return list(zip(nums, values))


def column_file(version, tid, name):
    return json.loads((ROOT / version / "tables" / tid / "json" / name).read_text(encoding="utf-8"))


def clean(text):
    text = re.sub(r"<br\s*/?>", " ", text)
    text = text.replace("&nbsp;", " ").replace("**", "").replace("*", "")
    return re.sub(r"\s+", " ", text).strip()


def xref(raw, refs):
    """Italic cross-references: `*Word*` naming a table becomes
    `Word: {Table}`; naming a generator, `Word (roll Generator)`."""
    def sub(m):
        word = m.group(1)
        if word not in refs:
            return word
        kind, name = refs[word]
        return f"{word}: {{{name}}}" if kind == "tbl" else f"{word} (roll {name})"
    return re.sub(r"\*([^*]+)\*", sub, raw)


def template(meta_template):
    """A meta template as one line: `[**X**]` and `**X**` become `{X}`."""
    t = re.sub(r"\[\*\*(.+?)\*\*\]", r"{\1}", meta_template)
    t = re.sub(r"\*\*(.+?)\*\*", r"{\1}", t)
    return re.sub(r"\s+", " ", t).strip()


def swatches(rows):
    out = []
    for r in rows:
        m = re.search(r"background-color:\s*(#[0-9A-Fa-f]{6})", r)
        if not m:
            raise ConvertError(f"no colour in swatch {r!r}")
        out.append(m.group(1).upper())
    return out


def mk(name, pairs, *, axis=False, label="", refs=None, transform=None, die=None, desc=""):
    entries = []
    for n, raw in pairs:
        text = clean(xref(raw, refs or {}))
        if transform:
            text = transform(text)
        entries.append((n, n, text))
    entries.sort()
    return Table(name, die or max(e[1] for e in entries), entries, axis, label, desc)


def renumber(pairs, offset):
    return [(n + offset, v) for n, v in pairs]


# --------------------------------------------------------------------------
# Juice Pop


def pop_articles():
    V = "pop"
    arts = []
    gen_refs = {
        "Immersion": ("gen", "Pop: Immersion"),
        "Challenge": ("gen", "Pop: Challenge"),
        "Settlement": ("gen", "Pop: Settlement Name"),
        "Dungeon": ("gen", "Pop: Dungeon Early"),
        "Treasure": ("tbl", "Pop: Treasure"),
    }

    # Yes/No & Next Scene ----------------------------------------------------
    yes_no = mk("Pop: Yes/No", col(V, "oracle", 1), label="Answer",
                desc="a neutral question (one die)")
    next_scene = {
        "Alter (Add)": "Alter (Add): add a symbol (roll Pop: Symbol)",
        "Alter (Remove)": "Alter (Remove): remove a symbol (roll Pop: Symbol)",
        "Interrupt (Favorable)": "Interrupt (Favorable): roll Pop: Random Event and Pop: Inspiration",
        "Interrupt (Unfavorable)": "Interrupt (Unfavorable): roll Pop: Random Event and Pop: Inspiration",
    }
    scene = mk("Pop: Next Scene", col(V, "next_scene", 0), label="Next Scene",
               transform=lambda t: next_scene.get(t, t),
               desc="does something change the scene you expect?")
    arts.append(Article(
        "pop/oracle.md", "Pop: Yes/No & Next Scene", [yes_no, scene],
        sections=[(("Juice Pop Tables", "Yes/No & Next Scene"), [Il(
            [("tbl", "Pop: Yes/No", "1d6", [1]), ("d", "Doubles", "1d6", [6])],
            before="*Is the tavern busy?* A neutral question: one die, and the follow-up die for doubles.",
            after="> Nope, you are the only one here. The barkeep was considering closing for the night.")], [])],
        extra=NEUTRAL_NOTE + "\n\n" + flow_part("pop"),
        rolls=[("tbl: Pop: Yes/No 2d6kh1 =?", "a likely question (the higher of two dice)"),
               ("tbl: Pop: Yes/No 2d6kl1 =?", "an unlikely question (the lower of two dice)"),
               ("d: Doubles 1d6 =?", "after a neutral question: the same number as the Yes/No die means "
                                     "doubles, so roll `tbl: Pop: Random Event =?`")]))

    # Random Event -----------------------------------------------------------
    arts.append(Article(
        "pop/random_event.md", "Pop: Random Event",
        [mk("Pop: Random Event", col(V, "random_event", 1), label="Random Event",
            desc="doubles on a Yes/No question")],
        sections=[(("Juice Pop Tables", "Random Event"), [], [])],
        rolls=[("tbl: Pop: Random Event 1d10 =?", "without a companion: only rows 1 to 10")]))

    # Name -------------------------------------------------------------------
    templates = col(V, "name", 1)
    syl = {d: col(V, "name", i) for d, i in (("1", 2), ("2", 3), ("3", 4))}

    def no_consonant(t):
        return re.sub(r"^\((.)\)", "", t)

    def with_consonant(t):
        return re.sub(r"^\((.)\)", r"\1", t)

    name_tables = [
        mk("Pop: Name 1 Start", syl["1"], axis=True, label="1",
           transform=lambda t: no_consonant(t).capitalize()),
        mk("Pop: Name 1", syl["1"], axis=True, label="1", transform=with_consonant),
        mk("Pop: Name 2 Start", syl["2"], axis=True, label="2", transform=str.capitalize),
        mk("Pop: Name 2", syl["2"], axis=True, label="2"),
        mk("Pop: Name 3", syl["3"], axis=True, label="3"),
    ]
    name = mk("Pop: Name", templates, label="Name", transform=name_entry,
              desc="a name: the row picks the pattern, then each syllable is rolled")
    arts.append(Article(
        "pop/name.md", "Pop: Name", [name] + name_tables,
        sections=[(("Juice Pop Tables", "Name"), [
            Il([("gen", "Pop: Name", [19, 1, 6, 1])], before="Row 19 is the pattern `123-i`:"),
            Il([("gen", "Pop: Name", [11, 2, 9, 5])], before="Row 11 is the pattern `111`:")], [])]))

    # Inspiration --------------------------------------------------------------
    word1 = mk("Pop: Inspiration Word 1", col(V, "inspiration", 1), axis=True, label="First")
    word2 = mk("Pop: Inspiration Word 2", col(V, "inspiration", 2), axis=True, label="Second")
    symbol = mk("Pop: Symbol", col(V, "inspiration", 3), label="Symbol",
                desc="a noun open to interpretation: an establishment, a monster, an omen")
    inspiration = Gen("Pop: Inspiration", [("First", word1.name, None), ("Second", word2.name, None)],
                      "{First} {Second}", "a pair of words when you are stuck")
    arts.append(Article(
        "pop/inspiration.md", "Pop: Inspiration", [inspiration, symbol, word1, word2],
        sections=[(("Juice Pop Tables", "Inspiration"), [
            Il([("gen", "Pop: Inspiration", [8, 17])]),
            Il([("gen", "Pop: Color + Symbol", [10, 3])], before="*What is the name of the tavern?*",
               after="> The Frosted Dagger")], [])]))

    # Color ------------------------------------------------------------------
    color = mk("Pop: Color", col(V, "color", 2) + col(V, "color", 5), label="Color",
               desc="a colour with a descriptive adjective")
    color_symbol = Gen("Pop: Color + Symbol", [("Color", color.name, None), ("Symbol", symbol.name, None)],
                       "{Color} {Symbol}", "a name for an establishment")
    hexes = swatches([v for _, v in col(V, "color", 1) + col(V, "color", 4)])
    arts.append(Article(
        "pop/color.md", "Pop: Color", [color, color_symbol],
        sections=[(("Juice Pop Tables", "Color"), [], [])],
        extra=color_prose(color, hexes)))

    # Immersion --------------------------------------------------------------
    senses = [("Sight", "see", 1), ("Sound", "hear", 2), ("Smell", "smell", 3), ("Touch", "feel", 4)]
    sense_tables = [mk(f"Pop: {n}", col(V, "immersion_senses", i), axis=True, label=n)
                    for n, _, i in senses]
    ranges = [(1, 3), (4, 6), (7, 8), (9, 10)]
    sense = Table("Pop: Immersion Sense", 10,
                  [(lo, hi, f"{verb} something {{Pop: {n}}}") for (lo, hi), (n, verb, _) in zip(ranges, senses)],
                  axis=True, label="Sense")
    context = [mk(f"Pop: Immersion {h}", col(V, "immersion_context", i), axis=True, label=h)
               for i, h in ((1, "Location"), (2, "Emotion"), (3, "Reason"))]
    immersion = Gen("Pop: Immersion",
                    [("Sense", sense.name, None)] + [(t.label, t.name, None) for t in context],
                    "You {Sense} {Location} and it causes {Emotion} because {Reason}.",
                    "what your character sees, hears, smells or feels")
    arts.append(Article(
        "pop/immersion.md", "Pop: Immersion", [immersion, sense] + sense_tables + context,
        sections=[(("Juice Pop Tables", "Immersion"), [Il([("gen", "Pop: Immersion", [4, 2, 2, 1, 9])])], [])]))

    # Dialogue -----------------------------------------------------------------
    meta = load_meta(V, "dialogue")
    dia = [mk(f"Pop: Dialogue {meta['columns'][i]}", col(V, "dialogue", i), axis=True, label=meta["columns"][i])
           for i in range(1, 5)]
    dialogue = Gen("Pop: Dialogue", [(t.label, t.name, None) for t in dia], template(meta["template"]),
                   "what an NPC says")
    arts.append(Article(
        "pop/dialogue.md", "Pop: Dialogue", [dialogue] + dia,
        sections=[(("Juice Pop Tables", "Dialog"), [Il([("gen", "Pop: Dialogue", [4, 2, 3, 5])])], [])]))

    # Challenge ----------------------------------------------------------------
    physical = col(V, "challenge", 1)
    mental = col(V, "challenge", 3)
    phys_t = mk("Pop: Physical Skill", physical, label="Skill", desc="a physical skill")
    ment_t = mk("Pop: Mental Skill", renumber(mental, -10), label="Skill", desc="a mental skill")
    skill_t = mk("Pop: Skill", physical + mental, label="Skill", desc="any skill: physical 1-10, mental 11-20")
    # numbered by the second # column (11-20) in print, rolled 1d10
    parts = [mk(f"Pop: Challenge {h}", renumber(col(V, "challenge", i), -10), axis=True, label=h)
             for i, h in ((4, "Obstacle"), (5, "Action"), (6, "Target"))]
    chal_template = template(load_meta(V, "challenge")["template"].split("If you fail")[0])

    def challenge(name, skill, desc):
        return Gen(name, [("Skill", skill.name, None)] + [(t.label, t.name, None) for t in parts],
                   chal_template, desc)
    arts.append(Article(
        "pop/challenge.md", "Pop: Challenge",
        [challenge("Pop: Challenge", skill_t, "a challenge with any skill"),
         challenge("Pop: Physical Challenge", phys_t, "a challenge with a physical skill"),
         challenge("Pop: Mental Challenge", ment_t, "a challenge with a mental skill"),
         skill_t, phys_t, ment_t] + parts,
        sections=[(("Juice Pop Tables", "Challenge"), [Il([
            ("gen", "Pop: Physical Challenge", [6, 4, 8, 6]),
            ("gen", "Pop: Mental Challenge", [7, 10, 6, 7])])], [])]))

    # Consequence --------------------------------------------------------------
    arts.append(Article(
        "pop/consequence.md", "Pop: Consequence",
        [mk("Pop: Consequence", col(V, "consequence", 1), label="Consequence",
            desc="when you fail a challenge")],
        sections=[(("Juice Pop Tables", "Consequence"), [Il([("tbl", "Pop: Consequence", "1d20", [19])])], [])]))

    # Person, Location, Quest ----------------------------------------------------
    trait = mk("Pop: Person Trait", col(V, "person", 1), axis=True, label="Trait")
    person = mk("Pop: Person", col(V, "person", 2), axis=True, label="Person")
    motive = mk("Pop: Person Motive", col(V, "person", 3), axis=True, label="Motive")
    npc = Gen("Pop: NPC", [("Trait", trait.name, None), ("Person", person.name, None),
                           ("Motive", motive.name, None)],
              "A {Trait} {Person}, concerned about {Motive}", "a person and what concerns them")
    arts.append(Article("pop/person.md", "Pop: Person", [npc, trait, person, motive],
                        intro=SPLIT_NOTE % "Person"))

    dungeon_type = mk("Pop: Dungeon Type", col(V, "location", 1), axis=True, label="Dungeon")
    adjective = mk("Pop: Location Adjective", col(V, "location", 2), axis=True, label="Adjective")
    noun = mk("Pop: Location Noun", col(V, "location", 3), axis=True, label="Noun")
    location = Gen("Pop: Location", [("Dungeon", dungeon_type.name, None), ("Adjective", adjective.name, None),
                                     ("Noun", noun.name, None)],
                   "{Dungeon} of {Adjective} {Noun}", "a dungeon and its name")
    arts.append(Article("pop/location.md", "Pop: Location", [location, dungeon_type, adjective, noun],
                        intro=SPLIT_NOTE % "Location"))

    quest_cols = [mk(f"Pop: Quest {h}", col(V, "quest", i), axis=True, label=h)
                  for i, h in ((1, "Objective"), (2, "Description"), (3, "Focus"), (4, "Complication"))]
    q = {t.label: t.name for t in quest_cols}
    axes_by_name = {"Trait": trait.name, "Person": person.name, "Motive": motive.name,
                    "Dungeon": dungeon_type.name, "Adjective": adjective.name, "Noun": noun.name, **q}
    full_template = template(load_meta(V, "quest")["template"])
    full_axes = [(a, axes_by_name[a], None) for a in markers(full_template)]
    side = Gen("Pop: Side Quest", [(a, q[a], None) for a in ("Objective", "Description", "Focus")],
               "{Objective} the {Description} {Focus}.", "a simple side quest (3 dice)")
    compl = Gen("Pop: Quest with Complication",
                [(a, q[a], None) for a in ("Objective", "Description", "Focus", "Complication")],
                "{Objective} the {Description} {Focus}, {Complication}.", "a quest with a complication (4 dice)")
    full = Gen("Pop: Quest", full_axes, full_template, "a quest giver, a quest and a destination (10 dice)")
    arts.append(Article(
        "pop/quest.md", "Pop: Quest", [full, side, compl] + quest_cols,
        sections=[(("Juice Pop Tables", "Quest"), [
            Il([("gen", "Pop: Side Quest", [9, 1, 10])]),
            Il([("gen", "Pop: Quest with Complication", [7, 5, 1, 8])]),
            Il([("gen", "Pop: Quest", [10, 7, 2, 3, 1, 9, 3, 6, 4, 3])])], [])]))

    # Settlement ----------------------------------------------------------------
    first = mk("Pop: Settlement Name First", col(V, "settlement", 1), axis=True, label="First")
    second = mk("Pop: Settlement Name Second", col(V, "settlement", 2), axis=True, label="Second",
                transform=str.lower)
    est = mk("Pop: Establishment", col(V, "settlement", 3), label="Establishment",
             refs={"Artisan": ("tbl", "Pop: Artisan")}, desc="an establishment (an Artisan rolls the artisan too)")
    artisan = mk("Pop: Artisan", col(V, "settlement", 4), label="Artisan", desc="an artisan")
    news = mk("Pop: News", col(V, "settlement", 5), label="News", desc="the news when you arrive")
    sname = Gen("Pop: Settlement Name", [("First", first.name, None), ("Second", second.name, None)],
                "{First}{Second}", "a settlement's name")
    arts.append(Article(
        "pop/settlement.md", "Pop: Settlement", [sname, est, artisan, news, first, second],
        sections=[(("Juice Pop Tables", "Settlement"), [Il([
            ("gen", "Pop: Settlement Name", [3, 10]),
            ("d", "Establishments", "1d6", [2]),
            ("tbl", "Pop: Establishment", "1d10", [8]),
            ("gen", "Pop: Color + Symbol", [14, 19]),
            ("tbl", "Pop: Establishment", "1d10", [7]),
            ("gen", "Pop: Color + Symbol", [6, 8]),
            ("tbl", "Pop: News", "1d10", [5])],
            after="> Lostwood has a Temple of the Midnight Snake and the Electric Dragon Messenging Service.")], [])],
        intro=("Settlements have 1d6 establishments. Name each establishment with `tbl: Pop: Color + Symbol =?`, "
               "and roll the news when you enter a settlement."),
        rolls=[("d: Establishments 1d6 =?", "how many establishments the settlement has"),
               ("tbl: Pop: Color + Symbol =?", "a name for each establishment")]))

    # Wilderness ------------------------------------------------------------------
    wrefs = dict(gen_refs, Feature=("tbl", "Pop: Wilderness Feature"))
    wdesc = mk("Pop: Wilderness Description", col(V, "wilderness", 1), axis=True, label="Description")
    env = mk("Pop: Environment", col(V, "wilderness", 2), label="Environment",
             desc="an environment; the table is the ladder, in order")
    wenc = mk("Pop: Wilderness Encounter", col(V, "wilderness", 3), label="Encounter", refs=wrefs,
              desc="an encounter (add `2d10kl1` early, `2d10kh1` late)")
    wfeat = mk("Pop: Wilderness Feature", col(V, "wilderness", 4), axis=True, label="Feature")
    ladder = mk("Pop: Ladder", col(V, "wilderness", 5), axis=True, label="Ladder")
    wstart = Gen("Pop: Wilderness Start", [("Description", wdesc.name, None), ("Environment", env.name, None)],
                 "{Description} {Environment}", "the area you start in")

    def next_area(name, keep, desc):
        return Gen(name, [("Ladder", ladder.name, None), ("Description", wdesc.name, None),
                          ("Encounter", wenc.name, f"2d10k{keep}1")],
                   "{Ladder}, {Description}. Encounter: {Encounter}.", desc)
    arts.append(Article(
        "pop/wilderness.md", "Pop: Wilderness",
        [wstart, next_area("Pop: Next Wilderness Area Early", "l", "the next area, until the encounter rolls doubles"),
         next_area("Pop: Next Wilderness Area Late", "h", "the next area, after the encounter rolled doubles"),
         env, wenc, wdesc, wfeat, ladder],
        sections=[(("Juice Pop Tables", "Wilderness Exploration"), [Il([
            ("gen", "Pop: Wilderness Start", [2, 5]),
            ("gen", "Pop: Next Wilderness Area Early", [8, 9, 4, 7]),
            ("gen", "Pop: Next Wilderness Area Early", [1, 6, 2, 5]),
            ("gen", "Pop: Next Wilderness Area Early", [6, 8, 3, 3]),
            ("gen", "Pop: Next Wilderness Area Late", [4, 7, 1, 5]),
            ("gen", "Pop: Next Wilderness Area Late", [2, 3, 8, 9])],
            after=("> Haunted Grassland, then Dying Forest (down 1), Shadowed Hills (up 2), Verdant Hills (same), "
                   "Vast Cavern (up 1) and Luminous Mountains (up 1). The third encounter rolled doubles, so the "
                   "last two areas roll with advantage."))],
            [(WILDERNESS_EXAMPLE, "Example:\n\n```\n```\n\n")])]))

    # Dungeon ----------------------------------------------------------------
    drefs = dict(gen_refs, Passage=("tbl", "Pop: Dungeon Passage"), Feature=("tbl", "Pop: Dungeon Feature"))
    narea = mk("Pop: Next Area", col(V, "dungeon", 1), label="Next Area", refs=drefs,
               desc="the next area (add `2d10kl1` early, `2d10kh1` late)")
    passage = mk("Pop: Dungeon Passage", col(V, "dungeon", 2), axis=True, label="Passage")
    denc = mk("Pop: Dungeon Encounter", col(V, "dungeon", 3), label="Encounter", refs=drefs,
              desc="an encounter (add `2d10kl1` early, `2d10kh1` late)")
    dfeat = mk("Pop: Dungeon Feature", col(V, "dungeon", 4), axis=True, label="Feature")

    def dungeon(name, keep, desc):
        return Gen(name, [("Next Area", narea.name, f"2d10k{keep}1"), ("Encounter", denc.name, f"2d10k{keep}1")],
                   "{Next Area}. Encounter: {Encounter}.", desc)
    arts.append(Article(
        "pop/dungeon.md", "Pop: Dungeon",
        [dungeon("Pop: Dungeon Early", "l", "the next area, until the next area rolls doubles"),
         dungeon("Pop: Dungeon Late", "h", "the next area, after the next area rolled doubles"),
         narea, denc, passage, dfeat],
        sections=[(("Juice Pop Tables", "Dungeon Exploration"), [], [("Example:\n\n- \n\n", "")])],
        intro=template(load_meta(V, "dungeon")["template"]).replace("{", "**").replace("}", "**")))

    # Treasure ----------------------------------------------------------------
    files = [column_file(V, "treasure", f"treasure_{i}.json")["rows"] for i in range(1, 5)]
    cat_entries, subtables = [], []
    for k in range(len(files[0]) // 7):
        cat = clean(files[0][7 * k])
        names = []
        for f in files[1:]:
            sub = clean(f[7 * k])
            t = mk(f"Pop: {cat} {sub}", list(enumerate(f[7 * k + 1:7 * k + 7], 1)), axis=True, label=sub)
            subtables.append(t)
            names.append(f"{{{t.name}}}")
        cat_entries.append((k + 1, k + 1, f"{cat}: {' '.join(names)}"))
    treasure = Table("Pop: Treasure", 6, cat_entries, label="Treasure",
                     desc="an object or treasure: the category and its three columns (4d6 in all)")
    arts.append(Article(
        "pop/treasure.md", "Pop: Treasure", [treasure] + subtables,
        sections=[(("Juice Pop Tables", "Treasure"), [], [])]))
    return arts


def name_entry(code):
    """A Pop Name Template cell (`123-i`) as references, per pop/tables/name/roll.py."""
    m = re.fullmatch(r"([123]+)([-+]?)([oai]?)", code.strip("`").replace(" ", ""))
    if not m:
        raise ConvertError(f"Pop: Name: unrecognized pattern {code!r}")
    digits, half, suffix = list(m.group(1)), m.group(2), m.group(3)
    if digits[0] == "3":
        raise ConvertError(f"Pop: Name: pattern {code!r} starts with column 3")
    if half and digits[-1] != "3":
        raise ConvertError(f"Pop: Name: pattern {code!r}: +/- applies only to a 3")
    parts = []
    for k, d in enumerate(digits):
        ref = f"Pop: Name {d}" + (" Start" if k == 0 else "")
        if half and k == len(digits) - 1:
            ref += " 1d10" if half == "-" else " 1d10+10"
        parts.append(f"{{{ref}}}")
    return "".join(parts) + suffix


def markers(t):
    return re.findall(r"\{([^{}]+)\}", t)


SPLIT_NOTE = ("The %s columns of the Quest table, split off: they are useful on their own. "
              "The full quest (`tbl: Pop: Quest =?`) rolls them too.")

NEUTRAL_NOTE = """\
Metagonist has no "read the left die" roll, so a neutral question is one die,
`tbl: Pop: Yes/No =?`, followed by `d: Doubles 1d6 =?`. When the second die shows the
same number as the first, you rolled doubles: roll a Random Event
(`tbl: Pop: Random Event =?`). The odds are the same as Juice's 2d6. Likely
(`2d6kh1`) and unlikely (`2d6kl1`) questions roll both dice and list them, so their
doubles show without a follow-up."""

WILDERNESS_EXAMPLE = re.compile(r"Example:\n\n- Start:.*?(?=\n> )", re.S)


def color_prose(color, hexes):
    lines = ["The swatch colours of the printed table:", "", "| # | Color | Hex |", "|---|---|---|"]
    for (n, _, text), h in zip(color.entries, hexes):
        lines.append(f"| {n} | {text} | `{h}` |")
    return "\n".join(lines)


# --------------------------------------------------------------------------
# Juice Smoothie


def smoothie_articles():
    V = "smoothie"
    arts = []

    def columns(tid, prefix, rename=None, start=1):
        meta = load_meta(V, tid)
        out = []
        for i in range(start, len(meta["columns"])):
            h = meta["columns"][i]
            name = (rename or {}).get(h, f"{prefix} {h}")
            out.append(mk(name, col(V, tid, i), axis=True, label=h))
        return meta, out

    def generator(name, meta, tables, desc):
        return Gen(name, [(t.label, t.name, None) for t in tables], template(meta["template"]), desc)

    yes_no = mk("Smoothie: Yes/No", col(V, "oracle", 1), label="Answer", desc="a neutral question")
    arts.append(Article(
        "smoothie/oracle.md", "Smoothie: Yes/No", [yes_no],
        sections=[(("Juice Smoothie Tables", "Yes/No Oracle"), [], [])],
        extra="Tips for playing solo:\n\n" + readme_tips(),
        rolls=[("tbl: Smoothie: Yes/No 2d6kh1 =?", "a likely question (the higher of two dice)"),
               ("tbl: Smoothie: Yes/No 2d6kl1 =?", "an unlikely question (the lower of two dice)")]))

    arts.append(Article(
        "smoothie/inspiration.md", "Smoothie: Inspiration",
        [mk("Smoothie: Inspiration", col(V, "inspiration", 1), label="Inspiration",
            desc="a micro-prompt for whatever is going on")],
        sections=[(("Juice Smoothie Tables", "Inspiration"), [], [])]))

    meta = load_meta(V, "name")
    names = [mk(f"Smoothie: Name {h}", col(V, "name", i), axis=True, label=a)
             for i, h, a in ((1, "1", "First"), (2, "2", "Second"), (3, "3", "Third"))]
    arts.append(Article(
        "smoothie/name.md", "Smoothie: Name",
        [Gen("Smoothie: Name", [(t.label, t.name, None) for t in names], "{First}{Second}{Third}",
             "a quick name (3d20)")] + names,
        sections=[(("Juice Smoothie Tables", "Name"), [], [])]))

    color = mk("Smoothie: Color", col(V, "color", 2), label="Color", desc="a colour, a second inspiration table")
    arts.append(Article(
        "smoothie/color.md", "Smoothie: Color", [color],
        sections=[(("Juice Smoothie Tables", "Color"), [], [])],
        extra=color_prose(color, swatches([v for _, v in col(V, "color", 1)]))))

    meta, sit = columns("situation", "Smoothie: Situation",
                        {"Atmosphere": "Smoothie: Atmosphere", "Situation": "Smoothie: Situation Prompt"})
    situation = generator("Smoothie: Situation", meta, sit, "the current situation")
    examples = [
        Il([("gen", "Smoothie: Wilderness", ["a luminous", "rocky mountain range"]),
            ("gen", "Smoothie: Situation", ["Fog hovers", "just out of sight", "disclosing", "a well.",
                                            "The silence is suddenly broken."])]),
        Il([("gen", "Smoothie: Dungeon", ["a narrow", "passage with a locked side door"]),
            ("gen", "Smoothie: Situation", ["Webs cling to every surface", "beyond reach", "hiding", "ruins.",
                                            "Someone is exposed to danger."])]),
    ]
    arts.append(Article(
        "smoothie/situation.md", "Smoothie: Situation", [situation] + sit,
        sections=[(("Juice Smoothie Tables", "Situation"), examples, [])],
        extra=flow_part("smoothie") + "\n\nThis is based off the \"Fluid Scene Structure\" in Mythic Magazine 34."))

    meta_s, start = columns("quest_start", "Smoothie: Start")
    meta_o, offer = columns("quest_offer", "Smoothie: Quest")
    arts.append(Article(
        "smoothie/quest.md", "Smoothie: Quest",
        [generator("Smoothie: Quest Start", meta_s, start, "where your adventure starts"),
         generator("Smoothie: Quest", meta_o, offer, "a quest giver, a quest and a destination")] + start + offer,
        sections=[(("Juice Smoothie Tables", "Quest"), [
            Il([("gen", "Smoothie: Quest Start", ["Fortified", "Small Town", "near", "a great tree", "A journey",
                                                  "occurred today", "Hope"])]),
            Il([("gen", "Smoothie: Quest", ["Lost", "Mage", "Treasure", "Escape from", "Toxic", "Remains", "Crypt",
                                            "Shrouded", "Fury", "under false pretenses"])])], [])]))

    meta_w, wild = columns("wilderness", "Smoothie: Wilderness")
    meta_d, dung = columns("dungeon", "Smoothie: Dungeon")
    arts.append(Article(
        "smoothie/exploration.md", "Smoothie: Exploration",
        [generator("Smoothie: Wilderness", meta_w, wild, "the wilderness area you enter"),
         generator("Smoothie: Dungeon", meta_d, dung, "the dungeon area you find")] + wild + dung,
        sections=[(("Juice Smoothie Tables", "Exploration"), examples, [])]))

    meta, conv = columns("conversation", "Smoothie: Conversation")
    arts.append(Article(
        "smoothie/conversation.md", "Smoothie: Conversation",
        [generator("Smoothie: Conversation", meta, conv, "what an NPC is talking about")] + conv,
        sections=[(("Juice Smoothie Tables", "Dialog"), [
            Il([("gen", "Smoothie: Conversation", ["negative news regarding", "an allied npc"])])], [])]))
    return arts


def readme_tips():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    m = re.search(r"## Tips\n\n(.*?)(?:\n## |\Z)", text, re.S)
    return m.group(1).strip() if m else ""


# --------------------------------------------------------------------------
# instructions.md


def instruction_lines():
    return INSTRUCTIONS.read_text(encoding="utf-8").splitlines()


def headings(lines):
    out, fence = [], False
    for i, line in enumerate(lines):
        if line.startswith("```"):
            fence = not fence
            continue
        m = None if fence else re.match(r"^(#{1,6})\s+(.*?)\s*$", line)
        if m:
            out.append((i, len(m.group(1)), m.group(2)))
    return out


def section(path):
    """The raw text under a heading, up to the next heading. `path` is the
    titles from an ancestor heading down to the wanted one."""
    lines = instruction_lines()
    hs = headings(lines)
    k = 0
    for title in path:
        while k < len(hs) and hs[k][2] != title:
            k += 1
        if k == len(hs):
            raise ConvertError(f"instructions.md: no section {' > '.join(path)}")
        k += 1
    start = hs[k - 1][0] + 1
    end = hs[k][0] if k < len(hs) else len(lines)
    return "\n".join(lines[start:end])


def homebrewery_to_markdown(text):
    out = []
    fence = False
    for line in text.splitlines():
        if line.startswith("```"):
            fence = not fence
            out.append(line)
            continue
        if not fence:
            s = line.strip()
            if s in (":", "::", "}}", "\\page", "\\column", "{{wide") or s.startswith("{{"):
                continue
        out.append(line.rstrip())
    text = "\n".join(out)
    text = re.sub(r"<style>.*?</style>", "", text, flags=re.S)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def flow_part(which):
    flow = homebrewery_to_markdown(section(("Flow",)))
    general, rest = flow.split("As for individual scenes", 1)
    pop, smoothie = rest.split("For Juice Smoothie", 1)
    return {"general": general.strip(),
            "pop": ("As for individual scenes" + pop).strip(),
            "smoothie": ("For Juice Smoothie" + smoothie).strip()}[which]


# --------------------------------------------------------------------------
# rendering


class Pack:
    def __init__(self, articles):
        self.articles = articles
        self.tables, self.gens = {}, {}
        errors = []
        for a in articles:
            for d in a.defs:
                if d.name in self.tables or d.name in self.gens:
                    errors.append(f"{d.name}: defined twice")
                (self.tables if isinstance(d, Table) else self.gens)[d.name] = d
        if errors:
            raise ConvertError("\n".join(errors))

    # ---- rolling with given dice

    def take(self, expr, dice, table):
        m = EXPR.match(expr)
        if not m:
            raise ConvertError(f"bad expression {expr!r}")
        n, sides, keep, mod = int(m.group(1) or 1), int(m.group(2)), m.group(3), int(m.group(4) or 0)
        if n > 1 and not keep:
            raise ConvertError(f"{expr}: a sum cannot index a table")
        raw = []
        for _ in range(n):
            try:
                v = next(dice)
            except StopIteration:
                raise ConvertError(f"{table.name}: the example has too few dice") from None
            if callable(v):               # a die source: random rolls in the tests
                v = v(sides)
            if isinstance(v, str):
                if n != 1 or mod:
                    raise ConvertError(f"{table.name}: an entry text needs a single plain die")
                v = table.find(v)
            if not 1 <= v <= sides:
                raise ConvertError(f"{table.name}: {v} is not a face of {expr}")
            raw.append(v)
        k = raw.index(max(raw)) if keep == "h" else raw.index(min(raw)) if keep == "l" else 0
        flags = ["d" if keep and i != k else "" for i in range(n)]
        shown = ", ".join(f"{v}{f}" for v, f in zip(raw, flags))
        return f"{expr}[{shown}]", raw[k] + mod

    def roll(self, tname, expr, dice, label):
        """Roll a table with the given dice. Returns the filled entry and the
        illustration lines (this roll, then its nested rolls)."""
        t = self.tables[tname]
        shown, n = self.take(expr or f"1d{t.die}", dice, t)
        nested = []

        def sub(m):
            rname, rexpr = split_ref(m.group(1))
            text, lines = self.roll(rname, rexpr, dice, self.tables[rname].label or rname.split(": ", 1)[1])
            nested.extend(lines)
            return text
        text = REF.sub(sub, t.lookup(n))
        return text, [(label, shown, text)] + nested

    def illustrate(self, il):
        lines = []
        for item in il.items:
            if lines:
                lines.append("")
            kind = item[0]
            if kind == "d":
                _, label, expr, dice = item
                m = EXPR.match(expr)
                if len(dice) != int(m.group(1) or 1):
                    raise ConvertError(f"d: {label}: dice do not match {expr}")
                lines.append(f"d: {label} {expr}[{', '.join(map(str, dice))}]")
            elif kind == "tbl":
                _, name, expr, dice = item
                it = iter(dice)
                shown, n = self.take(expr, it, self.tables[name])
                if next(it, None) is not None:
                    raise ConvertError(f"{name}: the example has too many dice")
                lines.append(f"tbl: {name} {shown} -> {self.tables[name].lookup(n)}")
            else:
                _, name, dice = item
                it = iter(dice)
                if name in self.gens:
                    g = self.gens[name]
                    axes, tmpl = g.axes, g.template
                else:
                    t = self.tables[name]
                    axes, tmpl = [(t.label, name, None)], f"{{{t.label}}}"
                values, body = {}, []
                for axis, tname, expr in axes:
                    text, rolled = self.roll(tname, expr, it, axis)
                    values[axis] = text
                    body.extend(rolled)
                if next(it, None) is not None:
                    raise ConvertError(f"{name}: the example has too many dice")
                lines.append(f"tbl: {name}")
                lines.extend(f"  {label}: {shown} -> {text}" for label, shown, text in body)
                lines.append("=> " + fill(tmpl, values))
        return lines

    # ---- validation

    def max_rolls(self, tname, expr=None, depth=0):
        if depth > MAX_DEPTH:
            raise ConvertError(f"{tname}: references nest deeper than {MAX_DEPTH} levels")
        t = self.tables[tname]
        m = EXPR.match(expr or f"1d{t.die}")
        own = int(m.group(1) or 1)
        return own + max(sum(self.max_rolls(*split_ref(r), depth + 1) for r in REF.findall(text))
                         for _, _, text in t.entries)

    def validate(self):
        errors = []
        names = list(self.tables) + list(self.gens)
        for name in names:
            errors += name_errors(name)
        for t in self.tables.values():
            covered = sorted(n for lo, hi, _ in t.entries for n in range(lo, hi + 1))
            if covered != list(range(1, t.die + 1)):
                errors.append(f"{t.name}: entries do not cover 1..{t.die} exactly")
            if t.axis and max(hi for _, hi, _ in t.entries) != t.die:
                errors.append(f"{t.name}: a gen-axis table must be rolled with 1d<highest entry>")
            for _, _, text in t.entries:
                if not text:
                    errors.append(f"{t.name}: empty entry")
                for r in REF.findall(text):
                    rname, rexpr = split_ref(r)
                    if rname not in self.tables:
                        errors.append(f"{t.name}: reference to unknown table {rname!r}")
                    elif rexpr and not self.expr_fits(rexpr, self.tables[rname]):
                        errors.append(f"{t.name}: {{{r}}} rolls outside {rname}")
        if errors:
            return errors
        for t in self.tables.values():
            try:
                self.max_rolls(t.name)
            except ConvertError as e:
                errors.append(str(e))
        for g in self.gens.values():
            if not 1 <= len(g.axes) <= MAX_AXES:
                errors.append(f"{g.name}: {len(g.axes)} axes (1 to {MAX_AXES})")
            axes = [a for a, _, _ in g.axes]
            if len(set(axes)) != len(axes):
                errors.append(f"{g.name}: duplicate axis")
            for axis, tname, expr in g.axes:
                if re.search(r"[:{}]", axis):
                    errors.append(f"{g.name}: axis {axis!r} contains ':', '{{' or '}}'")
                if tname not in self.tables:
                    errors.append(f"{g.name}: axis {axis} names unknown table {tname!r}")
                elif expr and not self.expr_fits(expr, self.tables[tname]):
                    errors.append(f"{g.name}: {axis} rolls outside {tname}")
            for mk_ in markers(g.template):
                if mk_ not in axes:
                    errors.append(f"{g.name}: template marker {{{mk_}}} names no axis")
            if "\n" in g.template:
                errors.append(f"{g.name}: the template is more than one line")
            if not errors:
                rolls = sum(self.max_rolls(t, e) for _, t, e in g.axes)
                if rolls > MAX_ROLLS:
                    errors.append(f"{g.name}: up to {rolls} rolls (max {MAX_ROLLS})")
        return errors

    @staticmethod
    def expr_fits(expr, table):
        m = EXPR.match(expr)
        if not m:
            return False
        sides, mod = int(m.group(2)), int(m.group(4) or 0)
        return 1 + mod >= 1 and sides + mod <= table.die


def split_ref(ref):
    """`Pop: Name 3 1d10+10` -> ("Pop: Name 3", "1d10+10")."""
    head, _, last = ref.rpartition(" ")
    if head and EXPR.match(last):
        return head, last
    return ref, None


def fill(tmpl, values):
    return re.sub(r"\{([^{}]+)\}", lambda m: values[m.group(1)], tmpl)


def name_errors(name):
    errors = []
    if not re.match(r"^(Pop|Smoothie): \S", name):
        errors.append(f"{name}: missing the Pop:/Smoothie: prefix")
    if re.search(r"\d+d|\bd\d", name, re.I):
        errors.append(f"{name}: contains dice")
    if re.search(r"[(){}]| -> ", name):
        errors.append(f"{name}: contains (, ), {{, }} or ' -> '")
    if re.search(r"\bdraw$", name, re.I):
        errors.append(f"{name}: ends in 'draw'")
    return errors


# --------------------------------------------------------------------------
# writing


def article_id(path):
    n = int(hashlib.sha256(path.encode("utf-8")).hexdigest(), 16)
    digits = "0123456789abcdefghijklmnopqrstuvwxyz"
    out = ""
    while n:
        n, r = divmod(n, 36)
        out = digits[r] + out
    return out[:12]


def yaml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def front_matter(path, title):
    return "\n".join([
        "---",
        f"id: {yaml_str(article_id(path))}",
        f"title: {yaml_str(title)}",
        f"author: {yaml_str(AUTHOR)}",
        f"source: {yaml_str(SOURCE)}",
        'ai: "none"',
        "---",
    ])


def lonelog(lines):
    return "```lonelog\n" + "\n".join(lines) + "\n```"


def definition_lines(d):
    if isinstance(d, Table):
        lines = [d.header()]
        for lo, hi, text in d.entries:
            lines.append(f"  {lo if lo == hi else f'{lo}-{hi}'}: {text}")
        return lines
    lines = [f"tbl: {d.name} (gen)"]
    for axis, tname, expr in d.axes:
        lines.append(f"  {axis}: {tname}" + (f" {expr}" if expr else ""))
    lines.append(f"  => {d.template}")
    return lines


def render_article(pack, a):
    parts = [front_matter(a.path, a.title), ""]
    if a.intro:
        parts += [a.intro, ""]
    card = []
    for d in a.defs:
        if card:
            card.append("")
        card += definition_lines(d)
    parts += [lonelog(card), ""]

    rolls = [(f"tbl: {d.name} =?", d.desc) for d in a.defs
             if isinstance(d, Gen) or not d.axis] + a.rolls
    parts += ["## How to roll", ""]
    parts += [f"- `{req}`" + (f": {desc}" if desc else "") for req, desc in rolls]
    parts += [""]

    for path, ils, replacements in a.sections:
        text = section(path)
        for old, new in replacements:
            text = old.sub(new, text) if isinstance(old, re.Pattern) else text.replace(old, new)
        text = homebrewery_to_markdown(text)
        parts += [f"## {path[-1]}", "", render_prose(pack, text, ils), ""]
    if a.extra:
        parts += [a.extra, ""]
    return "\n".join(parts).rstrip() + "\n"


def render_prose(pack, text, ils):
    """Replace each fenced Juice example with the next illustration (or drop
    it); illustrations left over go at the end."""
    ils = list(ils)
    out, block = [], None
    for line in text.splitlines():
        if line.startswith("```"):
            if block is None:
                block = []
                continue
            block = None
            if ils:
                out.append(render_il(pack, ils.pop(0)))
            continue
        if block is not None:
            block.append(line)
        else:
            out.append(line)
    for il in ils:
        out += ["", render_il(pack, il)]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()


def render_il(pack, il):
    if il is None:
        return ""
    parts = []
    if il.before:
        parts += [il.before, ""]
    parts.append(lonelog(pack.illustrate(il)))
    if il.after:
        parts += ["", il.after]
    return "\n" + "\n".join(parts) + "\n"


def introduction(pack):
    intro = homebrewery_to_markdown(section(("Introduction",)))
    diff = homebrewery_to_markdown(section(("Differences between Pop and Smoothie",)))
    use_ai = homebrewery_to_markdown(section(("Use of AI",)))
    credits = homebrewery_to_markdown(section(("Credits",)))
    toc = []
    for a in pack.articles:
        toc.append(f"- [[{a.title}]]")
    body = f"""\
{front_matter("introduction.md", "Juice Oracle")}

# Juice Oracle

{intro}

## Differences between Pop and Smoothie

{diff}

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

{flow_part("general")}

## Contents

### Juice Pop

{chr(10).join(t for t, a in zip(toc, pack.articles) if a.path.startswith("pop/"))}

### Juice Smoothie

{chr(10).join(t for t, a in zip(toc, pack.articles) if a.path.startswith("smoothie/"))}

## Use of AI

{use_ai}

## Credits

Juice Oracle is by {AUTHOR} ({SOURCE}).

{credits}

## License

Juice Oracle is licensed under the Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International
licence (CC BY-NC-SA 4.0): {DEED}. This pack is an adaptation and is shared under the same licence.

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
"""
    return body


# --------------------------------------------------------------------------
# checks on the output text


def output_errors(path, text):
    errors = []
    for block in re.findall(r"```lonelog\n(.*?)```", text, re.S):
        if "=?" in block:
            errors.append(f"{path}: a lonelog block holds a request (=?)")
        for line in block.splitlines():
            if re.search(r"\]\s*=\s*\d", line):
                errors.append(f"{path}: an illustration has a = total: {line.strip()}")
    return errors


def build():
    articles = pop_articles() + smoothie_articles()
    pack = Pack(articles)
    errors = pack.validate()
    if errors:
        raise ConvertError("\n".join(errors))
    files = {
        ".meta.yaml": "default_article: introduction.md\n",
        "pop/.meta.yaml": "title: Juice Pop\n",
        "smoothie/.meta.yaml": "title: Juice Smoothie\n",
        "introduction.md": introduction(pack),
    }
    for a in articles:
        files[a.path] = render_article(pack, a)
    for path, text in files.items():
        errors += output_errors(path, text)
    if errors:
        raise ConvertError("\n".join(errors))
    return pack, files


def write(files, out=OUT):
    for path, text in files.items():
        p = out / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8", newline="\n")
    for folder in ("pop", "smoothie"):
        for p in (out / folder).glob("*.md"):
            if f"{folder}/{p.name}" not in files:
                p.unlink()
                print(f"removed {p.relative_to(out)}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--check", action="store_true", help="validate only, write nothing")
    ap.add_argument("--out", type=Path, default=OUT, help="output folder (default: metagonist/)")
    args = ap.parse_args()
    try:
        pack, files = build()
    except ConvertError as e:
        sys.exit(f"convert.py: errors:\n{e}")
    if not args.check:
        write(files, args.out)
    print(f"{len(pack.tables)} tables, {len(pack.gens)} generators, {len(files)} files"
          + ("" if args.check else f" -> {args.out}"))


if __name__ == "__main__":
    main()
