# Rate backtest: 07 Dec 2026

- Generated 2026-12-07 05:56 UTC by `council/rate_audit.py`. The season is replayed one game day at a time; every rate is built from earlier games only and scored against what the player then scored.
- **Next game:** 3870 player-games (5+ earlier games, 10+ minutes, from the third week). **Next week:** 1433 player-weeks (each Monday, the mean of that week's games of 10+ minutes), and 1551 counting every game played. Players with no last season and no projection are left out, so every rate is scored on the same rows.
- Ranked by **RMSE**: plans add rates into weekly totals, and RMSE rewards the right mean.
- **MAE** and **RMSE** are in FP per game; **bias** is predicted minus actual (+ = too high). **Gain** is how much closer than the current rate, in absolute error per game; **t** above 2 is a real difference.
- ESPN's projection is read today and may have been revised in-season, so its row has seen the future; it is shown for reference only.
- **v2** is `decay h=8 k=3, exits: cut short, league trim`: the exit rule and the trim are chosen on the every-game table, since the 10-minute filter hides the very games the rule leaves out.

## Next week (the unit the plans decide on)

Best 12, then the reference rows:

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: before Q4, any cause | 1433 | 6.96 | 8.88 | -0.19 | +0.380 | +4.77 |
| decay h=12 k=3, exits: cut short | 1433 | 6.95 | 8.90 | -0.72 | +0.398 | +5.30 |
| decay h=8 k=3, exits: cut short + short-game rule | 1433 | 6.95 | 8.90 | -0.63 | +0.393 | +5.32 |
| decay h=8 k=3, exits: cut short | 1433 | 6.95 | 8.90 | -0.64 | +0.395 | +5.33 |
| decay h=8 k=3, exits: cut short, fouled out only | 1433 | 6.95 | 8.90 | -0.65 | +0.392 | +5.29 |
| decay h=8 k=3, exits: confirmed | 1433 | 6.94 | 8.91 | -0.80 | +0.406 | +5.67 |
| decay h=8 k=3, exits: cut short + blowouts | 1433 | 6.96 | 8.91 | -0.60 | +0.381 | +5.11 |
| decay h=8 k=3, exits: confirmed, league trim | 1433 | 6.94 | 8.92 | -1.00 | +0.401 | +5.54 |
| decay h=8 k=3, short-game rule only | 1433 | 6.95 | 8.92 | -0.83 | +0.398 | +5.67 |
| decay h=8 k=3, exits: short, any cause | 1433 | 6.99 | 8.92 | -0.36 | +0.353 | +4.46 |
| decay h=5 k=3, exits: cut short | 1433 | 6.97 | 8.92 | -0.52 | +0.375 | +5.03 |
| decay h=8 k=3, no outlier rule | 1433 | 6.95 | 8.93 | -0.87 | +0.394 | +5.58 |
| decay h=8 k=3, exits: cut short, league trim | 1433 | 6.97 | 8.93 | -1.21 | +0.379 | +4.94 |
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

## Next week, every game counted (the matchup's own total)

Every game a player played counts, injury exits included: what a matchup adds up. The exit rule (`council/exits.py`) and its variants, with and without the league exit trim, then the reference rows:

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, short-game rule only | 1551 | 6.86 | 8.71 | +0.37 | +0.224 | +3.29 |
| decay h=8 k=3, exits: confirmed, league trim | 1551 | 6.87 | 8.71 | +0.22 | +0.218 | +3.11 |
| decay h=8 k=3, no outlier rule | 1551 | 6.86 | 8.71 | +0.33 | +0.222 | +3.24 |
| decay h=8 k=3, exits: confirmed | 1551 | 6.87 | 8.72 | +0.41 | +0.212 | +3.04 |
| decay h=8 k=3, exits: cut short, league trim | 1551 | 6.89 | 8.73 | +0.02 | +0.194 | +2.62 |
| decay h=8 k=3, exits: cut short, fouled out only, league trim | 1551 | 6.89 | 8.74 | +0.03 | +0.191 | +2.58 |
| decay h=8 k=3, exits: before Q4, any cause, league trim | 1551 | 6.92 | 8.74 | -0.12 | +0.166 | +2.07 |
| decay h=8 k=3, exits: cut short + blowouts, league trim | 1551 | 6.90 | 8.74 | +0.01 | +0.181 | +2.42 |
| decay h=8 k=3, exits: cut short | 1551 | 6.90 | 8.75 | +0.56 | +0.178 | +2.46 |
| decay h=8 k=3, exits: cut short, fouled out only | 1551 | 6.91 | 8.75 | +0.55 | +0.175 | +2.42 |
| decay h=8 k=3, exits: cut short + blowouts | 1551 | 6.92 | 8.76 | +0.60 | +0.163 | +2.24 |
| decay h=8 k=3, exits: before Q4, any cause | 1551 | 6.96 | 8.78 | +1.01 | +0.120 | +1.55 |
| decay h=8 k=3, exits: short, any cause | 1551 | 7.03 | 8.88 | +0.87 | +0.052 | +0.66 |
| decay h=8 k=3, exits: short, any cause, league trim | 1551 | 7.04 | 8.90 | -0.62 | +0.039 | +0.45 |
| nested current 1/2/3/4/5 | 1551 | 7.08 | 9.04 | +0.23 | +0.000 | +0.00 |

## Next game

Best 12, then the reference rows:

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: before Q4, any cause | 3870 | 10.50 | 13.49 | -0.13 | +0.207 | +4.21 |
| decay h=8 k=3, exits: cut short + short-game rule | 3870 | 10.48 | 13.50 | -0.57 | +0.231 | +5.03 |
| decay h=12 k=3, exits: cut short | 3870 | 10.47 | 13.50 | -0.66 | +0.239 | +5.06 |
| decay h=8 k=3, exits: cut short | 3870 | 10.48 | 13.50 | -0.58 | +0.230 | +5.00 |
| decay h=8 k=3, exits: cut short, fouled out only | 3870 | 10.47 | 13.50 | -0.59 | +0.233 | +5.05 |
| decay h=8 k=3, exits: cut short + blowouts | 3870 | 10.48 | 13.51 | -0.54 | +0.223 | +4.82 |
| decay h=8 k=3, short-game rule only | 3870 | 10.46 | 13.51 | -0.74 | +0.244 | +5.49 |
| decay h=8 k=3, exits: confirmed | 3870 | 10.46 | 13.51 | -0.71 | +0.242 | +5.38 |
| decay h=8 k=3, exits: short, any cause | 3870 | 10.50 | 13.51 | -0.33 | +0.203 | +4.21 |
| decay h=8 k=3, exits: confirmed, league trim | 3870 | 10.46 | 13.52 | -0.91 | +0.250 | +5.49 |
| decay h=5 k=3, exits: cut short | 3870 | 10.50 | 13.52 | -0.45 | +0.206 | +4.52 |
| decay h=8 k=3, no outlier rule | 3870 | 10.46 | 13.52 | -0.78 | +0.246 | +5.49 |
| decay h=8 k=3, exits: cut short, league trim | 3870 | 10.46 | 13.52 | -1.15 | +0.250 | +5.23 |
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
