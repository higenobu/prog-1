import pytest

@pytest.mark.parametrize("a,b,expected", [
    (1, 2, 3),
    (5, -5, 0),
    (0, 0, 0),
])
def test_add_parametrized(a, b, expected):
    from src.app import calc
    assert calc.add(a, b) == expected

def test_user_factory_simple(user_factory):
    u1 = user_factory()
    u2 = user_factory()
    assert u1["id"] != u2["id"]
    assert u1["email"].startswith("user")

def test_monkeypatch_env(monkeypatch):
    import os
    monkeypatch.setenv("APP_ENV", "test-env")
    assert os.environ["APP_ENV"] == "test-env"
