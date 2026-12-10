#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call.

Writes one sentence to /output/entry.txt: an exact BTC/USD closing
price for tomorrow (Dec 11, 2026) plus the single catalyst behind it.

Built 2026-12-10 ~09:10 WIB (02:10 UTC), when BTC traded around
$48,908 (CoinGecko $48,908 and Coinbase $48,908.15 at 02:06 UTC;
Kraken last $48,984, 24h range $46,800-$50,428, +2.55% 24h). Context:
on Dec 9 the Fed hiked 25bp to 4.00-4.25% (unanimous, second hike of
2026) and its dot plot signalled two more hikes in 2027; BTC spiked
to ~$50,990, slid to ~$49,400, then reclaimed $50,000 before easing
back. US spot BTC ETFs took in $214M on Dec 7 and $418M on Dec 8
(~$632M in two days, biggest daily inflow in over a month, snapping
a six-week ~$7.8B outflow streak). The next catalyst is the US
November CPI print due today, Dec 10, at 13:30 UTC (8:30 a.m. ET),
forecast -0.1% m/m; a soft print revives rate-cut bets, and
21Shares' Matt Mena framed a soft print as room for a rebound to
$52,000-$55,000, while a hot print threatens $48,000 support.
Realized price ~$51,570 is the next wall above.

Python standard library only. No network, no files read outside the
repo. The sentence is a fixed constant: the program is deterministic.
"""

import os

CALL = (
    "Tomorrow BTC closes at $52,000 as a soft November CPI print at "
    "13:30 UTC today revives rate-cut bets and ETF buyers chase the "
    "breakout above $50,990."
)


MAX_CHARS = 160  # competition gate: one sentence, 1-160 characters


def main() -> None:
    assert 1 <= len(CALL) <= MAX_CHARS, f"call is {len(CALL)} chars, gate is 1-{MAX_CHARS}"
    assert CALL.strip(), "call must not be blank"
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
