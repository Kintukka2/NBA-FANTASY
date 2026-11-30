# Slump Watch: 30 Nov 2026

- Generated 2026-11-30 05:27 UTC by `council/slump_watch.py`. This is **a report, not a council verdict**.
- **Flag:** current FP/g **10 or more** below ESPN's projected FP/g. *Near the line* is 5 to 10 below.
- **Data:** all 111 rostered players in league 423671879, through scoring period 41. Teams have played **2 to 21 games**.
- **Checks:** No NBA game was in progress. Every current, projected, L7, L15, L30 and 2026 average re-scored with `scripts/league_scoring.py` matches ESPN's league-scored total (0 mismatches). Scoring period 41 (Sun 29 Nov US) re-scored from ESPN's final NBA box scores: all 64 rostered lines match.
- **L7 / L15 / L30:** FP/g over the last 7, 15 and 30 days, games in brackets, from ESPN's rolling splits, re-scored with `scripts/league_scoring.py`. **A → B** means `council/gamelog.py` dropped an outlier from that window (a bad game 12+ FP under the next worst, or a short game 10+ minutes under the next fewest); B is the average without it.
- **Projection gap:** ESPN's projection carries no `OREB`, `DREB`, `DD` or `TD`; the current average does. Every gap is therefore smaller than a like-for-like gap, by the *bonus* figure on each player's driver line.

## Headline

**4 rostered players are 10+ FP/g under projection, on 3 of 8 teams.**

| Team | Flagged | Top 3 by projection (current / projected) |
|---|---:|---|
| Cream Abdul-Yammar | 2 | Victor Wembanyama 73.5/60.5 · LaMelo Ball 34.4/46.4 · Josh Giddey 34.6/46.2 |
| Matt Wright's Foxies | 1 | Shai Gilgeous-Alexander 48.6/56.8 · Cooper Flagg 51.7/45.4 · Evan Mobley 39.9/43.3 |
| Melbourne poopoo | 1 | Anthony Davis 50.4/49.6 · Anthony Edwards 52.5/47.2 · Karl-Anthony Towns 52.3/44.1 |
| Come-in Cider (us) | 0 | Cade Cunningham 48.8/50.4 · Kawhi Leonard 40.0/45.8 · Jamal Murray 48.3/43.9 |
| Dr White Slong | 0 | Giannis Antetokounmpo 60.8/57.6 · Donovan Mitchell 44.3/46.5 · Joel Embiid 39.5/45.4 |
| Lauri Birds | 0 | Nikola Jokic 63.4/67.2 · Tyrese Haliburton 53.2/48.6 · Stephen Curry 44.4/43.0 |
| Snow Time Lakers | 0 | Jalen Johnson 45.4/50.0 · Jayson Tatum 46.5/48.1 · Kyrie Irving 39.9/44.2 |
| Team Nic Kerr | 0 | Luka Doncic 60.7/60.6 · Domantas Sabonis 44.9/46.7 · Tyrese Maxey 42.2/45.1 |

## By team

**Rank** is the player's rank on their fantasy roster by projection. **Min** is current / projected minutes. **Rate** is current FP/min as a share of projected FP/min. The driver line splits the gap into category shortfalls, in FP/g.

### Cream Abdul-Yammar: 2

| Player | NBA | Rank | GP | Min | Rate | Current | L7 | L15 | L30 | Projected | Gap | 2026 | ESPN status |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| LaMelo Ball | MIN | #2 | 19 | 28.5 / 32.9 | 0.85 | 34.4 (19) | 36.0 (2) | 31.0 (7) | 36.7 (14) | 46.4 | **−12.1** | 41.1 | **Out**, ESPN est. back 01 Dec |
| Josh Giddey | CHI | #3 | 18 | 28.6 / 35.5 | 0.93 | 34.6 (18) | 51.0 (3) | 38.1 (7) | 37.3 (13) | 46.2 | **−11.6** | 46.2 | Day-to-day, ESPN est. back 01 Dec |

