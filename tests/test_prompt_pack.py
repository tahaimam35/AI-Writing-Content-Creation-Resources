import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))
import prompt_pack


class TestPromptPack(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.prompts = prompt_pack.load_prompts()

    def test_data_is_not_empty(self):
        self.assertGreater(len(self.prompts), 0)

    def test_every_prompt_has_required_fields(self):
        for p in self.prompts:
            for field in ("id", "title", "category", "tags", "prompt"):
                self.assertIn(field, p, f"{p.get('id')} missing {field}")
                self.assertTrue(p[field], f"{p.get('id')} has empty {field}")

    def test_ids_are_unique(self):
        ids = [p["id"] for p in self.prompts]
        self.assertEqual(len(ids), len(set(ids)))

    def test_search_finds_by_tag(self):
        results = prompt_pack.search_prompts(self.prompts, "reel")
        self.assertTrue(results)
        self.assertTrue(all("reel" in str(p).lower() for p in results))

    def test_search_no_match(self):
        self.assertEqual(prompt_pack.search_prompts(self.prompts, "zzzznope"), [])

    def test_find_prompt(self):
        p = prompt_pack.find_prompt(self.prompts, "hook-writer")
        self.assertIsNotNone(p)
        self.assertIn("hook", p["title"].lower())

    def test_find_missing_prompt(self):
        self.assertIsNone(prompt_pack.find_prompt(self.prompts, "does-not-exist"))


if __name__ == "__main__":
    unittest.main()
