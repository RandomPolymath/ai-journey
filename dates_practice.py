from datetime import date

# Turn the text "2026-12-01" into a real date object.
filed = date.fromisoformat("2026-12-01")
print(filed)

# We use a fixed "today" so the answer never changes (this matters for testing later).
today = date(2027, 1, 15)
print(today)

# Subtracting two dates gives a timedelta, and .days is the number of days between them.
print((today - filed).days)

# strftime formats a date as text: %d is the day, %b the short month name, %Y the year.
print(filed.strftime("%d %b %Y"))

# weekday() gives 0 for Monday up to 6 for Sunday.
print(filed.weekday())

# TODO 1: predict all three outputs, then run the file and compare.
# TODO 2: try date.fromisoformat("not-a-date") and read the last line of the error.
#         Which error type is it? (This is the same type your Claim validation raises.)
# TODO 3: print how many days from filed to date(2027, 1, 15).
# For reference, date.today() gives the real current date, but we avoid it in code we want to test.