#!/usr/bin/env python3
"""Tests for convert.py: python3 scripts/metagonist/test_convert.py"""

import importlib.util
import itertools
import random
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import convert  # noqa: E402

PACK, FILES = convert.build()


def random_dice():
    return itertools.repeat(lambda sides: random.randint(1, sides))


def roll_generator(name):
    """Roll a generator (or a table with references) with random dice, as
    the platform would: returns ({axis: text}, filled template)."""
    if name in PACK.gens:
        g = PACK.gens[name]
        axes, tmpl = g.axes, g.template
    else:
        t = PACK.tables[name]
        axes, tmpl = [(t.label, name, None)], f"{{{t.label}}}"
    dice = random_dice()
    values = {a: PACK.roll(t, e, dice, a)[0] for a, t, e in axes}
    return values, convert.fill(tmpl, values)


class Structure(unittest.TestCase):
    def test_validation_passes(self):
        self.assertEqual(PACK.validate(), [])

    def test_ids_are_stable_and_well_formed(self):
        for path, text in FILES.items():
            if path.endswith(".md"):
                m = re.search(r'^id: "([0-9a-z]{12})"$', text, re.M)
                self.assertIsNotNone(m, path)
                self.assertEqual(m.group(1), convert.article_id(path))
        self.assertEqual(convert.article_id("pop/quest.md"), convert.article_id("pop/quest.md"))

    def test_front_matter(self):
        for path, text in FILES.items():
            if path.endswith(".md"):
                head = text.split("---")[1]
                for key in ("id", "title", "author", "source", "ai"):
                    self.assertRegex(head, rf'(?m)^{key}: ".*"$', f"{path}: {key}")
                self.assertNotIn("license", head)
                self.assertIn('ai: "none"', head)

    def test_no_requests_in_blocks(self):
        for path, text in FILES.items():
            for block in re.findall(r"```lonelog\n(.*?)```", text, re.S):
                self.assertNotIn("=?", block, path)

    def test_every_table_is_defined_in_one_article(self):
        seen = {}
        for a in PACK.articles:
            for d in a.defs:
                self.assertNotIn(d.name, seen, f"{d.name} in {a.path} and {seen.get(d.name)}")
                seen[d.name] = a.path

    def test_name_rules(self):
        self.assertTrue(convert.name_errors("Pop: Name 1 (start)"))
        self.assertTrue(convert.name_errors("Pop: Roll 2d6"))
        self.assertTrue(convert.name_errors("Pop: Card draw"))
        self.assertTrue(convert.name_errors("Quest"))
        self.assertFalse(convert.name_errors("Pop: Color + Symbol"))


class Coverage(unittest.TestCase):
    """Juice's roll.py rolls one die per content column and fills the meta
    template; the generators must roll the same columns and fill."""

    MAPPED = {  # generator -> (version, Juice table, template markers dropped)
        "Pop: Quest": ("pop", "quest", set()),
        "Pop: Dialogue": ("pop", "dialogue", set()),
        "Pop: Challenge": ("pop", "challenge", {"Consequence"}),
        "Smoothie: Situation": ("smoothie", "situation", set()),
        "Smoothie: Quest Start": ("smoothie", "quest_start", set()),
        "Smoothie: Quest": ("smoothie", "quest_offer", set()),
        "Smoothie: Wilderness": ("smoothie", "wilderness", set()),
        "Smoothie: Dungeon": ("smoothie", "dungeon", set()),
        "Smoothie: Conversation": ("smoothie", "conversation", set()),
    }

    def test_generators_match_juice_templates(self):
        for gen, (version, tid, dropped) in self.MAPPED.items():
            meta = convert.load_meta(version, tid)
            juice = set(re.findall(r"\[\*\*(.+?)\*\*\]", meta["template"])) - dropped
            axes = {a for a, _, _ in PACK.gens[gen].axes}
            self.assertEqual(axes, juice, gen)

    def test_smoothie_columns_match(self):
        # every Smoothie generator axis rolls the Juice column of the same header
        for gen, (version, tid, _) in self.MAPPED.items():
            if version != "smoothie":
                continue
            meta = convert.load_meta(version, tid)
            for axis, tname, _ in PACK.gens[gen].axes:
                idx = meta["columns"].index(axis)
                juice = [convert.clean(v) for _, v in convert.col(version, tid, idx)]
                ours = [text for _, _, text in PACK.tables[tname].entries]
                self.assertEqual(ours, juice, f"{gen}: {axis}")

    def test_every_generator_fills(self):
        random.seed(1)
        for name in list(PACK.gens) + [t.name for t in PACK.tables.values()
                                       if any(convert.REF.search(e[2]) for e in t.entries)]:
            for _ in range(200):
                values, filled = roll_generator(name)
                self.assertNotRegex(filled, r"[{}]", name)
                self.assertTrue(all(values.values()), name)


