import csv
from datetime import date
from models import Claim


# Read claims from a CSV file and return TWO things:
# the Claim objects that loaded fine, and a list of (claim_id, reason) for rows we skipped.
def load_claims(path):
    claims = []
    skipped = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                # CSV values are text, so convert the amount to int and the date to a date.
                claim = Claim(
                    row["claim_id"],
                    row["customer"],
                    int(row["amount"]),
                    row["status"],
                    date.fromisoformat(row["filed_on"]),
                )
            except ValueError as error:
                # Bad amount, negative amount, or bad date all raise ValueError.
                skipped.append((row["claim_id"], str(error)))
                continue
            claims.append(claim)
    return claims, skipped