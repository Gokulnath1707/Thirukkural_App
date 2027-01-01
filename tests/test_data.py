import sqlite3
import tempfile
import unittest
from pathlib import Path

from data.build_database import build, load_records, validate


class DatasetTests(unittest.TestCase):
    def test_dataset_validates_and_exports(self):
        records = load_records()
        validate(records)
        with tempfile.TemporaryDirectory() as directory:
            database = Path(directory) / "kurals.sqlite"
            build(records, database)
            connection = sqlite3.connect(database)
            try:
                self.assertEqual(connection.execute("SELECT COUNT(*) FROM kural").fetchone()[0], 1330)
                self.assertEqual(connection.execute("SELECT COUNT(*) FROM adhikaram").fetchone()[0], 133)
                self.assertEqual(connection.execute("SELECT COUNT(*) FROM paal").fetchone()[0], 3)
                self.assertEqual(connection.execute("SELECT text_ta FROM kural WHERE number = 1").fetchone()[0], records[0]["Kural"])
            finally:
                connection.close()


if __name__ == "__main__":
    unittest.main()
