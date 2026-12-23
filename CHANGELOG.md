# Changelog

This file documents notable user-facing changes to the `paddles` library.
It does *not* document trivial updates (e.g. fixing typos) or
alterations to the development environment and process, including the tests.

The format of this file is based on [Keep a Changelog](https://keepachangelog.com).

This project adheres to [Semantic Versioning](https://semver.org) but note that
the major version is zero: [anything may change](https://semver.org/#spec-item-4).

<!-- Per release: Added / Changed / Deprecated / Removed / Fixed / Security -->

## [Unreleased](https://github.com/dsa-ou/paddles/compare/v0.2.0...HEAD)
These changes are in the GitHub repository but not on [PyPI](https://pypi.org/project/paddles).

<!-- Nothing yet. -->
### Added
- Add Grade 0 with procedural implementations of stack, queue, deque, and set

### Changed
- Indicate only worst-case complexity, with Big-Oh

## [0.2.0](https://github.com/dsa-ou/paddles/compare/v0.1-beta...v0.2.0) - 2025-10-10

### Added
- Implement bags using Python dictionaries
- Implement bogo, bubble, insertion, selection, merge and quick sort
- Link to LeetCode problems using stacks, queues and sorting
- Support direct imports, i.e. `from paddles import <class>`

## [0.1-beta](https://github.com/dsa-ou/paddles/compare/v0.1-alpha...v0.1-beta) - 2024-01-05
This is version 0.1.0 on PyPI.

### Added
- Write module docstrings explaining each ADT
- Create github.io site

### Changed
- Improve class and method docstrings and doctests

## [0.1-alpha](https://github.com/dsa-ou/paddles/commits/v0.1-alpha) - 2023-12-28
This version is not on PyPI.

### Added
- Implement stacks using Python lists and linked lists
- Implement queues and deques using linked lists
