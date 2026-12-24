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


def union(set1, set2):
    """Return a new set containing members of both sets."""
    result = create()
    for member in set1:
        add(result, member)
    for member in set2:
        add(result, member)
    return result


def intersection(set1, set2):
    """Return a new set containing members present in both sets."""
    result = create()
    for member in set1:
        if has(set2, member):
            add(result, member)
    return result


def difference(set1, set2):
    """Return a new set with the members of `set1` not in `set2`."""
    result = create()
    for member in set1:
        if not has(set2, member):
            add(result, member)
    return result


def is_subset(set1, set2):
    """Check if every member of `set1` is in `set2`."""
    for member in set1:
        if not has(set2, member):
            return False
    return True


def is_equal(set1, set2):
    """Check if both sets have the same members."""
    return size(set1) == size(set2) and is_subset(set1, set2)


def is_disjoint(set1, set2):
    """Check if the sets have no members in common."""
    for member in set1:
        if has(set2, member):
            return False
    return True
