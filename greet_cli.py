# TODO: write a program that uses argparse with:
#         - a required "name" argument
#         - an optional --times option that takes a whole number and defaults to 1
#           (use type=int, which converts the typed text into an integer)
#       It should print "Hello, <name>!" that many times.
#
#       Hint: the loop is  for _ in range(args.times):
#       (the underscore _ is the usual name for "a loop variable I don't need")

import argparse

parser = argparse.ArgumentParser()
parser.add_argument("name", help="The name to greet")
parser.add_argument("--times", type=int, default=1, help="Number of times to greet")
args = parser.parse_args()

for _ in range(args.times):
    print(f"Hello, {args.name}!")