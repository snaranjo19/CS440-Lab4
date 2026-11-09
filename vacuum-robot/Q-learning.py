# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#   kernelspec:
#     display_name: Python 3
#     language: python
#     name: python3
# ---

# %% [markdown]
# # Q-LEARNING #
#
# In this notebook, a vacuum robot learns to move through a 4x4 grid using **Q-learning**. The robot starts at `(0,0)` and has to reach the `+10` cell at `(3,3)` while avoiding the `-1` cell at `(3,1)` and the obstacle at `(1,1)`.
#
# Q-learning keeps a table of **Q-values**, one for every (state, action) pair. A Q-value is the robot's estimate of how good an action is in a state. After every step the robot nudges that estimate toward what it just saw:
#
# <h3 align="center">Q(s,a) = Q(s,a) + alpha * (reward + gamma * max Q(s',a') - Q(s,a))</h3>
#
# * `alpha` is the learning rate: how far each update moves the old estimate.
# * `gamma` is the discount factor: how much future reward counts compared to immediate reward.
# * `s'` is the state the robot lands in after the action.

# %%
import random

# %% [markdown]
# ## THE ENVIRONMENT
#
# Everything that is fixed by the assignment is defined here, in one place. Positions are `(row, col)` tuples with row 0 at the top.
#
# * The robot can move up, down, left or right.
# * Moving into a wall or into the obstacle leaves the robot where it is.
# * Entering `(3,1)` or `(3,3)` ends the episode.
# * The reward is given for the cell the robot **enters**.

# %%
GRID_SIZE = 4
START = (0, 0)
OBSTACLE = (1, 1)
REWARDS = {(3, 1): -1, (3, 3): 10}   # every other cell is 0
TERMINAL = {(3, 1), (3, 3)}

ACTIONS = {
    'up': (-1, 0),
    'down': (1, 0),
    'left': (0, -1),
    'right': (0, 1),
}


def step(state, action):
    """Move the robot one step. Returns (next_state, reward, done)."""
    row = state[0] + ACTIONS[action][0]
    col = state[1] + ACTIONS[action][1]
    next_state = (row, col)

    off_grid = not (0 <= row < GRID_SIZE and 0 <= col < GRID_SIZE)
    if off_grid or next_state == OBSTACLE:
        next_state = state          # bumped into something, stay in place

    reward = REWARDS.get(next_state, 0)
    done = next_state in TERMINAL
    return next_state, reward, done


# %% [markdown]
# ## THE Q-TABLE
#
# The Q-table is a dictionary that maps `(state, action)` to a number. Every value starts at 0. The obstacle is never a state, so it has no entries.

# %%
def make_q_table():
    """Create a Q-table with every (state, action) value set to 0."""
    q_table = {}
    for row in range(GRID_SIZE):
        for col in range(GRID_SIZE):
            if (row, col) != OBSTACLE:
                for action in ACTIONS:
                    q_table[((row, col), action)] = 0.0
    return q_table


# %% [markdown]
# ## CHOOSING AN ACTION
#
# The robot uses **epsilon-greedy** exploration. With probability `epsilon` it tries a random action (explore). Otherwise it picks the action with the highest Q-value (exploit). If several actions are tied, it picks one of them at random.

# %%
def best_actions(q_table, state):
    """Return the list of actions with the highest Q-value in this state."""
    best_value = max(q_table[(state, action)] for action in ACTIONS)
    return [a for a in ACTIONS if q_table[(state, a)] == best_value]


def choose_action(q_table, state, epsilon, rng):
    """Epsilon-greedy action selection."""
    if rng.random() < epsilon:
        return rng.choice(list(ACTIONS))
    return rng.choice(best_actions(q_table, state))


# %% [markdown]
# ## TRAINING
#
# One **episode** is one trip from the start until the robot reaches a terminal cell, or runs out of steps. After every step we apply the Q-learning update. If the next state is terminal there is nothing after it, so we do not add the `gamma * max Q(s',a')` part.

# %%
ALPHA = 0.1          # learning rate
GAMMA = 0.99         # discount factor
EPSILON = 0.1        # chance of a random action
EPISODES = 500
MAX_STEPS = 100      # steps allowed per episode
SEED = 0             # fixed so every run gives the same result


def train(episodes=EPISODES, alpha=ALPHA, gamma=GAMMA, epsilon=EPSILON,
          max_steps=MAX_STEPS, seed=SEED):
    """Run Q-learning and return the learned Q-table."""
    rng = random.Random(seed)
    q_table = make_q_table()

    for _ in range(episodes):
        state = START
        for _ in range(max_steps):
            action = choose_action(q_table, state, epsilon, rng)
            next_state, reward, done = step(state, action)

            if done:
                target = reward
            else:
                target = reward + gamma * max(q_table[(next_state, a)] for a in ACTIONS)

            q_table[(state, action)] += alpha * (target - q_table[(state, action)])

            state = next_state
            if done:
                break

    return q_table


q_table = train()

# %% [markdown]
# ## THE LEARNED POLICY
#
# The policy is the best action in each cell, read straight from the Q-table. `S` is the start, `X` is the obstacle, and `G` and `P` are the goal and penalty cells. The arrows show the action the robot prefers in every other cell.

# %%
ARROWS = {'up': '^', 'down': 'v', 'left': '<', 'right': '>'}


def show_policy(q_table):
    """Print the best action for every cell of the grid."""
    for row in range(GRID_SIZE):
        line = ''
        for col in range(GRID_SIZE):
            cell = (row, col)
            if cell == OBSTACLE:
                line += ' X '
            elif REWARDS.get(cell, 0) > 0:
                line += ' G '
            elif cell in TERMINAL:
                line += ' P '
            else:
                action = best_actions(q_table, cell)[0]
                line += ' ' + ARROWS[action] + ' '
        print(line)


show_policy(q_table)

# %% [markdown]
# ## FOLLOWING THE POLICY
#
# Now the robot always takes the best action (no exploring) and we print the path it follows from the start.

# %%
def follow_policy(q_table, max_steps=MAX_STEPS):
    """Return the list of cells the robot visits when it only exploits."""
    state = START
    path = [state]
    for _ in range(max_steps):
        action = best_actions(q_table, state)[0]
        state, _, done = step(state, action)
        path.append(state)
        if done:
            break
    return path


print(follow_policy(q_table))
