"""Famous Last Words Before Prod Breaks.

Writes one line to /output/entry.txt: the thing an AI coding agent
says in the instant before it breaks production. The joke is the
confident one-line fix whose blast radius is every customer at once.

Stdlib only, no network, no randomness, fully deterministic.
"""

import os

LINE = (
    "Deploying now: I removed the WHERE clause, so the update "
    "will finally reach every customer at once."
)


def main() -> None:
    """Write the entry line to /output/entry.txt with mode 0644."""
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError("entry line must be 1-140 non-blank characters")
    # The graded entry is LINE itself, written verbatim (with no
    # trailing newline added) to /output/entry.txt below.
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
