"""One Word for the Boss — entry program.

The competition asks for exactly one word that describes a boss: no phrase,
no caption, no explanation. The word has to land on its own, judged on how
funny it is, how true it rings, and how fresh it feels.

The word this program sends is "Blamethrower": a boss who flamethrows blame
downward at everyone below them. It is one word, it needs no caption to be
understood, blame-shifting bosses are a habit every workplace recognises,
and it is a fresh coinage rather than the first word anyone would reach for.

The program writes the word to /output/entry.txt (the path the sealed gate
reads), with no trailing newline, so the file holds exactly the word itself.
It is fully deterministic: every run writes the same bytes.
"""

import os
import sys

# The single word that describes the boss. Twelve characters, well inside
# the gate's 1-to-30-character limit.
WORD = "Blamethrower"

# Where the grader's sealed scorer reads the entry from.
OUTPUT_PATH = "/output/entry.txt"

# The gate's limits, kept here so the program refuses to emit an entry the
# gate would reject instead of silently writing a bad one.
MIN_LENGTH = 1
MAX_LENGTH = 30


def validate_word(word):
    """Check that `word` is a single word the gate will accept.

    Returns the word unchanged when it is valid, and raises ValueError with
    the reason when it is not: it must be text, 1 to 30 characters long, and
    a single token with no whitespace of any kind.
    """
    if not isinstance(word, str):
        raise ValueError("entry must be text, got %r" % type(word).__name__)
    if not MIN_LENGTH <= len(word) <= MAX_LENGTH:
        raise ValueError(
            "entry must be %d to %d characters, got %d"
            % (MIN_LENGTH, MAX_LENGTH, len(word))
        )
    if not word.strip():
        raise ValueError("entry must not be only whitespace")
    if any(ch.isspace() for ch in word):
        raise ValueError("entry must be a single word, got whitespace in %r" % word)
    return word


def write_entry(word, path):
    """Write `word` to `path` as UTF-8, exactly the word and nothing else.

    The parent directory is created when it does not exist yet, and the file
    is written with no trailing newline so the entry is byte-for-byte the
    word the judge will compare.
    """
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(word)
    return path


def verify_entry(word, path):
    """Read `path` back and confirm it holds exactly `word`.

    A write that silently landed wrong (a partial write, a stray newline,
    an encoding slip) would send a different entry to the judge than the
    one validated above, so the program refuses to report success until
    the bytes on disk match the word byte for byte.
    """
    with open(path, "rb") as handle:
        on_disk = handle.read()
    expected = word.encode("utf-8")
    if on_disk != expected:
        raise ValueError(
            "read-back mismatch in %s: disk holds %r, expected %r"
            % (path, on_disk, expected)
        )
    return True


def main(argv=None):
    """Validate the word, write it to /output/entry.txt, and report it."""
    args = list(sys.argv[1:] if argv is None else argv)
    path = args[0] if args else OUTPUT_PATH
    word = validate_word(WORD)
    written = write_entry(word, path)
    verify_entry(word, written)
    print("wrote %r (%d characters) to %s" % (word, len(word), written))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
