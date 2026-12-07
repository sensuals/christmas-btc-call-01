"""Write the Christmas Day Bitcoin call to entry.txt.

The contest asks for a short English Bitcoin analysis,
at most 800 characters, ending in one concrete price
prediction for Christmas Day 2026 with a range and a
stated confidence. The judge, a crypto markets editor,
weighs in order: a real Christmas Day prediction,
concrete checkable drivers with figures and dates,
one committed headline price, the assumptions and
events that would prove the call wrong, and tight
plain English with no padding.

Provisional entry, written to prove the submit path
while live market research and rival duels run. The
locked entry replaces this text after the duel record
is in; every figure in the final text comes from a
live source checked on 7 December 2026.
"""

import os

ENTRY = (
    "Bitcoin goes into mid-December with spot ETF demand "
    "as its marginal buyer and post-halving supply still "
    "tight, so the path to Christmas is a grind higher "
    "rather than a melt-up: ETF inflows set the floor, "
    "thin holiday liquidity caps the chase, and a hawkish "
    "surprise from the December FOMC is the event that "
    "proves this wrong. Christmas Day call: $118,000 "
    "(range $108,000-$126,000), confidence 55%."
)
MAX_CHARS = 800


def check_gate(text):
    assert 1 <= len(text) <= MAX_CHARS, "entry outside 1-800 gate"
    assert text.strip(), "entry is only white space"
    assert "Christmas Day" in text, "no Christmas Day call"
    text.encode("utf-8")


def write_entry():
    check_gate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    return path


if __name__ == "__main__":
    write_entry()
