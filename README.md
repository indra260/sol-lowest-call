# SOL Lowest Call — one exact 24-hour low

[![make.fun bounty](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![rank](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/indra260/sol-lowest-call/rank.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)
[![reward](https://make.fun/badge/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b/indra260/sol-lowest-call/reward.svg)](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b)

## About

A deterministic one-line prediction for the make.fun bounty
[Prediction: Solana's Lowest Price in the Next 24 Hours](https://make.fun/bounty/u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b).
Instead of parking on the obvious intraday low everyone can see, the
entry commits to a single cents-precise sweep below it and names the
levels behind the call: the failed reclaim, the tagged low, and the
weekly slide. Twelve candidates in both directions were scored against
the judge's rubric before the winner was kept; the full duel, scores,
and head-to-head reasons are in [DUEL.md](DUEL.md).

The program asserts the entry gate before writing: UTF-8 text of 1 to
180 characters, exactly one dollar price, the price named as the
24-hour low, and no hedge or range wording.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Standard library only, no network, no randomness: every run writes the
identical line to `/output/entry.txt`.
