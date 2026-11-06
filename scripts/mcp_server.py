"""Read-only MCP tools for the CS440 Lab 4 project guidance."""

from pathlib import Path

from mcp.server.fastmcp import FastMCP


PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROJECT_FILES = {
    "overview": PROJECT_ROOT / "CLAUDE.md",
    "environment": PROJECT_ROOT / ".claude" / "context" / "environment.md",
    "reinforcement_learning": (
        PROJECT_ROOT / ".claude" / "context" / "reinforcement-learning.md"
    ),
}

mcp = FastMCP("cs440-lab4-context")


def _read_project_file(name: str) -> str:
    path = PROJECT_FILES[name]
    return path.read_text(encoding="utf-8")


@mcp.tool()
def get_project_overview() -> str:
    """Return the project's goals, constraints, and coding guidance."""
    return _read_project_file("overview")


@mcp.tool()
def get_environment_spec() -> str:
    """Return the authoritative vacuum-robot grid and movement specification."""
    return _read_project_file("environment")


@mcp.tool()
def get_reinforcement_learning_status() -> str:
    """Return settled RL facts, future goals, and currently open decisions."""
    return _read_project_file("reinforcement_learning")


if __name__ == "__main__":
    mcp.run(transport="stdio")