import json
import unicodedata
import unittest
from pathlib import Path

from alagiduthal_parser import analyze


class AlagiduthalTests(unittest.TestCase):
    def test_dataset_truth_result_is_reported_without_special_cases(self):
        source = Path(__file__).resolve().parents[1] / "thirukkural_dataset.json"
        records = json.loads(source.read_text(encoding="utf-8"))
        failed = []
        for record in records:
            text = unicodedata.normalize("NFC", str(record["Kural"]).replace("<br />", "\n"))
            result = analyze(text)
            if not result["valid"]:
                failed.append((record["ID"], result["warnings"]))
        self.assertEqual(
            len(failed),
            0,
            "Unresolved real-kural failures: " + repr(failed[:20]),
        )

    def test_nfc_and_known_endings(self):
        result = analyze("அரிது\nஉலகு")
        self.assertTrue(unicodedata.is_normalized("NFC", result["text"]))
        ending_names = [line["seer"][-1]["vaipaadu"] for line in result["lines"]]
        self.assertIn("பிறப்பு", ending_names)

    def test_broken_line_fails_for_shape_and_count(self):
        result = analyze("ஒரு")
        self.assertFalse(result["valid"])
        self.assertTrue(any(not rule["pass"] for rule in result["rules"]))


if __name__ == "__main__":
    unittest.main()
