"""This module implements the [Stack ADT](../stack.html) for [Grade 0](../grade_0.html).

The stack is implemented with a Python list.
Each stack operation is implemented with a function.

>>> from paddles.grade_0 import stack
>>> items = stack.create()      # create an empty stack
>>> stack.size(items)           # number of members
0
>>> stack.push(items, "first") # add a new member on top
>>> stack.push(items, "second")
>>> print(items)                # show the underlying list for debugging
['first', 'second']
>>> stack.pop(items)            # remove and return the top member
'second'
>>> stack.top(items)            # return the top member
'first'
"""


def create():
    """Return a new empty stack."""
    return []


def size(stack):
    """Return the number of members in the stack."""
    return len(stack)


def top(stack):
    """Return the top member of the stack.

    Pre-condition: the stack isn't empty.
    """
    assert size(stack) > 0, "top() called on empty stack"
    return stack[-1]


def push(stack, item):
    """Add `item` to the top of the stack."""
    stack.append(item)


def pop(stack):
    """Remove and return the top member of the stack.

    Pre-condition: the stack isn't empty.
    """
    assert size(stack) > 0, "pop() called on empty stack"
    return stack.pop()
