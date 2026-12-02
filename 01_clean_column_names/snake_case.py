import csv  # Module for reading and writing CSV files
import re  # Module for regular expression text matching/replacement
from pathlib import Path  # File path handling

# convert column to snake_case
def to_snake_case(name: str) -> str:
    name = name.replace("$", " usd ").strip()
    name = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", name)
    name = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name)
    return re.sub(r"[^a-zA-Z0-9]+", "_", name).strip("_").lower()

# Script's location
def main() -> None:
    src = Path(__file__).with_name("Customers_data.csv")
    dst = Path(__file__).with_name("Customers_data_cleaned.csv")

    # Open the source CSV (utf-8-sig strips any BOM) and load all rows into memory
    with src.open("r", encoding="utf-8-sig", newline="") as f_in:
        rows = list(csv.reader(f_in))

    # Clean the header row (rows[0]) into snake_case and log each mapping
    headers = [to_snake_case(col) for col in rows[0]]
    for raw, clean in zip(rows[0], headers):
        print(f"{raw!r} -> {clean}")

    # Write the cleaned headers and unchanged data rows (rows[1:]) to the output
    with dst.open("w", encoding="utf-8", newline="") as f_out:
        writer = csv.writer(f_out)
        writer.writerow(headers)
        writer.writerows(rows[1:])

# Run main() only when executed directly as a script, not when imported as a module
if __name__ == "__main__":
    main()