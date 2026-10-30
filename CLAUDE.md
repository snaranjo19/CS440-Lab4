# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project goals

CS440 Lab 4: apply **context engineering strategies** (from lecture) to a vacuum-robot reinforcement learning environment. The lab requires two strategies:

- **Strategy 1 — Write: Persistent Memory Architecture** — *implemented.* This file stays small and always loaded. Detailed context lives in `.claude/context/` and is injected on demand (see below).
- **Strategy 4 — Isolation via Sub-Agents** — *implemented.* Read-only sub-agents in `.claude/agents/`: `environment-reviewer` (grid/rewards/consistency review) and `rl-researcher` (missing Q-learning design decisions). Delegate matching tasks to them; they see only their own prompt and task text, not this conversation.

## Dynamic context loading

A `UserPromptSubmit` hook (`.claude/settings.json`) runs `scripts/context-switcher.sh`, which matches keywords in each prompt and injects the relevant file once per session:

| File | Injected when the prompt mentions |
|------|-----------------------------------|
| `.claude/context/environment.md` | grid, coordinates, obstacles, rewards, cells, walls |
| `.claude/context/reinforcement-learning.md` | reinforcement learning, Q-learning, the agent |

Keep detail in those files, not here. When a decision is made or an open question is answered, record it in the matching context file.

## Environment (summary)

4x4 grid, `(row, col)` with row 0 at the top. Start `(0,0)`, obstacle `(1,1)`, reward -1 at `(3,1)`, reward +10 at `(3,3)`, all other cells 0. Actions are up/down/left/right; moving into a wall leaves the robot in place. Full spec in `.claude/context/environment.md`.

## Constraints

- **Do not implement Q-learning, any learning algorithm, or the vacuum robot/agent.** Those are reserved for a future lab.
- Sub-agents are read-only (`tools: Read, Grep, Glob`). Do not give them Edit, Write or Bash.
- The grid values are fixed by the assignment. Do not change them.

## Coding conventions

Defaults for when code is added (adjust if the course specifies otherwise):

- Python 3, PEP 8, type hints on public functions.
- Define grid size, start, obstacle and reward cells in a single place. Never hard-code them elsewhere.
- Use `(row, col)` tuples for positions throughout.
- Seed any randomness so runs are reproducible.
- Shell scripts must use LF line endings (enforced by `.gitattributes`); CRLF breaks them under Git Bash.

## Repository layout

The git repository is `CS440-Lab4/`, nested inside the `Lab4/` folder. Run git commands from `CS440-Lab4/`. No source code, dependencies or tests exist yet. Add run/test commands here when they do.
