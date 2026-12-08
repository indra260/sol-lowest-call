"""Write one exact SOL 24-hour-low call to /output/entry.txt.

Anchor at build time (8 Dec 2026): SOL near 59.8, intraday low 58.68,
failed to hold 60, down about 17% on the week. The call is a stop sweep
below that intraday low: 57.41 sits 4.0% under spot and 2.2% under
58.68, while staying above the 56.49 low printed two days earlier.
"""

import os
import re

LINE = (
    "SOL's next-24-hour low: $57.41. Buy the sweep \u2014 60 failed, "
    "58.68 tagged, down 17% this week; stops sit underneath."
)

HEDGES = (
    "maybe", "might", "could", "perhaps", "probably", "likely",
    "around", "roughly", "approximately", "about", "if ",
)


def check(line):
    # Gate: UTF-8 text of 1 to 180 characters, not only white space.
    assert 1 <= len(line) <= 180, len(line)
    assert line.strip(), "entry must not be only white space"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    line.encode("utf-8")  # raises if the line is not encodable as UTF-8
    # Judge gate: one exact predicted price, stated as the 24-hour low.
    prices = re.findall(r"\$\d+\.\d{2}\b", line)
    assert len(prices) == 1, prices
    assert line.count("$") == 1, "exactly one dollar price"
    assert "24-hour low" in line, "the price must be named as the low"
    # No hedge, range, or direction-only wording may dilute the call.
    lowered = line.lower()
    for word in HEDGES:
        assert word not in lowered, word
    assert not re.search(r"\$\d+(?:\.\d+)?\s*[-/]\s*\$?\d", line), "no range"


def main():
    check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
