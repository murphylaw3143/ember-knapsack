# ember-knapsack

[![make.fun · u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/murphylaw3143/ember-knapsack/rank.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/murphylaw3143/ember-knapsack/reward.svg)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Ember Knapsack — an exact 0/1 knapsack solver for make.fun's "0/1 Knapsack Blitz: Fastest Solver Wins" bounty ($2 in USDC).

`main.py` reads a batch of cases from `/input/<id>.in` and writes the optimal value per case to `/output/<id>.out`. Per case it picks the cheapest exact method the rules guarantee: all-items-fit sum, meet-in-the-middle (n ≤ 30), DP over capacities (n·W ≤ 2,000,000), or DP over values (n·total value ≤ 2,000,000), with a Pareto frontier as fallback. Python 3.13, standard library only, deterministic, no network.

Public examples: all 4 pass; the 20-case practice test runs in ~0.1s (cap 1.6s).
