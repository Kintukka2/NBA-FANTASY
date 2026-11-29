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

## Since the last Slump Watch

Compared with [20261126-slump-watch.md](20261126-slump-watch.md). No games were played on Thu 26 Nov. The 11 games on Fri 27 Nov and the 5 on Sat 28 Nov were all final before this run ([ESPN scoreboard, 27 Nov](https://www.espn.com/nba/scoreboard/_/date/20261127); [ESPN scoreboard, 28 Nov](https://www.espn.com/nba/scoreboard/_/date/20261128)). Sunday's 10 games start at 3:30 PM ET with MIA@CLE ([ESPN scoreboard, 29 Nov](https://www.espn.com/nba/scoreboard/_/date/20261129)).

- **Our roster since the last report** (`council/roster.csv`): the 26 Nov ESPN sync, after that report, dropped Matas Buzelis and Brook Lopez and added Daniss Jenkins and Saddiq Bey. Today's sync dropped Myles Turner and added Jusuf Nurkic.
- **Joined the flagged list:** nobody.
- **Left it:** nobody. It is still 3 players on 2 teams:
  - LaMelo Ball, −12.1 → −12.1. He has not played since 25 Nov.
  - Josh Giddey, −11.6 → −11.6. He has not played since 25 Nov either.
  - Brandon Ingram, −17.0 → −14.8, after his third game back (Fri 27 Nov). His Rate went from 0.74 to 0.77, and his minutes from 26.5 to 28.3.
- **Gaps that moved 3+ FP/g:** none, in the flagged, near-the-line or trade tables. The largest moves:
  - Brandon Miller (Matt Wright's Foxies), −5.9 → −8.2;
  - Brandon Ingram, −17.0 → −14.8;
  - Alex Sarr (Team Nic Kerr), −7.1 → −8.0;
  - De'Aaron Fox (Matt Wright's Foxies), −8.7 → −9.5;
  - Jalen Johnson (Snow Time Lakers), −6.3 → −5.5.
- **Drivers:** unchanged. Ball and Giddey are under *minutes*, Ingram under *both*, and no near-the-line player changed driver.
- **Flagged and not active on ESPN:** on 26 Nov it was LaMelo Ball alone (Day-to-day, ESPN est. back 27 Nov). Today it is Josh Giddey (Day-to-day, ESPN est. back 01 Dec) and LaMelo Ball (**Out**, ESPN est. back 01 Dec).
- **Last 7 days lists:**
  - *Flagged, but within 10 over the last 7 days:* Josh Giddey is still the only name. His L7 went from 45.4 in 5 to 51.0 in 3, against a projection of 46.2.
  - *Not flagged, but 10+ under over the last 7 days:* 8 names on 26 Nov, 15 today.
    - **Joined (8):**
      - Anthony Black (us), L7 16.0 in 2 against a projection of 28.2;
      - Onyeka Okongwu (Cream Abdul-Yammar), 15.0 in 2 against 34.8;
      - James Harden (Team Nic Kerr), 26.5 in 2 against 42.1;
      - Pascal Siakam (Matt Wright's Foxies, in one of our offers), 26.5 in 4 against 41.1;
      - Jarrett Allen (Dr White Slong), 26.0 in 2 against 36.9;
      - Brandon Miller (Matt Wright's Foxies), 26.7 in 3 against 37.4;
      - Kyrie Irving (Snow Time Lakers), 33.7 in 3 against 44.2;
      - Desmond Bane (Cream Abdul-Yammar), 28.0 in 3 against 38.2.
    - **Left (1):** Cade Cunningham (us). His L7 is now 31.0 in 1 game (`form.py`), and the list needs 2.
    - **Still listed (7):**
      - De'Aaron Fox, 18.5 (2) → 17.5 (2);
      - Tyrese Maxey, 34.0 (3) → 28.6 (5), or 32.2 (4) without his dropped 27 Nov game;
      - Jaylen Brown, 22.5 (2) → 22.5 (2). He has not played since 25 Nov;
      - Alex Sarr, 25.2 (4) → 21.7 (3);
      - Luka Doncic, 38.0 (3) → 47.0 (2);
      - Derrick White, 25.7 (3) → 23.7 (3);
      - Michael Porter Jr., 21.2 (4) → 26.2 (4).
- **Near the line:** 19 names on 26 Nov, 20 today.
  - **Joined:**
    - Desmond Bane (Cream Abdul-Yammar), −5.7 (#8, efficiency, L7 28.0);
    - Austin Reaves (Cream Abdul-Yammar), −5.2 (#4, efficiency, L7 24.0).
  - **Left:** Trey Murphy III (us), −5.7 on 26 Nov.
  - **Changed team:** Matas Buzelis, whom we dropped on 26 Nov, is listed under Snow Time Lakers at −6.5 (#12, L7 30.8). On 26 Nov he was our #9 at −6.5 (L7 32.6).
  - Our near-the-line players are now Jalen Duren (−8.7) and Kawhi Leonard (−5.8), the same figures as on 26 Nov.
- **Under 2026, not under projection:**
  - **Joined:**
    - Alex Sarr (Team Nic Kerr), current 28.6 against 39.4 last season;
    - Tyrese Maxey (Team Nic Kerr), 42.2 against 52.8.
  - **Left:** Trey Murphy III (us). His season is now 33.0 (12) against 41.6 last season (`form.py`).
  - **Still listed:**
    - Jalen Duren, unchanged at 33.5;
    - Nikola Jokic, current 64.6 → 64.3, with his L15 at 63.7 (7) → 62.6 (7);
    - James Harden, current 35.0 → 35.0, with his L7 at 42.8 (4) → 26.5 (2).
- **ESPN status** (each injured player's timeline is under *Research*):
  - **In the report:**
    - LaMelo Ball: Day-to-day (ESPN est. 27 Nov) → **Out** (ESPN est. 01 Dec).
    - Josh Giddey: Active → Day-to-day (ESPN est. 01 Dec).
    - Anthony Black (us): Active → Day-to-day (ESPN est. 29 Nov).
  - **From `injuries.py` (29 Nov), for players outside today's tables:**
    - Cade Cunningham (us): Day-To-Day (ESPN est. 27 Nov) → Out, right knee (ESPN est. 30 Nov).
    - Jaylen Brown: day-to-day, left hamstring; his ESPN est. moved from 27 Nov to 01 Dec.
    - Joel Embiid: Day-To-Day for illness (ESPN est. 27 Nov, in the 26 Nov injury watch) → Day-To-Day for right foot plantar fasciitis (ESPN est. 01 Dec). He played Friday (41 FP in 28 min) and sat Saturday's second night for foot management ([Hoops Rumors, citing ESPN's Kris Rhim, 28 Nov](https://www.hoopsrumors.com/2026/11/atlantic-notes-sixers-injuries-lebron-robinson-walter-nets.html)); no timetable reported. PHI next plays Tue 1 Dec vs MEM.
    - Jalen Duren (us, Out, 30 Nov) and Kawhi Leonard (us, Out, 03 Dec) are unchanged.
    - Off the list:
      - Jalen Smith (us) played Sat 28 Nov;
      - De'Aaron Fox and Austin Reaves played Fri 27 Nov.
    - Also on today's list from the report's names:
      - Kyrie Irving (Out, left knee, ESPN est. 30 Nov);
      - Josh Hart (Day-To-Day, left calf, ESPN est. 29 Nov);
      - Damian Lillard (Out, right calf soreness, ESPN est. 01 Dec).
      - Hart played on Friday (32 min, [ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909326)). Lillard is out for Sunday against NO ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)). No timetable reported for either; Irving's entry is under *Research*.
- **Our pending trades:** there were 5 offers on 26 Nov and there are 5 today. All 5 are new. We proposed four, and Dr White Slong proposed one to us.
  - **New, proposed by us,** all expiring on 29 Nov:
    - Devin Booker (Snow Time Lakers), for Black and Smith; 09:44 UTC, the first to expire.
    - Pascal Siakam (Matt Wright's Foxies), for Smith and Black; 09:46 UTC.
    - Amen Thompson (Matt Wright's Foxies), for Smith and Black; 09:47 UTC. On 26 Nov we were offering Black and Leonard for him.
    - Stephon Castle (Melbourne poopoo), for Black; 09:49 UTC.
  - **New, proposed to us:** Donovan Mitchell (Dr White Slong, our opponent from Mon 30 Nov), for Jamal Murray. It expires 30 Nov 22:32 UTC.
  - **Gone (5):** all five of the 26 Nov offers. Each one's expiry time has passed. Our roster (`council/roster.csv`) shows no trade, so none was accepted.
    - Randle and White (Dr White Slong), due 27 Nov 01:17 UTC. Buzelis, who was in that offer, was dropped on 26 Nov.
    - Zion Williamson, due 27 Nov 01:47 UTC, and Jaden McDaniels, due 27 Nov 01:52 UTC (both Melbourne poopoo).
    - Giddey (Cream Abdul-Yammar), due 28 Nov 00:37 UTC.
    - Amen Thompson for Black and Leonard (Matt Wright's Foxies), due 28 Nov 03:57 UTC.
  - **Who appears most:**
    - Anthony Black is in 4 of the 5 offers, Jalen Smith in 3 and Jamal Murray in 1.
    - Kawhi Leonard, who was in all five offers on 26 Nov, is in none.

## Research

**Flagged:**

- **LaMelo Ball (MIN, Cream Abdul-Yammar, Out):** Minnesota downgraded him from questionable to out for Friday's NBA Cup game against Memphis, with a left ankle sprain (per Marc Stein). MIN lost 114-109 ([ClutchPoints via Yahoo Sports, 27 Nov](https://sports.yahoo.com/nba/articles/timberwolves-lamelo-ball-ruled-grizzlies-204228406.html); [ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909331)).
  - He is out again for Sunday at SAC, and "Ball's next chance to return will come against the Trail Blazers on Tuesday" ([CBS Sports, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/timberwolves-lamelo-ball-remains-out-sunday/)). The official report lists him Out with a left ankle sprain ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)).
  - No imaging result has been reported.
  - **Expected return:** no timetable reported; the earliest is Tue 1 Dec at POR (CBS); *ESPN est.* 01 Dec.
  - Without him on Friday, Ayo Dosunmu played 37 minutes and Bones Hyland 28 ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909331)).
  - From `form.py`: season 34.4 (19), L7 35.0 (3), L15 31.0 (7), L30 36.7 (14), Rate 34.6, projected 46.4. His L7 is within 5 of his season. The windows moved only as games rolled out.
- **Josh Giddey (CHI, Cream Abdul-Yammar, day-to-day):** He missed Saturday's 108-107 win over IND after waking up with soreness in his right ankle ([ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910048)).
  - The Bulls are being careful because he had arthroscopic surgery on that ankle in May.
  - Tiago Splitter: "It wasn't one particular play. It was just kind of an accumulation" ([Hoops Rumors, citing the Chicago Sun-Times, 28 Nov](https://www.hoopsrumors.com/2026/11/bulls-notes-williams-giddey-swain-trade-market.html)).
  - **Expected return:** no timetable reported; *ESPN est.* 01 Dec. CHI hosts NY on Tue 1 Dec ([ESPN scoreboard, 1 Dec](https://www.espn.com/nba/scoreboard/_/date/20261201)).
  - Tre Jones (36 min) and Buddy Hield (32 min) started in the backcourt in his place ([ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910048)).
  - From `form.py`: season 34.6 (18), L7 51.0 (3), L15 41.9 (8), L30 37.3 (13), Rate 43.3, projected 46.2.
    - His L7 is +16.4 over his season. It holds his 89-FP game of 22 Nov, in 41 minutes, with 24 and 40 FP after it (`gamelog.py`).
    - The report's L7 line gives 9.0 reb and 13.3 ast in 32.3 min, against 6.4, 9.2 and 28.6 for the season.
- **Brandon Ingram (LAC, Melbourne poopoo):** In his third game back, Fri 27 Nov against NO, he had 15 pts (6-15, 0-4 3PT, 3-4 FT), 5 reb, 3 ast, 3 stl and 3 TO in 32 min, 28 FP (`gamelog.py`) ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909335)).
  - LAC lost 105-104 in its NBA Cup group finale ([AP via CBS Los Angeles, 27 Nov](https://www.cbsnews.com/losangeles/news/pelicans-beat-clippers-105-104-in-nba-cup-group-finale-2/)).
  - His 32 minutes were his most in his three games back. I found no report of a minutes limit or of a date for full minutes.
  - From `form.py`: season, L7, L15 and L30 are all 23.7 (3); Rate 24.5; projected 38.5. Three games is still thin.
  - LAC plays at GS on Sun 29 Nov and at PHX on Tue 1 Dec ([ESPN scoreboard, 29 Nov](https://www.espn.com/nba/scoreboard/_/date/20261129)).

**Our players in the report:**

- **Cade Cunningham (DET, Out):** He missed Friday's 113-98 win over MIL ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909327)) and is out for Sunday against ORL with right knee tendinopathy. "How much time that will be is unknown" ([NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/cade-cunningham-knee-remains-out-sunday-vs-orl); [NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)).
  - J.B. Bickerstaff: "We want to give him some time to recover." He indicated Cunningham will likely miss more time, with DET playing back-to-back games on Sun 29 (ORL) and Mon 30 Nov (DEN). The quotes come via the Detroit Free Press's Omari Sankofa II ([Hoops Rumors, 28 Nov](https://www.hoopsrumors.com/2026/11/pistons-notes-nba-cup-harkless-cunningham-duren-robinson-thompson.html)).
  - **Expected return:** no timetable reported; *ESPN est.* 30 Nov. Monday's DEN game is the first day of our matchup.
  - From `form.py`: season 48.8 (15), L7 31.0 (1), small sample, L15 43.5 (4), L30 50.3 (10), Rate 42.1, projected 50.4.
    - His L7 is 17.8 under his season. It rests on one game, his 31 FP of 22 Nov (`gamelog.py`), a small sample. The knee is why that is his only game in the window.
  - **Daniss Jenkins (ours) runs the point:** he started Friday and had 13 pts (5-12, 3-9 3PT), 3 ast and 2 stl in 28 min, 24 FP ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909327)).
    - Rotoworld expects his role to grow while Cunningham is out ([NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/cade-cunningham-knee-remains-out-sunday-vs-orl)).
    - From `form.py`: season 29.8 (18), L7 28.7 (3), L15 30.7 (7), L30 31.1 (13), Rate 29.3.
- **Jalen Duren (DET, Out):** He was out on Friday and is out for Sunday with the right hamstring strain ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909327); [NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)).
  - DET assigned him to the Motor City Cruise on Saturday to practice, along with Duncan Robinson and Tolu Smith. Whether he will be available "remains uncertain" ([Heavy via Yahoo Sports, 28 Nov](https://sports.yahoo.com/nba/articles/pistons-jalen-duren-roster-move-190821267.html)).
  - Hoops Rumors counts 16 straight games missed ([Hoops Rumors, 28 Nov](https://www.hoopsrumors.com/2026/11/pistons-notes-nba-cup-harkless-cunningham-duren-robinson-thompson.html)).
  - **Expected return:** no timetable reported; *ESPN est.* 30 Nov. `council/news_overrides.csv` still has no Duren row.
  - From `form.py`: season 33.5 (2) → 44.0 (1), small sample; Rate 44.1, small sample. He has no game in his L7, L15 or L30.
- **Kawhi Leonard (TOR, Out):** I found nothing new since the Raptors' 24 Nov update. He was out Fri 27 Nov against BKN and is listed out for Sunday against DEN ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909329); [NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)).
  - **Expected return:** to be re-evaluated in one week from 24 Nov, around 1 Dec ([RotoWire, citing ESPN's Marc J. Spears, 24 Nov](https://rotowire.com/basketball/headlines/kawhi-leonard-injury-to-be-re-evaluated-in-one-week-540857); [Hoops Rumors, 24 Nov](https://www.hoopsrumors.com/2026/11/raptors-rule-out-kawhi-leonard-another-week.html)); *ESPN est.* 03 Dec.
  - From `form.py`: season 40.0 (2), small sample; Rate 43.3, small sample. He has no game in his L7, L15 or L30.
- **Anthony Black (ORL, day-to-day, in 4 of our 5 offers):** He was listed questionable, then ruled out, for Saturday at WSH with back soreness. He did some on-court work before the game ([Orlando Sentinel via Yahoo Sports, 27 Nov](https://sports.yahoo.com/nba/articles/magic-seek-better-result-wizards-232400287.html); [Hoops Rumors, citing the Orlando Sentinel's Jason Beede, 28 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-harper-fox-fears-black-davis-adams.html)).
  - At 1:30 AM ET Orlando had not yet submitted its report for Sunday at DET ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)).
  - **Expected return:** no timetable reported; *ESPN est.* 29 Nov.
  - Without him, ORL won 116-91 ([ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910046)):
    - Jalen Suggs started and had 11 pts, 8 reb and 11 ast in 28 min, 43 FP (`gamelog.py`).
    - Jevon Carter had 17 pts (5-7 3PT) in 26 min off the bench.
    - Kevin Porter Jr. did not play (reconditioning); details are in the trade watch.
  - From `form.py`: season 35.1 (14), L7 16.0 (2), small sample, L15 26.7 (6), L30 36.4 (12), Rate 26.5, projected 28.2.
    - His L7 is 19.1 under his season, on two games, a small sample. The causes are the 3-FP game of 24 Nov (2-8, 5 TO) and the back, not minutes (31.5 over L7, 32.9 for the season).
- **Jalen Smith (CHI, in 3 of our 5 offers):** He returned from his illness and started at center on Saturday against IND. He had 9 pts (2-9, 2-7 3PT), 12 reb, 3 ast and 1 blk in 30 min, 24 FP ([ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910048)). He is off ESPN's injury list.
  - From `form.py`: season 36.6 (16) → 38.3 (15), L7 38.7 (3), L15 42.2 (6), L30 37.7 (11) → 40.5 (10), Rate 39.0, projected 22.4.
- **Jamal Murray (DEN, in the Mitchell offer):** He had 36 pts (12-20, 9-10 FT), 5 reb, 1 ast and 3 stl in 35 min, 57 FP, in a 120-107 win at UTAH on Friday ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909334)).
  - From `form.py`: season 49.5 (17) → 52.1 (16), L7 58.7 (3), L15 48.9 (7), L30 51.2 (13), Rate 53.0, projected 43.9.
  - His L7 is +9.2 over his season. It holds his 90-FP game of 22 Nov, in 45 min, and Friday's 57 (`gamelog.py`), on more minutes (38.7 over L7, 36.8 for the season).
- **Trey Murphy III (NO, left the near-the-line list and the Under 2026 table):** He had 25 pts (9-16), 6 stl and 1 TO in 34 min, 54 FP, at LAC on Friday ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909335); [AP via CBS Los Angeles, 27 Nov](https://www.cbsnews.com/losangeles/news/pelicans-beat-clippers-105-104-in-nba-cup-group-finale-2/)).
  - He is not on Sunday's report at POR ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)).
  - The rest risk on Mon 30 Nov at SAC, the second night of the back-to-back and the first day of our matchup, stands. He sat the second night of the 20–21 Nov back-to-back ([NBC Sports, 23 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-23/trey-murphy-knee-good-to-go-monday-vs-suns)). I found no newer word.
  - From `form.py`: season 33.0 (12), L7 39.5 (2), small sample, L15 39.0 (3), L30 37.1 (8), Rate 38.2, projected 36.8. His L7 is +6.5 over his season, on two games, a small sample: Friday's 54 and 25 FP on 23 Nov.

**Our pending trades (players we would receive):**

- **Amen Thompson (HOU, Matt Wright's Foxies):** He had 20 pts (8-11), 5 reb and 5 ast in 26 min, 41 FP, in a 131-93 win over PHI on Saturday ([ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910050)).
  - From `form.py`: season 37.7 (19), L7 43.7 (3), L15 41.4 (7), L30 36.4 (14), Rate 40.9, projected 40.0.
  - His L7 is +6.0 over his season. The rise is production, since his minutes are down (30.0 over L7, 32.3 for the season); Saturday's 131-93 game was a blowout.
- **Pascal Siakam (IND, Matt Wright's Foxies, new offer):**
  - Fri 27 Nov vs PHI: 11 pts (3-14) in 25 min, 10 FP, in a 111-87 loss ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909328)).
  - Sat 28 Nov at CHI: 14 pts (6-14), 5 reb and 4 ast in 30 min, 19 FP ([ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910048)).
  - From `form.py`: season 36.5 (19), L7 26.5 (4), L15 30.5 (8), L30 35.2 (14), Rate 31.6, projected 41.1.
  - His L7 is 10.0 under his season. The cause is his shooting, not minutes (30.8 over L7, 31.9 for the season). I found no other reason.
- **Donovan Mitchell (CLE, Dr White Slong, offered to us for Murray):** CLE has not played since Wed 25 Nov, when he scored 60 FP in 34 min (`gamelog.py`). CLE hosts MIA on Sunday. He is not on ESPN's injury list.
  - From `form.py`: season 43.7 (18), L7 54.5 (2), small sample, L15 47.5 (6), L30 43.0 (14), Rate 48.5, projected 46.5.
  - His L7 is +10.8 over his season, on two games (49 and 60 FP), a small sample.
- **Stephon Castle (SA, Melbourne poopoo, new offer):** He had 26 pts (10-15), 4 reb, 9 ast, 2 stl and 6 TO in 36 min, 56 FP, in a 99-96 win over LAL on Friday ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909333)).
  - From `form.py`: season 37.2 (20), L7 46.8 (4), L15 47.4 (8), L30 37.3 (15), Rate 43.1, projected 36.9.
  - His L7 is +9.5 over his season, on more minutes (34.0 over L7, 30.4 for the season) while Fox missed two games.
  - Fox was upgraded to available and played on Friday ([Hoops Rumors, 28 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-harper-fox-fears-black-davis-adams.html)), and Castle still played 36 min.
- **Devin Booker (PHX, Snow Time Lakers, new offer):** He had 31 pts (11-21, 5-10 3PT), 5 reb, 5 ast and 5 TO in 38 min, 45 FP, in a 113-109 loss to DAL on Friday ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909332)).
  - From `form.py`: season 39.8 (18), L7 41.0 (3), L15 37.3 (7), L30 39.6 (15), Rate 39.5, projected 43.2.

**New to the lists:**

- **Onyeka Okongwu (ATL, Cream Abdul-Yammar):** He had 4 pts (2-10, 0-7 3PT) and 9 reb in 33 min, 11 FP, at BOS on Friday ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909330)).
  - From `form.py`: season 34.3 (18), L7 15.0 (2), small sample, L15 30.5 (6), L30 37.7 (13), Rate 27.8.
  - His L7 is 19.3 under his season, on two games, a small sample. The cause is his shooting; his minutes are 31.0 for both.
- **James Harden (CLE, Team Nic Kerr):** CLE has not played since 25 Nov.
  - His L7 fell from 42.8 (4) to 26.5 (2), a small sample, because his 80-FP game of 20 Nov rolled out. That leaves 23 and 30 FP (`gamelog.py`).
  - From `form.py`: season 35.0 (18), L15 42.3 (6), L30 36.6 (14), Rate 35.1. His minutes are up (36.5 over L7, 33.8 for the season), so the dip is production.
- **Jarrett Allen (CLE, Dr White Slong):** His L7 is 26.0 (2), a small sample, from 23 and 29 FP (`gamelog.py`).
  - From `form.py`: season 33.4 (16) → 35.7 (15), L15 31.3 (6), L30 32.0 (12) → 34.9 (11), Rate 31.2.
  - His L7 is 7.4 under his season, on more minutes (30.5 over L7, 27.2 for the season). No reason was found.
- **Brandon Miller (CHA, Matt Wright's Foxies):** He had 4 pts (1-14, 0-7 3PT) in 33 min, −5 FP, in Saturday's 118-116 loss to BKN ([ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910047)). That game moved his gap from −5.9 to −8.2.
  - From `form.py`: season 29.2 (16), L7 26.7 (3), L15 27.0 (6), L30 25.3 (11), Rate 27.4.
- **Kyrie Irving (DAL, Snow Time Lakers, Out):** He was out with his left knee for Friday's 113-109 win at PHX ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909332)).
  - **Expected return:** no timetable reported; *ESPN est.* 30 Nov.
  - From `form.py`: season 39.9 (15), L7 33.7 (3), L15 42.0 (5), L30 41.0 (11), Rate 38.9.
  - His L7 is 6.2 under his season. His minutes were normal (32.0 over L7, 30.9 for the season), and the only reason found is the knee.
- **Desmond Bane (ORL, Cream Abdul-Yammar, new near the line):** He had 7 pts (2-9, 1-7 3PT) and 5 ast in 29 min, 15 FP, at WSH on Saturday ([ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910046)).
  - From `form.py`: season 32.5 (17) → 34.6 (16), L7 28.0 (3), L15 38.4 (7), L30 35.2 (13), Rate 33.7.
- **Austin Reaves (LAL, Cream Abdul-Yammar, new near the line):** He returned from his heel bruise on Friday at SA. He had 21 pts (8-15, 5-9 3PT), 8 reb and 7 TO in 36 min, 24 FP ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909333)).
  - From `form.py`: season 38.2 (13) → 40.6 (12), L7 24.0 (1), small sample, L15 24.0 (1), small sample, L30 36.1 (8), Rate 29.8.
  - His L7 is 14.2 under his season, on one game, a small sample; his seven turnovers weighed on it.
- **Alex Sarr (WSH, Team Nic Kerr, new to *Under 2026*):** He had 9 pts (3-12) in 29 min, 11 FP, in Saturday's 116-91 home loss to ORL ([ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910046)).
  - Washington fired Brian Keefe after that game, with the team 7-13, and named assistant Adam Caporn interim head coach ([Hoops Rumors, 28 Nov](https://www.hoopsrumors.com/2026/11/wizards-fire-head-coach-brian-keefe.html)).
  - From `form.py`: season 28.6 (19), L7 21.7 (3), L15 25.4 (7), L30 27.5 (14), Rate 25.9.
  - His L7 is 6.9 under his season. The cause is production, not minutes (26.3 over L7, 26.7 for the season).
- **Tyrese Maxey (PHI, Team Nic Kerr, new to *Under 2026*):**
  - Fri 27 Nov at IND: 14 pts (3-13) in 29 min, 14 FP, in a 111-87 win. `gamelog.py` dropped it as a bad game ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909328)).
  - Sat 28 Nov at HOU: 17 pts and 7 ast in 26 min, 27 FP, in a 131-93 loss ([ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910050)).
  - From `form.py`: season 42.2 (20) → 43.7 (19), L7 28.6 (5) → 32.2 (4), L15 34.0 (7) → 37.3 (6), L30 40.4 (15) → 42.3 (14), Rate 38.5.
  - His L7 is 13.6 under his season. The causes are fewer minutes in the two blowouts (32.6 over L7, 35.2 for the season) and his shooting.

**Still on the Last 7 days list:**

- **Jaylen Brown (PHI, Snow Time Lakers, day-to-day):** The MRI on his left hamstring showed no new injury or reaggravation. He sat out Friday at IND, did not travel to HOU on Saturday, and is hopeful for Tue 1 Dec against MEM, the first night of a back-to-back ([NBC Sports, 27 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-27/brown-hamstring-doesnt-travel-on-road-trip); [6abc, 28 Nov](https://6abc.com/post/mri-76ers-star-jaylen-browns-left-hamstring-showed-no-new-injury/20092287/)).
  - He is a 76er because of the July trade with Boston, not a new deal; see the trade watch.
  - **Expected return:** earliest Tue 1 Dec vs MEM (reported); *ESPN est.* 01 Dec.
  - From `form.py`: season 38.5 (16) → 40.7 (15), L7 22.5 (2) → 40.0 (1), small sample, L15 36.5 (4) → 47.0 (3), L30 38.8 (11) → 42.2 (10), Rate 42.8. The 25 Nov injury exit is the only reason he is listed.
- **Luka Doncic (LAL, Team Nic Kerr):** He had 31 pts (14-31, 1-13 3PT), 6 reb, 8 ast and 3 stl in 39 min, 56 FP, in Friday's 99-96 loss at SA ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909333)).
  - From `form.py`: season 60.3 (17) → 62.8 (16), L7 47.0 (2), small sample, L15 47.5 (6), L30 60.7 (13), Rate 53.0.
  - His L7 is 13.3 under his season, on two games, a small sample. His minutes are normal (36.0 over L7, 36.3 for the season), and the cause is his shooting (1-13 from three on Friday).
- **De'Aaron Fox (SA, Matt Wright's Foxies):** He returned from his shin contusion on Friday and had 12 pts, 5 reb and 2 ast in 30 min, 15 FP ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909333); [Hoops Rumors, 28 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-harper-fox-fears-black-davis-adams.html)).
  - From `form.py`: season 28.6 (17), L7 17.5 (2), small sample, L15 14.6 (5), L30 24.8 (12), Rate 21.0.
  - His L7 is 11.1 under his season, on two games, a small sample: 20 and 15 FP around the shin injury.
- **Michael Porter Jr. (BKN, Team Nic Kerr):** He scored 22 FP in 31 min at TOR on Friday and 38 FP in 37 min (23 pts, 7-12) at CHA on Saturday (`gamelog.py`; [ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909329); [ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910047)).
  - From `form.py`: season 32.6 (18), L7 26.2 (4), L15 27.0 (7), L30 29.9 (14), Rate 29.0.
  - His L7 is 6.4 under his season. The cause is the 14-FP game of 23 Nov; his minutes are normal (33.2 over L7, 32.9 for the season).
- **Derrick White (BOS, Dr White Slong):** He had 13 pts (4-8), 2 stl and 1 blk in 31 min, 25 FP, in Friday's 87-86 loss to ATL ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909330)).
  - MassLive's Brian Robb calls his slump (40.3% FG, 29.6% 3PT) prolonged ([Hoops Rumors, 28 Nov](https://www.hoopsrumors.com/2026/11/celtics-notes-struggling-offense-pritchard-white-tatum-murray.html)).
  - From `form.py`: season 29.3 (18), L7 23.7 (3), L15 25.5 (6), L30 29.0 (14), Rate 27.0.
  - His L7 is 5.6 under his season. The cause is his shooting, not minutes (31.0 over L7, 30.1 for the season).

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
- **Research links:** [ESPN scoreboard, 27 Nov](https://www.espn.com/nba/scoreboard/_/date/20261127) · [ESPN scoreboard, 28 Nov](https://www.espn.com/nba/scoreboard/_/date/20261128) · [ESPN scoreboard, 29 Nov](https://www.espn.com/nba/scoreboard/_/date/20261129) · [Hoops Rumors, citing ESPN's Kris Rhim, 28 Nov](https://www.hoopsrumors.com/2026/11/atlantic-notes-sixers-injuries-lebron-robinson-walter-nets.html) · [ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909326) · [NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf) · [ClutchPoints via Yahoo Sports, 27 Nov](https://sports.yahoo.com/nba/articles/timberwolves-lamelo-ball-ruled-grizzlies-204228406.html) · [ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909331) · [CBS Sports, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/timberwolves-lamelo-ball-remains-out-sunday/) · [ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910048) · [Hoops Rumors, citing the Chicago Sun-Times, 28 Nov](https://www.hoopsrumors.com/2026/11/bulls-notes-williams-giddey-swain-trade-market.html) · [ESPN scoreboard, 1 Dec](https://www.espn.com/nba/scoreboard/_/date/20261201) · [ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909335) · [AP via CBS Los Angeles, 27 Nov](https://www.cbsnews.com/losangeles/news/pelicans-beat-clippers-105-104-in-nba-cup-group-finale-2/) · [ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909327) · [NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/cade-cunningham-knee-remains-out-sunday-vs-orl) · [Hoops Rumors, 28 Nov](https://www.hoopsrumors.com/2026/11/pistons-notes-nba-cup-harkless-cunningham-duren-robinson-thompson.html) · [Heavy via Yahoo Sports, 28 Nov](https://sports.yahoo.com/nba/articles/pistons-jalen-duren-roster-move-190821267.html) · [ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909329) · [RotoWire, citing ESPN's Marc J. Spears, 24 Nov](https://rotowire.com/basketball/headlines/kawhi-leonard-injury-to-be-re-evaluated-in-one-week-540857) · [Hoops Rumors, 24 Nov](https://www.hoopsrumors.com/2026/11/raptors-rule-out-kawhi-leonard-another-week.html) · [Orlando Sentinel via Yahoo Sports, 27 Nov](https://sports.yahoo.com/nba/articles/magic-seek-better-result-wizards-232400287.html) · [Hoops Rumors, citing the Orlando Sentinel's Jason Beede, 28 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-harper-fox-fears-black-davis-adams.html) · [ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910046) · [ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909334) · [NBC Sports, 23 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-23/trey-murphy-knee-good-to-go-monday-vs-suns) · [ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910050) · [ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909328) · [ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909333) · [ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909332) · [ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909330) · [ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910047) · [Hoops Rumors, 28 Nov](https://www.hoopsrumors.com/2026/11/wizards-fire-head-coach-brian-keefe.html) · [NBC Sports, 27 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-27/brown-hamstring-doesnt-travel-on-road-trip) · [6abc, 28 Nov](https://6abc.com/post/mri-76ers-star-jaylen-browns-left-hamstring-showed-no-new-injury/20092287/) · [Hoops Rumors, 28 Nov](https://www.hoopsrumors.com/2026/11/celtics-notes-struggling-offense-pritchard-white-tatum-murray.html)
