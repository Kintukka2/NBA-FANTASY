# Trade watch: 03 Dec 2026

- Generated 2026-12-03 06:03 UTC by `council/trade_watch.py`. This is **data, not a verdict**: each trade is a question for the research step.
- **Trades read:** ESPN's NBA transactions feed, 03 Nov to 03 Dec (30 days). 1 traded player is in the league pool (rostered, free agent or waivers).
- **Team he left:** his role there, and who has taken his minutes since (games without him against games with him, from ESPN's box scores). **Team he joined:** long absences at his positions (ESPN expects them out more than 7 days), the depth there, and whose minutes he takes.
- **Rate** is the weighted, outlier-adjusted rate (`council/gamelog.py`). L7 / L15 / L30 are FP/g over the last 7, 15 and 30 days, games in brackets.

## What it means for us

- **Pickup: Jalen Green (NO, free agent).** His opportunity is up only slightly: neither a start nor his minutes is confirmed, he has an illness (day-to-day, no timetable reported, *ESPN est. 7 Dec*), and the trade isn't official yet.
  - Rate 22.8. Season 22.2 (20), L7 19.5 (4), L15 25.6 (7), L30 23.4 (16), projected 32.4.
  - Next week New Orleans plays Mon 7, Thu 10 and Sun 13. We are already overfull on Thu 10.
  - In `council/matchup.py --next`, with this week's 2 leftover adds spent as pre-loads, he is the weakest option:

    | Pre-loads | Keep | 2 adds next week | 4 adds next week |
    |---|---:|---:|---:|
    | Barlow → Melton, George → Bassey | 1296 | 1365 | 1397 |
    | Barlow → Green, George → Bassey | 1283 | 1339 | 1366 |
    | Barlow → Green, George → Melton | 1274 | 1333 | 1369 |
    | Barlow → streamer → Green, keep George | 1245 | 1320 | 1366 |

  - Every run uses Kawhi off IR for Duren, `--beam 30 --min-minutes 16`, and `--rotate` of the pre-loads and Buzelis. Details are in `docs/analysis/20261203b-matchup8.md`.
  - With 3 or more adds, the optimiser drops Green on Mon 7.
- **No threat to our players.** Trey Murphy III's role is unchanged. His L7 is 43.7 (3) against a season of 33.8 (14), on minutes (34.7 against 33.1).
- **Cream Abdul-Yammar:**
  - Dejounte Murray moves to Phoenix. He is ramping up from his ankle (no timetable reported, *ESPN est. 6 Dec*), and his likely debut is Thu 10.
  - Jeremiah Fears keeps his minutes with slightly fewer shots.
- **Overrides added:**
  - `team` rows for Jalen Green (NO) and Dejounte Murray (PHX), until 17 Dec. ESPN's fantasy feed still lists them with their old teams.
  - `team` is a new override kind: `council/matchup.py` uses the new team's schedule.
  - No `role` row for Green until a start or a minutes figure is reported.

## Summary

| Date | Player | From → To | Role before | Role since | Rate | League |
|---|---|---|---|---|---:|---|
| 08 Nov | **Nique Clifford** | SAC → OKC | 8 GP, 6.2 min, 3.9 FP/g, started 0 | 12 GP, 15.7 min, 9.6 FP/g, started 0 | 10.0 | Free agent |

## Nique Clifford: SAC → OKC (08 Nov)

- ESPN: "Traded G Nique Clifford to the Oklahoma City Thunder."
- SG/SF · Free agent · rate **10.0** · season 7.3 (20) · L7 9.8 (4) · L15 10.4 (8) · L30 8.5 (15) · projected 20.8 · active
- With SAC: 8 GP, 6.2 min, 3.9 FP/g, started 0. With OKC: 12 GP, 15.7 min, 9.6 FP/g, started 0.

### The team he left: SAC

- **Role vacated:** 8 GP, 6.2 min, 3.9 FP/g, started 0. A small role: little opportunity opens.
- **Since the trade** (10 games without him, against 0 with him):

| Teammate | Pos | League | Min without / with | FP/g without / with | Starts without | Rate |
|---|---|---|---|---|---:|---:|
| De'Andre Hunter | SF/PF | Free agent | 37.0 / 27.6 | 26.8 / 23.9 | 9 of 9 | 24.3 |
| Darius Acuff Jr. | PG | Team Nic Kerr | 36.1 / 30.6 | 35.7 / 30.4 | 10 of 10 | 39.5 |
| Zach LaVine | SG/SF | Free agent | 33.4 / 32.8 | 32.6 / 32.0 | 5 of 5 | 31.7 |
| Keegan Murray | SF/PF | Free agent | 33.5 / 34.1 | 23.0 / 29.3 | 10 of 10 | 21.6 |
| Domantas Sabonis | PF/C | Team Nic Kerr | 30.5 / 34.8 | 42.1 / 46.7 | 10 of 10 | 40.9 |
| Precious Achiuwa | PF/C | Free agent | 17.0 / 24.3 | 17.7 / 24.1 | 1 of 7 | 21.4 |
| Malik Monk | PG/SG | Free agent | 18.1 / 26.2 | 18.6 / 27.7 | 1 of 8 | 18.2 |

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
| Ajay Mitchell | PG/SG | Lauri Birds | 9 GP, 31.0 min, 29.0 FP/g, started 9 | 31.4 |
| Jared McCain | PG/SG | Free agent | 10 GP, 30.0 min, 21.6 FP/g, started 6 | 19.6 |
| Kenrich Williams | SF | Free agent | 10 GP, 24.8 min, 29.4 FP/g, started 4 | 24.3 |
| Alex Caruso | PG/SG | Free agent | 7 GP, 22.3 min, 28.6 FP/g, started 0 | 29.9 |
| Micah Peavy | SF | Free agent | 8 GP, 19.8 min, 13.0 FP/g, started 5 | 11.8 |
| Brooks Barnhizer | SF | Free agent | 6 GP, 6.5 min, 7.3 FP/g, started 0 | 5.9 |

- **Whose minutes he takes** (10 games with him, 0 before him): minutes before / with him.


### Research

- **The trade:** an old one (8 Nov). The Hoops Rumors in-season tracker lists it as the season's only trade before 2 Dec ([Hoops Rumors, updated Nov](https://www.hoopsrumors.com/2026/11/2026-27-in-season-nba-trades.html)).
- **Verdict:** opportunity unchanged and small. He comes off the bench at 15.7 min and 9.6 FP/g with Oklahoma City. Season 7.3 (20), L7 9.8 (4), L15 10.4 (8), L30 8.5 (15), projected 20.8, rate 10.0. Not a pickup.

## Not yet in ESPN's feed: Jalen Green ↔ Dejounte Murray (2 Dec)

ESPN's transactions feed hasn't listed this trade. ESPN's injury feed already shows both players with their new teams, while its fantasy feed still shows the old ones. The `team` rows added to `council/news_overrides.csv` (below) give `council/matchup.py` the new schedules.

| Player | From → To | Season FP/g (GP) | L7 | L15 | L30 | Min: season / L7 | Projected | Rate | League | Status |
|---|---|---:|---:|---:|---:|---|---:|---:|---|---|
| **Jalen Green** | PHX → NO | 22.2 (20) | 19.5 (4) | 25.6 (7) | 23.4 (16) | 27.4 / 27.0 | 32.4 | 22.8 | Free agent | day-to-day (illness), ESPN est. 07 Dec |
| **Dejounte Murray** | NO → PHX | 30.6 (9) | — | — | 20.8 (5) | 31.4 / — | 39.0 | 26.7 | Cream Abdul-Yammar | out (left ankle), ESPN est. 06 Dec |

*From `python council/form.py`, 3 Dec 06:08 UTC.*

### Research

- **The trade:** Phoenix sends Jalen Green to New Orleans for Dejounte Murray, a 2033 second-round pick and a 2032 second-round swap. New Orleans also gets $3M in cash ([ESPN, 2 Dec](https://www.espn.com/nba/story/_/id/50670615/sources-suns-trading-jalen-green-pels-dejounte-murray); [Hoops Rumors, 2 Dec](https://hoopsrumors.com/2026/12/suns-trading-jalen-green-to-pelicans-for-dejounte-murray-draft-picks.html)).
  - It was agreed late Wed 2 Dec and was "not officially announced" by the AP's morning report on 3 Dec ([AP, 3 Dec](https://wsbtv.com/sports/suns-acquire-veteran/UFHNVE6OXY5U5K7T7JCLBU6L6I)). Devin Booker confirmed it after the Kings game ([Arizona Republic via Yahoo, 3 Dec](https://sports.yahoo.com/nba/articles/booker-confirms-suns-trading-jalen-052837461.html)).
  - **Why:** Murray requested a trade on 13 Nov. Green was averaging career lows (13.1 points in 27.3 min over 20 starts), and Phoenix's usual starting five had the league's worst plus-minus, −68 ([USA Today via Yahoo, 3 Dec](https://sports.yahoo.com/nba/articles/dejounte-murray-jalen-green-trade-051324455.html); [ESPN, 2 Dec](https://www.espn.com/nba/story/_/id/50670615/sources-suns-trading-jalen-green-pels-dejounte-murray)).
- **Green's new role:** ESPN expects him "to return to his natural position at shooting guard alongside" Jeremiah Fears ([ESPN, 2 Dec](https://www.espn.com/nba/story/_/id/50670615/sources-suns-trading-jalen-green-pels-dejounte-murray)). No start is confirmed:
  - Rotoworld says starting "may not be the case in New Orleans" ([NBC Sports, 3 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-03/jalen-green-headed-to-pelicans-for-dejounte-murray)).
  - CBS says he "will have to earn minutes" ([CBS, 3 Dec](https://www.cbssports.com/fantasy/basketball/news/pelicans-jalen-green-traded-to-new-orleans/)).
  - **Debut:** none reported. The earliest is Mon 7 Dec vs GS, once the trade clears and his illness passes. Illness: no timetable reported, *ESPN est. 7 Dec*.
  - New Orleans plays Mon 7, Thu 10 and Sun 13 next week.
- **The team he joined (NO):**
  - **Bryce McGowens** made the spot starts, with 22 points on 2 Dec ([Bleacher Report, 2 Dec](https://bleacherreport.com/articles/25540755-luka-dominates-lakers-win-vs-pelicans-box-score-stats-highlights-zion-reaves-top-players)). He has the most to lose: L7 31.0 (3) is 15.7 over his season of 15.3 (11), on 25.3 min against 14.2, because of the injuries; L15 24.5 (4), L30 17.2 (8), rate 23.4.
  - **Jordan Poole** fills "a similar role to Green" ([NBC Sports, 3 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-03/jalen-green-headed-to-pelicans-for-dejounte-murray)). Down. Season 22.2 (17), L7 19.2 (4), L15 26.1 (8), L30 23.7 (13), rate 22.5.
  - **Herb Jones** (right knee tendinitis) and **Bennedict Mathurin** (left plantar fasciitis) were questionable on 1 Dec ([Pelicans.com, 1 Dec](https://www.nba.com/pelicans/news/pelicans-vs-lakers-injury-report-game-preview-12-2-2026)). Neither has a timetable reported; *ESPN est. 7 Dec* for both. Their return squeezes the wings further.
- **The team he left (PHX):**
  - **Collin Gillespie** started in Green's place, with 17 points in 29 min ([Arizona Sports, 2 Dec](https://arizonasports.com/nba/phoenix-suns/suns-starting-lineup-green-out)). Rotoworld expects his value to take "the most significant hit" once Murray plays ([NBC Sports, 3 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-03/shams-pelicans-trade-dejounte-murray-to-suns)). Season 24.7 (21), L7 24.2 (5), L15 24.1 (8), L30 23.1 (17), rate 24.5.
  - **Murray** reports Thursday and is expected to start, sharing minutes with Gillespie ([Hoops Rumors, 2 Dec](https://hoopsrumors.com/2026/12/suns-trading-jalen-green-to-pelicans-for-dejounte-murray-draft-picks.html)).
    - His left ankle sprain has kept him out since 11 Nov ([Rotoballer, 3 Dec](https://www.rotoballer.com/player-news/dejounte-murray-traded-to-the-suns/2011038)). No timetable reported; *ESPN est. 6 Dec*.
    - The earliest game is Sun 6 Dec @HOU. Thu 10 vs OKC is more likely.
  - **Devin Booker** (Snow Time Lakers) loses some on-ball work ([NBC Sports, 3 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-03/shams-pelicans-trade-dejounte-murray-to-suns)). Season 39.1 (21), L7 35.6 (5), L15 37.0 (8), L30 39.4 (17), rate 37.5.
- **Verdict:**
  - **Green:** up slightly, for the season. He moves back to shooting guard on a thin team, but neither a start nor his minutes is confirmed, so there is no `role` row. Rate 22.8.
  - **Murray:** up. He is ramping up from the ankle, so Thu 10 is the likely debut.
  - **Trey Murphy III (ours):** unchanged. Green plays another position. Season 33.8 (14), L7 43.7 (3), L15 38.8 (5), L30 38.4 (8), rate 39.9. His L7 is 9.9 over his season on minutes (34.7 against 33.1). He was listed probable with patellar tendinopathy on 1 Dec ([Pelicans.com, 1 Dec](https://www.nba.com/pelicans/news/pelicans-vs-lakers-injury-report-game-preview-12-2-2026)).
  - **Jeremiah Fears (Cream):** minutes unchanged, slightly fewer shots. Season 33.3 (23), L7 33.0 (4), L15 34.9 (8), L30 35.0 (17), rate 33.5.
  - **Poole and McGowens:** down. **Gillespie:** down once Murray plays.

### Other moves (25 Nov – 3 Dec)

No other trade was reported, agreed or official ([Hoops Rumors tracker](https://www.hoopsrumors.com/2026/11/2026-27-in-season-nba-trades.html); [Basketball-Reference](https://www.basketball-reference.com/leagues/NBA_2027_transactions.html)).

- **Kevin Porter Jr.** signed with ORL on 25 Nov ([Magic, 25 Nov](https://www.nba.com/magic/news/orlando-magic-sign-free-agent-kevin-porter-jr-20261125)). He played 13 min in his debut, and Rotoworld rates him not worth rostering ([NBC Sports, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/kevin-porter-jr-plays-13-minutes-in-magic-debut)).
- **Cam Thomas** signed with UTAH and **Tony Bradley** was waived, officially on 30 Nov ([Jazz, 30 Nov](https://www.nba.com/jazz/news/utah-jazz-waive-tony-bradley)).
  - Thomas played 16 min off the bench in his debut ([Hoops Rumors, 2 Dec](https://www.hoopsrumors.com/2026/12/jazz-notes-thomas-nurkic-peterson.html)).
  - Bradley played 9.3 min a game, so his release frees nothing.
  - The script had listed Thomas as waived because ESPN's feed names both players in one line. It now reads only the clause that says "waived".
- **Washington** fired Brian Keefe on 28 Nov and named Adam Caporn interim coach ([Basketball-Reference](https://www.basketball-reference.com/leagues/NBA_2027_transactions.html)).

## Sources

- ESPN's NBA transactions feed (`site.api.espn.com/apis/site/v2/sports/basketball/nba/transactions`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-12-03 06:03 UTC.
- [Hoops Rumors, updated Nov](https://www.hoopsrumors.com/2026/11/2026-27-in-season-nba-trades.html)
- [ESPN, 2 Dec](https://www.espn.com/nba/story/_/id/50670615/sources-suns-trading-jalen-green-pels-dejounte-murray)
- [Hoops Rumors, 2 Dec](https://hoopsrumors.com/2026/12/suns-trading-jalen-green-to-pelicans-for-dejounte-murray-draft-picks.html)
- [AP, 3 Dec](https://wsbtv.com/sports/suns-acquire-veteran/UFHNVE6OXY5U5K7T7JCLBU6L6I)
- [Arizona Republic via Yahoo, 3 Dec](https://sports.yahoo.com/nba/articles/booker-confirms-suns-trading-jalen-052837461.html)
- [USA Today via Yahoo, 3 Dec](https://sports.yahoo.com/nba/articles/dejounte-murray-jalen-green-trade-051324455.html)
- [NBC Sports, 3 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-03/jalen-green-headed-to-pelicans-for-dejounte-murray)
- [CBS, 3 Dec](https://www.cbssports.com/fantasy/basketball/news/pelicans-jalen-green-traded-to-new-orleans/)
- [Bleacher Report, 2 Dec](https://bleacherreport.com/articles/25540755-luka-dominates-lakers-win-vs-pelicans-box-score-stats-highlights-zion-reaves-top-players)
- [Pelicans.com, 1 Dec](https://www.nba.com/pelicans/news/pelicans-vs-lakers-injury-report-game-preview-12-2-2026)
- [Arizona Sports, 2 Dec](https://arizonasports.com/nba/phoenix-suns/suns-starting-lineup-green-out)
- [NBC Sports, 3 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-03/shams-pelicans-trade-dejounte-murray-to-suns)
- [Rotoballer, 3 Dec](https://www.rotoballer.com/player-news/dejounte-murray-traded-to-the-suns/2011038)
- [Basketball-Reference](https://www.basketball-reference.com/leagues/NBA_2027_transactions.html)
- [Magic, 25 Nov](https://www.nba.com/magic/news/orlando-magic-sign-free-agent-kevin-porter-jr-20261125)
- [NBC Sports, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/kevin-porter-jr-plays-13-minutes-in-magic-debut)
- [Jazz, 30 Nov](https://www.nba.com/jazz/news/utah-jazz-waive-tony-bradley)
- [Hoops Rumors, 2 Dec](https://www.hoopsrumors.com/2026/12/jazz-notes-thomas-nurkic-peterson.html)
