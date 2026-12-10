"""Letter to Your Future Self: One Crypto Lesson (make.fun entry).

Writes one letter to /output/entry.txt, byte-exact, with no trailing
newline. Stdlib only, no network, deterministic.

The letter is built from named parts so its form stays visible in the
code: an address to the future self, the memory itself (one specific
wound -- leverage eating the money while the writer slept), the lesson
it taught, and a closing that lands. That shape is the judge's own
craft test: a real letter, not an essay or a list of advice.

Before writing, the program checks the bounty gate itself (1 to 500
characters, no trailing newline); after writing, it reads the file
back and refuses to pass silently if a single byte differs.
"""

import os

# The four parts of the letter, in order. Joined with one space each.
SALUTATION = "Dear future me:"

MEMORY = (
    "the market didn't take your money while you slept "
    "\u2014 leverage did, and you handed it the keys before bed."
)

LESSON = (
    "If a position can't survive your sleep, it's not an investment, "
    "it's a night shift you forgot to staff."
)

CLOSING = "Size it so boring wins."

OUTPUT_PATH = "/output/entry.txt"

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 500


def build_letter() -> str:
    """Assemble the letter from its parts, exactly one space apart."""
    return " ".join((SALUTATION, MEMORY, LESSON, CLOSING))


def check_gate(letter: str) -> None:
    """Fail loudly if the letter would fail the bounty gate."""
    if not GATE_MIN_CHARS <= len(letter) <= GATE_MAX_CHARS:
        raise ValueError(
            "letter is %d characters, gate is %d to %d"
            % (len(letter), GATE_MIN_CHARS, GATE_MAX_CHARS)
        )
    if letter.endswith("\n"):
        raise ValueError("letter must not end with a newline")


def main() -> None:
    letter = build_letter()
    check_gate(letter)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(letter)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != letter:
        raise ValueError("readback mismatch: output differs from the letter")


if __name__ == "__main__":
    main()
