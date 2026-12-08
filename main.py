#!/usr/bin/env python3
"""BTC Tomorrow forecast entry.

Writes one short forecast (price call + causal thesis + invalidation)
to /output/entry.txt. The final call was rebuilt from public market
data checked on 9 Dec 2026 (see METHOD.md): Tuesday's second push
stalled at $48,168 under Monday's $48,767 high, Monday's $214m
FBTC-led ETF inflow still could not hold $48,000 while IBIT bled
-$119.6m, and pre-FOMC de-risking pins price to the Dec 9 Deribit
max pain at $46,500 above Tuesday's $46,191 low.
Deterministic: the text is fixed in this file, so every run writes
identical bytes.
"""
from pathlib import Path

FORECAST = (
    "BTC drifts to $46,500 by Wednesday 07:00 WIB: Tuesday's second "
    "push stalled at $48,168 under Monday's $48,767 high, Monday's "
    "$214m FBTC-led inflow still could not hold $48,000 while IBIT "
    "bled -$119.6m, and pre-FOMC de-risking pins price to Dec 9 max "
    "pain at $46,500 above Tuesday's $46,191 low. Dead on a 4-hour "
    "close above $48,200."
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
