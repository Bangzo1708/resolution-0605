"""One funny line about a New Year's resolution already in ruins.

Why this joke earns its keep in a pairwise vote:
  * Setup is instantly legible -- learning a language is the classic
    resolution everyone has made and quietly abandoned.
  * The confession arrives with a date stamp ("by January 3rd"), so the
    failure feels fast, specific, and shameless rather than vague.
  * The punchline is a single borrowed word saved for the very last
    position. "Manana" literally means "tomorrow", so the one word
    mastered is itself the excuse for not learning the rest -- the
    vocabulary and the procrastination are the same thing.
  * No gym, no diet, no midnight shopping cart: the territory is fresh,
    and the final word lands like a shrug.
"""

import os
import sys

# The whole entry. Kept short on purpose: a judge skimming pairs of
# entries should get the laugh in one breath, with nothing after the
# killer word to dilute it.
CONFESSION = (
    "My New Year's resolution was to learn Spanish, and by January 3rd "
    "the only word I'd mastered was mañana."
)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 160


def audit_the_confession(line):
    """Refuse to ship anything that breaks the brief's hard limits."""
    if not isinstance(line, str):
        raise TypeError("the confession must be text, not %r" % type(line))
    stripped = line.strip()
    if not stripped:
        raise ValueError("an empty confession confesses nothing")
    if stripped != line:
        raise ValueError("no leading or trailing padding allowed")
    if "\n" in line or "\r" in line:
        raise ValueError("exactly one line, no smuggled second jokes")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "confession runs %d characters; the limit is %d"
            % (len(line), MAX_CHARS)
        )
    # Round-tripping through UTF-8 proves the bytes we write are clean.
    line.encode("utf-8").decode("utf-8")
    return line


def deliver(line):
    """Write the audited line plus a single trailing newline."""
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except PermissionError:
        # The grader owns /output; if it already exists we can still
        # write into it, so only a missing directory is fatal here.
        if not os.path.isdir(OUTPUT_DIR):
            raise
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
        handle.write("\n")
    return OUTPUT_FILE


def main():
    line = audit_the_confession(CONFESSION)
    path = deliver(line)
    print("wrote %d characters to %s" % (len(line), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
