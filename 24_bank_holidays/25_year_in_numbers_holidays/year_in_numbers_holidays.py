
# import modules:
import holidays  # External package (pip install holidays): public holidays for many countries.
from calendar import isleap, day_name  # isleap(): is it a leap year? day_name: "Monday", "Tuesday", ...
from datetime import date, timedelta  # date: a calendar date; timedelta: a step of time (e.g. one day)


def count_weekdays(year: int) -> dict[str, int]:
    # Start with every weekday at 0: {"Monday": 0, "Tuesday": 0, ...}
    counts = {name: 0 for name in day_name}
    current = date(year, 1, 1)  # Begin on January 1.
    while current.year == year:
        # weekday() gives 0 for Monday ... 6 for Sunday; day_name turns it into a name.
        counts[day_name[current.weekday()]] += 1
        current += timedelta(days=1)  # Move to the next day.
    return counts


# Working days = Monday-Friday days minus the public holidays that fall on those days.
def count_working_days(weekday_counts: dict[str, int], country_holidays: holidays.HolidayBase, year: int) -> int:
    weekdays = sum(weekday_counts[name] for name in list(day_name)[:5])  # First five names: Monday-Friday.
    holidays_on_weekdays = sum(1 for day in country_holidays if day.year == year and day.weekday() < 5)
    return weekdays - holidays_on_weekdays


# Takes a list of years, e.g. [2026, 2027, 2028], and prints one comparison table.
def print_comparison(years: list[int]) -> None:
    counts = {year: count_weekdays(year) for year in years}
    days = {year: 366 if isleap(year) else 365 for year in years}  # A leap year has one extra day.
    width = 12 + 10 * len(years) # Table width: 12 characters for the label column + 10 for each year column.

    # One holiday calendar per country, covering all the years in the table.
    uk = holidays.UnitedKingdom(subdiv="ENG", years=years)# subdiv="ENG","WLS","SCT","NIR"
    pl = holidays.Poland(years=years)

    # :<12 pads the text to 12 characters (left-aligned); :>10 right-aligns in 10 characters.
    print(f"{'':<12}" + "".join(f"{year:>10}" for year in years))
    print("-" * width)
    print(f"{'Days':<12}" + "".join(f"{days[year]:>10}" for year in years))
    print(f"{'Weeks':<12}" + "".join(f"{days[year] // 7:>10}" for year in years))
    print(f"{'Starts on':<12}" + "".join(f"{day_name[date(year, 1, 1).weekday()]:>10}" for year in years))
    print("-" * width)

    # Every year has the same weekday names, so one loop fills each row.
    for name in day_name:
        print(f"{name:<12}" + "".join(f"{counts[year][name]:>10}" for year in years))
    print("-" * width)

    # Holidays: how many in each year, and how many working days are left.
    print(f"{'UK holidays':<12}" + "".join(f"{sum(1 for d in uk if d.year == year):>10}" for year in years))
    print(f"{'UK work days':<12}" + "".join(f"{count_working_days(counts[year], uk, year):>10}" for year in years))
    print(f"{'PL holidays':<12}" + "".join(f"{sum(1 for d in pl if d.year == year):>10}" for year in years))
    print(f"{'PL work days':<12}" + "".join(f"{count_working_days(counts[year], pl, year):>10}" for year in years))


if __name__ == "__main__":
    this_year = date.today().year

    print_comparison([this_year, this_year + 1, this_year + 2])
