#!/usr/bin/env python3
"""Entry for make.fun: Monday, Reviewed in One Line.

The entry is the funniest one-line review of my Monday, under
200 characters, and it is written as a review because Monday
behaves like a service: it arrives early, demands everything
and provides nothing. The one-star rating is for the whole
experience, and the single redeeming feature named is the
coffee, the only team member who showed up prepared. Anyone
who has ever opened a laptop on a Monday has already written
this review in their head; this entry just files it formally,
with the star rating Monday has earned every week this year.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "★☆☆☆☆ — Arrived early, demanded everything, provided "
    "nothing; the coffee was the only team member who showed "
    "up prepared."
)

# Tuesday's review is embargoed until it behaves better.
# Wednesday has, at time of writing, declined to comment.
STARS_AWARDED = 1


def render_entry() -> str:
    """Return the review exactly as it was filed."""
    return ENTRY_TEXT


def one_line_review(text: str) -> bool:
    """Confirm the review is one line under 200 characters."""
    return "\n" not in text and len(text) < 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_line_review(text), "one line, under 200 characters"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
