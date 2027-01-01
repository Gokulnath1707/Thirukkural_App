import json

from datasets import load_dataset


DATASET_NAME = "Selvakumarduraipandian/Thirukural"
JSON_OUTPUT = "thirukkural_dataset.json"


def load_thirukkural_dataset():
    """Load the Thirukkural dataset."""
    return load_dataset(DATASET_NAME)


def export_to_json(dataset, json_path):
    """Write dataset records directly to a UTF-8 JSON array."""
    with open(json_path, "w", encoding="utf-8") as json_file:
        json.dump(dataset.to_list(), json_file, ensure_ascii=False, indent=2)
        json_file.write("\n")


if __name__ == "__main__":
    ds = load_thirukkural_dataset()
    train_dataset = ds["train"]
    export_to_json(train_dataset, JSON_OUTPUT)

    print(f"Loaded {len(train_dataset)} records with columns: {train_dataset.column_names}")
    print(f"Saved JSON to: {JSON_OUTPUT}")