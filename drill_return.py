# Explanation: two versions of the same function. One prints its answer, and one returns it.
def double_and_print(number):
    print(number * 2)


def double_and_return(number):
    return number * 2


# TODO 1: write an assert that checks double_and_return(5) equals 10.
#         Run the file. It should stay silent, which means the check passed.
assert double_and_return(5) == 10

# TODO 2: try to write an assert that checks double_and_print(5) equals 10.
#         Predict what happens, run it, and read the error.
#         What does double_and_print(5) actually give back?
#         (Hint: a function with no return line gives back None.)
# assert double_and_print(5) == 10