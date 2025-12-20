# Maze Pathfinding Using Search Algorithms

This project demonstrates the application of different search algorithms to solve the Maze Pathfinding problem, which is a common problem in Artificial Intelligence.

The goal is to find a valid path from a start position to a goal position in a maze while avoiding obstacles.

---

## Problem Description

The maze is represented as a two-dimensional grid:
- `0` represents a free cell
- `1` represents an obstacle

The agent can move in four directions:
- Up
- Down
- Left
- Right

Each move has an equal cost.

---

## Implemented Algorithms

The following search algorithms are implemented and tested:

### 1. Depth First Search (DFS)
- Explores paths deeply before backtracking.
- Can find a solution but does not guarantee the shortest path.
- Explores a large number of nodes in most cases.

### 2. A* Search Algorithm
- Uses path cost and heuristic estimation (Manhattan Distance).
- Guarantees the optimal solution when using an admissible heuristic.
- Efficient in terms of explored nodes.

### 3. Hill Climbing Algorithm
- A greedy local search algorithm.
- Chooses the neighbor closest to the goal.
- Fast but may fail due to local optima.

---
