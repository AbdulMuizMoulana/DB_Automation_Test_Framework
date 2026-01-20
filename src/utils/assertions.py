def assert_not_empty(data, message="Query returned no results"):
    assert data is not None, message
    if isinstance(data, list):
        assert len(data) > 0, message


def assert_equals(actual, expected, message=None):
    assert actual == expected, message or f"Expected {expected} but got {actual}"


def assert_greater_than(value, threshold, message=None):
    assert value > threshold, message or f"Expected {value} > {threshold}"
