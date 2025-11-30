from app.calculator import divide

def test_divide_simple():
    assert divide(10, 2) == 5

def test_divide_zero():
    assert divide(5, 0) == 0  # celowy błędny test
