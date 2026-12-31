import pytest
from models import Claim
from datetime import date


# A new claim should remember the three values it was built with.
def test_claim_stores_its_values():
    claim = Claim("C-1", "Asha", 5000)
    assert claim.claim_id == "C-1"
    assert claim.customer == "Asha"
    assert claim.amount == 5000


# If no status is given, __init__ should set it to "pending".
def test_default_status_is_pending():
    claim = Claim("C-1", "Asha", 5000)
    assert claim.status == "pending"


# 122000 is above the default limit of 70000, so this claim is high value.
def test_is_high_value_true_above_limit():
    claim = Claim("C-2", "Ravi", 122000)
    assert claim.is_high_value()


# 10000 is below the limit, so "not high value" must be true.
def test_is_high_value_false_below_limit():
    claim = Claim("C-3", "John", 10000)
    assert not claim.is_high_value()


# Creating a claim with a negative amount must raise a ValueError.
# pytest.raises passes only if that error actually happens.
def test_negative_amount_is_refused():
    with pytest.raises(ValueError):
        Claim("C-4", "Bad", -5)


# Calling approve() should change the status from "pending" to "approved".
def test_approve_changes_status():
    claim = Claim("C-5", "Asha", 100)
    claim.approve()
    assert claim.status == "approved"


# TODO 1: a custom limit. A claim of 500 with is_high_value(limit=100) should be True.
def test_is_high_value_with_custom_limit():
    claim = Claim("C-6", "Asha", 500)
    assert claim.is_high_value(limit=100)


# TODO 2: the boundary. A claim of exactly 70000 should NOT be high value
#         (the rule is "greater than", and 70000 > 70000 is False).
def test_exactly_at_limit_is_not_high_value():
    claim = Claim("C-7", "Asha", 70000)
    assert not claim.is_high_value()


# Bonus (explanation): one rupee above the limit should be high value,
# so together with the test above, the boundary is checked from both sides.
def test_one_above_the_limit_is_high_value():
    claim = Claim("C-11", "Asha", 70001)
    assert claim.is_high_value()


# TODO 3: to_dict() returns a dictionary with the four keys and the right values.
#         Comparing two dictionaries with == checks keys and values together.
def test_to_dict_has_the_right_keys_and_values():
    claim = Claim("C-8", "Asha", 2500)
    assert claim.to_dict() == {
        "claim_id": "C-8",
        "customer": "Asha",
        "amount": 2500,
        "status": "pending",
    }


# TODO 4: approving one claim must not change another claim's status.
#         We check both sides: the first changed, the second did not.
def test_approving_one_claim_does_not_change_another():
    first = Claim("C-9", "Asha", 100)
    second = Claim("C-10", "Ravi", 200)

    first.approve()

    assert first.status == "approved"
    assert second.status == "pending"


# TODO 5: str(claim) equals "C-1: Asha - Rs 5000 (pending)".
#         str() does the same thing print() does, so this tests the exact text format.
def test_str_shows_id_customer_amount_and_status():
    claim = Claim("C-1", "Asha", 5000)
    assert str(claim) == "C-1: Asha - Rs 5000 (pending)"

    

# days_open counts the calendar days between the filing date and the "today" we pass in.
def test_days_open_counts_days():
    claim = Claim("C-1", "Asha", 100, filed_on=date(2026, 12, 1))
    assert claim.days_open(date(2026, 12, 31)) == 30

# TODO: a claim filed today has been open 0 days.
def test_claim_filed_today_has_been_open_zero_days():
    # Arrange: a claim filed on the same day we pass in as "today".
    claim = Claim("C-2", "Asha", 100, filed_on=date(2026, 12, 31))

    # Act and Assert: the gap between the same two dates is 0 days.
    assert claim.days_open(date(2026, 12, 31)) == 0

# TODO: a claim created without filed_on should raise ValueError when you call days_open
#       (use pytest.raises, like your negative amount test).
def test_days_open_without_filing_date_raises_value_error():
    # Arrange: no filed_on given, so it defaults to None.
    claim = Claim("C-3", "Asha", 100)

    # Act and Assert: calling days_open must raise ValueError, otherwise the test fails.
    with pytest.raises(ValueError):
        claim.days_open(date(2026, 12, 31))