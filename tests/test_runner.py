"""Run: python -m unittest discover tests   (no keys or network needed)"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))
from runner import URL_RE, parse_plan, parse_review, recipe  # noqa: E402


class RunnerTest(unittest.TestCase):
    def test_only_github_repo_links_are_accepted(self):
        for url in ("https://github.com/a/b", "https://github.com/a/b.git", "https://github.com/a/b/"):
            self.assertEqual(URL_RE.fullmatch(url).group(1), "a/b")
        for url in ("http://github.com/a/b", "https://evil.com/a/b", "https://github.com/a",
                    "https://github.com/a/b;ls", "https://github.com/a/b/tree/main", "https://github.com/a/$(id)"):
            self.assertIsNone(URL_RE.fullmatch(url), url)

    def test_plan_is_validated(self):
        self.assertEqual(parse_plan({"setup": "pip install .", "run": "x", "port": "8000"}),
                         {"reason": "", "setup": ["pip install ."], "run": "x", "port": 8000})
        for bad in ({"run": ""}, {"run": ["x"]}, {"run": "x", "setup": [1]}, {"run": "x", "port": "web"}):
            with self.assertRaises((ValueError, TypeError)):
                parse_plan(bad)

    def test_review_needs_a_real_verdict(self):
        self.assertTrue(parse_review({"genuine": True, "en": None})["genuine"])
        with self.assertRaises(ValueError):
            parse_review({"genuine": "yes"})

    def test_recipe_keeps_the_last_copy_of_a_repeated_step(self):
        steps = recipe("a/b", "3.12", ["install", "sed", "install"], "run").splitlines()
        self.assertEqual(steps[-3:], ["sed", "install", "run"])
        self.assertIn("cd b", steps)


if __name__ == "__main__":
    unittest.main()
