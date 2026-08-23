# /// script
# requires-python = ">=3.12"
# dependencies = [
#     "httpx>=0.27",
#     "rich>=13.0",
# ]
# ///
"""
Act 4 demo: a single file that carries its own dependencies.

Everything this script needs is declared in the `# /// script` block above --
that is PEP 723. There is no virtualenv to create, no requirements.txt to
install, and no setup step at all:

    uv run analyze.py

uv reads the block, builds a cached environment for it, and runs the file.
Send this one file to anyone who has uv and it works.
"""

import httpx
from rich.console import Console
from rich.table import Table

PACKAGES = ["uv", "ruff", "httpx", "rich"]


def fetch(name: str) -> dict:
    r = httpx.get(f"https://pypi.org/pypi/{name}/json", timeout=10)
    r.raise_for_status()
    return r.json()["info"]


def main() -> None:
    console = Console()

    table = Table(title="Fetched with zero install steps")
    table.add_column("Package", style="cyan", no_wrap=True)
    table.add_column("Latest", style="green")
    table.add_column("Summary", style="magenta")

    for name in PACKAGES:
        try:
            info = fetch(name)
        except Exception as exc:  # offline during the demo -- degrade, don't crash
            table.add_row(name, "?", f"[red]unreachable: {type(exc).__name__}[/red]")
            continue
        summary = info["summary"] or ""
        table.add_row(name, info["version"], summary[:60])

    console.print(table)
    console.print(
        "\n[bold]This file declared its own dependencies.[/bold] "
        "No venv, no pip install, no requirements.txt.",
        style="yellow",
    )


if __name__ == "__main__":
    main()
