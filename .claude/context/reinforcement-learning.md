# Reinforcement learning: future goal and open details

## Status

Nothing RL-related is implemented, and nothing should be in this lab. Q-learning and the vacuum robot (the agent) are reserved for a future lab. Do not write a Q-table, an update rule, a training loop or an agent class unless the user explicitly says that lab has started.

## Project tooling

- `.claude/skills/q-learning/SKILL.md` contains project-specific guidance for Q-learning questions and future implementation requests. It is instruction material, not executable RL code, and does not override the restriction above.
- `.mcp.json` registers the read-only `cs440-lab4-context` MCP server. Its tools expose project guidance and specifications only; they do not train or run an agent.

## Future goal

A vacuum robot learns, by Q-learning, to move from the start `(0,0)` to the +10 cell at `(3,3)`, ideally avoiding the -1 cell at `(3,1)` and the obstacle at `(1,1)`. The grid, actions and rewards are in `environment.md`.

## Currently unspecified

Do not pick values for these on your own. Ask the user, then record the answer here.

- Learning rate (alpha) and discount factor (gamma)
- Exploration strategy (e.g. epsilon-greedy) and its schedule
- Number of episodes and maximum steps per episode
- Whether transitions are deterministic
- Reward timing: on entering a cell or on leaving it
- Q-value initialization and how a learned policy is evaluated or reported

## Environment facts that are settled

Actions are up/down/left/right, and moving into a wall leaves the robot in place (see `environment.md`).

Terminal cells: `(3,3)` (+10) and `(3,1)` (-1) are terminal. Entering either one ends the episode. This is defined in `environment.md`; do not list it as open.
