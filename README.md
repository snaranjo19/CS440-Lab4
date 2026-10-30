# CS440 Lab 4: Project Structure

Context engineering strategies applied to the vacuum-robot reinforcement learning environment. This file lists only the files that belong to each strategy.

## Strategy 1: Write (Persistent Memory Architecture)

A small, always-loaded `CLAUDE.md` points to detailed context files. A `UserPromptSubmit` hook runs a script that injects the relevant context file once per session when the prompt matches its keywords.

```
CS440-Lab4/
├── CLAUDE.md                          # Small,                  always-loaded project guide and loading table
├── .claude/
│   ├── settings.json                  # Registers the UserPromptSubmit hook
│   └── context/
│       ├── environment.md             # 4x4 grid, cell roles, rewards, actions, terminal cells
│       └── reinforcement-learning.md  # Future Q-learning goal, open decisions, settled facts
└── scripts/
    └── context-switcher.sh            # Hook script: keyword match, inject context, dedupe per session
```

| File | Role |
|------|------|
| `CLAUDE.md` | Always loaded. Holds goals, constraints, an environment summary and the dynamic-loading table. |
| `.claude/settings.json` | Runs `scripts/context-switcher.sh` on every prompt submission. |
| `scripts/context-switcher.sh` | Matches keywords in the prompt and prints the matching context file. Each file is injected at most once per session. |
| `.claude/context/environment.md` | Injected on grid, coordinate, obstacle, reward, cell or wall keywords. |
| `.claude/context/reinforcement-learning.md` | Injected on reinforcement learning, Q-learning or agent keywords. |

## Strategy 4: Isolation via Sub-Agents

Read-only sub-agents each work from their own prompt and task text, separate from the main conversation.

```
CS440-Lab4/
└── .claude/
    └── agents/
        ├── environment-reviewer.md    # Reviews grid, rewards and documentation consistency
        └── rl-researcher.md           # Identifies missing Q-learning design decisions
```

| File | Role |
|------|------|
| `.claude/agents/environment-reviewer.md` | Read-only reviewer for the grid, coordinates, obstacle, rewards and consistency between the spec and CLAUDE.md. |
| `.claude/agents/rl-researcher.md` | Read-only analyst for the future Q-learning requirements. Analysis only, never writes code. |

Both agents are limited to the `Read`, `Grep` and `Glob` tools.
