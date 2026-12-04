from src.square_root import square_root
import pytest

@pytest.mark.test_square_root
def test_second_degree_equation_0():
    square_root(1, 2, 1) == (-1, -1)

@pytest.mark.test_square_root
def test_second_degree_equation_1():
    square_root(1, -1, -2) == (2, -1)