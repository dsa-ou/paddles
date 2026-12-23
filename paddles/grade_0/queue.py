"""This module implements the [Queue ADT](../queue.html) for [Grade 0](../grade_0.html).

The queue is implemented with a Python list.
Each queue operation is implemented with a function.

>>> from paddles.grade_0 import queue
>>> items = queue.create()         # create an empty queue
>>> queue.size(items)              # number of members
0
>>> queue.enqueue(items, "first")  # add a new member at the back
>>> queue.enqueue(items, "second")
>>> print(items)                   # show the underlying list for debugging
['first', 'second']
>>> queue.dequeue(items)           # remove and return the front member
'first'
>>> queue.front(items)             # return the front member
'second'
"""


def create():
    """Return a new empty queue."""
    return []


def size(queue):
    """Return the number of members in the queue."""
    return len(queue)


def front(queue):
    """Return the front member of the queue.

    Pre-condition: the queue isn't empty.
    """
    assert size(queue) > 0, "front() called on empty queue"
    return queue[0]


def enqueue(queue, item):
    """Add `item` to the back of the queue."""
    queue.append(item)


def dequeue(queue):
    """Remove and return the front member of the queue.

    Pre-condition: the queue isn't empty.
    """
    assert size(queue) > 0, "dequeue() called on empty queue"
    return queue.pop(0)
