---
name: q-learning
description: Analyze or implement tabular Q-learning for the CS440 Lab 4 vacuum-robot grid. Use for Q-learning questions or implementation requests, while respecting the project's future-lab restriction.
---

# Q-Learning

## Project boundaries

- This repository is for the context-engineering lab. Do not implement Q-learning, a training loop, a Q-table, or a vacuum-robot agent unless the user explicitly authorizes implementation for the future RL lab.
- For analysis-only requests, explain design choices without writing implementation code.
- Treat `.claude/context/environment.md` as the source of truth for the environment and `.claude/context/reinforcement-learning.md` as the source of truth for settled RL decisions and open questions.
- Do not change the assignment's grid, coordinates, actions, or rewards.

## Environment

- The grid is 4x4. Represent positions as `(row, col)`, with row 0 at the top.
- Start at `(0,0)`; `(1,1)` is an obstacle.
- The reward is -1 at `(3,1)`, +10 at `(3,3)`, and 0 in all other cells.
- Actions are up, down, left, and right. Moving into a wall leaves the robot in place.
- `(3,1)` and `(3,3)` are terminal cells; entering either ends the episode.
- Use position tuples for states and do not treat the obstacle as a valid state.

## Q-Learning guidance

- Use a tabular Q representation keyed by state and action.
- The standard update is `Q(s,a) = Q(s,a) + alpha * (r + gamma * max_a' Q(s',a') - Q(s,a))`. For a terminal next state, do not bootstrap from `s'`.
- Do not assume hyperparameter values. The learning rate, discount factor, exploration strategy and schedule, episode count, maximum steps, transition stochasticity, reward timing, Q-value initialization, and evaluation/reporting are unspecified unless `.claude/context/reinforcement-learning.md` has been updated. Ask the user before choosing them.
- Seed any randomness for reproducibility. Use the project's available dependencies; do not add a dependency without need.
- Report the learned policy in terms of the project's grid coordinates and actions. Do not claim an optimal policy unless the result has been validated against the specified environment.

## Before implementing

Confirm that the user has authorized implementation for the future RL lab. Check the current environment and RL context files, clarify any still-open decisions, and keep the implementation separate from this skill and the agent definitions.