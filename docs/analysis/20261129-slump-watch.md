# Slump Watch: 29 Nov 2026

- Generated 2026-11-29 06:38 UTC by `council/slump_watch.py`. This is **a report, not a council verdict**.
- **Flag:** current FP/g **10 or more** below ESPN's projected FP/g. *Near the line* is 5 to 10 below.
- **Data:** all 111 rostered players in league 423671879, through scoring period 40. Teams have played **1 to 21 games**.
- **Checks:** No NBA game was in progress. Every current, projected, L7, L15, L30 and 2026 average re-scored with `scripts/league_scoring.py` matches ESPN's league-scored total (0 mismatches). Scoring period 40 (Sat 28 Nov US) re-scored from ESPN's final NBA box scores: all 29 rostered lines match.
- **L7 / L15 / L30:** FP/g over the last 7, 15 and 30 days, games in brackets, from ESPN's rolling splits, re-scored with `scripts/league_scoring.py`. **A → B** means `council/gamelog.py` dropped an outlier from that window (a bad game 12+ FP under the next worst, or a short game 10+ minutes under the next fewest); B is the average without it.
- **Projection gap:** ESPN's projection carries no `OREB`, `DREB`, `DD` or `TD`; the current average does. Every gap is therefore smaller than a like-for-like gap, by the *bonus* figure on each player's driver line.

## Headline

**3 rostered players are 10+ FP/g under projection, on 2 of 8 teams.**

| Team | Flagged | Top 3 by projection (current / projected) |
|---|---:|---|
| Cream Abdul-Yammar | 2 | Victor Wembanyama 72.3/60.5 · LaMelo Ball 34.4/46.4 · Josh Giddey 34.6/46.2 |
| Melbourne poopoo | 1 | Anthony Davis 50.4/49.6 · Anthony Edwards 52.5/47.2 · Karl-Anthony Towns 52.3/44.1 |
| Come-in Cider (us) | 0 | Cade Cunningham 48.8/50.4 · Kawhi Leonard 40.0/45.8 · Jamal Murray 49.5/43.9 |
| Dr White Slong | 0 | Giannis Antetokounmpo 60.7/57.6 · Donovan Mitchell 43.7/46.5 · Joel Embiid 39.5/45.4 |
| Lauri Birds | 0 | Nikola Jokic 64.3/67.2 · Tyrese Haliburton 53.2/48.6 · Stephen Curry 44.4/43.0 |
| Matt Wright's Foxies | 0 | Shai Gilgeous-Alexander 48.6/56.8 · Cooper Flagg 51.7/45.4 · Evan Mobley 39.9/43.3 |
| Snow Time Lakers | 0 | Jalen Johnson 44.5/50.0 · Jayson Tatum 47.2/48.1 · Kyrie Irving 39.9/44.2 |
| Team Nic Kerr | 0 | Luka Doncic 60.3/60.6 · Domantas Sabonis 45.1/46.7 · Tyrese Maxey 42.2/45.1 |

## By team

**Rank** is the player's rank on their fantasy roster by projection. **Min** is current / projected minutes. **Rate** is current FP/min as a share of projected FP/min. The driver line splits the gap into category shortfalls, in FP/g.

### Cream Abdul-Yammar: 2

| Player | NBA | Rank | GP | Min | Rate | Current | L7 | L15 | L30 | Projected | Gap | 2026 | ESPN status |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| LaMelo Ball | MIN | #2 | 19 | 28.5 / 32.9 | 0.85 | 34.4 (19) | 35.0 (3) | 31.0 (7) | 36.7 (14) | 46.4 | **−12.1** | 41.1 | **Out**, ESPN est. back 01 Dec |
| Josh Giddey | CHI | #3 | 18 | 28.6 / 35.5 | 0.93 | 34.6 (18) | 51.0 (3) | 41.9 (8) | 37.3 (13) | 46.2 | **−11.6** | 46.2 | Day-to-day, ESPN est. back 01 Dec |

