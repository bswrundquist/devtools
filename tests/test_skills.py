import re
import sqlite3
import unittest

from devtools import _data_root


class SkillExamples(unittest.TestCase):
    def test_reference_links_and_names(self):
        root = _data_root() / "skills"
        for skill in root.glob("*/SKILL.md"):
            body = skill.read_text(encoding="utf-8")
            with self.subTest(name=skill.parent.name):
                self.assertTrue(body.startswith(f"---\nname: {skill.parent.name}\n"))
                for link in re.findall(r"\]\((references/[^)]+)\)", body):
                    self.assertTrue((skill.parent / link).is_file(), link)
                self.assertNotIn("/pr-review-quick", body)
                self.assertNotIn("/diff-review-quick", body)

    @unittest.skipIf(
        sqlite3.sqlite_version_info < (3, 39), "requires SQLite FULL OUTER JOIN"
    )
    def test_data_diff_examples(self):
        body = (_data_root() / "skills/data-diff/SKILL.md").read_text(encoding="utf-8")
        key_check, compare = re.findall(r"```sql\n(.*?)\n```", body, re.DOTALL)
        db = sqlite3.connect(":memory:")
        self.addCleanup(db.close)
        db.executescript("""
            CREATE TABLE table_a(id INTEGER, amount INTEGER, status TEXT);
            INSERT INTO table_a VALUES(1,10,'ok'), (2,20,'ok');
            CREATE TABLE table_b AS SELECT * FROM table_a;
        """)
        self.assertEqual(db.execute(key_check).fetchall(), [])
        self.assertEqual(db.execute(compare).fetchone(), (0, 0, 0))
        # Same keys, counts, totals and column distributions, different assignments.
        db.execute("UPDATE table_b SET amount = 30 - amount")
        self.assertEqual(db.execute(compare).fetchone(), (0, 0, 2))
        db.execute("UPDATE table_b SET amount = 10, status = NULL WHERE id = 1")
        db.execute("DELETE FROM table_b WHERE id = 2")
        db.execute("INSERT INTO table_b VALUES (3,20,'ok')")
        self.assertEqual(db.execute(compare).fetchone(), (1, 1, 1))
        db.execute("INSERT INTO table_a VALUES (1,25,'ok'), (NULL,5,'ok')")
        self.assertCountEqual(db.execute(key_check).fetchall(), [(1, 2), (None, 1)])


if __name__ == "__main__":
    unittest.main()
