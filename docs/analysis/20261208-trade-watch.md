# Trade watch: 08 Dec 2026

- Generated 2026-12-08 19:34 UTC by `council/trade_watch.py`. This is **data, not a verdict**: each trade is a question for the research step.
- **Trades read:** ESPN's NBA transactions feed, 08 Nov to 08 Dec (30 days). 3 traded players are in the league pool (rostered, free agent or waivers).
- **Team he left:** his role there, and who has taken his minutes since (games without him against games with him, from ESPN's box scores). **Team he joined:** long absences at his positions (ESPN expects them out more than 7 days), the depth there, and whose minutes he takes.
- **Rate** is the v2 rate (`council/gamelog.py`: decay over this season's games, last season as 3 games, games cut short left out, league exit trim). L7 / L15 / L30 are FP/g over the last 7, 15 and 30 days, games in brackets.

## Summary

| Date | Player | From → To | Role before | Role since | Rate | League |
|---|---|---|---|---|---:|---|
| 03 Dec | **Dejounte Murray** | NO → PHX | 9 GP, 31.4 min, 30.6 FP/g, started 9 | no games | 31.2 | Waivers |
| 03 Dec | **Jalen Green** | PHX → NO | 20 GP, 27.4 min, 22.2 FP/g, started 20 | 1 GP, 28.0 min, 30.0 FP/g, started 0 | 23.8 | Free agent |
| 08 Nov | **Nique Clifford** | SAC → OKC | 8 GP, 6.2 min, 3.9 FP/g, started 0 | 12 GP, 15.7 min, 9.6 FP/g, started 0 | 11.0 | Free agent |

## Dejounte Murray (31.2): NO → PHX (03 Dec)

- ESPN: "Acquired G Dejounte Murray, a future second-round pick and a second-round pick swap from New Orleans in exchange for G Jalen Green."
- PG/SG · Waivers · rate **31.2** · season 30.6 (9) → 32.2 (8) · L7 — · L15 — · L30 13.7 (3) → 12.0 (2) · projected 39.0 · out, ESPN est. 10 Dec
- With NO: 9 GP, 31.4 min, 30.6 FP/g, started 9. With PHX: no games.

### The team he left: NO

- **Role vacated:** 9 GP, 31.4 min, 30.6 FP/g, started 9.
- **Since the trade** (10 games without him, against 0 with him):

| Teammate | Pos | League | Min without / with | FP/g without / with | Starts without | Rate |
|---|---|---|---|---|---:|---:|
| Jeremiah Fears | PG/SG | Cream Abdul-Yammar | 33.3 / 26.4 | 36.7 / 27.3 | 10 of 10 | 32.6 |
| Saddiq Bey | SF/PF | Free agent | 32.8 / 27.1 | 25.3 / 25.9 | 5 of 10 | 27.1 |
| Zion Williamson | PF/C | Melbourne poopoo | 33.8 / 30.9 | 46.4 / 40.0 | 8 of 8 | 43.0 |
| Jordan Poole | PG/SG | Free agent | 23.8 / 22.1 | 25.8 / 22.0 | 0 of 10 | 22.6 |
| Trey Murphy III | SG/SF | us | 33.0 / 32.5 | 37.7 / 36.8 | 5 of 6 | 36.1 |
| Herbert Jones | SF/PF | Free agent | 27.0 / 27.1 | 19.9 / 22.1 | 8 of 8 | 18.3 |
| Yves Missi | C | Free agent | 21.4 / 25.1 | 19.0 / 24.7 | 9 of 9 | 20.9 |
| Jalen Green | SG/SF | Free agent | 28.0 / 32.4 | 30.0 / 32.4 | 0 of 1 | 23.8 |

### The team he joined: PHX

- No long absence at his positions (PG/SG).
- **Depth at his positions**, last 10 games:

| Player | Pos | League | Role | Rate |
|---|---|---|---|---:|
| Devin Booker | PG/SG | Snow Time Lakers | 10 GP, 36.5 min, 36.6 FP/g, started 10 | 37.6 |
| Dillon Brooks | SG/SF | Free agent | 10 GP, 29.8 min, 29.6 FP/g, started 10 | 26.2 |
| Collin Gillespie | PG | Free agent | 10 GP, 25.9 min, 26.3 FP/g, started 2 | 27.0 |
| Jordan Goodwin | PG/SG | Free agent | 10 GP, 20.7 min, 20.0 FP/g, started 0 | 21.6 |
| Luke Kennard | SG | Free agent | 10 GP, 16.8 min, 10.7 FP/g, started 0 | 13.6 |
| Jamaree Bouyea | PG | Free agent | 3 GP, 6.3 min, 1.3 FP/g, started 0 | 7.7 |
| Pat Spencer | PG/SG | Free agent | 1 GP, 2.0 min, 0.0 FP/g, started 0 | 9.7 |

### Research

- **Verdict: no debut yet; the `return 2026-12-10` row holds** (*ESPN est.* 10 Dec). He was out Sun 6 @HOU with return-to-competition reconditioning; his last game was 11 Nov (left ankle sprain). The likeliest debut is **Thu 10 vs OKC**, not confirmed ([Arizona Sports, 5–6 Dec](https://arizonasports.com/nba/phoenix-suns/dejounte-murray-out-rockets); [SI, ~7 Dec](https://www.si.com/nba/suns/onsi/phoenix-suns-dejounte-murray-timeline-now-clear)).
- Whether he starts is undecided (SI); Arizona Sports expected him to "presumably start" beside Booker ([Arizona Sports, 3 Dec](https://arizonasports.com/nba/phoenix-suns/dejounte-murray-debut-suns)). No minutes limit reported, so no `role` row.
- **PHX without Green (Sun 6 @HOU):** Collin Gillespie started (32 min) and Khaman Maluach started (25 min) ([box score](https://www.basketball-reference.com/boxscores/202612060HOU.html)). Gillespie is up until Murray debuts, then down.
- **For this week's matchup:** he is on Cream Abdul-Yammar, our opponent. The plan counts him from Thu 10 (Thu 10, Sat 12).

## Jalen Green (23.8): PHX → NO (03 Dec)

- ESPN: "Acquired G Dejounte Murray, a future second-round pick and a second-round pick swap from New Orleans in exchange for G Jalen Green."
- SG/SF · Free agent · rate **23.8** · season 22.6 (21) · L7 25.5 (2) · L15 24.0 (6) · L30 23.0 (13) · projected 32.4 · active
- With PHX: 20 GP, 27.4 min, 22.2 FP/g, started 20. With NO: 1 GP, 28.0 min, 30.0 FP/g, started 0.

### The team he left: PHX

- **Role vacated:** 20 GP, 27.4 min, 22.2 FP/g, started 20.
- **Since the trade** (2 games without him, against 8 with him):

| Teammate | Pos | League | Min without / with | FP/g without / with | Starts without | Rate |
|---|---|---|---|---|---:|---:|
| Khaman Maluach | C | Free agent | 25.5 / 17.5 | 31.0 / 17.5 | 2 of 2 | 18.5 |
| Collin Gillespie | PG | Free agent | 30.5 / 24.8 | 39.0 / 23.1 | 2 of 2 | 27.0 |
| Ryan Dunn | SF/PF | Free agent | 15.5 / 11.1 | 21.0 / 9.0 | 0 of 2 | 14.8 |
| Jamaree Bouyea | PG | Free agent | 7.5 / 4.0 | -1.0 / 6.0 | 0 of 2 | 7.7 |
| Dillon Brooks | SG/SF | Free agent | 31.5 / 29.4 | 31.5 / 29.1 | 2 of 2 | 26.2 |
| Luke Kennard | SG | Free agent | 18.5 / 16.4 | 4.5 / 12.2 | 0 of 2 | 13.6 |
| Jordan Goodwin | PG/SG | Free agent | 21.5 / 20.5 | 15.0 / 21.2 | 0 of 2 | 21.6 |
| Koa Peat | PF | Free agent | 2.0 / 2.7 | 0.5 / 3.0 | 0 of 2 | 3.6 |

### The team he joined: NO

- No long absence at his positions (SF/SG).
- **Depth at his positions**, last 10 games:

| Player | Pos | League | Role | Rate |
|---|---|---|---|---:|
| Jeremiah Fears | PG/SG | Cream Abdul-Yammar | 10 GP, 33.3 min, 36.7 FP/g, started 10 | 32.6 |
| Trey Murphy III | SG/SF | us | 6 GP, 33.0 min, 37.7 FP/g, started 5 | 36.1 |
| Saddiq Bey | SF/PF | Free agent | 10 GP, 32.8 min, 25.3 FP/g, started 5 | 27.1 |
| Herbert Jones | SF/PF | Free agent | 8 GP, 27.0 min, 19.9 FP/g, started 8 | 18.3 |
| Jordan Poole | PG/SG | Free agent | 10 GP, 23.8 min, 25.8 FP/g, started 0 | 22.6 |
| Trendon Watford | SF/PF | Free agent | 5 GP, 20.0 min, 16.6 FP/g, started 1 | 16.0 |
| Bryce McGowens | SG | Free agent | 5 GP, 19.4 min, 22.4 FP/g, started 2 | 16.7 |
| Jaron Pierre Jr. | SG | Free agent | 4 GP, 16.2 min, 9.0 FP/g, started 0 | 10.3 |

- **Whose minutes he takes** (1 games with him, 9 before him): minutes before / with him.

  - Herbert Jones (18.3) (Free agent): 28.7 → 15.0 min
  - Yves Missi (20.9) (Free agent): 22.5 → 13.0 min
  - Jeremiah Fears (32.6) (Cream Abdul-Yammar): 34.2 → 25.0 min
  - Derik Queen (28.3) (Free agent): 22.2 → 15.0 min
  - Saddiq Bey (27.1) (Free agent): 33.4 → 27.0 min
  - Bryce McGowens (16.7) (Free agent): 20.5 → 15.0 min

### Research

- **Verdict: bench role, about the same minutes; one game is a small sample.** He debuted Mon 7 vs GS off the bench: 27:43, 19 points ([box score](https://www.basketball-reference.com/boxscores/202612070NOP.html); [On SI/Yahoo, 8 Dec](https://sports.yahoo.com/nba/articles/5-things-learned-jalen-greens-130004557.html)). He is the backup PG behind Jeremiah Fears and Trey Murphy III (36.1), with a possible path to a start ([Lindy's/Yahoo, 6 Dec](https://sports.yahoo.com/nba/articles/jalen-green-gets-candid-trade-170700176.html)).
- **NO after Murray:** Murray had been out since 11 Nov, so NO had already moved his minutes. Green takes Jordan Poole's (22.6) backup minutes ([FanSided, 3 Dec](https://fansided.com/nba/analyzing-the-new-look-pelicans-starting-lineup-and-rotation-with-jalen-green)); Poole played 21 min and Saddiq Bey 27 on Mon 7.
- **For us:** Murphy started Mon 7, so Green's minutes came from the bench, not from Murphy. At 23.8 Green is not a stream candidate.

## Nique Clifford (11.0): SAC → OKC (08 Nov)

- ESPN: "Traded G Nique Clifford to the Oklahoma City Thunder."
- SG/SF · Free agent · rate **11.0** · season 7.3 (20) → 7.7 (19) · L7 8.0 (1) · L15 7.4 (5) · L30 9.6 (12) · projected 20.8 · active
- With SAC: 8 GP, 6.2 min, 3.9 FP/g, started 0. With OKC: 12 GP, 15.7 min, 9.6 FP/g, started 0.

### The team he left: SAC

- **Role vacated:** 8 GP, 6.2 min, 3.9 FP/g, started 0. A small role: little opportunity opens.
- **Since the trade** (10 games without him, against 0 with him):

| Teammate | Pos | League | Min without / with | FP/g without / with | Starts without | Rate |
|---|---|---|---|---|---:|---:|
| De'Andre Hunter | SF/PF | Free agent | 36.4 / 27.6 | 28.2 / 23.9 | 9 of 9 | 24.6 |
| Darius Acuff Jr. | PG | Team Nic Kerr | 36.3 / 30.6 | 36.3 / 30.4 | 10 of 10 | 36.1 |
| Zach LaVine | SG/SF | Free agent | 32.8 / 32.8 | 32.2 / 32.0 | 4 of 4 | 30.5 |
| Keegan Murray | SF/PF | Free agent | 33.1 / 34.1 | 22.7 / 29.3 | 10 of 10 | 27.0 |
| Domantas Sabonis | PF/C | Team Nic Kerr | 30.0 / 34.8 | 39.4 / 46.7 | 10 of 10 | 40.6 |
| Precious Achiuwa | PF/C | Free agent | 18.6 / 24.3 | 18.4 / 24.1 | 2 of 8 | 26.1 |
| Malik Monk | PG/SG | Free agent | 18.1 / 26.2 | 18.7 / 27.7 | 1 of 7 | 17.8 |

### The team he joined: OKC

- **Long absences at his positions** (SF/SG):

| Player | Pos | Injury | ESPN est. | Min/g this season | FP/g |
|---|---|---|---|---:|---:|
| Jalen Williams (31.0) | SF/PF | Left Leg Fracture | 02 Mar | 31.7 | 26.3 |
| Cason Wallace (23.4 †) | PG/SG | Left Shoulder Surgery | 02 Mar | 16.3 | 18.7 |

- About **48 minutes a game** at his positions are out long-term (their season or last-season minutes).
- **Depth at his positions**, last 10 games:

| Player | Pos | League | Role | Rate |
|---|---|---|---|---:|
| Ajay Mitchell | PG/SG | Lauri Birds | 10 GP, 31.5 min, 30.5 FP/g, started 10 | 30.5 |
| Jared McCain | PG/SG | Free agent | 10 GP, 30.2 min, 22.6 FP/g, started 6 | 21.1 |
| Kenrich Williams | SF | Free agent | 10 GP, 24.0 min, 27.7 FP/g, started 3 | 21.2 |
| Alex Caruso | PG/SG | Free agent | 7 GP, 22.7 min, 29.0 FP/g, started 1 | 24.8 |
| Micah Peavy | SF | Free agent | 9 GP, 18.7 min, 12.7 FP/g, started 5 | 11.4 |
| Josh Dix | SG | Waivers | 3 GP, 17.7 min, 14.3 FP/g, started 0 | 9.0 |
| Brooks Barnhizer | SF | Free agent | 6 GP, 6.5 min, 7.3 FP/g, started 0 | 6.2 |

- **Whose minutes he takes** (9 games with him, 1 before him): minutes before / with him.

  - Alex Caruso (24.8) (Free agent): 30.0 → 21.5 min
  - Ajay Mitchell (30.5) (Lauri Birds): 36.0 → 31.0 min
  - Kenrich Williams (21.2) (Free agent): 27.0 → 23.7 min
  - Jared McCain (21.1) (Free agent): 33.0 → 29.9 min
  - Isaiah Hartenstein (31.1) (Melbourne poopoo): 30.0 → 27.6 min
  - Shai Gilgeous-Alexander (51.3) (Matt Wright's Foxies): 38.0 → 35.6 min

### Research

- **Verdict (carried from the 8 Dec 05:57 UTC run, under 24 hours old; nothing newer found): role gone, not a pickup.** OKC sent him to the G League on Sat 5 Dec and recalled him the same day ([CBS/RotoWire, 5 Dec](https://www.cbssports.com/fantasy/basketball/news/thunders-nique-clifford-assigned-to-g-league/); [Athlon via Yahoo, 6 Dec](https://sports.yahoo.com/nba/articles/thunder-recall-nique-clifford-first-142347644.html)). He was a DNP-CD Sun 6 vs LAL ([ESPN box score, 6 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937101)).
- **Other moves, 3–8 Dec:** no rotation player traded or released. Two non-rotation waivers: SAC waived Mason Plumlee ([RotoWire, 7 Dec](https://www.rotowire.com/basketball/headlines/mason-plumlee-news-waived-by-kings-542689)) and WSH waived two-way Reece Beekman. Many players become trade-eligible on 15 Dec.

## Sources

- ESPN's NBA transactions feed (`site.api.espn.com/apis/site/v2/sports/basketball/nba/transactions`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-12-08 19:34 UTC.

**Research (checked Tue 8 Dec 2026, about 2:45 PM ET):** links are inline above; the Clifford findings carry forward from the 05:57 UTC run.
