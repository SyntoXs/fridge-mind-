# Performance Comparison

Date: 2026-11-28
Machine: Linux-6.18.44-fc-v880-x86_64-with-glibc2.39 | Python 3.12.3
Median of 7 runs with time.perf_counter(), synthetic data (seed 303, 60 possible ingredients, 3-10 per recipe).
These numbers describe the recipe algorithm only, not the whole application.

## 1. Missing-ingredient search: loop vs set

| Recipes | Inventory items | Loop (ms) | Set (ms) | Faster |
|--------:|----------------:|----------:|---------:|:-------|
| 20 | 10 | 0.022 | 0.009 | set |
| 200 | 10 | 0.259 | 0.100 | set |
| 2000 | 10 | 2.741 | 1.138 | set |
| 20000 | 10 | 28.846 | 12.742 | set |
| 20 | 40 | 0.043 | 0.017 | set |
| 200 | 40 | 0.576 | 0.176 | set |
| 2000 | 40 | 5.909 | 1.863 | set |
| 20000 | 40 | 63.750 | 20.824 | set |

## 2. recommend_recipes: old vs current algorithm

Old = availability set rebuilt per recipe and missing list computed twice. Current = one set, one computation per recipe. Both return identical results.

| Recipes | Inventory items | Old (ms) | Current (ms) | Faster |
|--------:|----------------:|----------:|---------:|:-------|
| 20 | 10 | 0.051 | 0.033 | current |
| 200 | 10 | 0.419 | 0.222 | current |
| 2000 | 10 | 4.932 | 2.800 | current |
| 20000 | 10 | 57.274 | 43.751 | current |
| 20 | 40 | 0.117 | 0.083 | current |
| 200 | 40 | 0.801 | 0.423 | current |
| 2000 | 40 | 8.605 | 4.601 | current |
| 20000 | 40 | 127.626 | 92.154 | current |
