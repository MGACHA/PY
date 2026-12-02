import csv
import re
from pathlib import Path


def clean_column_name(name: str) -> str:
    """Convert a column name to snake_case."""
    name = name.replace("$", " usd ")
    name = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", name.strip())
    name = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name)
    name = re.sub(r"[^a-zA-Z0-9]+", "_", name)
    return name.strip("_").lower()


def main() -> None:
    source = Path(__file__).with_name("customers.csv")
    destination = Path(__file__).with_name("clean_customers.csv")

    with source.open("r", encoding="utf-8-sig", newline="") as input_file:
        reader = csv.DictReader(input_file)
        original_columns = reader.fieldnames or []
        cleaned_columns = [clean_column_name(column) for column in original_columns]
        rows = list(reader)

    for original, result in zip(original_columns, cleaned_columns):
        print(f"{original!r} -> {result}")

    with destination.open("w", encoding="utf-8", newline="") as output_file:
        writer = csv.DictWriter(output_file, fieldnames=cleaned_columns)
        writer.writeheader()
        for row in rows:
            writer.writerow(
                {
                    clean_column_name(original): value
                    for original, value in row.items()
                }
            )

    print(f"\nCleaned CSV saved to: {destination}")


if __name__ == "__main__":
    main()
