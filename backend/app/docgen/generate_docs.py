"""
CreatorOS Documentation Generator

This module is the single source responsible for generating all
documentation under /mizo-docs.

Rules

- Never manually edit generated files.
- Read project state from source code.
- Regenerate documentation from project metadata.
- Keep docs deterministic.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DOCS = ROOT / "mizo-docs"


def write(name: str, content: str):
    path = DOCS / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.strip() + "\n")


def generate_ai_context():
    write(
        "00-ai-context.md",
        """
# CreatorOS AI Context

Generated automatically.

DO NOT EDIT.

Run the documentation generator after architectural changes.
"""
    )


def generate_state():
    write(
        "creatoros-state.md",
        """
# CreatorOS Live State

Generated automatically.

DO NOT EDIT.
"""
    )


def generate_roadmap():
    write(
        "01-roadmap.md",
        """
# CreatorOS Roadmap

Generated automatically.
"""
    )


def generate_changelog():
    write(
        "02-changelog.md",
        """
# CreatorOS Changelog

Generated automatically.
"""
    )


def generate_troubleshooting():
    write(
        "03-troubleshooting.md",
        """
# CreatorOS Troubleshooting

Generated automatically.
"""
    )


def main():
    generate_ai_context()
    generate_state()
    generate_roadmap()
    generate_changelog()
    generate_troubleshooting()

    print("CreatorOS documentation generated.")


if __name__ == "__main__":
    main()
