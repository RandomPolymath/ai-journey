from datetime import date

# Explanation: subtracting None from a date crashes with a confusing message.
print(date(2026, 12, 31) - None)