# Exact Knapsack Blitz

[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![Rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/avisii1680769-cell/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![Reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/avisii1680769-cell/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack for the make.fun file harness. Python 3.13, standard library only; no installation or network needed.

Run `python3 main.py` on Linux with one `/input/<id>.in` file and an existing writable `/output` directory. Answers are written to `/output/<id>.out`, one integer per input case. Stdin is unused and stdout carries no answers.

The input starts with T; each case contains N W followed by N weight/value pairs. The solver drops overweight and zero-value items, returns the value sum when all remaining items fit, and otherwise estimates work to choose capacity DP, minimum-weight value DP, or meet-in-the-middle. Both DPs use flat integer lists and descending updates so each item is used at most once. Meet-in-the-middle prunes dominated subsets and searches the remaining frontier by weight.

The supported bounds are n*W <= 2,000,000, n*total_value <= 2,000,000, n <= 30, or all usable items fitting. At least one must hold per case. The program reads each input file completely and splits it once; its only import is sys.

Validation: `python3 tests/verify.py` from this repository, with the supplied sibling kit present and empty writable `/input` and `/output` directories. This checks all four public examples, seeded differential tests against independent references, and the specified large workloads. `--public` runs only the examples. Timings include interpreter startup; local Python 3.12 measurements are not server CPU scores.

MIT licensed; see LICENSE.
