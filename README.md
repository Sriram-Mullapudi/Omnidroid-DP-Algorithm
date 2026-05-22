# Omnidroid Assembly — Memoized Dynamic Programming

> **Course Project | Introduction to Theory of Algorithms | University of South Florida**

## Problem Overview

An **Omnidroid** is a robot made of `n` components, where each component has a sprocket cost and may depend on other components. The goal is to calculate the **minimum total sprocket cost** to assemble the entire robot, given a DAG (Directed Acyclic Graph) of dependencies.

The total cost of a component is its own sprocket cost **plus** the total cost of every component it depends on (recursively).

---

## Example

Given this dependency graph:

```
Component 7 depends on → 1, 2, 3, 6
Component 6 depends on → 4, 5
```

The total cost of Component 7 = cost(7) + cost(1) + cost(2) + cost(3) + cost(6) + cost(4) + cost(5)

---

## Approach — Memoized DFS on a DAG

1. **Build a reverse adjacency list** — for each dependency edge `(a, b)`, store `a` as a dependency of `b`
2. **Recursively compute** the total cost of the root node (`n-1`)
3. **Memoize** each computed cost so no component is ever evaluated more than once

### Time & Space Complexity
| | Complexity |
|--|--|
| Time | O(n + m) — each node and edge visited once |
| Space | O(n + m) — graph storage + memoization table |

---

## Input Format

```
n m
a1 b1       ← m dependency edges (component a is needed by component b)
a2 b2
...
c0          ← n sprocket costs, one per line
c1
...
```

- `n` = number of components
- `m` = number of dependencies
- Root node (final assembly) is always component `n-1`

---

## Running the Program

```bash
python3 Omnidroid_program.py <input_file>
```

**Examples:**
```bash
python3 Omnidroid_program.py small-input.txt
# → The omnidroid with 5 components and 5 dependencies requires 51 sprockets.

python3 Omnidroid_program.py example-input.txt
# → The omnidroid with 8 components and 12 dependencies requires 100 sprockets.

python3 Omnidroid_program.py big-input.txt
# → The omnidroid with 60 components and 795 dependencies requires 110081979982 sprockets.
```

---

## Test Cases

| File | Components | Dependencies | Expected Cost |
|------|-----------|--------------|---------------|
| `small-input.txt` | 5 | 5 | 51 |
| `example-input.txt` | 8 | 12 | 100 |
| `big-input.txt` | 60 | 795 | 110,081,979,982 |

All three produce correct output. ✅

---

## Key Concepts Demonstrated

- **Memoized Dynamic Programming** — top-down DP with result caching
- **DAG traversal** — recursive DFS on a directed acyclic dependency graph
- **Graph representation** — reverse adjacency list for efficient dependency lookup
- **Python** — clean, minimal implementation with file I/O and error handling
