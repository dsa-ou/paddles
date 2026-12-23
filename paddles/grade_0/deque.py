"""This module implements the [Deque ADT](../deque.html) for [Grade 0](../grade_0.html).

The deque is implemented with a Python list.
Each deque operation is implemented with a function.

>>> from paddles.grade_0 import deque
>>> items = deque.create()              # create an empty deque
>>> deque.size(items)                   # number of members
0
>>> deque.add_front(items, "first")     # add a member at the front
>>> deque.add_back(items, "second")     # add a member at the back
>>> deque.add_back(items, "third")
>>> print(items)                        # show the underlying list
['first', 'second', 'third']
>>> deque.take_front(items)             # remove the front member
'first'
>>> deque.take_back(items)              # remove the back member
'third'
>>> deque.front(items) == deque.back(items)
True
>>> print(items)
['second']
"""


def create():
    """Return a new empty deque."""
    return []


def size(deque):
    """Return the number of members in the deque."""
    return len(deque)


def front(deque):
    """Return the front member of the deque.

    Pre-condition: the deque isn't empty.
    """
    assert size(deque) > 0, "front() called on empty deque"
    return deque[0]


def back(deque):
    """Return the back member of the deque.

    Pre-condition: the deque isn't empty.
    """
    assert size(deque) > 0, "back() called on empty deque"
    return deque[-1]


def add_front(deque, item):
    """Add `item` to the front of the deque."""
    old_size = size(deque)
    deque.append(item)
    index = old_size
    while index > 0:
        deque[index] = deque[index - 1]
        index -= 1
    deque[0] = item


def add_back(deque, item):
    """Add `item` to the back of the deque."""
    deque.append(item)


def take_front(deque):
    """Remove and return the front member of the deque.

    Pre-condition: the deque isn't empty.
    """
    assert size(deque) > 0, "take_front() called on empty deque"
    return deque.pop(0)


def take_back(deque):
    """Remove and return the back member of the deque.

    Pre-condition: the deque isn't empty.
    """
    assert size(deque) > 0, "take_back() called on empty deque"
    return deque.pop()
