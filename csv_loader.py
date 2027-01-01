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
            except (ValueError, TypeError, KeyError) as error:
                # ValueError: bad amount, negative amount or bad date.
                # KeyError: a column is missing from the header.
                # TypeError: a row is too short, so a value is None.
                # row.get gives "?" instead of crashing if claim_id itself is missing.
                skipped.append((row.get("claim_id", "?"), str(error)))
                continue
            claims.append(claim)
    return claims, skipped