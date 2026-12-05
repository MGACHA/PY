# CSV to JSON and JSONL
[Watch this on YouTube](https://www.youtube.com/watch?v=AAklWP-ov2I&feature=youtu.be)

This Python example converts a CSV file containing customer data into two different JSON formats:

- `customers.json` — a standard JSON array
- `customers.jsonl` — one JSON object per line

![CSV source file](images/csv.png)

## Source file

The source file is [`customers.csv`](customers.csv). It contains a header row and three customer records:

| Customer ID | Order Total (£) | createdAt | Email Address |
|---|---:|---|---|
| 1001 | 25.50 | 2026-01-02 10:15:00 | ada@example.com |
| 1002 | 49.99 | 2026-01-03 14:30:00 | grace@example.com |
| 1003 | 12.75 | 2026-01-04 09:45:00 | linus@example.com |

## Running the script

Run the script from a terminal:

```powershell
python csv_to_json.py
```

The script reads `customers.csv` from the same directory and creates both output files. It also prints conversion counts and formatted previews in the terminal.

## How it works

The script uses three standard-library modules:

- `csv` — reads and parses CSV data
- `json` — converts Python data into JSON
- `pathlib.Path` — resolves file locations

`csv.DictReader` reads each CSV row as a Python dictionary. Each CSV column name becomes a dictionary key, and the value in that column becomes the dictionary value.

The script reads input using `utf-8-sig`, which supports normal UTF-8 files and files that contain a UTF-8 byte-order mark (BOM). Output is written using UTF-8, and `ensure_ascii=False` preserves characters such as the pound sign in `£`.

## JSON output

The `csv_to_json()` function loads all rows into a list and writes the list as one JSON array.

```python
rows = list(csv.DictReader(input_file))
json.dump(rows, output_file, ensure_ascii=False, indent=2)
```

![Customers JSON output](images/json.png)

The resulting [`customers.json`](customers.json) starts with `[` and ends with `]`:

```json
[
  {
    " Customer ID ": "1001",
    "Order Total (£)": "25.50",
    "createdAt": "2026-01-02 10:15:00",
    "Email Address": "ada@example.com"
  }
]
```

JSON is useful when the application needs to load the complete dataset as one document.

**Typical uses:** API responses, configuration, small datasets, and document storage.

## JSONL output

The `csv_to_jsonl()` function processes the CSV one row at a time and writes each row as an independent JSON object.

```python
for row in reader:
    output_file.write(json.dumps(row, ensure_ascii=False) + "\n")
```

![Customers JSONL output](images/jsonl.png)

The resulting [`customers.jsonl`](customers.jsonl) contains one JSON object on each line:

```jsonl
{" Customer ID ": "1001", "Order Total (£)": "25.50", "createdAt": "2026-01-02 10:15:00", "Email Address": "ada@example.com"}
{" Customer ID ": "1002", "Order Total (£)": "49.99", "createdAt": "2026-01-03 14:30:00", "Email Address": "grace@example.com"}
{" Customer ID ": "1003", "Order Total (£)": "12.75", "createdAt": "2026-01-04 09:45:00", "Email Address": "linus@example.com"}
```

JSONL does not use an outer array or commas between records. This makes it possible to read, append, and process one record at a time.

**Typical uses:** log files, large datasets, data pipelines, streaming, and machine-learning datasets.

## JSON vs. JSONL

| Feature | JSON | JSONL |
|---|---|---|
| Structure | One complete JSON document | One JSON object per line |
| Collection wrapper | Uses an outer array | No outer array |
| Memory usage | The JSON conversion loads all rows into memory | Rows can be processed while streaming |
| Adding records | Usually requires updating the document | A new line can be appended |
| Reading | Load the complete document | Read and process the file line by line |
| Best for | Smaller datasets and structured documents | Large datasets and streaming workflows |

## Key implementation details

- `csv_to_jsonl()` returns the number of rows written.
- `csv_to_json()` loads the CSV rows, returns the record count, and writes the JSON array.
- `main()` locates all files relative to `csv_to_json.py`, avoiding dependence on the terminal's current directory.
- The `if __name__ == "__main__":` block ensures the conversion runs only when the script is executed directly.

## Key takeaway

Use **JSON** when you need one complete, easy-to-open document. Use **JSONL** when you need to process a large dataset incrementally or send records through a streaming pipeline.
