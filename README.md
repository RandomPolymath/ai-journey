# AI Journey

My learning log as I build skills toward AI engineering roles.

## What's here
- Python basics (variables, lists, dictionaries, functions)
- Working with JSON files
- Practice project: a small insurance-claims data tool
- Reading and writing CSV files, working with dates, and a claims report

Built with Python. Updated daily.

## Project 1: User Lookup Tool
A command-line Python tool that fetches user data from a public API,
validates input, handles errors, and saves results as JSON.
## Running the tests
`pytest`
## Claims report tool
Load a claims CSV and write a report:

`python claims_cli.py claims.csv --today 2026-12-31`

Options: `--out` (report file name) and `--today` (pretend today's date).
Bad rows are skipped and listed with the reason.

**Skills:** HTTP requests, JSON, functions, error handling, input validation, Git.
**Run it:** `python user_tool.py`