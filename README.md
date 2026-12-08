# 0/1 Knapsack Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.svg)](https://make.fun/c/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![rank](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Andikaraeng008/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/rank.svg)](https://make.fun/c/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![reward](https://make.fun/badge/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/Andikaraeng008/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313/reward.svg)](https://make.fun/c/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Adaptive hybrid exact solver (Python 3.13, standard library only): per case it
picks the cheapest exact method for the instance shape — all-fit sum,
capacity DP (with per-weight top-k pruning), value DP, meet-in-the-middle
with Pareto pruning, or a Pareto-frontier fallback. Reads the batch from
`/input/<id>.in` and writes answers to `/output/<id>.out`.