- **LaMelo Ball** (minutes): scoring −6.7, reb −1.2, ast −5.1, stocks +0.4, TO −0.0; bonus +0.7.
  - Current: 28.5 min, 17.3 pts, 6.2-15.3 FG, 1.6-2.1 FT, 4.4 reb, 5.7 ast, 1.6 stl, 0.2 blk, 3.3 TO
  - Last 7 days (3 GP): 30.3 min, 16.0 pts, 6.0-14.7 FG, 1.3-1.7 FT, 4.7 reb, 6.0 ast, 1.0 stl, 0.7 blk, 2.3 TO
  - Projected: 32.9 min, 23.9 pts, 8.3-20.5 FG, 2.8-3.2 FT, 5.6 reb, 8.3 ast, 1.4 stl, 0.3 blk, 3.3 TO
- **Josh Giddey** (minutes): scoring −8.7, reb −2.8, ast −0.8, stocks −3.5, TO +1.1; bonus +3.0.
  - Current: 28.6 min, 10.4 pts, 4.1-9.7 FG, 1.2-1.8 FT, 6.4 reb, 9.2 ast, 0.4 stl, 0.6 blk, 3.2 TO
  - Last 7 days (3 GP): 32.3 min, 13.0 pts, 5.7-13.0 FG, 1.0-1.3 FT, 9.0 reb, 13.3 ast, 0.3 stl, 0.7 blk, 3.0 TO
  - Projected: 35.5 min, 18.5 pts, 6.6-14.5 FG, 3.4-4.4 FT, 9.2 reb, 9.6 ast, 1.2 stl, 0.6 blk, 3.8 TO
