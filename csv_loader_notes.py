import csv                                    #import the csv module for reading CSV files
from datetime import date                     #import the date class from the datetime module for working with dates
from models import Claim                      #import the Claim class from the models module for creating Claim Objects


# Read claims from a CSV file and return TWO things:
# the Claim objects that loaded fine, and a list of (claim_id, reason) for rows we skipped.
def load_claims(path):                         # define a function named load_claims that takes a file path as an argument
    claims = []                                # create an empty list to store successfully loaded Claim objects
    skipped = []                               # create an empty list to store information about skipped rows
    with open(path, newline="", encoding="utf-8") as f:               # open the CSV file at the specified path for reading, with UTF-8 encoding and no extra newlines
        for row in csv.DictReader(f):                                  # iterate over each row in the CSV file using DictReader, which returns each row as a dictionary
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
                skipped.append((row.get("claim_id", "?"), str(error)))      #append a tuple containing the claim_id (or "?" if missing) and the error message to the skipped list
                continue
            claims.append(claim)
    return claims, skipped