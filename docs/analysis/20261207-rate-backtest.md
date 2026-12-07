# Rate backtest: 07 Dec 2026

- Generated 2026-12-07 05:40 UTC by `council/rate_audit.py`. The season is replayed one game day at a time; every rate is built from earlier games only and scored against what the player then scored.
- **Next game:** 3870 player-games (5+ earlier games, 10+ minutes, from the third week). **Next week:** 1433 player-weeks (each Monday, the mean of that week's games). Players with no last season and no projection are left out, so every rate is scored on the same rows.
- Ranked by **RMSE**: plans add rates into weekly totals, and RMSE rewards the right mean.
- **MAE** and **RMSE** are in FP per game; **bias** is predicted minus actual (+ = too high). **Gain** is how much closer than the current rate, in absolute error per game; **t** above 2 is a real difference.
- ESPN's projection is read today and may have been revised in-season, so its row has seen the future; it is shown for reference only.

## Next week (the unit the plans decide on)

Best 12, then the reference rows:

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, external exits + short-game rule | 1433 | 6.94 | 8.91 | -0.78 | +0.403 | +5.67 |
| decay h=12 k=3, external exits | 1433 | 6.94 | 8.91 | -0.88 | +0.407 | +5.60 |
| decay h=8 k=3, external exits | 1433 | 6.94 | 8.91 | -0.80 | +0.406 | +5.67 |
| decay h=8 k=3, short-game rule only | 1433 | 6.95 | 8.92 | -0.83 | +0.398 | +5.67 |
| decay h=8 k=3, no outlier rule | 1433 | 6.95 | 8.93 | -0.87 | +0.394 | +5.58 |
| decay h=5 k=3, external exits | 1433 | 6.96 | 8.93 | -0.66 | +0.387 | +5.38 |
| decay h=20 k=6, external exits | 1433 | 6.97 | 8.93 | -0.64 | +0.377 | +4.14 |
| decay h=8 k=3 | 1433 | 6.98 | 8.94 | -0.60 | +0.366 | +5.55 |
| decay h=12 k=3 | 1433 | 6.98 | 8.94 | -0.68 | +0.365 | +5.44 |
| decay h=40 k=6 | 1433 | 6.99 | 8.95 | -0.53 | +0.357 | +4.08 |
| decay h=5 k=3 | 1433 | 6.99 | 8.95 | -0.49 | +0.352 | +5.29 |
| decay h=1e+09 k=6 | 1433 | 6.98 | 8.95 | -0.58 | +0.361 | +4.12 |
| nested 1/3/0/0/0 | 1433 | 7.05 | 9.03 | -0.81 | +0.297 | +4.15 |
| nested 2/4/2/1/1 | 1433 | 7.06 | 9.05 | -0.79 | +0.284 | +5.72 |
| nested 1/2/1/1/1 | 1433 | 7.11 | 9.11 | -0.79 | +0.237 | +6.56 |
| nested 1/4/2/1/0 | 1433 | 7.12 | 9.14 | -0.97 | +0.224 | +4.04 |
| nested 1/5/3/2/1 | 1433 | 7.17 | 9.20 | -0.98 | +0.176 | +4.29 |
| season (raw) | 1433 | 7.23 | 9.30 | -1.71 | +0.114 | +1.63 |
| nested season only | 1433 | 7.29 | 9.37 | -1.26 | +0.053 | +0.84 |
| season | 1433 | 7.29 | 9.37 | -1.26 | +0.053 | +0.84 |
| nested current, no outlier rule | 1433 | 7.30 | 9.39 | -1.20 | +0.041 | +1.38 |
| L30 | 1433 | 7.32 | 9.40 | -1.18 | +0.026 | +0.43 |
| nested current 1/2/3/4/5 | 1433 | 7.34 | 9.43 | -0.84 | +0.000 | +0.00 |
| L15 | 1433 | 7.61 | 9.79 | -0.88 | -0.269 | -5.12 |
| last season | 1433 | 8.10 | 10.30 | +0.54 | -0.759 | -4.59 |
| L7 | 1433 | 8.35 | 10.67 | -0.71 | -1.005 | -12.51 |

## Next game

Best 12, then the reference rows:

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, external exits + short-game rule | 3870 | 10.46 | 13.51 | -0.70 | +0.243 | +5.44 |
| decay h=8 k=3, short-game rule only | 3870 | 10.46 | 13.51 | -0.74 | +0.244 | +5.49 |
| decay h=8 k=3, external exits | 3870 | 10.46 | 13.51 | -0.71 | +0.242 | +5.38 |
| decay h=12 k=3, external exits | 3870 | 10.46 | 13.51 | -0.80 | +0.250 | +5.41 |
| decay h=8 k=3, no outlier rule | 3870 | 10.46 | 13.52 | -0.78 | +0.246 | +5.49 |
| decay h=5 k=3, external exits | 3870 | 10.49 | 13.52 | -0.58 | +0.219 | +4.92 |
| decay h=20 k=6, external exits | 3870 | 10.50 | 13.53 | -0.63 | +0.204 | +3.60 |
| decay h=8 k=3 | 3870 | 10.48 | 13.53 | -0.55 | +0.223 | +5.25 |
| decay h=12 k=3 | 3870 | 10.48 | 13.54 | -0.63 | +0.228 | +5.22 |
| decay h=5 k=3 | 3870 | 10.50 | 13.54 | -0.43 | +0.202 | +4.83 |
| decay h=20 k=6 | 3870 | 10.52 | 13.54 | -0.49 | +0.190 | +3.45 |
| decay h=40 k=6 | 3870 | 10.51 | 13.54 | -0.55 | +0.198 | +3.59 |
| nested 2/4/2/1/1 | 3870 | 10.51 | 13.58 | -0.70 | +0.198 | +5.87 |
| nested 1/3/0/0/0 | 3870 | 10.51 | 13.58 | -0.76 | +0.198 | +4.02 |
| nested 1/2/1/1/1 | 3870 | 10.54 | 13.62 | -0.68 | +0.168 | +6.99 |
| nested 1/4/2/1/0 | 3870 | 10.54 | 13.64 | -0.86 | +0.169 | +4.36 |
| nested 1/5/3/2/1 | 3870 | 10.56 | 13.67 | -0.85 | +0.147 | +5.14 |
| season (raw) | 3870 | 10.57 | 13.73 | -1.50 | +0.134 | +2.85 |
| nested season only | 3870 | 10.62 | 13.78 | -1.12 | +0.087 | +1.95 |
| season | 3870 | 10.62 | 13.78 | -1.12 | +0.087 | +1.95 |
| L30 | 3870 | 10.65 | 13.81 | -1.02 | +0.056 | +1.36 |
| nested current, no outlier rule | 3870 | 10.67 | 13.83 | -0.96 | +0.032 | +1.86 |
| nested current 1/2/3/4/5 | 3870 | 10.71 | 13.85 | -0.67 | +0.000 | +0.00 |
| L15 | 3870 | 10.90 | 14.10 | -0.68 | -0.198 | -5.66 |
| last season | 3870 | 11.35 | 14.44 | +0.33 | -0.647 | -6.07 |
| L7 | 3870 | 11.61 | 14.93 | -0.46 | -0.902 | -15.63 |
