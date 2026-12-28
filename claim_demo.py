class Claim:
    def __init__(self, claim_id, customer, amount, status="pending"):
        self.claim_id = claim_id
        self.customer = customer
        self.amount = amount
        self.status = status

    def is_high_value(self, limit=70000):
        return self.amount > limit

    def summary(self):
        return f"{self.claim_id}: {self.customer} - Rs {self.amount} ({self.status})"

    def approve(self):
        self.status = "approved"


c1 = Claim("C-1001", "John Doe", 10000)
c2 = Claim("C-1003", "Ravi Kumar", 122000)

print(c1.summary())
print(c2.is_high_value())
c1.approve()
print(c1.summary())
print(c1.amount)
print(c2.summary())
print(c2.amount)