from src.square_root import square_root
import pytest

@pytest.mark.test_c_None
def test_c_None_0():
    assert square_root(1, 1, 0) == (0, -1)

@pytest.mark.test_c_None
def test_c_None_1():
    assert square_root(2, 4, 0) == (0, -2)