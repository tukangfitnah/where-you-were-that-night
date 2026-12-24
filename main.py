#!/usr/bin/env python3
"""Write the router's excuse to /output/entry.txt.

The router is not malfunctioning, it is confessing: it picked the
one second of the call that could not be repeated -- the judge
asking for an alibi -- to run its security patch and reboot.
"""

import os

# Intent: "security patch" is the router's own vocabulary, "just as"
# makes the timing the crime, and "that night" ends on the alibi --
# the reader finishes the inference, so nothing follows it.
LINE = "Sorry, security patch. I rebooted just as the judge asked where you were that night."


def main() -> None:
    if not 1 <= len(LINE) <= 160 or "\n" in LINE or not LINE.strip():
        raise ValueError("entry line must be one non-empty line of 1-160 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
