def add(a, b):
    return a + b


def test_add_works():
    assert add(2, 3) == 5


def test_add_with_negative():
    assert add(-1, 1) == 0