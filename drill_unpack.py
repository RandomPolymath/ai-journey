# TODO 1: write a function min_avg_max(numbers) that returns THREE things:
#         the smallest number, the average, and the biggest number.
#         Hint: min(numbers), max(numbers), and sum(numbers) / len(numbers).

def min_avg_max(numbers):
    return min(numbers), sum(numbers) / len(numbers), max(numbers)

# TODO 2: call it with [4, 9, 2, 7] and unpack the result into three names, then print each one.
min_val, avg_val, max_val = min_avg_max([4, 9, 2, 7])
print(f"Minimum: {min_val}")
print(f"Average: {avg_val}")
print(f"Maximum: {max_val}")

# TODO 3: predict what happens if you unpack into only TWO names, then try it and read the last line of the error.
try:
    two_vals,one_vals = min_avg_max([4, 9, 2, 7])
    print(f"Two values: {two_vals}")
    print(f"One value: {one_vals}")
except ValueError as e:
    print(f"Error: {e}")