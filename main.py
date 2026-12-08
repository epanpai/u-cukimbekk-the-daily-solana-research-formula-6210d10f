# The Daily Solana Research Formula — entry program (program/v1, text media).
#
# Writes one formula text to $MAKEFUN_OUTPUT_DIR/entry.txt (else /output/).
# The text is a practical AI workflow for automating daily Solana market
# research and alerting, written by the builder (see BUILD_LOG.md):
#   - ordered daily loop with a fixed run time,
#   - named data sources (Birdeye, Helius, SolanaFM, LunarCrush, Dune),
#     a named model (GPT-5-mini) and named tools (Telegram, PagerDuty,
#     Postgres),
#   - concrete decision thresholds (volume +50%, whale inflow >$250k,
#     sentiment z>2 with price +5%),
#   - alerting design: what, where, a single daily digest, 24h dedupe,
#     repeat muting,
#   - real-world handling: rate limit, retries with backoff, caching,
#     missing-data skip, fail loudly via PagerDuty.
# Deterministic: two runs write byte-identical output. Stdlib only,
# no network, no input files.
#
# Gate: /output/entry.txt must be UTF-8, 1-600 characters, not only
# whitespace. This text is 577 characters.

import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

ENTRY = (
    "06:00 UTC loop. 1) Ingest: Birdeye price/volume, Helius webhooks "
    "(whale transfers), SolanaFM stake data, LunarCrush sentiment, Dune "
    "dashboards. 2) Score with GPT-5-mini: 24h volume change, whale net "
    "flow, sentiment z-score. 3) Act: alert only if volume +50% AND whale "
    "inflow >$250k, or sentiment z>2 with price +5%. 4) Alert: Telegram "
    "#sol-research, single 18:00 UTC digest; dedupe token+signal 24h, mute "
    "repeats. 5) Ops: Helius 10 req/s, retry 3x exponential backoff, "
    "Birdeye cache 60s, missing feed skips token, PagerDuty page on 2 "
    "consecutive failures, log runs to Postgres."
)


def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 600, f"entry is {len(text)} chars, must be 1-600"
    assert text.strip(), "entry must not be only whitespace"
    out_dir = Path(OUTPUT_DIR)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
