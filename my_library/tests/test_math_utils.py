import pytest
from my_library.math_utils import calculate_mean, factorial, is_prime

def test_calculate_mean():
    assert calculate_mean([1, 2, 3]) == 2
    assert calculate_mean([10, 20, 30]) == 20
    assert calculate_mean([]) == 0

def test_factorial():
    assert factorial(5) == 120
    assert factorial(0) == 1
    assert factorial(1) == 1
    assert factorial(3) == 6

def test_factorial_negative():
    with pytest.raises(ValueError):
        factorial(-1)

def test_is_prime():
    assert is_prime(2) == True
    assert is_prime(3) == True
    assert is_prime(4) == False
    assert is_prime(17) == True
    assert is_prime(1) == False
    assert is_prime(0) == False
