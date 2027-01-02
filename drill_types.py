from datetime import date

# Explanation: one row exactly as DictReader would give it, with every value as text.
row = {"amount": "10000", "filed_on": "2026-12-01"}

print(type(row["amount"]))
print(row["amount"] + row["amount"])
print(int(row["amount"]) + int(row["amount"]))
print(type(date.fromisoformat(row["filed_on"])))

# TODO: predict all four printed lines BEFORE running. The second one is the surprising one.
#       Then run the file and write down any you got wrong.