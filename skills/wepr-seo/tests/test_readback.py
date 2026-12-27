import runpy
import unittest
from pathlib import Path

summarize = runpy.run_path(str(Path(__file__).resolve().parents[1] /
                               "scripts" / "check-readback.py"))["summarize"]


class ReadbackTest(unittest.TestCase):
    def test_compare_like_for_like(self):
        a = dict(source="GSC", query="test", page="/", market="CN",
                 device="mobile", complete=True, position=12)
        for change, expected in [({"position": 9}, 3), ({"position": 0}, None),
                                 ({"source": "snapshot"}, None), ({"complete": False}, None),
                                 ({"device": "desktop"}, None), ({"query": ""}, None)]:
            with self.subTest(change=change):
                pair = {"before": a, "after": {**a, **change}}
                out = summarize({"rank_pairs": [pair], "answers": []})
                self.assertEqual(out["rank_pairs"][0]["gain"], expected)

    def test_live_samples_only(self):
        answers = [dict(platform=p, searched=s, cited=c) for p, s, c in
                   [("A", True, True), ("A", True, False), ("A", True, None),
                    ("B", False, True)]]
        out = summarize({"rank_pairs": [], "answers": answers})["platforms"]
        self.assertEqual(out["A"], dict(valid=2, cited=1, excluded=1, rate=0.5))
        self.assertIsNone(out["B"]["rate"])


if __name__ == "__main__":
    unittest.main()
