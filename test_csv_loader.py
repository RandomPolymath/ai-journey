from csv_loader import load_claims


# Explanation: write a tiny CSV into a temporary folder, load it, and check the good row loads.
def test_load_claims_reads_a_good_row(tmp_path):
    # Arrange: tmp_path is a throwaway folder. write_text creates a small CSV file inside it.
    file_path = tmp_path / "claims.csv"
    file_path.write_text(
        "claim_id,customer,amount,status,filed_on\n"
        "C-1,Asha,5000,pending,2026-12-01\n",
        encoding="utf-8",
    )

    # Act: load the file we just wrote.
    claims, skipped = load_claims(file_path)

    # Assert: one claim loaded, its amount became a real number, and nothing was skipped.
    assert len(claims) == 1
    assert claims[0].amount == 5000
    assert skipped == []

    # TODO: write a test where one row has amount "-5". Check that len(claims) == 0
#       and len(skipped) == 1 and that skipped[0][0] is that claim's id.
def test_load_claims_skips_a_row_with_negative_amount(tmp_path):
    # Arrange: tmp_path is a throwaway folder. write_text creates a small CSV file inside it.
    file_path = tmp_path / "claims.csv"
    file_path.write_text(
        "claim_id,customer,amount,status,filed_on\n"
        "C-2,Ravi,-5,pending,2026-12-01\n",
        encoding="utf-8",
    )

    # Act: load the file we just wrote.
    claims, skipped = load_claims(file_path)

    # Assert: no claims loaded, one row skipped, and the skipped claim id is correct.
    assert len(claims) == 0
    assert len(skipped) == 1
    assert skipped[0][0] == "C-2"

# TODO: write a test where one row has filed_on "not-a-date" and check it is skipped.
def test_load_claims_skips_a_row_with_invalid_filed_on_date(tmp_path):
    # Arrange: tmp_path is a throwaway folder. write_text creates a small CSV file inside it.
    file_path = tmp_path / "claims.csv"
    file_path.write_text(
        "claim_id,customer,amount,status,filed_on\n"
        "C-3,Meera,10000,pending,not-a-date\n",
        encoding="utf-8",
    )

    # Act: load the file we just wrote.
    claims, skipped = load_claims(file_path)

    # Assert: no claims loaded, one row skipped, and the skipped claim id is correct.
    assert len(claims) == 0
    assert len(skipped) == 1
    assert skipped[0][0] == "C-3"

# Explanation: the file has no filed_on column at all, so row["filed_on"] raises KeyError.
# The loader should skip the row instead of crashing.
def test_missing_column_is_skipped(tmp_path):
    # Arrange: a header with only four columns.
    file_path = tmp_path / "claims.csv"
    file_path.write_text(
        "claim_id,customer,amount,status\n"
        "C-1,Asha,5000,pending\n",
        encoding="utf-8",
    )

    # Act: load the file.
    claims, skipped = load_claims(file_path)

    # Assert: nothing loaded, and the one row was reported as skipped.
    assert claims == []
    assert len(skipped) == 1


# TODO: write test_short_row_is_skipped. The header has all five columns,
#       but the data row is just "C-2,Asha,5000" (three values).
#       Check that claims is empty and that skipped[0][0] == "C-2".

def test_short_row_is_skipped(tmp_path):
    #Arrange
    file_path = tmp_path / "claims.csv"
    file_path.write_text(
        "claim_id,customer,amount,status,filed_on\n"
        "C-2,Asha,5000\n",
        encoding="utf-8",
    )

    #Act
    claims, skipped = load_claims(file_path)

    #Assert
    assert claims == []
    assert skipped[0][0] == "C-2"