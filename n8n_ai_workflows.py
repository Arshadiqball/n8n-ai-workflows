"""Check a three-step automation flow."""
from __future__ import annotations

ORDER = ("webhook", "summarize", "sheet")

def check(nodes: list[str]) -> list[str]:
    names = [node.strip() for node in nodes]
    if tuple(names) != ORDER:
        raise ValueError("flow must be webhook, summarize, sheet")
    return names

def main() -> None:
    print(check(["webhook", "summarize", "sheet"]))

if __name__ == "__main__":
    main()
