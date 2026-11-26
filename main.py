# The Painfully Honest Out-of-Office — make.fun entry.
# This script puts the auto-reply line below into entry.txt.
# The folder comes from MAKEFUN_OUTPUT_DIR, defaulting to /output.
# Nothing but the standard library; runs offline, same result always.

import os
import sys
from pathlib import Path

MESSAGE = "Thank you for your email; I am away until Monday, will not be reading this, and will return to 400 unread messages I intend to answer in the order of whoever shouts loudest."

def write_entry():
    if MESSAGE.count("\n") or len(MESSAGE.strip()) == 0:
        sys.exit("entry text must be exactly one non-empty line")
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    # Written as-is, with no newline appended, so the bytes never vary.
    with folder.joinpath("entry.txt").open("w", encoding="utf-8") as stream:
        stream.write(MESSAGE)

write_entry()
