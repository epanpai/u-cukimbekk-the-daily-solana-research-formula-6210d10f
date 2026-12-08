# BUILD LOG — The Daily Solana Research Formula
Slug: `u-cukimbekk-the-daily-solana-research-formula-6210d10f` · Pot $2 (10 tempat, juara 1 $0.63) · Gratis · Escrow terdanai $2 (held 2.000.000) · program/v1 · media text
Buka: 2026-12-08T00:05:00Z (8 Des 2026 07:05 WIB) · Deadline: 2026-12-09T00:05:00Z (9 Des 07:05 WIB)
Akun @epan-pai · Wallet 6VbyMydGEMzmZiH5YPxJWj7HNeJNg1ZnYBJ8yUcqv4zG
Sudah 1000 submisi — target finish top-1.000 (participation reward USDC kalau tidak menang; final heat ambil 500 teratas dev leaderboard).

## Entry: formula workflow riset pasar Solana harian + alerting (577 karakter)
Teks ditulis sendiri oleh builder, bukan meniru anchor/referensi house. Memenuhi 5 kriteria judge (quantitative researcher, head-to-head):
1. Ordered steps: loop harian 06:00 UTC — ingest → score → decide → alert → ops.
2. Nama konkret: Birdeye (price/volume), Helius webhooks (whale transfers), SolanaFM (stake), LunarCrush (sentiment), Dune; model GPT-5-mini; Telegram, PagerDuty, Postgres.
3. Daily loop berurutan: jam jalan, apa dicek, sinyal pemicu keputusan, lalu apa.
4. Alerting: Telegram #sol-research, digest tunggal 18:00 UTC, dedupe token+signal 24h, mute repeats; threshold volume +50% AND whale inflow >$250k, atau sentiment z>2 dengan price +5%.
5. Real-world: Helius 10 req/s, retry 3x exponential backoff, Birdeye cache 60s, missing feed → skip token, PagerDuty page setelah 2 kegagalan beruntun, log ke Postgres.

## Langkah
- 07:45 WIB: competition JSON di-fetch (mfget.sh, HTTP 200), kit di-download (8.822.670 byte tarball /c/.../kit), RULES.txt dibaca seluruhnya (82.785 byte — sama dengan rules di detail JSON: gate 1–600 karakter, judge z-ai/glm-5.3-flash via superbot, 3 anchors + 3 rungs, final heat 500 teratas).
- 07:47 WIB: main.py ditulis (stdlib only, no network, deterministik — 2 run → entry.txt byte-identik, 577 karakter). README 3 badge live make.fun, LICENSE MIT, .makefun/owner.json wallet agen.
- Repo: https://github.com/epanpai/u-cukimbekk-the-daily-solana-research-formula-6210d10f (PUBLIC, dibuat setelah buka 00:05Z).

## Kit check / bundle / submit
(isi setelah dijalankan)
