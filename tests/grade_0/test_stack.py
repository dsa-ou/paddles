"""Closed-box unit tests for the Grade 0 Stack ADT implementation."""

from paddles.grade_0 import stack

ITEMS = ["bottom", -5, True, 10, "top"]


def test_create():
    """Test that new stacks have size 0."""
    assert stack.size(stack.create()) == 0


def test_push():
    """Test that pushing adds to the top and increments the size."""
    a_stack = stack.create()
    for item in ITEMS:
        old_size = stack.size(a_stack)
        stack.push(a_stack, item)
        assert stack.size(a_stack) == old_size + 1
        assert stack.top(a_stack) == item


def test_pop():
    """Test that popping returns the top item and decrements the size."""
    a_stack = stack.create()
    for item in ITEMS:
        stack.push(a_stack, item)
    while stack.size(a_stack) > 0:
        old_size = stack.size(a_stack)
        assert stack.top(a_stack) == stack.pop(a_stack)
        assert stack.size(a_stack) == old_size - 1


def test_lifo():
    """Test the last-in first-out behaviour."""
    a_stack = stack.create()
    for item in ITEMS:
        stack.push(a_stack, item)
    for item in reversed(ITEMS):
        assert stack.pop(a_stack) == item
