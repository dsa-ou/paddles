"""Closed-box unit tests for the Grade 0 Set ADT implementation."""

from paddles.grade_0 import set  # noqa: A004

ITEMS = ["first", -5, True, 10, "last", "first"]
UNIQUE_ITEMS = ["first", -5, True, 10, "last"]
EMPTY_SET = []
FIRST_SET = ["first", -5, True]
SECOND_SET = [-5, "last", 10]
SUBSET = ["first", True]
EQUIVALENT_SET = [True, "first", -5]
SETS = (EMPTY_SET, FIRST_SET, SECOND_SET, SUBSET, EQUIVALENT_SET)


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


def test_union():
    """Test that union contains all members of both sets."""
    combined = set.union(FIRST_SET, SECOND_SET)

    assert set.size(combined) == 5  # noqa: PLR2004
    for item in ["first", -5, True, "last", 10]:
        assert set.has(combined, item)


def test_intersection():
    """Test that intersection contains only common members."""
    common = set.intersection(FIRST_SET, SECOND_SET)

    assert set.size(common) == 1
    assert set.has(common, -5)
    assert not set.has(common, "first")


def test_difference():
    """Test that difference contains only members unique to the first set."""
    remaining = set.difference(FIRST_SET, SECOND_SET)

    assert set.size(remaining) == 2  # noqa:PLR2004
    assert set.has(remaining, "first")
    assert set.has(remaining, True)  # noqa: FBT003
    assert not set.has(remaining, -5)


def test_is_subset():
    """Test that is_subset checks every member of the first set."""
    assert set.is_subset(SUBSET, FIRST_SET)
    assert not set.is_subset(FIRST_SET, SUBSET)


def test_is_disjoint():
    """Test that is_disjoint checks for no common members."""
    assert not set.is_disjoint(FIRST_SET, SECOND_SET)


def test_is_equal():
    """Test set equality independently of member order."""
    assert set.is_equal(FIRST_SET, EQUIVALENT_SET)
    assert not set.is_equal(FIRST_SET, EMPTY_SET)


def test_set_operation_properties():
    """Test basic identities shared by the set operations."""
    for set1 in SETS:
        assert set.is_subset(set1, set1)
        assert set.is_subset(EMPTY_SET, set1)
        assert set.is_disjoint(EMPTY_SET, set1)
        assert set.is_equal(set.union(set1, EMPTY_SET), set1)
        assert set.is_equal(set.intersection(set1, EMPTY_SET), EMPTY_SET)
        assert set.is_equal(set.difference(set1, set1), EMPTY_SET)
        for set2 in SETS:
            # union and intersection are commutative
            assert set.is_equal(set.union(set1, set2), set.union(set2, set1))
            assert set.is_equal(
                set.intersection(set1, set2),
                set.intersection(set2, set1),
            )
