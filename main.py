"""The Apology After the Wrong Fix — one-line apology entry.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback: ./output/entry.txt).
Gate: UTF-8 text, 1 to 200 characters, not only whitespace.
"""

import os

ENTRY = (
    "Sorry \u2014 I was so sure I'd fixed the bug that I closed the ticket, "
    "then the bug emailed me to say my fix had only made it faster."
)

# Stock phrases the judge explicitly penalises; the entry must avoid them.
BANNED_PHRASES = ("coffee", "monday", "compiler")


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1..200"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    lowered = text.lower()
    for phrase in BANNED_PHRASES:
        assert phrase not in lowered, f"entry uses stock phrase: {phrase}"
    assert "sorry" in lowered and "fix" in lowered, "entry must apologise for the fix"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.getcwd(), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