- **LaMelo Ball** (minutes): scoring −6.7, reb −1.2, ast −5.1, stocks +0.4, TO −0.0; bonus +0.7.
  - Current: 28.5 min, 17.3 pts, 6.2-15.3 FG, 1.6-2.1 FT, 4.4 reb, 5.7 ast, 1.6 stl, 0.2 blk, 3.3 TO
  - Last 7 days (2 GP): 29.5 min, 18.0 pts, 6.5-17.0 FG, 1.5-1.5 FT, 4.5 reb, 5.5 ast, 1.0 stl, 0.5 blk, 2.0 TO
  - Projected: 32.9 min, 23.9 pts, 8.3-20.5 FG, 2.8-3.2 FT, 5.6 reb, 8.3 ast, 1.4 stl, 0.3 blk, 3.3 TO
- **Josh Giddey** (minutes): scoring −8.7, reb −2.8, ast −0.8, stocks −3.5, TO +1.1; bonus +3.0.
  - Current: 28.6 min, 10.4 pts, 4.1-9.7 FG, 1.2-1.8 FT, 6.4 reb, 9.2 ast, 0.4 stl, 0.6 blk, 3.2 TO
  - Last 7 days (3 GP): 32.3 min, 13.0 pts, 5.7-13.0 FG, 1.0-1.3 FT, 9.0 reb, 13.3 ast, 0.3 stl, 0.7 blk, 3.0 TO
  - Projected: 35.5 min, 18.5 pts, 6.6-14.5 FG, 3.4-4.4 FT, 9.2 reb, 9.6 ast, 1.2 stl, 0.6 blk, 3.8 TO
