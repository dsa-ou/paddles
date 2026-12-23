"""This module implements a list-backed Set ADT for [Grade 0](../grade_0.html).

Each set operation is implemented with a function.

>>> from paddles.grade_0 import set
>>> members = set.create()          # create an empty set
>>> set.add(members, "first")       # add a member
>>> set.add(members, "second")
>>> set.add(members, "first")       # adding an existing member has no effect
>>> set.size(members)               # number of unique members
2
>>> set.has(members, "first")
True
>>> set.remove(members, "first")
>>> set.has(members, "first")
False
"""


def create():
    """Return a new empty set."""
    return []


def size(a_set):
    """Return the number of members in the set."""
    return len(a_set)


def has(a_set, item):
    """Return whether `item` is a member of the set."""
    for index in range(size(a_set)):
        if a_set[index] == item:
            return True
    return False


def add(a_set, item):
    """Add `item` to the set if it isn't already a member."""
    if not has(a_set, item):
        a_set.append(item)


def remove(a_set, item):
    """Remove `item` from the set."""
    for index in range(size(a_set)):
        if a_set[index] == item:
            a_set.pop(index)
            return
