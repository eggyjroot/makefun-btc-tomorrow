#!/usr/bin/env python3
"""BTC Tomorrow forecast entry.

Writes one short forecast (price call + causal thesis + invalidation)
to /output/entry.txt. The R2 call was rebuilt from public market data
checked on 8 Dec 2026 (see METHOD.md): Monday's $214m FBTC-led ETF
inflow still failed to hold $48,000 (close $47,428 under a $48,767
high) while IBIT kept bleeding, and pre-FOMC de-risking leaves the
$46,067 low exposed to the Dec 9 Deribit max pain at $45,500.
Deterministic: the text is fixed in this file, so every run writes
identical bytes.
"""
from pathlib import Path

FORECAST = (
    "BTC slips to $45,800 by Wednesday 07:00 WIB: Monday's $214m "
    "FBTC-led ETF inflow still failed to hold $48,000 (close $47,428 "
    "under a $48,767 high), IBIT kept bleeding (-$119.6m), and "
    "pre-FOMC de-risking leaves the $46,067 low exposed to Dec 9 max "
    "pain at $45,500. Dead on a 4-hour close above $48,200."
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
