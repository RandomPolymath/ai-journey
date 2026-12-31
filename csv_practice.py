import csv

# Read claims.csv. DictReader turns each row into a dictionary keyed by the header names.
# newline="" is the csv module's required setting for opening files.
with open("claims.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)
        print(type(row["amount"]))
        print(type(int(row["amount"])))
        if int(row["amount"]) > 20000:
            print(f"High value claim: {row['customer']} - Rs {row['amount']}")

# TODO 1: before running, predict: will row["amount"] print as a number or as text?
# TODO 2: inside the loop, add print(type(row["amount"])) and check your prediction.
# TODO 3: print only the customers whose amount is above 20000.
#         You will need int(row["amount"]) to compare, because CSV values are text.