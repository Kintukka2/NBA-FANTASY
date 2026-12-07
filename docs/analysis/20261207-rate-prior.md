# Rate prior: last season needs 5 games (07 Dec 2026)

- Written 2026-12-07 23:05 UTC. This is **a change record for the rate**, not a council verdict.
- The full backtest is [20261207-rate-prior-backtest.md](20261207-rate-prior-backtest.md), section *The prior when last season is a small sample*, from `python council/rate_audit.py`.
- It extends the v2 validation in [20261207-rate-v2-validation.md](20261207-rate-v2-validation.md).

## The problem

v2 counted last season as 3 games of prior, however few games last season held.

- **Damian Lillard (32.9, was 23.8):** his 2026 season was 1 game of 3 minutes for 0 FP, so it counted as three games at 0.0.
  - That put his rate 7.6 under his season average: 31.4 FP/g over 18 games.
  - Form: L7 none · L15 40.0 (2), a small sample · L30 31.2 (10). ESPN projects 38.6.
  - He is out: no timetable reported ([NBC, 4 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-04/damian-lillard-calf-out-again-saturday-vs-mem)); *ESPN est.* 10 Dec.
- **Noa Essengue (12.4, was 10.6)** had the same flaw: 2 games at 0.5.

## The rule now

`gamelog.prior` sets the prior:

- last season's FP/g when last season has **5+ games**;
- under 5 games, ESPN's projection;
- with no projection, last season, as before.

It still counts as 3 games. The news watch's screen for injured free agents uses the same prior, so a cameo season no longer hides a returning starter.

## The test

`rate_audit.py` replays the season, building every rate from earlier games only. It scores the v2 rate as built on 7 Dec against the same rate with other priors. **Gain** is how much closer each variant gets than v2 as built, in FP per game. **t** above 2 is a real difference.

| Prior | Next week, every game: RMSE (gain, t) | Next week, 10+ min | Next game | Rates it changes in the replay |
|---|---|---|---|---|
| Last season, any sample (v2 as built) | 8.73 | 8.93 | 13.52 | — |
| **Last season only with 5+ GP** (adopted) | **8.70 (+0.030, t 2.16)** | 8.89 (+0.032, t 2.16) | 13.51 (+0.013, t 1.43) | Lillard, Essengue |
| Last season only with 10+ GP | 8.70 (+0.029, t 2.01) | 8.89 (+0.031, t 2.01) | 13.51 (+0.014, t 1.54) | + Walker Kessler |
| Last season only with 20+ GP | 8.71 (+0.016, t 1.03) | 8.90 (+0.016, t 0.96) | 13.52 (+0.007, t 0.66) | 12 players, Tatum, Sabonis and Trae Young among them |
| Last season worth at most its games | 8.71 (+0.016, t 2.31) | 8.91 (+0.017, t 2.31) | 13.51 (+0.008, t 1.92) | Lillard, Essengue |

The rows the adopted rule changes show the effect:

- **Weekly, every game:** RMSE falls from 11.10 to 5.74 and bias from −9.88 to −3.32 (9 player-weeks).
- **Next game:** RMSE falls from 12.49 to 9.35 (23 games).

**Why 5 games, not 10 or 20:**

- **10 games** ties with 5 overall. 5 wins narrowly on the every-game weekly table, the one v2's rules were chosen on.
- The one player 10 adds, Walker Kessler (5 games last season at 46.4 against a 38.6 projection), comes out even: worse on the weekly rows, better on next games.
- **20 games** scores worse. It would move seven rostered rates on a t near 1.
- **Capping the prior at its own games** helps the same two players, but less than the projection does. Among players with no projection it would touch only 21 fringe free agents, so it is not adopted.

**The projection's leak:** ESPN's projection is read today and may have seen in-season games, which flatters it. Against a 0.0 prior the margin is far too wide for that to matter.

## What changes live

Two rates change today, and neither player is on a roster in the league:

- Damian Lillard (32.9, was 23.8)
- Noa Essengue (12.4, was 10.6): season 12.3 (20) · L7 21.0 (2), a small sample (two games, noise) · L15 17.0 (6) · L30 14.2 (13) · ESPN projects 8.3.

No plan this week used either player, and every other rate is unchanged, Kessler (42.7) and Jayson Tatum (45.3) included.

Re-run `python council/rate_audit.py` in mid-January 2027 with the rest of the re-tune (CLAUDE.md).
