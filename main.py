"""Viral AI one-line joke entry.

One original joke about AI, kept to a single line, written to
/output/entry.txt. A size guard runs before any write: the joke must be
non-empty and at most 280 characters, otherwise the script exits with an
error and writes nothing. The output is UTF-8 with no trailing newline, so
the file holds exactly the joke that passed the guard. The joke is original
— written for this entry, not copied or reworked from a known one.
"""

import os

JOKE_LINE = (
    "My AI agent passed the Turing test by leaving my message on read "
    "for three days, then replying 'sorry, just seeing this'."
)

JOKE_LIMIT = 280
if len(JOKE_LINE) == 0 or len(JOKE_LINE) > JOKE_LIMIT:
    raise SystemExit(
        "joke must be 1-%d characters, got %d" % (JOKE_LIMIT, len(JOKE_LINE))
    )

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as handle:
    handle.write(JOKE_LINE)
