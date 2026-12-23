"""Closed-box unit tests for the Grade 0 Set ADT implementation."""

from paddles.grade_0 import set  # noqa: A004

ITEMS = ["first", -5, True, 10, "last", "first"]
UNIQUE_ITEMS = ["first", -5, True, 10, "last"]


def test_create():
    """Test that new sets have size 0."""
    assert set.size(set.create()) == 0


def test_add():
    """Test that adding members keeps the set unique and updates its size."""
    a_set = set.create()
    for item in ITEMS:
        old_size = set.size(a_set)
        was_member = set.has(a_set, item)
        set.add(a_set, item)
        if was_member:
            assert set.size(a_set) == old_size
        else:
            assert set.size(a_set) == old_size + 1
        assert set.has(a_set, item)
    assert set.size(a_set) == len(UNIQUE_ITEMS)


def test_has():
    """Test membership checks for present and absent items."""
    a_set = set.create()
    for item in UNIQUE_ITEMS:
        set.add(a_set, item)

    for item in UNIQUE_ITEMS:
        assert set.has(a_set, item)
    assert not set.has(a_set, "missing")


def test_remove():
    """Test that removing members updates membership and size."""
    a_set = set.create()
    for item in UNIQUE_ITEMS:
        set.add(a_set, item)

    for item in UNIQUE_ITEMS:
        old_size = set.size(a_set)
        set.remove(a_set, item)
        assert not set.has(a_set, item)
        assert set.size(a_set) == old_size - 1

    assert set.size(a_set) == 0
