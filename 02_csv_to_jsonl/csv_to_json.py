import csv #reading and writing CSV files
import json #converting Python dictionaries into JSON text
from pathlib import Path
#Stream one CSV row as one JSON object per line
def csv_to_jsonl(source: Path, destination: Path) -> int:
    count = 0

    # utf-8-sig handles CSV files that may begin with a UTF-8 BOM.
    with source.open("r", encoding="utf-8-sig", newline="") as input_file:
        reader = csv.DictReader(input_file)
        with destination.open("w", encoding="utf-8") as output_file:
            for row in reader:
                output_file.write(json.dumps(row, ensure_ascii=False) + "\n")
                count += 1
    return count

#Write all CSV rows inside one JSON array
def csv_to_json(source: Path, destination: Path) -> int:
    with source.open("r", encoding="utf-8-sig", newline="") as input_file:
        rows = list(csv.DictReader(input_file))
    with destination.open("w", encoding="utf-8") as output_file:
        json.dump(rows, output_file, ensure_ascii=False, indent=2)
    return len(rows)

def main() -> None:
    folder = Path(__file__).resolve().parent

    # Read the existing CSV and create separate output files.
    source = folder / "customers.csv"
    json_destination = folder / "customers.json"
    jsonl_destination = folder / "customers.jsonl"

    # Produce both formats from the same input data.
    json_count = csv_to_json(source, json_destination)
    jsonl_count = csv_to_jsonl(source, jsonl_destination)

    print(f"Converted {json_count} rows to JSON")
    print(f"Saved output to: {json_destination}")
    print("\nJSON preview:")
    print(json_destination.read_text(encoding="utf-8"))

    print(f"\nConverted {jsonl_count} rows to JSONL")
    print(f"Saved output to: {jsonl_destination}")
    print("\nJSONL preview:")
    print(jsonl_destination.read_text(encoding="utf-8"))


# Run main only when this file is executed directly.
if __name__ == "__main__":
    main()
