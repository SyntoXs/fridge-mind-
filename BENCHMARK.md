# Performance Comparison

Date: 2026-12-03
Machine: macOS-26.6.2-arm64-arm-64bit | Python 3.12.10
Median of 7 runs with time.perf_counter(), synthetic data (seed 303, 60 possible ingredients, 3-10 per recipe).
These numbers describe the recipe algorithm only, not the whole application.

## 1. Missing-ingredient search: loop vs set

| Recipes | Inventory items | Loop (ms) | Set (ms) | Faster |
|--------:|----------------:|----------:|---------:|:-------|
| 20 | 10 | 0.021 | 0.009 | set |
| 200 | 10 | 0.256 | 0.098 | set |
| 2000 | 10 | 2.629 | 1.085 | set |
| 20000 | 10 | 27.374 | 11.506 | set |
| 20 | 40 | 0.047 | 0.017 | set |
| 200 | 40 | 0.614 | 0.183 | set |
| 2000 | 40 | 5.931 | 1.848 | set |
| 20000 | 40 | 60.327 | 19.549 | set |

## 2. recommend_recipes: old vs current algorithm

Old = availability set rebuilt per recipe and missing list computed twice. Current = one set, one computation per recipe. Both return identical results.

| Recipes | Inventory items | Old (ms) | Current (ms) | Faster |
|--------:|----------------:|----------:|---------:|:-------|
| 20 | 10 | 0.047 | 0.032 | current |
| 200 | 10 | 0.389 | 0.215 | current |
| 2000 | 10 | 4.468 | 2.616 | current |
| 20000 | 10 | 50.049 | 38.573 | current |
| 20 | 40 | 0.111 | 0.081 | current |
| 200 | 40 | 0.720 | 0.402 | current |
| 2000 | 40 | 7.715 | 4.240 | current |
| 20000 | 40 | 99.956 | 58.336 | current |
