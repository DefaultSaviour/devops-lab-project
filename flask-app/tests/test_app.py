import pytest
from app import calculate_race_times

def test_calculate_race_times_normal():
    result = calculate_race_times(5)
    assert result == {
        "5K": "25:00",
        "10K": "50:00",
        "Half Marathon": "1:45:29",
        "Marathon": "3:30:58"
    }

def test_calculate_race_times_zero():
    # Zero pace produces zero time for all distances
    result = calculate_race_times(0)
    assert result == {
        "5K": "0:00",
        "10K": "0:00",
        "Half Marathon": "0:00",
        "Marathon": "0:00"
    }

def test_calculate_race_times_negative():
    result = calculate_race_times(-5)
    # Check that the output is still a valid time string
    assert isinstance(result["5K"], str)
    assert ":" in result["5K"]


def test_calculate_race_times_empty():
    # Empty input should raise an error because float("") fails
    with pytest.raises(Exception):
        calculate_race_times("")
