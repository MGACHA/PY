from datetime import date # `date` handles calendar dates; 
from random import Random # `Random` creates repeatable random ornaments.


def days_until_christmas(now: date) -> int:
    christmas = date(now.year, 12, 24) # Set Christmas to December 24 of the current year.
    if now >= christmas:
        christmas = date(now.year + 1, 12, 24) # If Christmas has passed, count down to next year's Christmas instead.
    return (christmas - now).days # Subtracting dates gives a timedelta; return its whole-day count.

# Draw a Christmas tree with randomly placed ornaments.
def draw_christmas_tree(seed: int = 24) -> None:
    random = Random(seed)
    ornaments = ("o","*","J","&","O") # Choose symbols when decorating the tree.

    # Print the star and the top of the tree.
    print("        *")
    print("        |")

    # Build eight rows, making each row two characters wider than the last.
    for row in range(1, 9):
        width = row * 2 - 1
        # Randomly place ornaments among the branch characters.
        line = "".join(
            random.choice(ornaments) if random.random() < 0.20 else "^"
            for _ in range(width)
        )
        # Center the row so the branches form a tree shape.
        print(line.center(17))

    # Finish the tree with a trunk and a greeting.
    print("       ###")
    print("   MERRY CHRISTMAS")


if __name__ == "__main__":
    # Fixed recording date
    #recording_date = date(2026, 12, 9)
    #days = days_until_christmas(recording_date)
    days = days_until_christmas(date.today())

    # Print the title, tree, and number of days remaining.
    print("CHRISTMAS COUNTDOWN")
    print("===================")
    draw_christmas_tree()
    print()
    # Grammar!
    print(f"{days} day{'s' if days != 1 else ''} until Christmas!")
