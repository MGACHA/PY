# Convert CSV Headers to snake_case

[Watch this on YouTube](https://youtu.be/8tRv5Tme0Wg)

## Purpose

`snake_case.py` reads `Customers_data.csv`, cleans its header row, and saves the result as `Customers_data_cleaned.csv`.

The data rows are copied without changes. Only the column names are transformed.

## Files

- `snake_case.py` — the Python script
- `Customers_data.csv` — input CSV with the original headers
- `Customers_data_cleaned.csv` — output CSV with cleaned headers

## Run

Run PowerShell from this folder:

```powershell
python snake_case.py
```

## What the script does

1. Uses `Path` to find the input and output files next to the script.
2. Opens `Customers_data.csv` with `utf-8-sig`, which also handles a possible UTF-8 BOM.
3. Loads the CSV rows into memory with `csv.reader`.
4. Treats the first row as the header.
5. Converts each header with the `to_snake_case()` function.
6. Prints every original-to-cleaned header pair.
7. Writes the cleaned headers and unchanged data rows to `Customers_data_cleaned.csv`.

## Header-cleaning rules

`to_snake_case()` applies these changes:

- replaces `$` with ` usd `;
- removes spaces at the beginning and end;
- separates capitalised or camelCase words;
- replaces spaces, symbols, and other non-alphanumeric characters with underscores;
- removes leading and trailing underscores;
- converts the result to lowercase.

## Example

### Before cleaning

`Customers_data.csv`

![CSV before header cleaning](images/before.png)

### After cleaning

`Customers_data_cleaned.csv`

![CSV after header cleaning](images/after.png)

### Header transformations

```text
'Customer ID'      -> customer_id
'Order Total ($)'  -> order_total_usd
'createdAt'        -> created_at
'Email Address'    -> email_address
```

## Important behaviour

- The original `Customers_data.csv` is not modified.
- A new file, `Customers_data_cleaned.csv`, is created or overwritten.
- All rows below the header are written unchanged.
- The script loads the complete input file into memory, so it is best suited to small or medium-sized CSV files.

## One-minute explanation

“This script reads `Customers_data.csv` and focuses on the first row, which contains the column names. It converts each name to a consistent snake_case format, for example changing `Order Total ($)` to `order_total_usd`. The script prints the before-and-after names and writes a new file called `Customers_data_cleaned.csv`. The data rows remain unchanged.”
