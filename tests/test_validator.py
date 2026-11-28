import pytest

from src.validator import is_valid_indian_mobile


@pytest.mark.parametrize("number", [
    "9876543210",
    "+91 98765 43210",
    "+919876543210",
    "98765-43210",
    "09876543210",
])
def test_valid_numbers(number):
    assert is_valid_indian_mobile(number)


@pytest.mark.parametrize("number", [
    "1234567890",      # must start with 6-9
    "98765",           # too short
    "98765432101234",  # too long
    "",
    "abcdefghij",
])
def test_invalid_numbers(number):
    assert not is_valid_indian_mobile(number)


def test_non_string_input():
    assert not is_valid_indian_mobile(9876543210)
    assert not is_valid_indian_mobile(None)
