# Rate backtest: 07 Dec 2026

- Generated 2026-12-07 23:02 UTC by `council/rate_audit.py`. The season is replayed one game day at a time; every rate is built from earlier games only and scored against what the player then scored.
- **Next game:** 3870 player-games (5+ earlier games, 10+ minutes, from the third week). **Next week:** 1433 player-weeks (each Monday, the mean of that week's games of 10+ minutes), and 1551 counting every game played. Players with no last season and no projection are left out, so every rate is scored on the same rows.
- Ranked by **RMSE**: plans add rates into weekly totals, and RMSE rewards the right mean.
- **MAE** and **RMSE** are in FP per game; **bias** is predicted minus actual (+ = too high). **Gain** is how much closer than v1 (the rate until 7 Dec), in absolute error per game; **t** above 2 is a real difference.
- ESPN's projection is read today and may have been revised in-season, so its row has seen the future; it is shown for reference only.
- **v2** is `decay h=8 k=3, exits: cut short, league trim, last season only with 5+ GP`: the exit rule and the trim are chosen on the every-game table, since the 10-minute filter hides the very games the rule leaves out.

## Next week (the unit the plans decide on)

Best 12, then the reference rows:

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: before Q4, any cause | 1433 | 6.96 | 8.88 | -0.18 | +0.376 | +4.72 |
| decay h=8 k=3, exits: cut short, league trim, 10+ GP else projection, else at most its games | 1433 | 6.93 | 8.89 | -1.17 | +0.407 | +5.39 |
| decay h=8 k=3, exits: cut short, league trim, last season only with 10+ GP | 1433 | 6.93 | 8.89 | -1.17 | +0.407 | +5.39 |
| decay h=8 k=3, exits: cut short, league trim, 5+ GP else projection, else at most its games | 1433 | 6.93 | 8.89 | -1.17 | +0.409 | +5.42 |
| decay h=8 k=3, exits: cut short, league trim, last season only with 5+ GP | 1433 | 6.93 | 8.89 | -1.17 | +0.409 | +5.42 |
| decay h=12 k=3, exits: cut short | 1433 | 6.94 | 8.89 | -0.72 | +0.395 | +5.27 |
| decay h=8 k=3, exits: cut short + short-game rule | 1433 | 6.95 | 8.90 | -0.63 | +0.391 | +5.30 |
| decay h=8 k=3, exits: cut short | 1433 | 6.94 | 8.90 | -0.64 | +0.393 | +5.30 |
| decay h=8 k=3, exits: cut short, fouled out only | 1433 | 6.95 | 8.90 | -0.65 | +0.390 | +5.27 |
| decay h=8 k=3, exits: cut short, league trim, last season only with 20+ GP | 1433 | 6.95 | 8.90 | -1.16 | +0.392 | +5.22 |
| decay h=8 k=3, exits: confirmed | 1433 | 6.93 | 8.90 | -0.79 | +0.404 | +5.64 |
| decay h=8 k=3, exits: cut short, league trim, prior worth at most its games | 1433 | 6.94 | 8.91 | -1.19 | +0.393 | +5.19 |
| nested 1/3/0/0/0 | 1433 | 7.05 | 9.03 | -0.81 | +0.290 | +4.06 |
| nested 2/4/2/1/1 | 1433 | 7.06 | 9.04 | -0.79 | +0.283 | +5.69 |
| nested 1/2/1/1/1 | 1433 | 7.10 | 9.10 | -0.79 | +0.237 | +6.56 |
| nested 1/4/2/1/0 | 1433 | 7.12 | 9.14 | -0.97 | +0.222 | +4.02 |
| nested 1/5/3/2/1 | 1433 | 7.16 | 9.20 | -0.98 | +0.176 | +4.28 |
| season (raw) | 1433 | 7.23 | 9.29 | -1.70 | +0.113 | +1.61 |
| nested season only | 1433 | 7.29 | 9.36 | -1.26 | +0.052 | +0.81 |
| season | 1433 | 7.29 | 9.36 | -1.26 | +0.052 | +0.81 |
| nested current, no outlier rule | 1433 | 7.30 | 9.38 | -1.19 | +0.041 | +1.38 |
| L30 | 1433 | 7.31 | 9.40 | -1.18 | +0.025 | +0.42 |
| nested current 1/2/3/4/5 | 1433 | 7.34 | 9.42 | -0.84 | +0.000 | +0.00 |
| L15 | 1433 | 7.61 | 9.78 | -0.87 | -0.269 | -5.11 |
| last season | 1433 | 8.11 | 10.31 | +0.54 | -0.775 | -4.69 |
| L7 | 1433 | 8.34 | 10.66 | -0.71 | -1.004 | -12.50 |

## Next week, every game counted (the matchup's own total)

Every game a player played counts, injury exits included: what a matchup adds up. The exit rule (`council/exits.py`) and its variants, with and without the league exit trim, then the reference rows:

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, last season only with 5+ GP | 1551 | 6.85 | 8.70 | +0.06 | +0.222 | +3.03 |
| decay h=8 k=3, short-game rule only | 1551 | 6.85 | 8.70 | +0.37 | +0.222 | +3.27 |
| decay h=8 k=3, exits: confirmed, league trim | 1551 | 6.86 | 8.71 | +0.22 | +0.216 | +3.08 |
| decay h=8 k=3, no outlier rule | 1551 | 6.85 | 8.71 | +0.33 | +0.220 | +3.22 |
| decay h=8 k=3, exits: confirmed | 1551 | 6.86 | 8.71 | +0.41 | +0.209 | +3.01 |
| decay h=8 k=3, exits: cut short, league trim | 1551 | 6.88 | 8.73 | +0.02 | +0.192 | +2.59 |
| decay h=8 k=3, exits: cut short, fouled out only, league trim | 1551 | 6.89 | 8.73 | +0.03 | +0.189 | +2.55 |
| decay h=8 k=3, exits: before Q4, any cause, league trim | 1551 | 6.91 | 8.74 | -0.11 | +0.163 | +2.04 |
| decay h=8 k=3, exits: cut short + blowouts, league trim | 1551 | 6.90 | 8.74 | +0.01 | +0.177 | +2.38 |
| decay h=8 k=3, exits: cut short | 1551 | 6.90 | 8.74 | +0.56 | +0.176 | +2.43 |
| decay h=8 k=3, exits: cut short, fouled out only | 1551 | 6.90 | 8.74 | +0.55 | +0.173 | +2.39 |
| decay h=8 k=3, exits: cut short + blowouts | 1551 | 6.91 | 8.76 | +0.60 | +0.160 | +2.20 |
| decay h=8 k=3, exits: before Q4, any cause | 1551 | 6.96 | 8.78 | +1.01 | +0.116 | +1.50 |
| decay h=8 k=3, exits: short, any cause | 1551 | 7.03 | 8.88 | +0.88 | +0.049 | +0.62 |
| decay h=8 k=3, exits: short, any cause, league trim | 1551 | 7.04 | 8.89 | -0.62 | +0.036 | +0.42 |
| nested current 1/2/3/4/5 | 1551 | 7.07 | 9.03 | +0.23 | +0.000 | +0.00 |

## Next game

Best 12, then the reference rows:

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: before Q4, any cause | 3870 | 10.50 | 13.49 | -0.13 | +0.205 | +4.17 |
| decay h=8 k=3, exits: cut short + short-game rule | 3870 | 10.48 | 13.50 | -0.57 | +0.229 | +4.99 |
| decay h=12 k=3, exits: cut short | 3870 | 10.47 | 13.50 | -0.65 | +0.237 | +5.03 |
| decay h=8 k=3, exits: cut short | 3870 | 10.48 | 13.50 | -0.57 | +0.229 | +4.96 |
| decay h=8 k=3, exits: cut short, fouled out only | 3870 | 10.47 | 13.50 | -0.58 | +0.231 | +5.02 |
| decay h=8 k=3, exits: cut short, league trim, 5+ GP else projection, else at most its games | 3870 | 10.44 | 13.51 | -1.11 | +0.262 | +5.55 |
| decay h=8 k=3, exits: cut short, league trim, last season only with 5+ GP | 3870 | 10.44 | 13.51 | -1.11 | +0.262 | +5.55 |
| decay h=8 k=3, exits: cut short, league trim, 10+ GP else projection, else at most its games | 3870 | 10.44 | 13.51 | -1.11 | +0.263 | +5.57 |
| decay h=8 k=3, exits: cut short, league trim, last season only with 10+ GP | 3870 | 10.44 | 13.51 | -1.11 | +0.263 | +5.57 |
| decay h=8 k=3, exits: cut short + blowouts | 3870 | 10.48 | 13.51 | -0.53 | +0.221 | +4.78 |
| decay h=8 k=3, short-game rule only | 3870 | 10.46 | 13.51 | -0.74 | +0.243 | +5.46 |
| decay h=8 k=3, exits: confirmed | 3870 | 10.46 | 13.51 | -0.71 | +0.241 | +5.34 |
| nested 2/4/2/1/1 | 3870 | 10.51 | 13.58 | -0.70 | +0.197 | +5.84 |
| nested 1/3/0/0/0 | 3870 | 10.51 | 13.58 | -0.76 | +0.196 | +3.98 |
| nested 1/2/1/1/1 | 3870 | 10.54 | 13.62 | -0.68 | +0.168 | +6.98 |
| nested 1/4/2/1/0 | 3870 | 10.54 | 13.64 | -0.86 | +0.168 | +4.35 |
| nested 1/5/3/2/1 | 3870 | 10.56 | 13.67 | -0.84 | +0.147 | +5.16 |
| season (raw) | 3870 | 10.57 | 13.73 | -1.49 | +0.135 | +2.86 |
| nested season only | 3870 | 10.62 | 13.78 | -1.12 | +0.087 | +1.96 |
| season | 3870 | 10.62 | 13.78 | -1.12 | +0.087 | +1.96 |
| L30 | 3870 | 10.65 | 13.80 | -1.02 | +0.056 | +1.36 |
| nested current, no outlier rule | 3870 | 10.67 | 13.83 | -0.96 | +0.032 | +1.86 |
| nested current 1/2/3/4/5 | 3870 | 10.71 | 13.85 | -0.67 | +0.000 | +0.00 |
| L15 | 3870 | 10.90 | 14.10 | -0.67 | -0.198 | -5.66 |
| last season | 3870 | 11.36 | 14.45 | +0.34 | -0.651 | -6.10 |
| L7 | 3870 | 11.61 | 14.93 | -0.46 | -0.902 | -15.62 |

## The prior when last season is a small sample

v2 as built on 7 Dec (last season as the prior, whatever its games) against the same rate with another prior: last season only with N+ games (else ESPN's projection, which leaks: see above), or last season worth at most the games it holds. The 5+ GP rule went live on 7 Dec (`gamelog.prior`). First every row, then only the rows where the variant differs. Gain is against the 7 Dec v2 here.

### Next week, every game counted

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, 10+ GP else projection, else at most its games | 1551 | 6.85 | 8.70 | +0.05 | +0.029 | +2.01 |
| decay h=8 k=3, exits: cut short, league trim, last season only with 10+ GP | 1551 | 6.85 | 8.70 | +0.05 | +0.029 | +2.01 |
| decay h=8 k=3, exits: cut short, league trim, 5+ GP else projection, else at most its games | 1551 | 6.85 | 8.70 | +0.06 | +0.030 | +2.16 |
| decay h=8 k=3, exits: cut short, league trim, last season only with 5+ GP | 1551 | 6.85 | 8.70 | +0.06 | +0.030 | +2.16 |
| decay h=8 k=3, exits: cut short, league trim, last season only with 20+ GP | 1551 | 6.87 | 8.71 | +0.06 | +0.016 | +1.03 |
| decay h=8 k=3, exits: cut short, league trim, prior worth at most its games | 1551 | 6.87 | 8.71 | +0.04 | +0.016 | +2.31 |
| decay h=8 k=3, exits: cut short, league trim | 1551 | 6.88 | 8.73 | +0.02 | +0.000 | +0.00 |

Rows that **last season only with 5+ GP** changes (9 rows, 2 players: Damian Lillard, Noa Essengue):

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, last season only with 5+ GP | 9 | 4.72 | 5.74 | -3.32 | +5.167 | +2.92 |
| decay h=8 k=3, exits: cut short, league trim | 9 | 9.88 | 11.10 | -9.88 | +0.000 | +0.00 |

Rows that **last season only with 10+ GP** changes (14 rows, 3 players: Damian Lillard, Noa Essengue, Walker Kessler):

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, last season only with 10+ GP | 14 | 4.97 | 6.19 | -1.98 | +3.160 | +2.29 |
| decay h=8 k=3, exits: cut short, league trim | 14 | 8.13 | 9.88 | -5.45 | +0.000 | +0.00 |

Rows that **last season only with 20+ GP** changes (52 rows, 12 players: Charles Bassey, Damian Lillard, Dejounte Murray, Domantas Sabonis, Jayson Tatum, Max Strus, Noa Essengue, Trae Young…):

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, last season only with 20+ GP | 52 | 6.07 | 7.59 | +0.75 | +0.482 | +1.03 |
| decay h=8 k=3, exits: cut short, league trim | 52 | 6.55 | 8.28 | -0.42 | +0.000 | +0.00 |

Rows that **prior worth at most its games** changes (9 rows, 2 players: Damian Lillard, Noa Essengue):

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, prior worth at most its games | 9 | 7.19 | 8.32 | -7.14 | +2.697 | +3.40 |
| decay h=8 k=3, exits: cut short, league trim | 9 | 9.88 | 11.10 | -9.88 | +0.000 | +0.00 |

Rows that **else at most its games** changes (9 rows, 2 players: Damian Lillard, Noa Essengue):

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, 5+ GP else projection, else at most its games | 9 | 4.72 | 5.74 | -3.32 | +5.167 | +2.92 |
| decay h=8 k=3, exits: cut short, league trim | 9 | 9.88 | 11.10 | -9.88 | +0.000 | +0.00 |

Rows that **else at most its games** changes (14 rows, 3 players: Damian Lillard, Noa Essengue, Walker Kessler):

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, 10+ GP else projection, else at most its games | 14 | 4.97 | 6.19 | -1.98 | +3.160 | +2.29 |
| decay h=8 k=3, exits: cut short, league trim | 14 | 8.13 | 9.88 | -5.45 | +0.000 | +0.00 |

### Next week, games of 10+ minutes

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, 10+ GP else projection, else at most its games | 1433 | 6.93 | 8.89 | -1.17 | +0.031 | +2.01 |
| decay h=8 k=3, exits: cut short, league trim, last season only with 10+ GP | 1433 | 6.93 | 8.89 | -1.17 | +0.031 | +2.01 |
| decay h=8 k=3, exits: cut short, league trim, 5+ GP else projection, else at most its games | 1433 | 6.93 | 8.89 | -1.17 | +0.032 | +2.16 |
| decay h=8 k=3, exits: cut short, league trim, last season only with 5+ GP | 1433 | 6.93 | 8.89 | -1.17 | +0.032 | +2.16 |
| decay h=8 k=3, exits: cut short, league trim, last season only with 20+ GP | 1433 | 6.95 | 8.90 | -1.16 | +0.016 | +0.96 |
| decay h=8 k=3, exits: cut short, league trim, prior worth at most its games | 1433 | 6.94 | 8.91 | -1.19 | +0.017 | +2.31 |
| decay h=8 k=3, exits: cut short, league trim | 1433 | 6.96 | 8.93 | -1.21 | +0.000 | +0.00 |

Rows that **last season only with 5+ GP** changes (9 rows, 2 players: Damian Lillard, Noa Essengue):

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, last season only with 5+ GP | 9 | 6.37 | 7.65 | -4.97 | +5.167 | +2.92 |
| decay h=8 k=3, exits: cut short, league trim | 9 | 11.53 | 12.52 | -11.53 | +0.000 | +0.00 |

Rows that **last season only with 10+ GP** changes (14 rows, 3 players: Damian Lillard, Noa Essengue, Walker Kessler):

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, last season only with 10+ GP | 14 | 6.03 | 7.39 | -3.04 | +3.160 | +2.29 |
| decay h=8 k=3, exits: cut short, league trim | 14 | 9.19 | 10.92 | -6.50 | +0.000 | +0.00 |

Rows that **last season only with 20+ GP** changes (51 rows, 12 players: Charles Bassey, Damian Lillard, Dejounte Murray, Domantas Sabonis, Jayson Tatum, Max Strus, Noa Essengue, Trae Young…):

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, last season only with 20+ GP | 51 | 6.59 | 8.05 | +0.35 | +0.457 | +0.96 |
| decay h=8 k=3, exits: cut short, league trim | 51 | 7.04 | 8.76 | -0.88 | +0.000 | +0.00 |

Rows that **prior worth at most its games** changes (9 rows, 2 players: Damian Lillard, Noa Essengue):

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, prior worth at most its games | 9 | 8.84 | 10.00 | -8.78 | +2.697 | +3.40 |
| decay h=8 k=3, exits: cut short, league trim | 9 | 11.53 | 12.52 | -11.53 | +0.000 | +0.00 |

Rows that **else at most its games** changes (9 rows, 2 players: Damian Lillard, Noa Essengue):

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, 5+ GP else projection, else at most its games | 9 | 6.37 | 7.65 | -4.97 | +5.167 | +2.92 |
| decay h=8 k=3, exits: cut short, league trim | 9 | 11.53 | 12.52 | -11.53 | +0.000 | +0.00 |

Rows that **else at most its games** changes (14 rows, 3 players: Damian Lillard, Noa Essengue, Walker Kessler):

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, 10+ GP else projection, else at most its games | 14 | 6.03 | 7.39 | -3.04 | +3.160 | +2.29 |
| decay h=8 k=3, exits: cut short, league trim | 14 | 9.19 | 10.92 | -6.50 | +0.000 | +0.00 |

### Next game

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, 5+ GP else projection, else at most its games | 3870 | 10.44 | 13.51 | -1.11 | +0.013 | +1.43 |
| decay h=8 k=3, exits: cut short, league trim, last season only with 5+ GP | 3870 | 10.44 | 13.51 | -1.11 | +0.013 | +1.43 |
| decay h=8 k=3, exits: cut short, league trim, 10+ GP else projection, else at most its games | 3870 | 10.44 | 13.51 | -1.11 | +0.014 | +1.54 |
| decay h=8 k=3, exits: cut short, league trim, last season only with 10+ GP | 3870 | 10.44 | 13.51 | -1.11 | +0.014 | +1.54 |
| decay h=8 k=3, exits: cut short, league trim, prior worth at most its games | 3870 | 10.45 | 13.51 | -1.13 | +0.008 | +1.92 |
| decay h=8 k=3, exits: cut short, league trim, last season only with 20+ GP | 3870 | 10.45 | 13.52 | -1.10 | +0.007 | +0.66 |
| decay h=8 k=3, exits: cut short, league trim | 3870 | 10.46 | 13.52 | -1.15 | +0.000 | +0.00 |

Rows that **last season only with 5+ GP** changes (23 rows, 2 players: Damian Lillard, Noa Essengue):

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, last season only with 5+ GP | 23 | 8.14 | 9.35 | -2.31 | +2.186 | +1.47 |
| decay h=8 k=3, exits: cut short, league trim | 23 | 10.32 | 12.49 | -9.14 | +0.000 | +0.00 |

Rows that **last season only with 10+ GP** changes (37 rows, 3 players: Damian Lillard, Noa Essengue, Walker Kessler):

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, last season only with 10+ GP | 37 | 7.13 | 8.95 | -1.72 | +1.493 | +1.57 |
| decay h=8 k=3, exits: cut short, league trim | 37 | 8.63 | 11.07 | -5.19 | +0.000 | +0.00 |

Rows that **last season only with 20+ GP** changes (139 rows, 12 players: Charles Bassey, Damian Lillard, Dejounte Murray, Domantas Sabonis, Jayson Tatum, Max Strus, Noa Essengue, Trae Young…):

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, last season only with 20+ GP | 139 | 9.53 | 12.33 | +1.07 | +0.187 | +0.66 |
| decay h=8 k=3, exits: cut short, league trim | 139 | 9.71 | 12.55 | -0.23 | +0.000 | +0.00 |

Rows that **prior worth at most its games** changes (23 rows, 2 players: Damian Lillard, Noa Essengue):

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, prior worth at most its games | 23 | 8.90 | 10.48 | -6.10 | +1.425 | +2.05 |
| decay h=8 k=3, exits: cut short, league trim | 23 | 10.32 | 12.49 | -9.14 | +0.000 | +0.00 |

Rows that **else at most its games** changes (23 rows, 2 players: Damian Lillard, Noa Essengue):

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, 5+ GP else projection, else at most its games | 23 | 8.14 | 9.35 | -2.31 | +2.186 | +1.47 |
| decay h=8 k=3, exits: cut short, league trim | 23 | 10.32 | 12.49 | -9.14 | +0.000 | +0.00 |

Rows that **else at most its games** changes (37 rows, 3 players: Damian Lillard, Noa Essengue, Walker Kessler):

| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |
|---|---:|---:|---:|---:|---:|---:|
| decay h=8 k=3, exits: cut short, league trim, 10+ GP else projection, else at most its games | 37 | 7.13 | 8.95 | -1.72 | +1.493 | +1.57 |
| decay h=8 k=3, exits: cut short, league trim | 37 | 8.63 | 11.07 | -5.19 | +0.000 | +0.00 |

