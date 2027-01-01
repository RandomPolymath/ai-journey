import argparse

# Explanation: describe the arguments the program accepts.
parser = argparse.ArgumentParser(description="Say hello.")
parser.add_argument("name", help="who to greet")
parser.add_argument("--shout", action="store_true", help="use capital letters")

# Explanation: read what the user actually typed.
args = parser.parse_args()

message = f"Hello, {args.name}!"
print(message.upper() if args.shout else message)

# TODO 1: run: python argparse_demo.py Asha
# TODO 2: run: python argparse_demo.py Asha --shout
# TODO 3: run: python argparse_demo.py --help      (notice the help text is written for you)
# TODO 4: run: python argparse_demo.py             (read the error: the name is required)