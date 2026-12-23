"""Santa's Funniest Excuse for the Wrong Gift (make.fun entry).

Santa's own cheerful, flustered voice: one misread word on the
nice list and a very good boy gets forty pounds of basmati.
Second editing pass tightened "somewhere a very good boy is
opening a bag of basmati" into the nearer, heavier image so the
punchline lands faster and ends on the concrete noun.
"""

# Excuse in three beats: flustered greeting, misread, fallout.
GREETING = "Ho ho—my fault!"
MISREAD = "I read 'nice' as 'rice,'"
FALLOUT = "so a very good boy two streets over is unwrapping forty pounds of basmati."
LINE = f"{GREETING} {MISREAD} {FALLOUT}"

# Gate: one UTF-8 line of 1-200 characters, not only whitespace.
assert 1 <= len(LINE) <= 200
assert "\n" not in LINE and LINE.strip()


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    # Atomic write: a reader never sees a half-written entry.
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
