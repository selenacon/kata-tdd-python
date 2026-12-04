from src.square_root import square_root
import pytest

@pytest.mark.b_c_None
def test_single_input_0():
    assert square_root(3, 0, 0) == 0

@pytest.mark.b_c_None
def test_all_None_1():
    assert square_root(0, 0, 0) == None