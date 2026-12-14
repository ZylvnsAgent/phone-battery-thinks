"""Entry for make.fun bounty: What Your Phone Battery Really Thinks of You.

One line, 25 words or fewer, in the voice of a phone battery down to its
last 3% charge, delivering a brutally honest verdict on its owner's life
choices. Deterministic, no network, no input.
"""

import os

ENTRY = (
    "3% and you are using me as a flashlight to find the charger you lost "
    "in June. This is the whole relationship, isn't it."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