class PopName(unittest.TestCase):
    """Pop: Name against Juice's own pattern method (pop/tables/name/roll.py)."""

    @classmethod
    def setUpClass(cls):
        p = convert.ROOT / "pop" / "tables" / "name" / "roll.py"
        spec = importlib.util.spec_from_file_location("juice_name_roll", p)
        cls.juice = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(cls.juice)
        cls.cols = {d: [v for _, v in convert.col("pop", "name", i)] for d, i in (("1", 2), ("2", 3), ("3", 4))}
        cls.templates = [v for _, v in convert.col("pop", "name", 1)]

    def test_every_pattern_every_syllable(self):
        random.seed(2)
        for row, code in enumerate(self.templates, 1):
            digits, half, suffix = self.juice.parse_pattern(code)
            for _ in range(300):
                faces, chunks = [row], []
                for k, d in enumerate(digits):
                    if half and k == len(digits) - 1:
                        f = random.randint(1, 10)
                        r = f if half == "-" else 10 + f
                    else:
                        f = r = random.randint(1, 20)
                    faces.append(f)
                    chunks.append((d, self.cols[d][r - 1]))
                juice = self.juice.assemble(chunks, suffix)
                ours = PACK.roll("Pop: Name", None, iter(faces), "Name")[0]
                self.assertEqual(ours, juice, f"row {row} {code} faces {faces}")

    def test_juice_examples(self):
        self.assertEqual(PACK.roll("Pop: Name", None, iter([19, 1, 6, 1]), "Name")[0], "Anetani")
        self.assertEqual(PACK.roll("Pop: Name", None, iter([11, 2, 9, 5]), "Name")[0], "Emasu")


class Tables(unittest.TestCase):
    def test_yes_no_order(self):
        t = PACK.tables["Pop: Yes/No"]
        self.assertEqual(t.lookup(6), "Yes, and ...")
        self.assertEqual(t.lookup(1), "No, and ...")

    def test_d10_zero_is_ten(self):
        self.assertEqual(PACK.tables["Pop: Quest Focus"].lookup(10), "Villain")

    def test_two_column_pairs(self):
        self.assertEqual(PACK.tables["Pop: Color"].lookup(11), "Fragrant Lavender")
        self.assertEqual(PACK.tables["Pop: Skill"].lookup(11), "Tool")
        self.assertEqual(PACK.tables["Pop: Mental Skill"].lookup(1), "Tool")

    def test_cross_references(self):
        self.assertEqual(PACK.tables["Pop: Next Area"].lookup(1), "Passage: {Pop: Dungeon Passage}")
        self.assertEqual(PACK.tables["Pop: Dungeon Encounter"].lookup(3), "Immersion (roll Pop: Immersion)")
        self.assertEqual(PACK.tables["Pop: Establishment"].lookup(6), "Artisan: {Pop: Artisan}")

    def test_treasure_rolls_four_dice(self):
        self.assertEqual(PACK.max_rolls("Pop: Treasure"), 4)
        text = PACK.roll("Pop: Treasure", None, iter([5, 3, 3, 3]), "Treasure")[0]
        self.assertEqual(text, "Weapon: Rough Steel Sword/Dagger")


if __name__ == "__main__":
    unittest.main()
