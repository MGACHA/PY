# Python Christmas Countdown

🎥 **Watch the short video:** [Python Christmas Countdown on YouTube](https://youtube.com/shorts/-nrvqMzmQw4?feature=share)

A festive, beginner-friendly Python script that prints an ASCII Christmas tree and calculates how many days remain until December 24.

## Preview

![Christmas countdown output showing 19 days until Christmas](images/todays_date.png)

The tree uses a fixed random seed, so its ornament pattern stays the same each time the script runs. The countdown changes based on the current date.

## Requirements

- Python 3
- No third-party packages

## Run the script

From this directory, run:

```powershell
python christmas_countdown.py
```

## How it works

### Countdown calculation

The script imports `date` from Python's built-in `datetime` module. It gets today's date with `date.today()`, then `days_until_christmas()` subtracts that date from December 24 of the current year.

If today's date is December 24 or later, the function uses December 24 of the next year. Subtracting two `date` objects returns a `timedelta`; its `.days` attribute gives the number of whole days.

### Tree and ornaments

`draw_christmas_tree()` uses a loop to print eight rows. Each row grows wider than the previous one, and `.center()` aligns the rows to form a tree. The `random` module places ornaments among the branch characters.

The function uses `Random(seed)` with a fixed seed, so the ornament pattern is repeatable instead of changing each time the script runs.

### Output

The main block prints a title, draws the tree, and displays the countdown. The f-string chooses the singular `"day"` when the count is one and `"days"` otherwise.

## Example output

![Christmas countdown output showing 15 days until Christmas](images/15days.png)

The number of days shown in the screenshots depends on the date when they were captured. Running the script calculates a fresh countdown for the current date.

## Python concepts in this example

- Standard-library imports
- Functions and type hints
- Date subtraction with `datetime.date`
- Loops, string construction, and string alignment
- Reproducible pseudo-random output
- f-strings and simple singular/plural formatting
