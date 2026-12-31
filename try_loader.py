from csv_loader import load_claims

# Load the sample file. The function returns two things, which we unpack into two names.
claims, skipped = load_claims("claims.csv")
print(f"Loaded {len(claims)} claims, skipped {len(skipped)}")

# Show the raw lists exactly as Python holds them.
print("\nRaw claims list:")
print(claims)
print("\nRaw skipped list:")
print(skipped)

# Show each loaded claim. print(claim) uses the __str__ method from models.py.
print("\nLoaded claims:")
for claim in claims:
    print(claim)

# TODO: loop over skipped and print each one as: C-1005: <reason>
print("\nSkipped rows:")
for claim_id, reason in skipped:
    print(f"{claim_id}: {reason}")