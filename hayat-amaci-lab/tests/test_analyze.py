import tempfile
import unittest
from pathlib import Path

from analyze import summarize


class AnalyzeTests(unittest.TestCase):
    def summarize_csv(self, rows):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "pilot.csv"
            path.write_text("participant_id,baseline,follow_up\n" + rows, encoding="utf-8")
            return summarize(path)

    def test_complete_and_incomplete_pairs(self):
        result = self.summarize_csv("a,1,4\nb,5,4\nc,,9\n")
        self.assertEqual(result["complete_pairs"], 2)
        self.assertEqual(result["incomplete_pairs"], 1)
        self.assertEqual(result["completion_rate"], 2 / 3)
        self.assertEqual(result["mean_change"], 1)
        self.assertEqual(result["median_change"], 1)

    def test_no_pairs(self):
        result = self.summarize_csv("a,1,\n")
        self.assertEqual(result["completion_rate"], 0)
        self.assertIsNone(result["mean_change"])

    def test_duplicate_id(self):
        with self.assertRaisesRegex(ValueError, "unique"):
            self.summarize_csv("a,1,2\na,2,3\n")

    def test_out_of_range_rating(self):
        with self.assertRaisesRegex(ValueError, "0 to 10"):
            self.summarize_csv("a,1,11\n")
