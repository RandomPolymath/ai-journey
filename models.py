class Claim:
    """One insurance claim."""

    def __init__(self, claim_id, customer, amount, status="pending", filed_on=None):
        # print("Building claim", claim_id)
        if amount < 0:
            raise ValueError("amount cannot be negative")
        self.claim_id = claim_id
        self.customer = customer
        self.amount = amount
        self.status = status
        self.filed_on = filed_on

    def days_open(self, today):
        if self.filed_on is None:
            raise ValueError("this claim has no filing date")
        return (today - self.filed_on).days

    
    def is_high_value(self, limit=70000):
        return self.amount > limit

    def approve(self):
        self.status = "approved"

    def to_dict(self):
        return {
            "claim_id": self.claim_id,
            "customer": self.customer,
            "amount": self.amount,
            "status": self.status,
        }

    def __str__(self):
        return f"{self.claim_id}: {self.customer} - Rs {self.amount} ({self.status})"

    def __repr__(self):
        return f"Claim({self.claim_id!r}, {self.customer!r}, {self.amount!r}, status={self.status!r})"