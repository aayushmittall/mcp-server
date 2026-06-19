from src.server import add, hello


def test_hello() -> None:
    assert hello("Lambda") == "Hello, Lambda!"


def test_add() -> None:
    assert add(2, 3.5) == 5.5

