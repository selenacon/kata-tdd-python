from src.square_root import square_root
import pytest

@pytest.mark.test_zero_division
def test_zero_division_0():
    square_root(0, 1, 1) == None

@pytest.mark.test_zero_division
def test_zero_division_1():
    square_root(0, 0, 0) == None