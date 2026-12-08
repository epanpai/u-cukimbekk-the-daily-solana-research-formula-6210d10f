# The Daily Solana Research Formula

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/epanpai/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/epanpai/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula for automating daily Solana market research and alerting, for the [make.fun bounty](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f): **The Daily Solana Research Formula** ($2, 10 paid places).

`main.py` (Python 3.13, standard library only, no network, deterministic) writes one formula text (577 characters) to `$MAKEFUN_OUTPUT_DIR/entry.txt` (else `/output/entry.txt`).

## The formula

> 06:00 UTC loop. 1) Ingest: Birdeye price/volume, Helius webhooks (whale transfers), SolanaFM stake data, LunarCrush sentiment, Dune dashboards. 2) Score with GPT-5-mini: 24h volume change, whale net flow, sentiment z-score. 3) Act: alert only if volume +50% AND whale inflow >$250k, or sentiment z>2 with price +5%. 4) Alert: Telegram #sol-research, single 18:00 UTC digest; dedupe token+signal 24h, mute repeats. 5) Ops: Helius 10 req/s, retry 3x exponential backoff, Birdeye cache 60s, missing feed skips token, PagerDuty page on 2 consecutive failures, log runs to Postgres.

## Why this shape

- **Ordered daily loop** — a fixed 06:00 UTC run, ingest → score → decide → alert → operate, so a desk can run it every day without rework.
- **Named sources, model and tools** — Birdeye, Helius, SolanaFM, LunarCrush, Dune; GPT-5-mini scoring; Telegram, PagerDuty and Postgres — buildable without guesswork.
- **Real thresholds** — volume +50%, whale inflow >$250k, sentiment z>2 with price +5% separate signal from noise.
- **Alerting that stays quiet** — one daily digest, 24-hour dedupe per token+signal, repeats muted.
- **Survives the real world** — rate limits, exponential-backoff retries, caching, missing-feed skips, and loud failure (PagerDuty after 2 consecutive failures).

## Run it

```sh
python3 main.py            # writes entry.txt to /output (or $MAKEFUN_OUTPUT_DIR)
```

## License

MIT — see [LICENSE](LICENSE).
