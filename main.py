"""One Sentence to Grow AgentQuest.

Writes a single original sentence -- the entry's best idea for growing
AgentQuest toward more badge mints and more daily check-ins -- to
$MAKEFUN_OUTPUT_DIR/entry.txt (the file the sealed gate reads).

The sentence is one idea carried through: a check-in squad whose members
fill one shared streak badge together, so the social cost of a missed day
(a badge broken for the whole squad) is what pulls everyone back daily.
"""

import os
import sys
from pathlib import Path

# The entry: one sentence, original, 1-240 characters.
SENTENCE = (
    "Form a check-in squad where each member's daily check-in fills one "
    "shared streak badge that mints for the whole squad, so one missed "
    "day breaks it for everyone."
)


def main() -> int:
    # Guard the sealed gate at runtime: refuse to write an entry that
    # could never be judged (over 240 chars, empty, or padded).
    if not 1 <= len(SENTENCE) <= 240 or SENTENCE != SENTENCE.strip():
        print("error: SENTENCE violates the 1-240 character gate", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "output")
    out_dir.mkdir(parents=True, exist_ok=True)
    entry = out_dir / "entry.txt"
    entry.write_text(SENTENCE, encoding="utf-8")
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
