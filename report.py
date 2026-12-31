import csv
from datetime import date
from csv_loader import load_claims

# TODO 1: call load_claims("claims.csv") and unpack the two results into claims and skipped.

claims, skipped = load_claims("claims.csv")

# TODO 2: print how many loaded and how many skipped,
#         then print each skipped claim id with its reason.

print(f"Loaded {len(claims)} claims, skipped {len(skipped)}")
for claim_id, reason in skipped:
    print(f"{claim_id}: {reason}")

# TODO 3: set today = date(2026, 12, 31)  (a fixed date, so the report is repeatable).
today = date(2026, 12, 31)

# TODO 4: write report.csv with the columns claim_id, customer, amount, status, days_open
#         using csv.DictWriter. Each row is a dictionary built from a claim:
#         {"claim_id": claim.claim_id, ..., "days_open": claim.days_open(today)}

with open("report.csv", "w", newline="", encoding="utf-8") as f:
    fieldnames = ["claim_id", "customer", "amount", "status", "days_open"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    for claim in claims:
        row = {
            "claim_id": claim.claim_id,
            "customer": claim.customer,
            "amount": claim.amount,
            "status": claim.status,
            "days_open": claim.days_open(today)
        }
        writer.writerow(row)

# TODO 5: print the claim that has been open the longest.
#         Hint: max(claims, key=lambda c: c.days_open(today))
#         ("lambda" is a tiny one-line function; key= tells max what to compare.)
longest_open_claim = max(claims, key=lambda c: c.days_open(today))
print(longest_open_claim)
print(longest_open_claim.days_open(today))
print(f"The claim that has been open the longest is: {longest_open_claim}")