"""Closed-box unit tests for the Grade 0 Deque ADT implementation."""

from paddles.grade_0 import deque

ITEMS = ["first", -5, True, 10, "last"]


def test_create():
    """Test that new deques have size 0."""
    assert deque.size(deque.create()) == 0


def test_add_front():
    """Test that adding at the front increments size and updates the front."""
    a_deque = deque.create()
    for item in ITEMS:
        old_size = deque.size(a_deque)
        deque.add_front(a_deque, item)
        assert deque.size(a_deque) == old_size + 1
        assert deque.front(a_deque) == item
    assert deque.back(a_deque) == ITEMS[0]


def test_add_back():
    """Test that adding at the back increments size and updates the back."""
    a_deque = deque.create()
    for item in ITEMS:
        old_size = deque.size(a_deque)
        deque.add_back(a_deque, item)
        assert deque.size(a_deque) == old_size + 1
        assert deque.back(a_deque) == item
    assert deque.front(a_deque) == ITEMS[0]


def test_take_front():
    """Test that taking from the front returns the front and decrements size."""
    a_deque = deque.create()
    for item in ITEMS:
        deque.add_back(a_deque, item)
    while deque.size(a_deque) > 0:
        old_size = deque.size(a_deque)
        assert deque.front(a_deque) == deque.take_front(a_deque)
        assert deque.size(a_deque) == old_size - 1


def test_take_back():
    """Test that taking from the back returns the back and decrements size."""
    a_deque = deque.create()
    for item in ITEMS:
        deque.add_back(a_deque, item)
    while deque.size(a_deque) > 0:
        old_size = deque.size(a_deque)
        assert deque.back(a_deque) == deque.take_back(a_deque)
        assert deque.size(a_deque) == old_size - 1


def test_both_ends():
    """Test operations on both ends and the resulting member order."""
    a_deque = deque.create()
    deque.add_back(a_deque, "middle")
    deque.add_front(a_deque, "first")
    deque.add_back(a_deque, "last")

    assert deque.take_front(a_deque) == "first"
    assert deque.take_back(a_deque) == "last"
    assert deque.front(a_deque) == "middle"
    assert deque.back(a_deque) == "middle"


def test_fifo():
    """Test that adding and removing from different ends behaves like a queue."""
    a_deque = deque.create()
    for item in ITEMS:
        deque.add_back(a_deque, item)
    for item in ITEMS:
        assert deque.take_front(a_deque) == item
    for item in ITEMS:
        deque.add_front(a_deque, item)
    for item in ITEMS:
        assert deque.take_back(a_deque) == item


def test_lifo():
    """Test that adding and removing from the same end behaves like a stack."""
    a_deque = deque.create()
    for item in ITEMS:
        deque.add_front(a_deque, item)
    for item in reversed(ITEMS):
        assert deque.take_front(a_deque) == item
    for item in ITEMS:
        deque.add_back(a_deque, item)
    for item in reversed(ITEMS):
        assert deque.take_back(a_deque) == item
