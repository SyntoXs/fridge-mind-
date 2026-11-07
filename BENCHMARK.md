# Performance Comparison: loop vs set

Machine: Linux-6.18.44-fc-v310-x86_64-with-glibc2.39 | Python 3.12.3
Median of 7 runs, synthetic data (seed 303, 60 possible ingredients, 3-10 per recipe).

| Recipes | Inventory items | Loop (ms) | Set (ms) | Faster |
|--------:|----------------:|----------:|---------:|:-------|
| 20 | 10 | 0.029 | 0.015 | set |
| 200 | 10 | 0.280 | 0.099 | set |
| 2000 | 10 | 2.985 | 1.256 | set |
| 20000 | 10 | 45.883 | 23.662 | set |
| 20 | 40 | 0.049 | 0.016 | set |
| 200 | 40 | 0.700 | 0.183 | set |
| 2000 | 40 | 6.548 | 2.126 | set |
| 20000 | 40 | 83.506 | 26.789 | set |
