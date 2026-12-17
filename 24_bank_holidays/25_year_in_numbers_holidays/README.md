# Python Year in Numbers with Bank Holidays

A beginner-friendly Python script that compares the current year and the next two years in one table: days, weeks, how often each weekday appears, and the UK (England) and Polish public holidays and working days.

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
python year_in_numbers_holidays.py
```

## How it works

### Count the weekdays

`count_weekdays()` starts at January 1 and uses a `while` loop to step through the year one day at a time with `timedelta`. `date.weekday()` returns 0 for Monday up to 6 for Sunday, and `calendar.day_name` turns that number into a name. A dictionary keeps the count for each weekday.

### Days and weeks

`calendar.isleap()` decides whether a year has 366 or 365 days. Floor division (`//`) gives the whole weeks.

### Bank holidays

```python
uk = holidays.UnitedKingdom(subdiv="ENG", years=years)
pl = holidays.Poland(years=years)
```

Each call builds a calendar of public holidays for all the years in the table. `subdiv` selects a UK region: `"ENG"`, `"WLS"`, `"SCT"` or `"NIR"`. Without it, holidays that Scotland doesn't have, such as Easter Monday, are missing.

When a holiday falls on a weekend, the package adds a substitute day such as `Boxing Day (observed)`. These are counted too.

### Working days

`count_working_days()` adds up the Monday-Friday days and subtracts the holidays that fall on those days.

### Print the table

`print_comparison()` takes a list of years and prints one column per year. f-string alignment (`:<12` for the label, `:>10` for each year) keeps the columns lined up, and the table width adjusts to the number of years.

To change the years, edit the list at the bottom of the script.

## Example output

```text
                  2026      2027      2028
------------------------------------------
Days               365       365       366
Weeks               52        52        52
Starts on     Thursday    Friday  Saturday
------------------------------------------
Monday              52        52        52
Tuesday             52        52        52
Wednesday           52        52        52
Thursday            53        52        52
Friday              52        53        52
Saturday            52        52        53
Sunday              52        52        53
------------------------------------------
UK holidays          9        10         9
UK work days       253       253       252
PL holidays         14        14        14
PL work days       253       253       251
```

The years shown depend on the current date. The holiday counts for England include substitute days.

## Python concepts in this example

- Standard-library (`calendar`, `datetime`) and third-party (`holidays`) imports
- Functions and type hints
- `while` loop and date arithmetic with `timedelta`
- Dictionaries and dictionary comprehensions
- Generator expressions with `sum()` and `join()`
- f-strings with alignment
