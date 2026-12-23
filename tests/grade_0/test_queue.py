"""Closed-box unit tests for the Grade 0 Queue ADT implementation."""

from paddles.grade_0 import queue

ITEMS = ["first", -5, True, 10, "last"]


def test_create():
    """Test that new queues have size 0."""
    assert queue.size(queue.create()) == 0


def test_enqueue():
    """Test that enqueueing adds to the back and increments the size."""
    a_queue = queue.create()
    for item in ITEMS:
        old_size = queue.size(a_queue)
        queue.enqueue(a_queue, item)
        assert queue.size(a_queue) == old_size + 1
        assert queue.front(a_queue) == ITEMS[0]


def test_dequeue():
    """Test that dequeueing returns the front item and decrements the size."""
    a_queue = queue.create()
    for item in ITEMS:
        queue.enqueue(a_queue, item)
    while queue.size(a_queue) > 0:
        old_size = queue.size(a_queue)
        assert queue.front(a_queue) == queue.dequeue(a_queue)
        assert queue.size(a_queue) == old_size - 1


def test_fifo():
    """Test the first-in first-out behaviour."""
    a_queue = queue.create()
    for item in ITEMS:
        queue.enqueue(a_queue, item)
    for item in ITEMS:
        assert queue.dequeue(a_queue) == item
