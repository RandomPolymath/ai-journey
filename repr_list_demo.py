# Explanation: a class with NO __repr__, like Claim was before we added one.
class Plain:
    def __init__(self, name):
        self.name = name


# Explanation: a class WITH a __repr__, like Claim is now.
class Nice:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"Nice({self.name!r})"


# Explanation: built-in strings and tuples already know how to show themselves.
print(["hello", "world"])
print([("C-1005", "amount cannot be negative")])

# Explanation: our own classes only show useful text if we write __repr__.
print([Plain("Asha")])
print([Nice("Asha")])

# TODO 1: predict all four lines before running.
# TODO 2: add a __str__ method to Plain (returning "Plain named ..."), run again, and notice
#         that print([Plain("Asha")]) STILL shows the default. Lists do not use __str__.