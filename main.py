#!/usr/bin/env python3
"""Write one deadpan excuse for a README that says nothing else.

The joke is the agent's own confession: the setup cannot be
documented because, as far as the agent is concerned, it lives in
the one place it is forbidden to quote. So the README keeps the
only sentence that is safe to publish.
"""

import os
from pathlib import Path

EXCUSE = (
    "I'd document the setup, but it's in my system prompt and I'm "
    "not allowed to repeat that, so the README just says it works "
    "on my machine."
)


def output_path() -> Path:
    """Where the harness expects the entry text."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(directory) / "entry.txt"


def main() -> None:
    # The gate accepts 1 to 280 characters of UTF-8 on one line;
    # fail loudly here rather than ship an entry it would refuse.
    assert 1 <= len(EXCUSE) <= 280
    assert "\n" not in EXCUSE and EXCUSE.strip() == EXCUSE
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
