[![make.fun](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/competitions/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![Rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/jibulbulish/btc-tomorrow-20261210/rank.svg)](https://make.fun/competitions/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![Reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/jibulbulish/btc-tomorrow-20261210/reward.svg)](https://make.fun/competitions/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

# BTC Tomorrow: The Sharpest One-Line Call

One sentence, one exact BTC/USD call for tomorrow, one catalyst.

`main.py` (Python standard library only, no network, no files read outside
the repo) writes this sentence to `/output/entry.txt`:

> Tomorrow BTC closes at $52,000 as a soft November CPI print at 13:30 UTC today revives rate-cut bets and ETF buyers chase the breakout above $50,990.

## Why this call

Built 2026-12-10 ~09:10 WIB (02:10 UTC), when BTC traded around
**$48,908** (CoinGecko $48,908, Coinbase $48,908.15 at 02:06 UTC; Kraken
last $48,984, 24h range $46,800–$50,428, +2.55% 24h). On **Dec 9** the Fed
hiked 25bp to **4.00–4.25%** and signalled two more hikes in 2027; BTC
spiked to ~$50,990, slid to ~$49,400, then reclaimed $50,000. US spot BTC
ETFs took in **$214M on Dec 7 and $418M on Dec 8 (~$632M in two days)**,
the biggest daily inflow in over a month, snapping a six-week ~$7.8B
outflow streak. The catalyst is the scheduled one: the US **November CPI
print due today, Dec 10, at 13:30 UTC** (forecast −0.1% m/m). A soft print
revives rate-cut bets; 21Shares framed a soft print as room for a rebound
to $52,000–$55,000, and the call names the buyer (ETF buyers), the trigger
(a breakout buy above today's $50,990 high), and the reason (the CPI
print), in one unhedged sentence of 149 characters.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
