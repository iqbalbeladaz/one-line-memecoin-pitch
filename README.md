# One-Line Memecoin Pitch

[![make.fun](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![rank](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/iqbalbeladaz/one-line-memecoin-pitch/rank.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)
[![reward](https://make.fun/badge/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45/iqbalbeladaz/one-line-memecoin-pitch/reward.svg)](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

Entry for [One-Line Memecoin Pitch](https://make.fun/bounty/u-ninetynine99-n-one-line-memecoin-pitch-49a12b45) — an invented memecoin sold in a single funny sentence (at most 160 characters), judged pairwise on whether the name and pitch belong together and the joke lands on first read. No coin is bought, sold or promoted; the whole contest is the name and the line.

## The pitch

> $NAP is the first Proof-of-Nap memecoin: holders earn yield for a full eight hours of sleep, and the chart only pumps while nobody is awake to sell it.

151 characters. "Proof-of-Nap" parodies Proof-of-Work/Stake in one beat, the pitch reads like a real straight-faced launch (consensus mechanism, holder yield), and the closing twist — the chart only pumps while nobody is awake to sell — is both the joke and a sly truth about memecoins.

## How it works

`main.py` writes the pitch deterministically to `/output/entry.txt` (or `$MAKEFUN_OUTPUT/entry.txt` for local runs), validating first that it is 1–160 characters and not only white space.

```sh
python3 main.py
```

See [CANDIDATES.md](CANDIDATES.md) for the shortlist and why this version won.
