#!/usr/bin/env python3
"""One sentence: a dead houseplant's funniest excuse.

The plant is not pleading thirst. It is filing a dignity complaint.
Left alone for the holiday, it watched the neighbour lavish care on
the umbrella stand — twice — praise that stand for thriving, and
walk straight past the one living thing in the hall that actually
needed water. So the excuse is wounded, petty, and absurdly formal:
not a death by neglect, but a resignation after professional
embarrassment. One sentence, no links, no names, no second joke
trailing after the punchline.
"""

import os
import sys

# The entry: a single sentence, specific enough to be unmistakably
# this plant, this neighbour, and this umbrella stand.
ENTRY = (
    "I did not die of thirst; I died of professional embarrassment "
    "after your neighbour watered the umbrella stand twice, told it "
    "it was thriving, and walked straight past me."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Enforce the gate: 1-200 UTF-8 characters, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # One sentence: a single terminal full stop, nothing after it.
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")  # raises if not encodable
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the entry directly to its final path.

    No temporary file: the grader runs as an unprivileged user, so the
    file is created in place and chmodded 0644 before exit. No
    trailing newline — the file is exactly the one sentence.
    """
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    data = validate(text).encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    return path


def main(argv=None):
    try:
        write_entry(ENTRY)
    except (OSError, ValueError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
