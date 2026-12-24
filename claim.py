claim = {
    "claim_id": "C-1001",
    "customer": "John Doe",
    "amount": 10000,
    "status": "pending",
}

print(claim["customer"])
claim["status"] = "approved"
claim["city"] = "Bangalore"

claims = [
    claim,
    {"claim_id": "C-1002","customer": "John Moe","amount": 50000,"status": "on hold"},
]

print(len(claims))

for c in claims:              
    print(f"{c['claim_id']}: {c['customer']} - Rs {c['amount']} ({c['status']})")

    claims = [
    claim,
    {"claim_id": "C-1002","customer": "John Moe","amount": 50000,"status": "on hold"},
    {"claim_id": "C-1003","customer": "Ravi Kumar","amount": 122000,"status": "pending"},
]

for c in claims:
    if c['amount'] > 70000:
        print(f"High value claim: {c['claim_id']} - Rs {c['amount']}")