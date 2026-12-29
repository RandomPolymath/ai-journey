from models import Claim

# Experiment 3: forgetting the parentheses on a method
c = Claim("C-9", "Test", 500)
print(c.is_high_value)
print(c.is_high_value())