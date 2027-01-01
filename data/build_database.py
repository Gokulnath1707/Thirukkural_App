"""Validate the supplied Kural JSON and build the offline SQLite seed database."""

from __future__ import annotations

import json
import sqlite3
import shutil
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "thirukkural_dataset.json"
DATABASE = Path(__file__).with_name("thirukkural.sqlite")
BUNDLED_DATABASE = ROOT / "mobile" / "assets" / "thirukkural.db"

REQUIRED_FIELDS = {
    "ID", "Adhigaram_ID", "Paal", "Iyal", "Adhigaram", "Kural",
    "Transliteration", "Vilakam", "Couplet", "Chapter", "Section",
    "Athigaram", "Kalaingar_Urai", "Parimezhalagar_Urai",
    "M_Varadharajanar", "Solomon_Pappaiya",
}


def load_records() -> list[dict[str, object]]:
    records = json.loads(SOURCE.read_text(encoding="utf-8"))
    if not isinstance(records, list):
        raise ValueError("Dataset must be a JSON array")
    return [
        {key: unicodedata.normalize("NFC", value) if isinstance(value, str) else value for key, value in record.items()}
        for record in records
    ]


def validate(records: list[dict[str, object]]) -> None:
    errors: list[str] = []
    if len(records) != 1330:
        errors.append(f"Expected 1330 kurals, found {len(records)}")
    ids = [record.get("ID") for record in records]
    if ids != list(range(1, 1331)):
        errors.append("IDs must be consecutive from 1 to 1330")
    chapters = Counter(record.get("Adhigaram_ID") for record in records)
    if set(chapters) != set(range(1, 134)) or any(count != 10 for count in chapters.values()):
        errors.append("Expected 133 adhikarams with exactly 10 kurals each")
    for position, record in enumerate(records, start=1):
        missing = REQUIRED_FIELDS - record.keys()
        if missing:
            errors.append(f"Record {position} is missing: {', '.join(sorted(missing))}")
            continue
        for field in REQUIRED_FIELDS:
            value = str(record[field])
            if not value.strip():
                errors.append(f"Record {position} has an empty {field}")
            if not unicodedata.is_normalized("NFC", value):
                errors.append(f"Record {position} has non-NFC {field}")
    if errors:
        raise ValueError("\n".join(errors))


def build(records: list[dict[str, object]], database: Path = DATABASE) -> None:
    if database.exists():
        database.unlink()
    with sqlite3.connect(database) as connection:
        connection.executescript("""
            PRAGMA foreign_keys = ON;
            CREATE TABLE paal (id INTEGER PRIMARY KEY, name_ta TEXT NOT NULL UNIQUE);
            CREATE TABLE iyal (
                id INTEGER PRIMARY KEY, paal_id INTEGER NOT NULL REFERENCES paal(id),
                name_ta TEXT NOT NULL, UNIQUE(paal_id, name_ta)
            );
            CREATE TABLE adhikaram (
                id INTEGER PRIMARY KEY, iyal_id INTEGER NOT NULL REFERENCES iyal(id),
                name_ta TEXT NOT NULL, UNIQUE(iyal_id, name_ta)
            );
            CREATE TABLE kural (
                id INTEGER PRIMARY KEY, adhikaram_id INTEGER NOT NULL REFERENCES adhikaram(id),
                number INTEGER NOT NULL UNIQUE, text_ta TEXT NOT NULL,
                transliteration TEXT NOT NULL
            );
            CREATE TABLE source_licence (
                id INTEGER PRIMARY KEY, field_name TEXT NOT NULL UNIQUE,
                source TEXT, licence TEXT, status TEXT NOT NULL
            );
        """)
        paal_ids: dict[str, int] = {}
        iyal_ids: dict[tuple[int, str], int] = {}
        for record in records:
            paal = str(record["Paal"])
            if paal not in paal_ids:
                cursor = connection.execute("INSERT INTO paal(name_ta) VALUES (?)", (paal,))
                paal_ids[paal] = cursor.lastrowid
            key = (paal_ids[paal], str(record["Iyal"]))
            if key not in iyal_ids:
                cursor = connection.execute("INSERT INTO iyal(paal_id, name_ta) VALUES (?, ?)", key)
                iyal_ids[key] = cursor.lastrowid
            connection.execute(
                "INSERT INTO adhikaram(id, iyal_id, name_ta) VALUES (?, ?, ?)",
                (record["Adhigaram_ID"], iyal_ids[key], record["Adhigaram"]),
            ) if int(record["ID"]) % 10 == 1 else None
            connection.execute(
                "INSERT INTO kural(adhikaram_id, number, text_ta, transliteration) VALUES (?, ?, ?, ?)",
                (record["Adhigaram_ID"], record["ID"], record["Kural"], record["Transliteration"]),
            )
        connection.executemany(
            "INSERT INTO source_licence(field_name, source, licence, status) VALUES (?, ?, ?, ?)",
            [(field, "Selvakumarduraipandian/Thirukural", None, "licence-unverified") for field in REQUIRED_FIELDS],
        )
    connection.close()


if __name__ == "__main__":
    records = load_records()
    validate(records)
    build(records)
    BUNDLED_DATABASE.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(DATABASE, BUNDLED_DATABASE)
    print(f"Validated {len(records)} kurals and wrote {DATABASE}")
