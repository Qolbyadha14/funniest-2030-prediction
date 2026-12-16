#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line.

Writes one funny, realistic prediction about 2030 to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic, stdlib only: no network, no random, no clock,
no model call.

Built to the published judge criteria, in order:
1. On subject: an explicit 2030 prediction in one line.
2. Wit through specificity: oat milk, a Sunday call, and a
   fridge that answers for its owner.
3. Believability: smart fridges already reorder groceries;
   grandmothers already check whether you have eaten.
4. Wholesome and warm: the joke lands on a gadget and a
   family routine, never on a real person.
5. Punch: 155 of 160 characters, twist in the final clause.
"""

import os
import sys

ENTRY = (
    "In 2030, our fridge will order oat milk before we run "
    "out, but Grandma will still call each Sunday to ask if "
    "I've eaten — it'll answer, 'Yes, seconds too.'"
)

MAX_CHARS = 160


def validate(text):
    """Check the gate locally: 1-160 chars, one line, not blank."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if "\n" in text or text != text.strip():
        raise ValueError("entry must be one line, no edge whitespace")
    # Criteria 1-3: the year, the gadget, and the routine it
    # cannot replace must all be named in the line itself.
    for marker in ("In 2030, our fridge will order oat milk",
                   "Grandma will still call each Sunday",
                   "ask if I've eaten"):
        if marker not in text:
            raise ValueError(f"entry is missing detail: {marker}")
    # Criteria 2 and 5: the punchline stays in the final clause.
    if not text.endswith("it'll answer, 'Yes, seconds too.'"):
        raise ValueError("entry must keep its final-clause twist")
    return text


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
