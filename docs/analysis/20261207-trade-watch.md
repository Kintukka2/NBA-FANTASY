# Trade watch: 06 Dec 2026

- Generated 2026-12-07 04:22 UTC by `council/trade_watch.py`. This is **data, not a verdict**: each trade is a question for the research step.
- **Trades read:** ESPN's NBA transactions feed, 06 Nov to 06 Dec (30 days). 3 traded players are in the league pool (rostered, free agent or waivers).
- **Team he left:** his role there, and who has taken his minutes since (games without him against games with him, from ESPN's box scores). **Team he joined:** long absences at his positions (ESPN expects them out more than 7 days), the depth there, and whose minutes he takes.
- **Rate** is the weighted, outlier-adjusted rate (`council/gamelog.py`). L7 / L15 / L30 are FP/g over the last 7, 15 and 30 days, games in brackets.

## Summary

| Date | Player | From → To | Role before | Role since | Rate | League |
|---|---|---|---|---|---:|---|
| 03 Dec | **Dejounte Murray** | NO → PHX | 9 GP, 31.4 min, 30.6 FP/g, started 9 | no games | 23.5 | Cream Abdul-Yammar |
| 03 Dec | **Jalen Green** | PHX → NO | 20 GP, 27.4 min, 22.2 FP/g, started 20 | no games | 22.1 | Free agent |
| 08 Nov | **Nique Clifford** | SAC → OKC | 8 GP, 6.2 min, 3.9 FP/g, started 0 | 12 GP, 15.7 min, 9.6 FP/g, started 0 | 10.9 | Free agent |

## Dejounte Murray: NO → PHX (03 Dec)

- ESPN: "Acquired G Dejounte Murray, a future second-round pick and a second-round pick swap from New Orleans in exchange for G Jalen Green."
- PG/SG · Cream Abdul-Yammar · rate **23.5** · season 30.6 (9) · L7 — · L15 — · L30 14.5 (4) · projected 39.0 · out, ESPN est. 10 Dec
- With NO: 9 GP, 31.4 min, 30.6 FP/g, started 9. With PHX: no games.

### The team he left: NO

- **Role vacated:** 9 GP, 31.4 min, 30.6 FP/g, started 9.
- No game yet since the trade. His teammates at PG/SG, last 10 games:

| Teammate | Pos | League | Role | Rate |
|---|---|---|---|---:|
| Jeremiah Fears | PG/SG | Cream Abdul-Yammar | 10 GP, 34.1 min, 36.3 FP/g, started 10 | 35.9 |
| Trey Murphy III | SG/SF | us | 5 GP, 33.6 min, 38.8 FP/g, started 4 | 38.3 |
| Jordan Poole | PG/SG | Free agent | 10 GP, 24.1 min, 25.7 FP/g, started 0 | 21.3 |
| Bryce McGowens | SG | Free agent | 4 GP, 20.5 min, 24.5 FP/g, started 2 | 23.8 |
| Jaron Pierre Jr. | SG | Free agent | 5 GP, 17.6 min, 12.0 FP/g, started 0 | 9.3 |
| AJ Johnson | SG | Free agent | 2 GP, 7.0 min, -0.5 FP/g, started 0 | 1.1 |
| Bennedict Mathurin | SG/SF | Free agent | 1 GP, 6.0 min, -1.0 FP/g, started 0 | 2.8 |

### The team he joined: PHX

- No long absence at his positions (PG/SG).
- **Depth at his positions**, last 10 games:

| Player | Pos | League | Role | Rate |
|---|---|---|---|---:|
| Devin Booker | PG/SG | Snow Time Lakers | 10 GP, 36.5 min, 36.6 FP/g, started 10 | 36.8 |
| Dillon Brooks | SG/SF | Free agent | 10 GP, 29.8 min, 29.6 FP/g, started 10 | 28.0 |
| Collin Gillespie | PG | Free agent | 10 GP, 25.9 min, 26.3 FP/g, started 2 | 26.7 |
| Jordan Goodwin | PG/SG | Free agent | 10 GP, 20.7 min, 20.0 FP/g, started 0 | 18.5 |
| Luke Kennard | SG | Free agent | 10 GP, 16.8 min, 10.7 FP/g, started 0 | 11.1 |
| Jamaree Bouyea | PG | Free agent | 3 GP, 6.3 min, 1.3 FP/g, started 0 | 2.3 |
| Pat Spencer | PG/SG | Free agent | 1 GP, 2.0 min, 0.0 FP/g, started 0 | 2.9 |

### Research

- **Verdict: no debut yet. The `return 2026-12-10` row holds** (*ESPN est.* 10 Dec; target reported for Thu 10 vs OKC). The background is in [the 5 Dec research](20261205-trade-watch.md).
- He did not debut Sun 6 @HOU. He was questionable for "return-to-competition reconditioning", then ruled out. The Suns are **targeting Thu 10 vs OKC** per John Gambadoro ([Arizona Sports, 5 Dec, updated 6 Dec](https://arizonasports.com/nba/phoenix-suns/dejounte-murray-out-rockets)). ESPN's box score lists him Out, "Not Injury Related" ([ESPN box score, 6 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937096)).
- Ott: "He hasn't played since November 11, so making sure everything's good there." The schedule break lets them get him into the gym with the group ([Hoops Rumors, 6 Dec](https://www.hoopsrumors.com/2026/12/injury-notes-furphy-powell-d-murray-harris-monk-thybulle.html), citing Duane Rankin).
- **Role:** no minutes cap or starting decision has been reported. Early reports have him sharing guard minutes with Gillespie ([SSBCrack, 6 Dec](https://news.ssbcrack.com/suns-face-rockets-after-jalen-green-dejounte-murray-trade-with-rotation-questions-looming/)). That isn't enough for a `role` row.
- **Phoenix without him Sun 6** (one game, small sample): Gillespie started (32 min, 12/6/8, 2 stl), Brooks scored 32 in 36 min, and Goodwin (16 min) and Kennard (14) were scoreless ([ESPN box score, 6 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937096)).
- **For this week's matchup:** he is on Cream Abdul-Yammar. The plan counts him from Thu 10 (Thu 10, Sat 12), at a rate of 23.5 that rests on his 4 games in the last 30 days.

## Jalen Green: PHX → NO (03 Dec)

- ESPN: "Acquired G Dejounte Murray, a future second-round pick and a second-round pick swap from New Orleans in exchange for G Jalen Green."
- SG/SF · Free agent · rate **22.1** · season 22.2 (20) · L7 20.0 (2) · L15 22.8 (5) · L30 22.6 (13) · projected 32.4 · active
- With PHX: 20 GP, 27.4 min, 22.2 FP/g, started 20. With NO: no games.

### The team he left: PHX

- **Role vacated:** 20 GP, 27.4 min, 22.2 FP/g, started 20.
- **Since the trade** (2 games without him, against 8 with him):

| Teammate | Pos | League | Min without / with | FP/g without / with | Starts without | Rate |
|---|---|---|---|---|---:|---:|
| Khaman Maluach | C | Free agent | 25.5 / 17.5 | 31.0 / 17.5 | 2 of 2 | 22.2 |
| Collin Gillespie | PG | Free agent | 30.5 / 24.8 | 39.0 / 23.1 | 2 of 2 | 26.7 |
| Ryan Dunn | SF/PF | Free agent | 15.5 / 11.1 | 21.0 / 9.0 | 0 of 2 | 14.7 |
| Jamaree Bouyea | PG | Free agent | 7.5 / 4.0 | -1.0 / 6.0 | 0 of 2 | 2.3 |
| Dillon Brooks | SG/SF | Free agent | 31.5 / 29.4 | 31.5 / 29.1 | 2 of 2 | 28.0 |
| Luke Kennard | SG | Free agent | 18.5 / 16.4 | 4.5 / 12.2 | 0 of 2 | 11.1 |
| Jordan Goodwin | PG/SG | Free agent | 21.5 / 20.5 | 15.0 / 21.2 | 0 of 2 | 18.5 |
| Koa Peat | PF | Free agent | 2.0 / 2.7 | 0.5 / 3.0 | 0 of 2 | 1.9 |

### The team he joined: NO

- No long absence at his positions (SF/SG).
- **Depth at his positions**, last 10 games:

| Player | Pos | League | Role | Rate |
|---|---|---|---|---:|
| Saddiq Bey | SF/PF | Free agent | 10 GP, 34.2 min, 26.9 FP/g, started 6 | 25.1 |
| Jeremiah Fears | PG/SG | Cream Abdul-Yammar | 10 GP, 34.1 min, 36.3 FP/g, started 10 | 35.9 |
| Trey Murphy III | SG/SF | us | 5 GP, 33.6 min, 38.8 FP/g, started 4 | 38.3 |
| Herbert Jones | SF/PF | Free agent | 8 GP, 28.5 min, 18.9 FP/g, started 8 | 16.3 |
| Jordan Poole | PG/SG | Free agent | 10 GP, 24.1 min, 25.7 FP/g, started 0 | 21.3 |
| Bryce McGowens | SG | Free agent | 4 GP, 20.5 min, 24.5 FP/g, started 2 | 23.8 |
| Trendon Watford | SF/PF | Free agent | 4 GP, 20.5 min, 17.8 FP/g, started 1 | 18.3 |
| Jaron Pierre Jr. | SG | Free agent | 5 GP, 17.6 min, 12.0 FP/g, started 0 | 9.3 |

### Research

- **Verdict: cleared, and his debut is expected Mon 7 vs GS. Starting isn't announced. No `role` row** until a minutes figure or a coach statement.
- The illness has cleared. He is off the Pelicans' Mon 7 report ([CBS/RotoWire, 6 Dec](https://www.cbssports.com/fantasy/basketball/news/pelicans-jalen-green-will-make-pelicans-debut-monday/); [Heavy, 6 Dec](https://heavy.com/sports/nba/golden-state-warriors/jalen-green-update-pelicans-matchup/)). Mosley: "I plan on him making his debut Monday" ([Eichenhofer on X, 5 Dec](https://x.com/Jim_Eichenhofer/status/2129295487669023182); [NBC Sports, 5 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-05/jalen-green-expected-to-make-pelicans-debut-monday)).
- **Start or bench:** Heavy says Mosley hasn't decided. NBC says he will "likely start", sending Herb Jones and Bryce McGowens to the bench ([NBC Sports, 5 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-05/jalen-green-expected-to-make-pelicans-debut-monday)). Jones (knee) is off the report but "will likely come off the bench" ([NBC Sports, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/herb-jones-knee-removed-from-injury-report)).
- **Who loses minutes:** McGowens, who started the last two games only because others were out, is "earning the coaching staff's trust" ([Hoops Rumors, 6 Dec](https://www.hoopsrumors.com/2026/12/fischers-latest-green-mathurin-turner-lopez-love-warriors.html)). Jordan Poole is bench either way ([RotoWire, 6 Dec](https://www.rotowire.com/basketball/headlines/jalen-green-news-will-make-pelicans-debut-monday-542536)).
- **Derik Queen (a streamer in our plan) is not affected.** Green doesn't play center. Queen's bench role holds with Missi healthy ([CBS/RotoWire, 2 Dec](https://www.cbssports.com/fantasy/basketball/news/pelicans-derik-queen-another-double-double-in-reserve-role/)). **Trey Murphy III (ours)** shares the wing with Green. Murphy is a fixed starter, so we watch his shots, not his minutes.
- Mathurin (day-to-day, foot) is a likely trade candidate from 15 Dec ([Hoops Rumors, 6 Dec](https://www.hoopsrumors.com/2026/12/fischers-latest-green-mathurin-turner-lopez-love-warriors.html)).

## Nique Clifford: SAC → OKC (08 Nov)

- ESPN: "Traded G Nique Clifford to the Oklahoma City Thunder."
- SG/SF · Free agent · rate **10.9** · season 7.3 (20) · L7 12.5 (2) · L15 9.7 (6) · L30 9.8 (13) · projected 20.8 · active
- With SAC: 8 GP, 6.2 min, 3.9 FP/g, started 0. With OKC: 12 GP, 15.7 min, 9.6 FP/g, started 0.

### The team he left: SAC

- **Role vacated:** 8 GP, 6.2 min, 3.9 FP/g, started 0. A small role: little opportunity opens.
- **Since the trade** (10 games without him, against 0 with him):

| Teammate | Pos | League | Min without / with | FP/g without / with | Starts without | Rate |
|---|---|---|---|---|---:|---:|
| De'Andre Hunter | SF/PF | Free agent | 36.4 / 27.6 | 28.2 / 23.9 | 9 of 9 | 28.6 |
| Darius Acuff Jr. | PG | Team Nic Kerr | 36.3 / 30.6 | 36.3 / 30.4 | 10 of 10 | 39.1 |
| Zach LaVine | SG/SF | Free agent | 32.8 / 32.8 | 32.2 / 32.0 | 4 of 4 | 28.9 |
| Keegan Murray | SF/PF | Free agent | 33.1 / 34.1 | 22.7 / 29.3 | 10 of 10 | 23.0 |
| Domantas Sabonis | PF/C | Team Nic Kerr | 30.0 / 34.8 | 39.4 / 46.7 | 10 of 10 | 36.6 |
| Precious Achiuwa | PF/C | Free agent | 18.6 / 24.3 | 18.4 / 24.1 | 2 of 8 | 22.1 |
| Malik Monk | PG/SG | Free agent | 18.1 / 26.2 | 18.7 / 27.7 | 1 of 7 | 21.0 |

### The team he joined: OKC

- **Long absences at his positions** (SF/SG):

| Player | Pos | Injury | ESPN est. | Min/g this season | FP/g |
|---|---|---|---|---:|---:|
| Jalen Williams | SF/PF | Left Leg Fracture | 02 Mar | 31.7 | 26.3 |
| Cason Wallace | PG/SG | Left Shoulder Surgery | 02 Mar | 16.3 | 18.7 |

- About **48 minutes a game** at his positions are out long-term (their season or last-season minutes).
- **Depth at his positions**, last 10 games:

| Player | Pos | League | Role | Rate |
|---|---|---|---|---:|
| Ajay Mitchell | PG/SG | Lauri Birds | 10 GP, 31.5 min, 30.5 FP/g, started 10 | 32.1 |
| Jared McCain | PG/SG | Free agent | 10 GP, 30.2 min, 22.5 FP/g, started 6 | 25.8 |
| Kenrich Williams | SF | Free agent | 10 GP, 24.0 min, 27.7 FP/g, started 3 | 22.4 |
| Alex Caruso | PG/SG | Free agent | 7 GP, 22.7 min, 29.0 FP/g, started 1 | 28.2 |
| Micah Peavy | SF | Free agent | 9 GP, 18.7 min, 12.7 FP/g, started 5 | 10.7 |
| Brooks Barnhizer | SF | Free agent | 6 GP, 6.5 min, 7.3 FP/g, started 0 | 6.0 |

- **Whose minutes he takes** (9 games with him, 1 before him): minutes before / with him.

  - Alex Caruso (Free agent): 30.0 → 21.5 min
  - Ajay Mitchell (Lauri Birds): 36.0 → 31.0 min
  - Kenrich Williams (Free agent): 27.0 → 23.7 min
  - Jared McCain (Free agent): 33.0 → 29.9 min
  - Isaiah Hartenstein (Melbourne poopoo): 30.0 → 27.6 min
  - Shai Gilgeous-Alexander (Matt Wright's Foxies): 38.0 → 35.6 min

### Research

- **Verdict: role gone, not a pickup.** OKC sent him to the G League on Sat 5 Dec and recalled him the same day ([CBS/RotoWire, 5 Dec](https://www.cbssports.com/fantasy/basketball/news/thunders-nique-clifford-assigned-to-g-league/); [Athlon via Yahoo, 6 Dec](https://sports.yahoo.com/nba/articles/thunder-recall-nique-clifford-first-142347644.html)). He was a **DNP-CD Sun 6 vs LAL** ([ESPN box score, 6 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937101)).
- OKC's guards are back. Ajay Mitchell started with 36 min and Caruso started with 30. Mara played 26, and Stirtz and Peavy took 10 each. His 5 Dec L7 bump came while Mitchell was out. He averages 11.9 min/g over 20 games (Athlon).

## Other trades and releases (05–07 Dec)

- **No new trades, and no release of a rotation player.** The last entry is the 3 Dec Murray–Green deal ([ESPN transactions](https://www.espn.com/nba/transactions); [Basketball-Reference](https://www.basketball-reference.com/leagues/NBA_2027_transactions.html); [Hoops Rumors](https://www.hoopsrumors.com/transactions)). Sacramento fired coach Doug Christie the same day.
- **Talks only** (Jake Fischer via [Hoops Rumors, 6 Dec](https://www.hoopsrumors.com/2026/12/fischers-latest-green-mathurin-turner-lopez-love-warriors.html)):
  - Mathurin is a candidate from 15 Dec.
  - A Myles Turner–Jakob Poeltl swap makes sense on paper. Turner is out at least 5 more weeks (MCL sprain).
  - Brook Lopez is a top deadline name, with Toronto interested.
  - None of this is an override.

## Sources

- ESPN's NBA transactions feed (`site.api.espn.com/apis/site/v2/sports/basketball/nba/transactions`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-12-07 04:22 UTC.

**Research (checked Sun 6 Dec 2026, US time):**

- [Arizona Sports, 5 Dec, updated 6 Dec](https://arizonasports.com/nba/phoenix-suns/dejounte-murray-out-rockets)
- [ESPN box score, 6 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937096)
- [Hoops Rumors, 6 Dec](https://www.hoopsrumors.com/2026/12/injury-notes-furphy-powell-d-murray-harris-monk-thybulle.html)
- [SSBCrack, 6 Dec](https://news.ssbcrack.com/suns-face-rockets-after-jalen-green-dejounte-murray-trade-with-rotation-questions-looming/)
- [CBS/RotoWire, 6 Dec](https://www.cbssports.com/fantasy/basketball/news/pelicans-jalen-green-will-make-pelicans-debut-monday/)
- [Heavy, 6 Dec](https://heavy.com/sports/nba/golden-state-warriors/jalen-green-update-pelicans-matchup/)
- [Eichenhofer on X, 5 Dec](https://x.com/Jim_Eichenhofer/status/2129295487669023182)
- [NBC Sports, 5 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-05/jalen-green-expected-to-make-pelicans-debut-monday)
- [NBC Sports, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/herb-jones-knee-removed-from-injury-report)
- [Hoops Rumors, 6 Dec](https://www.hoopsrumors.com/2026/12/fischers-latest-green-mathurin-turner-lopez-love-warriors.html)
- [RotoWire, 6 Dec](https://www.rotowire.com/basketball/headlines/jalen-green-news-will-make-pelicans-debut-monday-542536)
- [CBS/RotoWire, 2 Dec](https://www.cbssports.com/fantasy/basketball/news/pelicans-derik-queen-another-double-double-in-reserve-role/)
- [CBS/RotoWire, 5 Dec](https://www.cbssports.com/fantasy/basketball/news/thunders-nique-clifford-assigned-to-g-league/)
- [Athlon via Yahoo, 6 Dec](https://sports.yahoo.com/nba/articles/thunder-recall-nique-clifford-first-142347644.html)
- [ESPN box score, 6 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937101)
- [ESPN transactions](https://www.espn.com/nba/transactions)
- [Basketball-Reference](https://www.basketball-reference.com/leagues/NBA_2027_transactions.html)
- [Hoops Rumors](https://www.hoopsrumors.com/transactions)
