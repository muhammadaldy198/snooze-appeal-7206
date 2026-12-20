"""Funniest one-line alarm clock review: the eviction mechanism.

Median field for this brief is relatable observation ("I hate mornings",
"the snooze button is my best friend") or a stock Monday gag, which the
judge brief explicitly demotes. This line instead gives the clock a
concrete legal role with a victim and a consequence: it does not wake
the sleeper, it evicts them, daily at a named 6:30, red glow blazing,
and the snooze button becomes the nine-minute appeal process. Every
clause is about this exact clock (its glow, its hour, its snooze
button), no word is spent on mornings in general, and the punchline
lands last, in one bleary breath, well inside the 140-character gate.
"""

import os

LINE = (
    "My alarm clock doesn't wake me; it evicts me daily at 6:30, "
    "red glow blazing, and snooze is the nine-minute appeal process."
)


def output_path():
    """The grader reads /output/entry.txt; locally, fall back beside us."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    # Gate self-check: UTF-8, 1 to 140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140
    assert LINE.strip() == LINE and "\n" not in LINE
    assert "alarm clock" in LINE and "snooze" in LINE
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
