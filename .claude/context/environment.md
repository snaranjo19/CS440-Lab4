# Environment: 4x4 vacuum-robot grid

Coordinates are `(row, col)`, row 0 at the top, col 0 at the left. Confirmed by the user.

| Cell    | Role         | Reward |
|---------|--------------|--------|
| `(0,0)` | Start        | 0      |
| `(1,1)` | Obstacle     | n/a (impassable) |
| `(3,1)` | Penalty cell | -1     |
| `(3,3)` | Goal cell    | +10    |
| others  | Empty        | 0      |

```
      col 0  col 1  col 2  col 3
row 0   S      .      .      .
row 1   .      X      .      .
row 2   .      .      .      .
row 3   .     -1      .     +10
```

## Actions and movement

- Actions: up, down, left, right.
- Moving into a wall (off the grid) leaves the robot where it is.
- The obstacle at `(1,1)` is impassable. Moving into it is assumed to behave like a wall (robot stays put).
- The positions `(3,3)` and `(3,1)` are terminal. Entering either one ends the episode, so no further action is taken from it. The start `(0,0)` and all other cells are non-terminal.

## Still unspecified

Whether transitions are stochastic, and whether a reward is given on entering a cell or on leaving it.

These grid values are fixed by the assignment. Keep them defined in one place in code.
