"""Module B"""
from bar.a import test_function as a_test_function

def test_function() -> str:
    """Test function"""
    return "Hello from B!"

def test_using_a() -> str:
    """Test using function from A"""

    return a_test_function()
