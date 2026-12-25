import json

claim = {
    "claim_id": "C-1001",
    "customer": "John Doe",
    "amount": 10000,
    "status": "pending",
}
claims = [
    claim,
    {"claim_id": "C-1002","customer": "John Moe","amount": 50000,"status": "on hold"},
    {"claim_id": "C-1003","customer": "Ravi Kumar","amount": 122000,"status": "pending"},
]

def is_high_value(claim, limit=70000):
    return claim['amount'] > limit

def summarize_claim(claim):
    return f"{claim['claim_id']}: {claim['customer']} - Rs {claim['amount']} ({claim['status']})"

def total_amount(claims):
    total = 0
    for c in claims:
        total = total + c["amount"]
    return total

print(is_high_value(claims[2]))
print(total_amount(claims))
print(summarize_claim(claims[0]))
print(summarize_claim(claims[1]))
print(summarize_claim(claims[2]))



with open("claims.json", "w") as f:
    json.dump(claims, f, indent=2)

with open("claims.json") as f:
    loaded = json.load(f)

print(loaded[0]["customer"])

for c in claims:
    if is_high_value(c):
        print("High value:", summarize_claim(c))