import csv
from datetime import date
from models import Claim
from claims_cli import build_report_rows, write_report, find_longest_open

# Explanation: one fixed "today" keeps every expected answer the same on every run.
TODAY = date(2026, 12, 31)


# Explanation: three claims with known filing dates, built fresh for each test.
# C-1 is pending and open 30 days, C-2 is approved and open 60 days, C-3 is pending and open 11 days.
def make_claims():
    return [
        Claim("C-1", "Asha", 100, status="pending", filed_on=date(2026, 12, 1)),
        Claim("C-2", "Ravi", 200, status="approved", filed_on=date(2026, 11, 1)),
        Claim("C-3", "John", 300, status="pending", filed_on=date(2026, 12, 20)),
    ]


# Explanation: each report row must have the five columns in order, with days_open calculated.
def test_report_rows_have_the_five_columns():
    rows = build_report_rows(make_claims(), TODAY)
    assert list(rows[0].keys()) == ["claim_id", "customer", "amount", "status", "days_open"]
    assert rows[0]["days_open"] == 30


# TODO 1: test that build_report_rows returns one row per claim, and that the
#         days_open values for the three claims are 30, 60 and 11.
def test_report_rows_are_one_per_claim_with_correct_days_open():
    # Arrange and Act: build the rows from the three known claims.
    rows = build_report_rows(make_claims(), TODAY)

    # Assert: three rows, and the days_open values in the same order as the claims.
    assert len(rows) == 3
    assert [row["days_open"] for row in rows] == [30, 60, 11]


# TODO 2: test that find_longest_open returns claim C-1 (the approved C-2 is ignored,
#         even though it has been open longer).
def test_find_longest_open_ignores_approved_claims():
    # Act: C-2 has been open 60 days but is approved, so the winner should be C-1 (30 days).
    longest = find_longest_open(make_claims(), TODAY)

    # Assert: we got a claim back, and it is the right one.
    assert longest.claim_id == "C-1"


# TODO 3: test that find_longest_open returns None when every claim is approved,
#         and also when the list is empty. (Two separate tests are clearer than one.)
def test_find_longest_open_returns_none_when_all_approved():
    # Arrange: two claims, both approved.
    claims = [
        Claim("C-1", "Asha", 100, status="approved", filed_on=date(2026, 12, 1)),
        Claim("C-2", "Ravi", 200, status="approved", filed_on=date(2026, 11, 1)),
    ]

    # Act and Assert: nothing is open, so the answer is None.
    assert find_longest_open(claims, TODAY) is None


# Explanation: the second half of TODO 3. An empty list must not crash max(), it must give None.
def test_find_longest_open_returns_none_for_an_empty_list():
    assert find_longest_open([], TODAY) is None


# TODO 4: test write_report using tmp_path. Write two rows to a file, read it back
#         with csv.DictReader, and check that you get two rows with the right claim_ids.
def test_write_report_writes_the_rows_to_a_file(tmp_path):
    # Arrange: two rows of the shape build_report_rows produces, and a path in the temporary folder.
    rows = [
        {"claim_id": "C-1", "customer": "Asha", "amount": 100, "status": "pending", "days_open": 30},
        {"claim_id": "C-2", "customer": "Ravi", "amount": 200, "status": "approved", "days_open": 60},
    ]
    file_path = tmp_path / "report.csv"

    # Act: write the file.
    write_report(rows, file_path)

    # Read it back. list(...) turns the reader into a normal list of dictionaries.
    with open(file_path, newline="", encoding="utf-8") as f:
        loaded = list(csv.DictReader(f))

    # Assert: two data rows came back, with the right ids, and values are TEXT when read from CSV.
    assert len(loaded) == 2
    assert [row["claim_id"] for row in loaded] == ["C-1", "C-2"]
    assert loaded[0]["amount"] == "100"