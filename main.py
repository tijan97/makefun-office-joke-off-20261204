"""Write the office joke entry to the output directory.

The competition gate requires /output/entry.txt to be UTF-8 text of
1 to 199 characters, exactly one sentence. This program writes a single
original one-liner about office life: the boss's "we're a family"
speech, taken literally enough that the boss becomes Dad and the
promotion becomes a Christmas promise that never arrives.
"""

import os

JOKE = (
    "The boss calls us a family, which explains the unpaid overtime "
    "and why Dad promises my promotion every Christmas."
)


def _validate(text):
    """Fail loudly rather than emit an entry the gate would refuse."""
    assert 1 <= len(text) <= 199, "entry must be 1-199 characters"
    stripped = text.strip()
    assert stripped.count(".") == 1 and stripped.endswith("."), (
        "entry must be exactly one sentence"
    )


def main():
    _validate(JOKE)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
