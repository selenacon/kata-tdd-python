from src.square_root import square_root
import pytest

@pytest.mark.test_b_None
def test_b_None_real_0():
    assert square_root(1, 0, -1) == (1, -1)
    assert square_root(-1, 0, 1) == (1, -1)

@pytest.mark.test_b_None
def test_b_None_1():
    assert square_root(1, 0, 1) == None
    assert square_root(-1, 0, -1) == None