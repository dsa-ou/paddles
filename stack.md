# Stack ADT

## Stack options

- data structure: dynamic array; static array (for bounded stacks); linked list
- style: procedural; OO without inheritance; OO with inheritance
- API: minimal (no op can be implemented w/ the others); convenience; Pythonic
  - minimal: create, push, pop, top, size
  - convenience: is_empty, create(Sequence)
  - Pythonic: len(s), s[-1], if s
- capacity: bounded (static or dynamic); unbounded
  - API: capacity(), is_bounded, is_unbounded, is_full
- members: homogeneous, heterogeneous
- indexable: implements [Sequence ABC](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence)
  - providing an iterable stack that isn't indexable is pointless

## Library organisation

The library should have incremental grades that lead to a full library. The grades could be minimal implementations w/o inheritance, while the full library only has efficient Pythonic implementations. The library is still meant to be pedagogical rather than production quality, i.e. it re-implements some of Python's built-in types.

The EiffelBase organisation (access, storage, and traversal branches) is strange:
- Why separate traversal? It's tied to the ADT: what would a hierarchical or bilinear stack be?
- Storage: isn't a resizable bounded collection effectively unbounded?
- The infinite interface (hasn't size) is never instantiated: left open for math sequences.

[EiffelBase2](https://dev.eiffel.com/EiffelBase2) has 2 branches: containers, streams.
An iterator is a stream over a container. Lots of specific iterators.
Again, why not make each one part of their container?

### Grades

Grade | 0 | 1 | 2
-|-|-|-
DS | `list` | `list` | linked
style | procedural | OO | OO
Python | `list` | | | default args
API | min | min | min
capacity | unbounded | (un)bounded | unbounded
classes | N/A | UnboundedStack, BoundedStack | LinkedListStack

### Full

In the following A < B, C means A is a subclass of B and C.
Define X means the body is `NotImplemented`.
Ideally, all classes are generic, i.e. Box[T], etc.
Should abstract classes be named `...ADT`?

ADTs refer to [ABCs](https://docs.python.org/3/library/collections.abc.html),
so that constructors can use Python literals, e.g. Stack([1,2,3]).
Python resolves methods in order given by superclasses,
e.g. Indexable.count(i) is IterableBox.count(), not Sequence.count().
Would be cleaner to not use ABCs, as long as type checking works.

- Box
  - define: size, capacity
  - implement: is_empty, is_full, is_bounded (finite capacity), is_unbounded, is_finite, is_infinite
  - invariant: 0 ≤ size ≤ capacity
- IterableBox < Box, Iterable, Container
  - define: for member in box
  - implement: item in box, box.count(item), is_homogeneous, is_heterogeneous
- IndexableBox < IterableBox, Sequence (a reversible sized container)
  - define: box[i]
  - implement: len(box), box1 == box2
  - from Sequence: box.index(member, start=0, stop=None), for member in reversed(box)
- Stack < Box
  - define: `__init__(members: Sequence|None = None, capacity: int|float=math.inf)`
    - pre-cond: len(members) <= capacity
  - define: push, pop, top
  - implement: len
- IndexableStack < Stack, Indexable
  - transparent stacks for shift-reduce parsing, graph cycle detection, stack trace dumps
- ((Dynamic|Static)Array|LinkedList)(Indexable)Stack < (Indexable)Stack
  - static array: raise error on infinite capacity or don't have default capacity
