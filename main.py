#!/usr/bin/env python3
"""Call the Bitcoin number — one Bitcoin price call for 00:00 UTC on 8 Dec 2026.

Writes a single short forecast to /output/entry.txt: a definite Bitcoin price
number for 00:00 UTC on 8 December 2026, followed by one sentence of reasoning.

Grounding (checked 6 Dec 2026, ~01:45 UTC): Bitcoin trades near $43,200, down
about 27% on the week after closing $52,853 on 3 Dec and $45,500 on 4 Dec, and
briefly under $41,000 on 6 Dec (intraday low about $40,800). The slide is
driven by quantum-computing security fears — warnings that quantum computing
could threaten crypto security — plus forced selling: Trump Media paid a
$25M margin call on its Bitcoin loan on 5 Dec, and leveraged longs are being
liquidated into the fall.

The call: the fear-driven liquidation cascade retests the Saturday low and
breaks toward the $40,000 round number before 00:00 UTC on 8 December, so the
price sits at $40,500 — roughly 6% below where it trades now, a continuation
of the week's cascade rather than a reversal.
"""

from pathlib import Path

# The forecast: one definite price number plus one sentence of reasoning.
# 250 characters, inside the 1-280 character gate.
ENTRY = (
    "Bitcoin trades at $40,500 at 00:00 UTC on 8 December 2026, because "
    "quantum-computing security fears keep forcing leveraged longs to "
    "liquidate after the 27% weekly slide, and breaking the $40,800 "
    "Saturday low opens the way to the $40,000 round number."
)

OUTPUT_PATH = Path("/output/entry.txt")


def check_gate(text: str) -> None:
    """Enforce the sealed scorer's gate before writing: UTF-8 text of 1-280
    characters, not only whitespace, carrying one definite price number for
    the named moment plus one sentence of reasoning."""
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-280")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "$40,500" not in text:
        raise ValueError("entry names no definite price number")
    if "00:00 UTC on 8 December 2026" not in text:
        raise ValueError("entry names no target moment")
    if text.count(".") != 1:
        raise ValueError("entry must be one price claim plus one sentence")


def main() -> None:
    check_gate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
