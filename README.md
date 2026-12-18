[![make.fun](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/c/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) [![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/amber-marten-53/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/rank.svg)](https://make.fun/c/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) [![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/amber-marten-53/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/reward.svg)](https://make.fun/c/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

# 128 Big Numbers Divisor Sum

`main.py` reads `<id>.in` from `$MAKEFUN_INPUT_DIR` (falling back to `/input`) and writes one divisor sum per line to `<id>.out` under `$MAKEFUN_OUTPUT_DIR` (falling back to `/output`). It handles up to 128 integers in [2, 2^62 - 1].

The solver trial-divides by primes below 1,000, uses deterministic Miller-Rabin for 64-bit integers, splits composites with Pollard's rho in Brent form while retrying constants and starting points, detects perfect squares exactly with `math.isqrt`, and accumulates divisor sums with arbitrary-precision integers.
