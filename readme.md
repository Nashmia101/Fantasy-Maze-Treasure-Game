# Maze & Treasure Hollows

A Monash algorithms assignment implementing a self-balancing BST, two treasure-selection strategies, and depth-first pathfinding through a text-defined maze.

## Overview

The assignment is built on provided scaffolding (`data_structures/`, `algorithms/`, `ed_utils/`, `config.py`, `random_gen.py`, `treasure.py`) and three student-implemented modules: `betterbst.py`, `hollows.py`, and `maze.py`.

A maze is loaded from a `.txt` file using single-character tiles (`P` start, `E` exit, `#` wall, `M` mystical hollow, `S` spooky hollow, `.`/` ` empty). Hollows scattered through the maze hold treasures with a value and weight; the goal is to find a path out of the maze and, along the way, greedily collect the highest value-to-weight treasures without exceeding a backpack capacity.

## Task 1: BetterBST (`betterbst.py`)

Subclasses the provided `BinarySearchTree` to build a height-balanced tree from a list of `(key, item)` pairs, rather than inserting them one at a time (which can degrade to a linked list on sorted input).

- Sorts the input with the provided `mergesort` implementation
- Recursively picks the median element as the subtree root and builds left/right halves the same way
- Overall complexity: O(n log n) best and worst case (O(n log n) for the sort, O(n log n) for n balanced insertions)

## Task 2: Hollows (`hollows.py`)

Two treasure-storage strategies, both built on top of the value-to-weight ratio of each treasure:

**SpookyHollow** — treasures are unique to that hollow. Stored in a `BetterBST` keyed by ratio. `get_optimal_treasure` walks the tree for the highest-ratio treasure at or under the backpack capacity and deletes it: O(log n) best case, O(n) worst case.

**MysticalHollow** — treasures are shared across every mystical hollow in the maze (removing one removes it everywhere). Stored in a `MaxHeap` keyed by ratio, built with `heapify` in O(n). `get_optimal_treasure` pops from the max end until a treasure fits the capacity, re-heapifying the rest: O(log n) best case, O(n log n) worst case.

## Task 3: Maze (`maze.py`)

- **`find_way_out`** — recursive depth-first search from the start position (`depth` helper) that backtracks on dead ends and returns the first path to any exit, or `None` if the maze has no reachable exit.
- **`take_treasures`** — walks a given path position by position; at every hollow cell it calls that hollow's `get_optimal_treasure` with the remaining backpack capacity and deducts the taken treasure's weight. Returns the list of treasures collected, or `None` if none were viable. Worst case O(P · n log n), where P is the path length and n is the treasure count in the largest hollow encountered (mystical hollows dominate the bound since their extraction is O(n log n) vs. spooky's O(n)).

## Project Structure

```
.
├── algorithms/              # quicksort, mergesort, binary_search (provided)
├── data_structures/         # BST, MaxHeap, LinkedList, HashTable, etc. (provided)
├── ed_utils/
│   └── decorators.py        # test-weighting/visibility decorators (provided)
├── mazes/                   # sample .txt maze files
├── tests/                   # unittest suite (test_clone, test_task1-3)
├── betterbst.py              # Task 1
├── hollows.py                 # Task 2
├── maze.py                     # Task 3
├── treasure.py                  # Treasure class + random treasure generator (provided)
├── config.py                     # Tile/direction enums (provided)
├── random_gen.py                  # seeded LCG random generator (provided)
└── run_tests.py                    # test runner, filterable by task number
```

## Running Tests

```bash
python run_tests.py        # run all tasks
python run_tests.py 3      # run only Task 3 tests
```

## Attribution

`betterbst.py`, `hollows.py`, and `maze.py` are original implementations against the provided interfaces and constraints (e.g. no built-in `.sort()`/`sorted()`, no list-based hollow storage). All other modules, including the data structure and algorithm library, `config.py`, `random_gen.py`, and `treasure.py`, were provided as unit scaffolding.
