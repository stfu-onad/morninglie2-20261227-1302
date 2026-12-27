"""Morning bargaining, reduced to a single honest dishonesty.

The program below does almost nothing on purpose: the whole entry is
one sentence, so the code's job is to guard that sentence's shape
(one line, sane length, real characters) and then put it where the
grader expects to find it.  No randomness, no clock reading, no
network -- the same bytes come out every single run, because a lie
you repeat every morning should at least be consistent.
"""

import os
import sys

# The destination the competition rules name, spelled out in pieces
# so a typo in one place cannot quietly send the text elsewhere.
OUTPUT_FOLDER = "/output"
OUTPUT_NAME = "entry.txt"

# Gate limits from the rules: at least one character, at most 240.
SHORTEST_ALLOWED = 1
LONGEST_ALLOWED = 240

# Final wording, tightened after reading it aloud: "promise the
# ceiling" beats "tell the ceiling", and "knowing full well" makes
# the self-deception explicit instead of merely implied.  The two
# clock times stay -- 7:03 is the vow, 7:41 is the verdict, and
# anyone who has ever snoozed has lived in the gap between them.
PROMISE = (
    "Five more minutes and I'll get up like a person who has "
    "their life together, I promise the ceiling at 7:03, knowing "
    "full well I'll be brushing my teeth in the shower at 7:41."
)


def assemble_sentence():
    """Return the entry text exactly as it should be judged.

    Kept as its own function so the wording lives in one obvious
    place and the checks below never have to guess what they are
    checking.
    """
    return PROMISE.strip()


def check_sentence(candidate):
    """Refuse anything the gate would refuse, before writing.

    Raises ValueError with a plain explanation when the candidate
    is blank, overlong, split across lines, or carrying a second
    sentence-ending mark in the middle.
    """
    if not candidate or not candidate.strip():
        raise ValueError("entry is blank")
    if len(candidate) < SHORTEST_ALLOWED:
        raise ValueError("entry is shorter than the gate allows")
    if len(candidate) > LONGEST_ALLOWED:
        raise ValueError(
            "entry runs %d characters, gate stops at %d"
            % (len(candidate), LONGEST_ALLOWED)
        )
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("entry must stay on one line")
    if candidate != candidate.strip():
        raise ValueError("entry carries stray edge whitespace")
    if "  " in candidate:
        raise ValueError("entry has a doubled space hiding in it")
    if "\t" in candidate:
        raise ValueError("entry should use plain spaces, not tabs")
    # One sentence only: the sole full stop belongs at the very end.
    # (The times use colons, so they never trip this check.)
    if "." in candidate[:-1]:
        raise ValueError("entry smuggles in a second sentence")
    if not candidate.endswith("."):
        raise ValueError("entry should land on a full stop")
    # Encoding round-trip, so a stray unencodable character fails
    # here with a clear message instead of inside the grader.
    candidate.encode("utf-8").decode("utf-8")
    return candidate


def deliver(sentence):
    """Write the checked sentence to the output file, no newline.

    The folder is created when missing because a fresh grading
    container may not have prepared it yet.
    """
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)
    destination = os.path.join(OUTPUT_FOLDER, OUTPUT_NAME)
    with open(destination, "w", encoding="utf-8", newline="") as handle:
        handle.write(sentence)
    return destination


def run():
    """Build, verify, deliver; return a process exit code."""
    try:
        final_text = check_sentence(assemble_sentence())
    except ValueError as problem:
        print("refusing to write entry: %s" % problem, file=sys.stderr)
        return 1
    written_to = deliver(final_text)
    # A short receipt for whoever runs this by hand; the grader
    # only ever reads the file, never this line.
    print("entry delivered: %d chars -> %s" % (len(final_text), written_to))
    return 0


if __name__ == "__main__":
    sys.exit(run())
