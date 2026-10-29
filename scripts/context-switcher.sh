#!/usr/bin/env bash
# UserPromptSubmit hook: inject only the context files relevant to the prompt.
# Claude Code passes the hook input as JSON on stdin; whatever this script
# prints to stdout (exit 0) is added to Claude's context for that prompt.
# Pure bash/sed/grep on purpose: jq is not installed on the target Windows setup.

set -u

PROJECT_DIR="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}"
CONTEXT_DIR="$PROJECT_DIR/.claude/context"

INPUT="$(cat)"

# Pull fields out of the JSON without jq. Fall back to the raw input if the
# prompt field can't be isolated, so matching still works.
SESSION_ID="$(printf '%s' "$INPUT" | sed -n 's/.*"session_id"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p')"
PROMPT="$(printf '%s' "$INPUT" | sed -n 's/.*"prompt"[[:space:]]*:[[:space:]]*"\(.*\)"[[:space:]]*[,}].*/\1/p')"
[ -z "$PROMPT" ] && PROMPT="$INPUT"
PROMPT="$(printf '%s' "$PROMPT" | tr '[:upper:]' '[:lower:]')"

# Dedup state: one marker file per (session, context). Context already injected
# earlier in the session is still in the conversation, so don't inject it again.
STATE_DIR="${TMPDIR:-${TEMP:-/tmp}}/vacuum-robot-context/${SESSION_ID:-no-session}"
mkdir -p "$STATE_DIR" 2>/dev/null

inject() { # inject <name> <file>
  local name="$1" file="$2"
  [ -f "$file" ] || return 0
  [ -e "$STATE_DIR/$name" ] && return 0
  touch "$STATE_DIR/$name" 2>/dev/null
  printf '=== Project context: %s ===\n' "$name"
  cat "$file"
  printf '\n'
}

ENV_KEYWORDS='grid|coordinate|obstacle|reward|cell|layout|wall|row|col(umn)?\b|\(?[0-3], ?[0-3]\)?'
RL_KEYWORDS='reinforcement|q-learning|q learning|qlearning|q-table|q table|\bagent\b|policy|epsilon|discount|\bmdp\b'

if printf '%s' "$PROMPT" | grep -Eq "$ENV_KEYWORDS"; then
  inject environment "$CONTEXT_DIR/environment.md"
fi

if printf '%s' "$PROMPT" | grep -Eq "$RL_KEYWORDS"; then
  inject reinforcement-learning "$CONTEXT_DIR/reinforcement-learning.md"
fi

exit 0
