from datetime import date

# TODO 1: how many days are there from 2026-12-01 to 2027-02-10?
#         Predict a number first, then calculate it in code with (later - earlier).days.
earlier = date(2026, 12, 1)
later = date(2027, 2, 10)
days_diff = (later - earlier).days
print(f"Days between {earlier} and {later}: {days_diff}")

# TODO 2: which day of the week is 2027-01-04?
#         weekday() gives 0 for Monday up to 6 for Sunday. Predict first.
target_date = date(2027, 1, 4)
weekday = target_date.weekday()
print(f"Day of the week for {target_date}: {weekday}")

# TODO 3: print 2027-01-04 formatted as "04 Jan 2027" using strftime.
#         The codes are %d (day), %b (short month name) and %Y (four-digit year).

formatted_date = target_date.strftime("%d %b %Y")
print(f"Formatted date: {formatted_date}")