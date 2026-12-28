import json
from models import Claim

with open("claims.json") as f:
    raw_claims = json.load(f)

claims = []
for d in raw_claims:
    claim = Claim(d["claim_id"], d["customer"], d["amount"], d["status"])
    claims.append(claim)

print(len(claims))   # quick check: should print 3

# TODO 1: print every claim
print("\nAll claims:")
for claim in claims:
    print(claim)

# TODO 2: print only the high-value claims
print("\nHigh-value claims:")
for claim in claims:
    if claim.is_high_value():
        print(claim)

# TODO 3: approve the first claim, then print it again
claims[0].approve()
print("\nAfter approving the first claim:")
print(claims[0])

# TODO 4: add up all the amounts and print the total
total = 0
for claim in claims:
    total = total + claim.amount
print("\nTotal amount: Rs", total)

# TODO 5: save all the claims to claims_updated.json
data = [c.to_dict() for c in claims]
with open("claims_updated.json", "w") as f:
    json.dump(data, f, indent=2)
print("\nSaved to claims_updated.json")