from src.app import calc

def test_add():
    assert calc.add(1, 2) == 3
    assert calc.add(-1, 1) == 0

def test_divide():
    assert calc.divide(6, 3) == 2.0

def test_divide_by_zero():
    import pytest
    with pytest.raises(ZeroDivisionError):
        calc.divide(1, 0)

def test_greet(capsys):
    res = calc.greet("Alice")
    captured = capsys.readouterr()
    assert "Hello, Alice!" in captured.out
    assert res == "Hello, Alice!"
