# Explanation: a list of dictionaries, like the rows of a CSV.
people = [
    {"name": "Asha", "age": 31},
    {"name": "Ravi", "age": 27},
    {"name": "Meera", "age": 35},
]

# TODO 1: use max(...) with key=lambda to print the oldest person's name.
#         Remember: max returns the whole dictionary, so you still need ["name"] afterwards.
print(max(people, key=lambda person: person["age"]))
print(max(people, key=lambda person: person["age"])["name"])

# TODO 2: use min(...) with key=lambda to print the youngest person's name.
print(min(people, key=lambda person: person["age"]))
print(min(people, key=lambda person: person["age"])["name"])

# TODO 3: rewrite the lambda from TODO 1 as a normal function with def,
#         pass it as key=your_function (no brackets), and check it gives the same answer.

# Explanation: the same measuring rule as the lambda, but written as a normal function with a name.
# It takes ONE person and gives back the number that max should compare (their age).
def get_age(person):
    return person["age"]


# Explanation: key=get_age has NO brackets. We hand max the function itself,
# and max calls it once for each person.
oldest_with_def = max(people, key=get_age)
print(oldest_with_def["name"])