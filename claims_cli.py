import argparse
import csv
from datetime import date
from csv_loader import load_claims


# Explanation: describes the three arguments the program accepts (worked example, nothing to do here).
# type=date.fromisoformat makes argparse convert "2026-12-31" into a real date for us,
# and reject anything that is not a valid date with a clear message.
def parse_args():
    parser = argparse.ArgumentParser(description="Load claims from a CSV file and write a report.")
    parser.add_argument("csv_path", help="path to the claims CSV file")
    parser.add_argument("--out", default="report.csv", help="where to write the report (default: report.csv)")
    parser.add_argument("--today", type=date.fromisoformat, default=None,
                        help="pretend today is this date, YYYY-MM-DD (default: the real date)")
    return parser.parse_args()


# TODO 1: build_report_rows(claims, today) returns a list of dictionaries, one per claim,
#         with the keys claim_id, customer, amount, status, days_open (in that order).
def build_report_rows(claims, today):
    rows = []
    for claim in claims:
        rows.append({
            "claim_id": claim.claim_id,
            "customer": claim.customer,
            "amount": claim.amount,
            "status": claim.status,
            "days_open": claim.days_open(today),
        })
    return rows


# TODO 2: write_report(rows, path) writes the rows to a CSV file using csv.DictWriter
#         (header first, then every row), like your earlier report.py.
def write_report(rows, path):
    # Explanation: the column names, in the order they should appear in the file.
    fieldnames = ["claim_id", "customer", "amount", "status", "days_open"]
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


# TODO 3: find_longest_open(claims, today) returns the claim that has been open the longest
#         among claims whose status is NOT "approved", or None if there are none.
def find_longest_open(claims, today):
    # Explanation: keep only the claims that are not approved.
    open_claims = [c for c in claims if c.status != "approved"]

    # Explanation: max() crashes on an empty list, so we check first and return None instead.
    if not open_claims:
        return None

    return max(open_claims, key=lambda c: c.days_open(today))


# Explanation: main() joins everything together. It is the ONLY place that prints
# or reads the real clock.
def main():
    args = parse_args()
    today = args.today or date.today()

    # TODO 4: call load_claims(args.csv_path), print "Loaded X claims, skipped Y",
    #         then print each skipped row as "  C-1005: <reason>" (two spaces at the start).
    claims, skipped = load_claims(args.csv_path)
    print(f"Loaded {len(claims)} claims, skipped {len(skipped)}")
    for claim_id, reason in skipped:
        print(f"  {claim_id}: {reason}")

    # TODO 5: rows = build_report_rows(...), then write_report(rows, args.out),
    #         then print "Report written to <path>".
    rows = build_report_rows(claims, today)
    write_report(rows, args.out)
    print(f"Report written to {args.out}")

    # TODO 6: longest = find_longest_open(...). If it is None, print "No open claims".
    #         Otherwise print "Longest-open claim still open: <id> for <N> days".
    longest = find_longest_open(claims, today)
    if longest is None:
        print("No open claims")
    else:
        print(f"Longest-open claim still open: {longest.claim_id} for {longest.days_open(today)} days")

if __name__ == "__main__":
    main()
