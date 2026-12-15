# 128 Big Numbers Divisor Sum

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/Auuuaa/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/Auuuaa/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Reads N (1–128) then N integers X below 2^62, writes sigma(X) — the sum of
all positive divisors — one per line. Trial division by the primes below
1000 strips small factors with their exponents; a deterministic Miller-Rabin
test for numbers below 2^64 recognises prime leftovers; perfect squares
split by exact integer root; the rest split by Pollard's rho with Brent's
cycle search, gcds batched 128 steps at a time and a fresh polynomial
constant whenever a cycle closes without a factor. Sigma is the exact
product of (p^(e+1) − 1) / (p − 1) over the factorisation.

## Run

```sh
python3 -P -s main.py   # reads /input/<id>.in, writes /output/<id>.out
echo "3
12
999999937
1000000016000000063" | python3 -P -s main.py   # local stdin: 28, 999999938, 1000000018000000080
```
