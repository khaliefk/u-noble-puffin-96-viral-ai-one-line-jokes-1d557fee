"""Viral AI One-Line Jokes entry: writes one original one-line joke."""

from pathlib import Path

JOKE = (
    "AI wrote my viral post in 4 seconds; I spent 4 hours replying "
    "'haha thanks, I worked really hard on it.'"
)


def main() -> None:
    assert "\n" not in JOKE and "\r" not in JOKE, "joke must be a single line"
    assert JOKE.strip(), "joke must not be only white space"
    assert 1 <= len(JOKE) <= 280, f"joke must be 1-280 characters, got {len(JOKE)}"

    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(JOKE, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
