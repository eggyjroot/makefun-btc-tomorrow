#!/usr/bin/env python3
"""BTC Tomorrow forecast entry.

Writes one short forecast (price call + causal thesis + invalidation)
to /output/entry.txt. The call was built from public market data
checked on 8 Dec 2026 (see METHOD.md): spot held near $47,055 after
Monday's $48,702 push faded under $48,000, US spot ETFs bled a sixth
straight week, and the 9 Dec Deribit expiry max pain sits at $45,500.
Deterministic: the text is fixed in this file, so every run writes
identical bytes.
"""
from pathlib import Path

FORECAST = (
    "BTC slides to $45,600 by Wednesday 07:00 WIB: Monday's $48,702 "
    "push faded under $48,000 as US spot ETFs bled a sixth straight "
    "week (-$7.8bn, IBIT -$1.54bn last week), and pre-FOMC de-risking "
    "into a 95%-priced Dec 9 hike keeps sellers in control, with the "
    "9 Dec Deribit expiry max pain at $45,500 pulling price down. "
    "The call is dead on a 4-hour close above $48,200."
)


def main():
    # The competition gate accepts 1-400 characters of UTF-8 text that
    # is not only whitespace; refuse to write anything outside it so a
    # future edit of FORECAST cannot silently produce an invalid entry.
    if not 1 <= len(FORECAST) <= 400 or not FORECAST.strip():
        raise SystemExit(f"forecast outside the 1-400 character gate: {len(FORECAST)}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(FORECAST, encoding="utf-8")


if __name__ == "__main__":
    main()
