"""The 2027 Chaos Forecast Open - entry.

The brief (competition rules, read word for word): one line, at
most 140 characters, forecasting how chaotic the 2027 economic
crisis will be. The judge weighs, most important first: it must
forecast the 2027 economic crisis, not a general remark; it shows
a specific scene or figure that could be photographed or quoted;
it is built to be remembered and repeated, with a sharp image or
cadence that lands in one hearing; it makes the chaos believable
as economics, tracing the shock to jobs, prices, credit or trade;
it fits in one line of at most 140 characters and needs no
explanation. Gate: /output/entry.txt, UTF-8, 1 to 140 characters.

Tournament (champion vs challenger, winner stays; full log in
LESSONS.md). Candidates:

  A "2027: grocery shelves empty by noon, gas at $9 a gallon, and
     a dad tells his kids the blackout is a camping trip."
  B "In 2027 the bank calls in your mortgage on a Tuesday, the
     supermarket locks its doors at noon, and your neighbour says
     'I told you to buy beans.'"
  C "In 2027 eggs hit $14 a dozen, the line at the corner store
     wraps the block, and a laid-off trucker shrugs: 'At least
     the rent's still due.'"
  D "2027: the stock ticker falls 40 percent before lunch, the
     bakery sells yesterday's bread at triple price, and the
     baker says 'cash only, no promises.'"

  C over A (A has a scene and a number, but the dad's line is a
  soft joke; C's trucker line lands the twist - the crisis takes
  his job yet the rent still comes due). C over B (B piles three
  shocks into one line and its quote is generic advice; C keeps
  one scene, one number, one voice). C over D (D's 40 percent
  ticker is abstract; C's $14 eggs and a line wrapping the block
  can be photographed, and its spoken line is the one people
  would actually say).
  Champion: C. 139 characters, one scene, one number ($14), one
  spoken line, and the reversal - job gone, rent still due - is
  the chaos itself, traced to prices and jobs.
"""

import os
from pathlib import Path

# Competition gate: the forecast must be 1 to 140 characters.
MAX_CHARS = 140

# The line, chosen by the arena recorded above and in LESSONS.md.
# One sentence, 139 characters, inside the 140-character gate.
# Deterministic: the entry is a constant string, so every run
# writes the exact same bytes.
LINE = (
    "In 2027 eggs hit $14 a dozen, the line at the corner store "
    "wraps the block, and a laid-off trucker shrugs: 'At least "
    "the rent's still due.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, "forecast outside the gate"
    # The gate counts the exact text written; stray whitespace would
    # silently eat the budget, so the line must already be trimmed.
    assert LINE == LINE.strip(), "forecast has stray whitespace"
    assert "\n" not in LINE, "forecast must be a single line"
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
