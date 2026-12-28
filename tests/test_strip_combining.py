import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location(
    "deinflect", ROOT / "deinflect" / "__init__.py",
    submodule_search_locations=[str(ROOT / "deinflect")],
)


class StripCombiningTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import sys
        cls.deinflect = importlib.util.module_from_spec(SPEC)
        sys.modules["deinflect"] = cls.deinflect
        SPEC.loader.exec_module(cls.deinflect)

    def test_accents_are_removed(self):
        for lang, word, bare in (
            ("grc", "ἄνθρωπος", "ανθρωπος"),
            ("el", "λόγος", "λογος"),
            ("it", "perché", "perche"),
            ("la", "amō", "amo"),
            ("sga", "fír", "fir"),
            ("sh", "kȕća", "kuca"),
        ):
            with self.subTest(lang=lang):
                self.assertIn(bare, self.deinflect.candidates(lang, word))

    def test_every_language_returns_the_word_itself(self):
        for lang, *_ in self.deinflect.ALL_LANGS:
            for word in ("λόγος", "makan", "kumain", "casa"):
                with self.subTest(lang=lang, word=word):
                    self.assertIn(word, self.deinflect.candidates(lang, word))


if __name__ == "__main__":
    unittest.main()