- **Near the line:** John Collins −8.0 (#12, minutes, L7 24.5), Desmond Bane −5.5 (#8, efficiency, L7 30.0).

### Matt Wright's Foxies: 1

| Player | NBA | Rank | GP | Min | Rate | Current | L7 | L15 | L30 | Projected | Gap | 2026 | ESPN status |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| De'Aaron Fox | SA | #7 | 18 | 28.9 / 31.3 | 0.77 | 27.1 (18) | 7.5 (2) | 12.4 (5) | 22.9 (13) | 38.2 | **−11.1** | 37.6 | Active |

- **De'Aaron Fox** (efficiency): scoring −9.4, reb −0.2, ast −0.4, stocks −1.0, TO −0.5; bonus +0.5.
  - Current: 28.9 min, 11.8 pts, 3.9-8.3 FG, 3.3-3.9 FT, 3.8 reb, 5.4 ast, 1.1 stl, 0.3 blk, 2.6 TO
  - Last 7 days (2 GP): 28.0 min, 7.0 pts, 3.0-7.0 FG, 1.0-1.5 FT, 2.5 reb, 2.5 ast, 0.0 stl, 0.0 blk, 3.0 TO
  - Projected: 31.3 min, 20.6 pts, 7.7-16.3 FG, 3.2-4.2 FT, 4.0 reb, 5.6 ast, 1.4 stl, 0.3 blk, 2.3 TO
- **Near the line:** Shai Gilgeous-Alexander −8.3 (#1, efficiency, L7 49.3), Brandon Miller −8.2 (#8, efficiency, L7 26.7), Damian Lillard −7.2 (#6, efficiency, L7 40.0).

### Melbourne poopoo: 1

| Player | NBA | Rank | GP | Min | Rate | Current | L7 | L15 | L30 | Projected | Gap | 2026 | ESPN status |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Brandon Ingram | LAC | #7 | 4 | 28.8 / 35.3 | 0.75 | 23.5 (4) | 23.5 (4) | 23.5 (4) | 23.5 (4) | 38.5 | **−15.0** | 36.5 | Active |

- **Brandon Ingram** (both): scoring −13.7, reb +0.3, ast −2.1, stocks −1.0, TO +0.6; bonus +1.0.
  - Current: 28.8 min, 14.2 pts, 5.5-16.2 FG, 2.8-3.2 FT, 6.0 reb, 3.8 ast, 1.0 stl, 0.2 blk, 2.5 TO
  - Projected: 35.3 min, 22.6 pts, 8.5-17.6 FG, 3.9-4.8 FT, 5.7 reb, 4.8 ast, 0.8 stl, 0.7 blk, 2.8 TO
- **Near the line:** Ty Jerome −5.8 (#5, efficiency, L7 32.0).

### Come-in Cider (us): 0

No one flagged.

- **Near the line:** Jalen Duren −8.7 (#5, minutes, L7 —), Kawhi Leonard −5.8 (#2, minutes, L7 —).

### Dr White Slong: 0

No one flagged.

- **Near the line:** Derrick White −7.4 (#6, minutes, L7 26.8), Joel Embiid −5.9 (#3, efficiency, L7 41.0), Josh Hart −5.6 (#9, efficiency, L7 43.0).

### Lauri Birds: 0

No one flagged.

- **Near the line:** Darius Garland −7.9 (#5, efficiency, L7 31.2), Kevin Durant −7.0 (#4, efficiency, L7 40.3), Ivica Zubac −5.9 (#7, minutes, L7 32.5).

### Snow Time Lakers: 0

No one flagged.


### Team Nic Kerr: 0

No one flagged.

- **Near the line:** Alex Sarr −8.0 (#7, efficiency, L7 21.7), Trae Young −7.4 (#4, efficiency, L7 42.0), James Harden −7.0 (#5, efficiency, L7 29.7), Michael Porter Jr. −6.3 (#6, efficiency, L7 26.2).

## Drivers

- *minutes*: 3+ minutes short of projection while producing at least 85% of the projected rate.
- *efficiency*: within 3 minutes of projection, so the shortfall is production.
- *both*: minutes short and the rate down too.

| Driver | Flagged players |
|---|---|
| minutes | LaMelo Ball, Josh Giddey |
| efficiency | De'Aaron Fox |
| both | Brandon Ingram |

- **Flagged and not active on ESPN:** Josh Giddey (Day-to-day, ESPN est. back 01 Dec), LaMelo Ball (**Out**, ESPN est. back 01 Dec).

## Last 7 days

Players with 2+ games in the last 7 days whose L7 FP/g tells a different story from the season.

- **Flagged, but within 10 of projection over the last 7 days:** Josh Giddey (Cream Abdul-Yammar, L7 51.0 in 3 vs projected 46.2, season gap −11.6).
- **Not flagged, but 10+ under projection over the last 7 days:** Anthony Black (Come-in Cider (us), L7 16.3 in 3 vs projected 28.2, L7 gap −11.8, season gap 5.8), Tyrese Maxey (Team Nic Kerr, L7 29.0 in 4 vs projected 45.1, L7 gap −16.1, season gap −2.9), Jaylen Brown (Snow Time Lakers, L7 22.5 in 2 vs projected 38.6, L7 gap −16.1, season gap −0.1), Alex Sarr (Team Nic Kerr, L7 21.7 in 3 vs projected 36.6, L7 gap −14.9, season gap −8.0), Pascal Siakam (Matt Wright's Foxies, L7 26.5 in 4 vs projected 41.1, L7 gap −14.6, season gap −4.6), Onyeka Okongwu (Cream Abdul-Yammar, L7 21.7 in 3 vs projected 34.8, L7 gap −13.1, season gap −0.4), Michael Porter Jr. (Team Nic Kerr, L7 26.2 in 4 vs projected 38.9, L7 gap −12.7, season gap −6.3), James Harden (Team Nic Kerr, L7 29.7 in 3 vs projected 42.1, L7 gap −12.4, season gap −7.0), Kyrie Irving (Snow Time Lakers, L7 32.5 in 2 vs projected 44.2, L7 gap −11.7, season gap −4.3), Ty Jerome (Melbourne poopoo, L7 32.0 in 4 vs projected 43.5, L7 gap −11.5, season gap −5.8), Jalen Brunson (Melbourne poopoo, L7 32.5 in 4 vs projected 43.8, L7 gap −11.3, season gap −3.5), Brandon Miller (Matt Wright's Foxies, L7 26.7 in 3 vs projected 37.4, L7 gap −10.7, season gap −8.2), Derrick White (Dr White Slong, L7 26.8 in 4 vs projected 37.0, L7 gap −10.3, season gap −7.4).

## Under 2026, not under projection

10+ under last season's average, but within 10 of projection.

| Player | Team | GP | Min | Current | L7 | L15 | L30 | Projected | 2026 |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|
| Jalen Duren | Come-in Cider (us) | 2 | 19.0 / 31.0 | 33.5 | — | — | — | 42.2 | 44.3 |
| Nikola Jokic | Lauri Birds | 18 | 36.9 / 35.6 | 63.4 | 61.0 (4) | 60.9 (8) | 64.2 (14) | 67.2 | 74.9 |
| Alex Sarr | Team Nic Kerr | 19 | 26.7 / 28.6 | 28.6 | 21.7 (3) | 25.4 (7) | 27.5 (14) | 36.6 | 39.4 |
| Tyrese Maxey | Team Nic Kerr | 20 | 35.2 / 34.2 | 42.2 | 29.0 (4) → 34.0 (3) | 34.0 (7) → 37.3 (6) | 40.4 (15) → 42.3 (14) | 45.1 | 52.8 |
| James Harden | Team Nic Kerr | 19 | 33.8 / 33.6 | 35.1 | 29.7 (3) | 39.5 (6) | 36.9 (14) | 42.1 | 45.1 |

## Our pending trades

With **Dr White Slong**, proposed to us, expires 30 Nov 22:32 UTC.

| Player | Side | GP | Min | Current | L7 | L15 | L30 | Projected | Gap | ESPN status |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| Donovan Mitchell | we receive | 19 | 33.3 / 33.9 | 44.3 | 54.7 (3) | 50.5 (6) | 44.7 (14) | 46.5 | −2.2 | Active |
| Jamal Murray | we send | 18 | 36.7 / 35.0 | 48.3 | 51.0 (4) | 46.2 (8) | 49.6 (14) | 43.9 | +4.4 | Active |

With **Lauri Birds**, proposed by us, expires 02 Dec 05:19 UTC.

| Player | Side | GP | Min | Current | L7 | L15 | L30 | Projected | Gap | ESPN status |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| Ausar Thompson | we receive | 18 | 29.6 / 26.8 | 39.7 | 45.8 (4) | 45.8 (8) | 43.1 (14) | 30.8 | +8.9 | Active |
| Jalen Smith | we send | 16 | 25.6 / 19.5 | 36.6 | 38.7 (3) | 42.4 (5) | 37.7 (11) → 40.5 (10) | 22.4 | +14.2 | Active |
| Anthony Black | we send | 15 | 31.9 / 28.9 | 33.9 | 16.3 (3) | 27.3 (6) | 34.9 (13) | 28.2 | +5.8 | Active |

With **Lauri Birds**, proposed by us, expires 02 Dec 05:21 UTC.

| Player | Side | GP | Min | Current | L7 | L15 | L30 | Projected | Gap | ESPN status |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| Kevin Durant | we receive | 20 | 33.1 / 34.6 | 35.9 | 40.3 (3) | 36.3 (7) | 34.5 (15) | 42.9 | −7.0 | Active |
| Jalen Smith | we send | 16 | 25.6 / 19.5 | 36.6 | 38.7 (3) | 42.4 (5) | 37.7 (11) → 40.5 (10) | 22.4 | +14.2 | Active |
| Anthony Black | we send | 15 | 31.9 / 28.9 | 33.9 | 16.3 (3) | 27.3 (6) | 34.9 (13) | 28.2 | +5.8 | Active |

## Sources

- ESPN fantasy API, league 423671879: `mRoster`, `mTeam`, `mSettings`, `mStatus` and `mPendingTransactions` views, read 2026-11-30 05:27 UTC.
- ESPN NBA scoreboard and box scores (`site.api.espn.com`) for the live-game guard and the box-score check.