- **Near the line:** Desmond Bane −5.7 (#8, efficiency, L7 28.0), Austin Reaves −5.2 (#4, efficiency, L7 24.0).

### Melbourne poopoo: 1

| Player | NBA | Rank | GP | Min | Rate | Current | L7 | L15 | L30 | Projected | Gap | 2026 | ESPN status |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Brandon Ingram | LAC | #7 | 3 | 28.3 / 35.3 | 0.77 | 23.7 (3) | 23.7 (3) | 23.7 (3) | 23.7 (3) | 38.5 | **−14.8** | 36.5 | Active |

- **Brandon Ingram** (both): scoring −11.7, reb −0.0, ast −2.3, stocks −2.0, TO +0.3; bonus +1.0.
  - Current: 28.3 min, 16.3 pts, 6.0-17.3 FG, 3.7-4.3 FT, 5.7 reb, 3.7 ast, 1.0 stl, 0.0 blk, 2.7 TO
  - Projected: 35.3 min, 22.6 pts, 8.5-17.6 FG, 3.9-4.8 FT, 5.7 reb, 4.8 ast, 0.8 stl, 0.7 blk, 2.8 TO

### Come-in Cider (us): 0

No one flagged.

- **Near the line:** Jalen Duren −8.7 (#5, minutes, L7 —), Kawhi Leonard −5.8 (#2, minutes, L7 —).

### Dr White Slong: 0

No one flagged.

- **Near the line:** Derrick White −7.7 (#6, minutes, L7 23.7), Joel Embiid −5.9 (#3, efficiency, L7 52.0), Josh Hart −5.6 (#9, efficiency, L7 37.2).

### Lauri Birds: 0

No one flagged.

- **Near the line:** Darius Garland −7.6 (#5, efficiency, L7 30.5), Kevin Durant −7.0 (#4, efficiency, L7 40.3), Ivica Zubac −5.9 (#7, minutes, L7 32.5).

### Matt Wright's Foxies: 0

No one flagged.

- **Near the line:** De'Aaron Fox −9.5 (#7, efficiency, L7 17.5), Shai Gilgeous-Alexander −8.3 (#1, efficiency, L7 49.3), Brandon Miller −8.2 (#8, efficiency, L7 26.7), Damian Lillard −7.2 (#6, efficiency, L7 34.0).

### Snow Time Lakers: 0

No one flagged.

- **Near the line:** Matas Buzelis −6.5 (#12, efficiency, L7 30.8), Jalen Johnson −5.5 (#1, efficiency, L7 42.0).

### Team Nic Kerr: 0

No one flagged.

- **Near the line:** Alex Sarr −8.0 (#7, efficiency, L7 21.7), Trae Young −7.4 (#4, efficiency, L7 42.0), James Harden −7.1 (#5, efficiency, L7 26.5), Michael Porter Jr. −6.3 (#6, efficiency, L7 26.2).

## Drivers

- *minutes*: 3+ minutes short of projection while producing at least 85% of the projected rate.
- *efficiency*: within 3 minutes of projection, so the shortfall is production.
- *both*: minutes short and the rate down too.

| Driver | Flagged players |
|---|---|
| minutes | LaMelo Ball, Josh Giddey |
| efficiency | — |
| both | Brandon Ingram |

- **Flagged and not active on ESPN:** Josh Giddey (Day-to-day, ESPN est. back 01 Dec), LaMelo Ball (**Out**, ESPN est. back 01 Dec).

## Last 7 days

Players with 2+ games in the last 7 days whose L7 FP/g tells a different story from the season.

- **Flagged, but within 10 of projection over the last 7 days:** Josh Giddey (Cream Abdul-Yammar, L7 51.0 in 3 vs projected 46.2, season gap −11.6).
- **Not flagged, but 10+ under projection over the last 7 days:** Anthony Black (Come-in Cider (us), L7 16.0 in 2 vs projected 28.2, L7 gap −12.2, season gap 7.0), De'Aaron Fox (Matt Wright's Foxies, L7 17.5 in 2 vs projected 38.2, L7 gap −20.7, season gap −9.5), Onyeka Okongwu (Cream Abdul-Yammar, L7 15.0 in 2 vs projected 34.8, L7 gap −19.8, season gap −0.5), Tyrese Maxey (Team Nic Kerr, L7 28.6 in 5 vs projected 45.1, L7 gap −16.5, season gap −2.9), Jaylen Brown (Snow Time Lakers, L7 22.5 in 2 vs projected 38.6, L7 gap −16.1, season gap −0.1), James Harden (Team Nic Kerr, L7 26.5 in 2 vs projected 42.1, L7 gap −15.6, season gap −7.1), Alex Sarr (Team Nic Kerr, L7 21.7 in 3 vs projected 36.6, L7 gap −14.9, season gap −8.0), Pascal Siakam (Matt Wright's Foxies, L7 26.5 in 4 vs projected 41.1, L7 gap −14.6, season gap −4.6), Luka Doncic (Team Nic Kerr, L7 47.0 in 2 vs projected 60.6, L7 gap −13.6, season gap −0.3), Derrick White (Dr White Slong, L7 23.7 in 3 vs projected 37.0, L7 gap −13.3, season gap −7.7), Michael Porter Jr. (Team Nic Kerr, L7 26.2 in 4 vs projected 38.9, L7 gap −12.7, season gap −6.3), Jarrett Allen (Dr White Slong, L7 26.0 in 2 vs projected 36.9, L7 gap −10.9, season gap −3.4), Brandon Miller (Matt Wright's Foxies, L7 26.7 in 3 vs projected 37.4, L7 gap −10.7, season gap −8.2), Kyrie Irving (Snow Time Lakers, L7 33.7 in 3 vs projected 44.2, L7 gap −10.5, season gap −4.3), Desmond Bane (Cream Abdul-Yammar, L7 28.0 in 3 vs projected 38.2, L7 gap −10.2, season gap −5.7).

## Under 2026, not under projection

10+ under last season's average, but within 10 of projection.

| Player | Team | GP | Min | Current | L7 | L15 | L30 | Projected | 2026 |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|
| Jalen Duren | Come-in Cider (us) | 2 | 19.0 / 31.0 | 33.5 | — | — | — | 42.2 | 44.3 |
| Alex Sarr | Team Nic Kerr | 19 | 26.7 / 28.6 | 28.6 | 21.7 (3) | 25.4 (7) | 27.5 (14) | 36.6 | 39.4 |
| Nikola Jokic | Lauri Birds | 17 | 36.8 / 35.6 | 64.3 | 65.0 (3) | 62.6 (7) | 65.4 (13) | 67.2 | 74.9 |
| Tyrese Maxey | Team Nic Kerr | 20 | 35.2 / 34.2 | 42.2 | 28.6 (5) → 32.2 (4) | 34.0 (7) → 37.3 (6) | 40.4 (15) → 42.3 (14) | 45.1 | 52.8 |
| James Harden | Team Nic Kerr | 18 | 33.8 / 33.6 | 35.0 | 26.5 (2) | 42.3 (6) | 36.6 (14) | 42.1 | 45.1 |

## Our pending trades

With **Matt Wright's Foxies**, proposed by us, expires 29 Nov 09:47 UTC.

| Player | Side | GP | Min | Current | L7 | L15 | L30 | Projected | Gap | ESPN status |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| Amen Thompson | we receive | 19 | 32.3 / 36.5 | 37.7 | 43.7 (3) | 41.4 (7) | 36.4 (14) | 40.0 | −2.3 | Active |
| Jalen Smith | we send | 16 | 25.6 / 19.5 | 36.6 | 38.7 (3) | 42.2 (6) | 37.7 (11) → 40.5 (10) | 22.4 | +14.2 | Active |
| Anthony Black | we send | 14 | 32.9 / 28.9 | 35.1 | 16.0 (2) | 26.7 (6) | 36.4 (12) | 28.2 | +7.0 | Day-to-day, ESPN est. back 29 Nov |

With **Matt Wright's Foxies**, proposed by us, expires 29 Nov 09:46 UTC.

| Player | Side | GP | Min | Current | L7 | L15 | L30 | Projected | Gap | ESPN status |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| Pascal Siakam | we receive | 19 | 31.9 / 34.8 | 36.5 | 26.5 (4) | 30.5 (8) | 35.2 (14) | 41.1 | −4.6 | Active |
| Jalen Smith | we send | 16 | 25.6 / 19.5 | 36.6 | 38.7 (3) | 42.2 (6) | 37.7 (11) → 40.5 (10) | 22.4 | +14.2 | Active |
| Anthony Black | we send | 14 | 32.9 / 28.9 | 35.1 | 16.0 (2) | 26.7 (6) | 36.4 (12) | 28.2 | +7.0 | Day-to-day, ESPN est. back 29 Nov |

With **Dr White Slong**, proposed to us, expires 30 Nov 22:32 UTC.

| Player | Side | GP | Min | Current | L7 | L15 | L30 | Projected | Gap | ESPN status |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| Donovan Mitchell | we receive | 18 | 33.2 / 33.9 | 43.7 | 54.5 (2) | 47.5 (6) | 43.0 (14) | 46.5 | −2.8 | Active |
| Jamal Murray | we send | 17 | 36.8 / 35.0 | 49.5 | 58.7 (3) | 48.9 (7) | 51.2 (13) | 43.9 | +5.5 | Active |

With **Melbourne poopoo**, proposed by us, expires 29 Nov 09:49 UTC.

| Player | Side | GP | Min | Current | L7 | L15 | L30 | Projected | Gap | ESPN status |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| Stephon Castle | we receive | 20 | 30.4 / 32.7 | 37.2 | 46.8 (4) | 47.4 (8) | 37.3 (15) | 36.9 | +0.3 | Active |
| Anthony Black | we send | 14 | 32.9 / 28.9 | 35.1 | 16.0 (2) | 26.7 (6) | 36.4 (12) | 28.2 | +7.0 | Day-to-day, ESPN est. back 29 Nov |

With **Snow Time Lakers**, proposed by us, expires 29 Nov 09:44 UTC.

| Player | Side | GP | Min | Current | L7 | L15 | L30 | Projected | Gap | ESPN status |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| Devin Booker | we receive | 18 | 34.7 / 35.8 | 39.8 | 41.0 (3) | 37.3 (7) | 39.6 (15) | 43.2 | −3.4 | Active |
| Anthony Black | we send | 14 | 32.9 / 28.9 | 35.1 | 16.0 (2) | 26.7 (6) | 36.4 (12) | 28.2 | +7.0 | Day-to-day, ESPN est. back 29 Nov |
| Jalen Smith | we send | 16 | 25.6 / 19.5 | 36.6 | 38.7 (3) | 42.2 (6) | 37.7 (11) → 40.5 (10) | 22.4 | +14.2 | Active |

## Sources

- ESPN fantasy API, league 423671879: `mRoster`, `mTeam`, `mSettings`, `mStatus` and `mPendingTransactions` views, read 2026-11-29 06:38 UTC.
- ESPN NBA scoreboard and box scores (`site.api.espn.com`) for the live-game guard and the box-score check.
