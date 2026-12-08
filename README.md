# BTC Tomorrow: Sharpest Price Call Wins

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/inahdarsinah667-ux/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94-repo/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

A small deterministic Python program (`main.py`, python3.13, no network)
that writes tomorrow's BTC call to `/output/entry.txt`.

## The call

> Tomorrow BTC pushes higher toward $50,000 as the fading quantum-panic
> selloff forces shorts to cover ahead of Wednesday's Fed decision,
> extending the oversold bounce off $40,800. The call is dead on a daily
> close below $45,600.

Direction: long, toward $50,000. Single catalyst: short covering as the
quantum-panic selloff fades into Wednesday's Fed decision. Invalidation:
a daily close below $45,600.

## Market context (8 Dec 2026, ~07:10 WIB)

BTC trades near $47,700 after bouncing ~19% off a Saturday low near
$40,800. The selloff was driven by a quantum-cryptography scare (NSA
post-quantum warning on 2 Dec, >$4.5B liquidations, worst week since
June 2022, -23%); Anthropic and OpenAI then issued a joint statement on
Saturday saying the encryption findings pose no immediate threat, which
sparked the oversold rebound (14-day RSI fell well below 20). The US Fed
FOMC decision is Wednesday (a 25bp hike expected per FedWatch) and CPI
prints Thursday.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

The output is validated before it is written: UTF-8 text, 1-400
characters, exactly one or two sentences, naming BTC, the $50,000 target
and the $45,600 invalidation level.
