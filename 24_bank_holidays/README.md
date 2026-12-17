# Python Bank Holidays: UK and Poland

A short, beginner-friendly Python script that prints all public holidays for England and Poland in 2027, with a total for each country.

## Requirements

- Python 3
- The third-party package [`holidays`](https://pypi.org/project/holidays/)

Install it with:

```powershell
python -m pip install holidays
```

## Run the script

From this directory, run:

```powershell
python bank_holidays.py
```

On Windows, if Polish characters cause a `UnicodeEncodeError`, run this first:

```powershell
$env:PYTHONUTF8=1
```

## How it works

### Create a holiday calendar

```python
uk = holidays.UnitedKingdom(subdiv="ENG", years=2027)
pl = holidays.Poland(years=2027)
```

Each call creates a dictionary-like object: the keys are dates and the values are holiday names.

### Print the holidays in order

`sorted(uk.items())` returns each `(date, name)` pair sorted by date, and a `for` loop prints them. `len(uk)` gives the number of holidays.

### Choosing a UK region

Bank holidays differ across the UK, so `subdiv` selects a region:

| Value | Region |
|---|---|
| `"ENG"` | England |
| `"WLS"` | Wales |
| `"SCT"` | Scotland |
| `"NIR"` | Northern Ireland |

Without `subdiv`, the list only contains holidays shared by the whole UK. For example, Easter Monday and the Late Summer Bank Holiday are missing because Scotland doesn't have them.

### Substitute days

When a holiday falls on a weekend, the package adds a substitute weekday, such as `Boxing Day (observed)`. These are included in the count, so the total can be higher than the number of holidays in a calendar.

## Example output

```text
HOLIDAYS UK 2027
2027-01-01 New Year's Day
2027-03-26 Good Friday
2027-03-29 Easter Monday
2027-05-03 May Day
2027-05-31 Spring Bank Holiday
2027-08-30 Late Summer Bank Holiday
2027-12-25 Christmas Day
2027-12-26 Boxing Day
2027-12-27 Christmas Day (observed)
2027-12-28 Boxing Day (observed)
UK holidays 10
HOLIDAYS PL 2027
...
PL holidays 14
```

Polish holiday names are shown in Polish.

## Python concepts in this example

- Installing and importing an external package
- Dictionary-like objects and `.items()`
- Sorting with `sorted()`
- `for` loops and `len()`
- f-strings
