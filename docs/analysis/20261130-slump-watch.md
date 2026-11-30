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

## Since the last Slump Watch

Compared with [20261129-slump-watch.md](20261129-slump-watch.md), which ran through scoring period 40. All 10 games on Sun 29 Nov were final before this run ([ESPN scoreboard, 29 Nov](https://www.espn.com/nba/scoreboard/_/date/20261129)). Today's report re-scored all 64 rostered lines from scoring period 41. Teams have now played 2 to 21 games, against 1 to 21 on 29 Nov.

- **Our roster:** no change. `council/roster.csv` was last changed by the 29 Nov sync (Turner dropped, Nurkic added). The 30 Nov sync changed only `council/taken.txt`:
  - OG Anunoby, Zach LaVine and Matas Buzelis left other teams' rosters;
  - Derik Queen, Ja Morant and Jakob Poeltl joined them.
- **Headline:** 3 players on 2 teams → **4 players on 3 teams**.
- **Joined the flagged list (1):** De'Aaron Fox (Matt Wright's Foxies), −9.5 → **−11.1**, driver *efficiency*. On 29 Nov he was the closest near-the-line name. He scored 0 FP in 26 min against BOS on Sunday (`gamelog.py`).
- **Left it:** nobody.
  - LaMelo Ball, −12.1 → −12.1. He missed Sunday too. His L7 went from 35.0 (3) to 36.0 (2) as a game rolled out of the window.
  - Josh Giddey, −11.6 → −11.6. CHI did not play Sunday. His L15 went from 41.9 (8) to 38.1 (7).
  - Brandon Ingram, −14.8 → −15.0, after his fourth game back (23 FP in 30 min at GS, `gamelog.py`). His Rate went from 0.77 to 0.75, his minutes from 28.3 to 28.8, and his current average from 23.7 (3) to 23.5 (4).
- **Gaps that moved 3+ FP/g:** none, among players in both reports' flagged, near-the-line and trade tables. The largest moves:
  - De'Aaron Fox, −9.5 → −11.1;
  - Anthony Black (us), +7.0 → +5.8;
  - Jamal Murray (us), +5.5 → +4.4;
  - Donovan Mitchell (Dr White Slong), −2.8 → −2.2;
  - Darius Garland (Lauri Birds), −7.6 → −7.9;
  - Derrick White (Dr White Slong), −7.7 → −7.4.
  - John Collins and Ty Jerome are new to the near-the-line list, so they have no 29 Nov figure.
- **Drivers:** Fox fills the *efficiency* row, which was empty on 29 Nov. Ball and Giddey are still under *minutes* and Ingram under *both*.
- **Flagged and not active on ESPN:** unchanged. Josh Giddey (Day-to-day, ESPN est. back 01 Dec) and LaMelo Ball (**Out**, ESPN est. back 01 Dec). Fox is active.
- **Last 7 days lists:**
  - *Flagged, but within 10 over the last 7 days:* Josh Giddey is still the only name, at L7 51.0 in 3, unchanged.
  - *Not flagged, but 10+ under over the last 7 days:* 15 names on 29 Nov, 13 today.
    - **Joined (2), both on Melbourne poopoo:**
      - Ty Jerome, L7 32.0 in 4 against a projection of 43.5;
      - Jalen Brunson, 32.5 in 4 against 43.8.
    - **Left (4):**
      - De'Aaron Fox, who is now flagged.
      - Luka Doncic (Team Nic Kerr), after 38 pts (6-12 3PT) and 68 FP at MEM on Sunday ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910051)). His L7 is now 54.0 (3) (`form.py`). That is still 6.7 under his season, because the window also holds his 38 FP of 23 Nov and his 1-13 three-point night of 27 Nov ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909333)).
      - Jarrett Allen (Dr White Slong), after 21 pts (8-10) and 11 reb against MIA ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910054)). His L7 is now 38.3 (3).
      - Desmond Bane (Cream Abdul-Yammar), after 27 pts at DET ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910055)). His L7 is now 30.0 (4).
    - **Still listed (11):**
      - Anthony Black (us), 16.0 (2) → 16.3 (3). His L7 gap went from −12.2 to −11.8 and his season gap from 7.0 to 5.8;
      - Onyeka Okongwu, 15.0 (2) → 21.7 (3);
      - Tyrese Maxey, 28.6 (5) → 29.0 (4);
      - Jaylen Brown, 22.5 (2) → 22.5 (2);
      - James Harden, 26.5 (2) → 29.7 (3);
      - Alex Sarr, 21.7 (3) → 21.7 (3);
      - Pascal Siakam, 26.5 (4) → 26.5 (4);
      - Michael Porter Jr., 26.2 (4) → 26.2 (4);
      - Brandon Miller, 26.7 (3) → 26.7 (3);
      - Kyrie Irving, 33.7 (3) → 32.5 (2);
      - Derrick White, 23.7 (3) → 26.8 (4).
- **Near the line:** 20 names on 29 Nov, 18 today.
  - **Joined (2):**
    - John Collins (DET, listed under Cream Abdul-Yammar), −8.0 (#12, minutes, L7 24.5). He was on no list on 29 Nov.
      - Where he is rostered needs checking. `form.py` (05:29 UTC) lists him as a free agent, and the 30 Nov 02:06 UTC taken list does not include him.
      - From `form.py`: season 23.7 (19), L7 24.5 (4), L15 22.1 (8), L30 23.2 (14), Rate 23.7.
    - Ty Jerome (Melbourne poopoo), −5.8 (#5, efficiency, L7 32.0).
  - **Left (4):**
    - De'Aaron Fox, who is now flagged.
    - Austin Reaves (Cream Abdul-Yammar), −5.2 on 29 Nov.
      - From `form.py`: season 38.5 (14) → 40.8 (13), L7 33.5 (2), small sample, L15 33.5 (2), small sample, L30 36.9 (9), projected 43.3.
      - His L7 is 5.0 under his season, on two games, a small sample: 24 FP with 7 TO on 27 Nov, and 43 FP on Sunday (`gamelog.py`).
    - Matas Buzelis, −6.5 on 29 Nov. Snow Time Lakers dropped him (the 30 Nov taken list), and he is now a free agent (`form.py`).
    - Jalen Johnson (Snow Time Lakers), −5.5 on 29 Nov. He is now 45.4/50.0 in the headline table.
  - **Our near-the-line players** are unchanged: Jalen Duren (−8.7) and Kawhi Leonard (−5.8).
  - **Other movers:**
    - Darius Garland, −7.6 → −7.9, with his L7 at 30.5 → 31.2;
    - Derrick White, −7.7 → −7.4, L7 23.7 → 26.8;
    - James Harden, −7.1 → −7.0, L7 26.5 → 29.7;
    - Desmond Bane, −5.7 → −5.5, L7 28.0 → 30.0.
    - Three gaps are unchanged while their L7 moved without a game: Joel Embiid (−5.9, L7 52.0 → 41.0), Josh Hart (−5.6, L7 37.2 → 43.0) and Damian Lillard (−7.2, L7 34.0 → 40.0).
- **Under 2026, not under projection:** the same five names.
  - Nikola Jokic: current 64.3 → 63.4. His L7 went from 65.0 (3) to 61.0 (4), his L15 from 62.6 (7) to 60.9 (8), and his L30 from 65.4 (13) to 64.2 (14).
  - James Harden: current 35.0 → 35.1. L7 26.5 (2) → 29.7 (3), L15 42.3 (6) → 39.5 (6), L30 36.6 (14) → 36.9 (14).
  - Tyrese Maxey: his L7 went from 28.6 (5) → 32.2 (4) to 29.0 (4) → 34.0 (3). His L15 and L30 are unchanged.
  - Jalen Duren and Alex Sarr are unchanged.
- **ESPN status** (the timelines for our players and the flagged ones are under *Research*):
  - **In the report:** Anthony Black (us) went from Day-to-day (ESPN est. back 29 Nov) to **Active**, and played Sunday. Ball, Giddey and Fox are unchanged.
  - **From `injuries.py` (30 Nov), for other players the report names:**
    - **Josh Hart** (Dr White Slong, near the line): Day-To-Day (ESPN est. 29 Nov) → **Out**, left calf (ESPN est. 01 Dec).
      - He was ruled out for Sunday against ATL ([NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/josh-hart-calf-out-sunday-vs-hawks)). No timetable reported.
      - NY next plays Tue 1 Dec at CHI.
    - **Kyrie Irving** (Snow Time Lakers, Last 7 days list): Out (ESPN est. 30 Nov) → off ESPN's injury list.
      - He was removed from the injury report for Mon 30 Nov against BOS, and Dusty May expects him to play ([NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/kyrie-irving-knee-removed-from-injury-report); [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/hc-dusty-may-expects-irving-to-play-vs-boston)).
      - Dallas's report does not list him ([NBA injury report, 30 Nov 12:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)).
    - **Stephen Curry** (Lauri Birds, headline): Out, right abdomen. His ESPN est. moved from 12 Dec (29 Nov injury watch) to 07 Dec.
      - He told reporters he expects to return next week. RotoWire calls Mon 7 Dec against NO the earliest realistic date ([CBS Sports/RotoWire, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/warriors-stephen-curry-expected-to-return-next-week/)).
      - Hoops Rumors' headline reads "Stephen Curry Hopes To Return By December 10" ([Hoops Rumors, 29 Nov](https://www.hoopsrumors.com/2026/11/stephen-curry-hopes-to-return-by-december-10.html)).
    - **Evan Mobley** (Matt Wright's Foxies, headline): Out, left toe sprain. His ESPN est. moved from 29 Nov to 01 Dec.
      - The Cavaliers' re-evaluation, due 7 to 10 days after 16 Nov ([Cavaliers, 16 Nov](https://www.nba.com/cavaliers/news/releases-evan-mobley-261116)), has passed with no timetable reported. He was out Sunday against MIA ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910054)).
      - `council/news_overrides.csv` holds a return floor of 06 Dec for him.
    - **Unchanged:**
      - Cade Cunningham (Out, ESPN est. 30 Nov), Jalen Duren (Out, 30 Nov) and Kawhi Leonard (Out, 03 Dec).
      - Jaylen Brown: Day-To-Day, left hamstring, ESPN est. 01 Dec. His earliest return is Tue 1 Dec against MEM (reported by [6abc, 28 Nov](https://6abc.com/post/mri-76ers-star-jaylen-browns-left-hamstring-showed-no-new-injury/20092287/)).
      - Joel Embiid: Day-To-Day, right foot plantar fasciitis, ESPN est. 01 Dec. No timetable reported ([Hoops Rumors, citing ESPN's Kris Rhim, 28 Nov](https://www.hoopsrumors.com/2026/11/atlantic-notes-sixers-injuries-lebron-robinson-walter-nets.html)).
      - Damian Lillard: Out, right calf soreness, ESPN est. 01 Dec. No timetable reported ([NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/damian-lillard-calf-remains-out-sunday-vs-nor)). He was out again Sunday against NO ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910058)).
- **Our pending trades:** 5 offers on 29 Nov, 3 today.
  - **Still open:** Donovan Mitchell (Dr White Slong, our opponent this week) for Jamal Murray. Dr White Slong proposed it to us, and it expires 30 Nov 22:32 UTC.
  - **New (2),** both proposed by us to Lauri Birds:
    - Ausar Thompson, for Jalen Smith and Anthony Black; expires 02 Dec 05:19 UTC;
    - Kevin Durant, for Smith and Black; expires 02 Dec 05:21 UTC.
  - **Gone (4):** all four of the offers we proposed that were due on 29 Nov. Each one's expiry time has passed. Our roster (`council/roster.csv`) shows no trade, so none was accepted.
    - Devin Booker (Snow Time Lakers), due 09:44 UTC;
    - Pascal Siakam (Matt Wright's Foxies), due 09:46 UTC;
    - Amen Thompson (Matt Wright's Foxies), due 09:47 UTC;
    - Stephon Castle (Melbourne poopoo), due 09:49 UTC.
  - **Who appears most:** Jalen Smith and Anthony Black are each in 2 of the 3 offers, and Jamal Murray in 1.

## Research

**Flagged:**

- **De'Aaron Fox (SA, Matt Wright's Foxies), newly flagged:** In Sunday's 126-105 win over BOS he had 2 pts (1-4, 0-2 3PT), 0 reb, 3 ast and 3 TO in 26 min, 0 FP (`gamelog.py`) ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910052)).
  - Stephon Castle had 17 pts and 9 ast in 31 min in the same game.
  - Dylan Harper, who missed four games with a hip injury, had 21 pts, 5 reb and 6 ast in 27 min off the bench (48 FP, `gamelog.py`).
  - Mitch Johnson said Harper could return to the starting five as early as Monday at MIL ([Hoops Rumors, citing the San Antonio Express-News' Jeff McDonald, 29 Nov](https://www.hoopsrumors.com/2026/11/southwest-notes-williamson-harris-cisse-harper.html)). That would start a third ball-handler beside Castle and Fox.
  - After Friday's game, RotoWire wrote that Fox "doesn't seem able to find a role he's comfortable in when he's not the primary ball-handler." It says the offense runs through Wembanyama and Castle ([CBS Sports/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/spurs-deaaron-fox-quiet-in-return-to-lineup/)).
  - He is not injured. He came back on Friday from a bruised right shin that cost him two games ([CBS Sports/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/spurs-deaaron-fox-quiet-in-return-to-lineup/); [Hoops Rumors, 28 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-harper-fox-fears-black-davis-adams.html)), and he is not on ESPN's injury list.
  - From `form.py`: season 27.1 (18), L7 7.5 (2), small sample, L15 12.4 (5), L30 22.9 (13), Rate 16.5, projected 38.2.
    - His L7 is 19.6 under his season, on two games, a small sample: 15 FP on Friday and 0 on Sunday.
    - The cause is production, not minutes (28.0 over L7, 28.9 for the season).
- **Brandon Ingram (LAC, Melbourne poopoo):** In his fourth game back, Sunday at GS, he had 8 pts (4-13, 0-5 3PT), 7 reb, 4 ast, 1 stl, 1 blk and 2 TO in 30 min, 23 FP (`gamelog.py`) ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910059)).
  - LAC lost 105-103 on Gui Santos's layup at the buzzer. Before that, Draymond Green forced Ingram into a fadeaway 20-footer that "he missed well long" ([Warriors On SI, 30 Nov](https://www.si.com/nba/warriors/onsi/takeaways-from-warriors-win-over-clips-dray-s-3-defensive-plays-set-up-santos-game-winner-01m8n9crt1qj)).
  - His minutes in four games are 27, 26, 32 and 30 (`gamelog.py`). I again found no report of a minutes limit or of a date for full minutes. LAC plays at PHX on Tue 1 Dec ([NBA injury report, 30 Nov 12:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)).
  - From `form.py`: season, L7, L15 and L30 are all 23.5 (4); Rate 24.4; projected 38.5. His L7 equals his season because all four games are in it.
- **LaMelo Ball (MIN, Cream Abdul-Yammar, Out):** He was ruled out with the left ankle sprain and missed a second straight game, Sunday at SAC ([Roundtable Sports via Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/timberwolves-vs-kings-injury-report-235244165.html)).
  - MIN won 116-98 without him. Ayo Dosunmu had 34 pts (14-20) in 38 min, Terrence Shannon Jr. started (30 min), and Bones Hyland played 24 ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910060)).
  - **Expected return:** no timetable reported. The earliest is Tue 1 Dec at POR ([CBS Sports, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/timberwolves-lamelo-ball-remains-out-sunday/)); *ESPN est.* 01 Dec. At 12:30 AM ET Minnesota had not submitted its report for Tuesday ([NBA injury report, 30 Nov 12:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)).
  - From `form.py`: season 34.4 (19), L7 36.0 (2), small sample, L15 31.0 (7), L30 36.7 (14), Rate 34.9, projected 46.4. His L7 is within 5 of his season.
- **Josh Giddey (CHI, Cream Abdul-Yammar, day-to-day):** CHI has not played since Saturday, and I found nothing new since the Bulls' 28 Nov word on his right ankle soreness ([Hoops Rumors, citing the Chicago Sun-Times, 28 Nov](https://www.hoopsrumors.com/2026/11/bulls-notes-williams-giddey-swain-trade-market.html)).
  - **Expected return:** no timetable reported; *ESPN est.* 01 Dec. CHI hosts NY on Tue 1 Dec, and at 12:30 AM ET Chicago had not submitted its report for that game ([NBA injury report, 30 Nov 12:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)).
  - From `form.py`: season 34.6 (18), L7 51.0 (3), L15 38.1 (7), L30 37.3 (13), Rate 42.3, projected 46.2.
    - His L7 is +16.4 over his season. It holds his 89-FP game of 22 Nov, in 41 min, on more minutes and assists: the report's L7 line gives 32.3 min and 13.3 ast, against 28.6 and 9.2 for the season.

**Our players in the report:**

- **Anthony Black (ORL, in 2 of our 3 offers):** He was available on Sunday at DET after missing Saturday with back soreness ([NBC Sports, citing the Orlando Sentinel's Jason Beede, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/anthony-black-back-available-vs-detroit)).
  - He came off the bench for the first time since 25 Oct. Goga Bitadze stayed in the starting five with Jalen Suggs, Desmond Bane, Franz Wagner and Wendell Carter ([CBS Sports/RotoWire, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/magics-anthony-black-not-starting-sunday-541544/)).
  - He had 7 pts (3-4), 2 reb, 5 ast and 2 TO in 19 min, 17 FP, in a 108-101 win ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910055); `gamelog.py`).
  - Orlando Magic Daily: "It is hard to blame coach Sean Sweeney for sticking with that duo [Carter and Bitadze], even with Black returning" ([Orlando Magic Daily, 29 Nov](https://orlandomagicdaily.com/orlando-magic-gut-out-hard-fought-win-against-detroit-pistons-01m8ms4ch79s)).
  - Kevin Porter Jr. sat out again. His next chance to debut is Wed 2 Dec at DAL ([NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/kevin-porter-jr-reconditioning-remains-out)). Details are in the trade watch.
  - ESPN status: Day-to-day → Active.
  - From `form.py`: season 33.9 (15), L7 16.3 (3), L15 27.3 (6), L30 34.9 (13), Rate 26.3, projected 28.2.
    - His L7 is 17.6 under his season. Three things explain it: the 3-FP game of 24 Nov, the back, and Sunday's 19 bench minutes (27.3 over L7, 31.9 for the season).
- **Cade Cunningham (DET, Out):** He missed Sunday's 108-101 loss to ORL. It was his third straight absence and his fourth in six games, with right knee tendinopathy ([The Detroit News via Yahoo Sports, 29 Nov](https://sports.yahoo.com/nba/articles/pistons-taking-cautionary-approach-amid-160248108.html)).
  - The Detroit News: "Cunningham's return remains uncertain." J.B. Bickerstaff: "We just want to give him a little bit of time to recover."
  - Hoops Rumors reports that Bickerstaff expects him to miss more time ([Hoops Rumors, 29 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-banchero-porter-pistons-clark-edey.html)).
  - At 12:30 AM ET Detroit had not submitted its report for Monday against DEN, the first day of our matchup ([NBA injury report, 30 Nov 12:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)).
  - **Expected return:** no timetable reported; *ESPN est.* 30 Nov.
  - From `form.py`: season 48.8 (15), L7 31.0 (1), small sample, L15 43.5 (4), L30 50.3 (10), Rate 42.1, projected 50.4.
    - His L7 is 17.8 under his season. It rests on one game, his 31 FP of 22 Nov, a small sample. The knee is why that is his only game in the window.
  - **Daniss Jenkins (ours)** started again: 9 pts (4-9), 4 reb, 4 ast and 4 TO in 34 min, 15 FP ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910055); `gamelog.py`).
    - From `form.py`: season 29.1 (19), L7 25.2 (4), L15 28.8 (8), L30 29.9 (14), Rate 27.3.
- **Jalen Duren (DET, Out):** Sunday was his 18th straight missed game ([The Detroit News via Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/short-handed-pistons-fall-loss-013840626.html)).
  - Duren and Duncan Robinson have been practicing as they ramp up ([Hoops Rumors, 29 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-banchero-porter-pistons-clark-edey.html)). Detroit recalled him from the Motor City Cruise on Saturday.
  - The Detroit News: "the Pistons are poised to welcome Duren back soon" ([The Detroit News via Yahoo Sports, 29 Nov](https://sports.yahoo.com/nba/articles/pistons-taking-cautionary-approach-amid-160248108.html)).
  - Detroit's report for Monday was not in at 12:30 AM ET.
  - **Expected return:** no timetable reported; *ESPN est.* 30 Nov.
  - From `form.py`: season 33.5 (2) → 44.0 (1), small sample; Rate 44.1, small sample. He has no game in his L7, L15 or L30.
- **Kawhi Leonard (TOR, Out):** He was out on Sunday against DEN, a 118-105 Raptors win, with left knee injury management, and "he is expected to be re-evaluated this week" ([Athlon Sports via Yahoo Sports, 29 Nov](https://sports.yahoo.com/nba/articles/final-injury-report-nuggets-raptors-190000036.html); [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910057)).
  - **Expected return:** to be re-evaluated about a week after 24 Nov, around 1 Dec ([RotoWire, citing ESPN's Marc J. Spears, 24 Nov](https://rotowire.com/basketball/headlines/kawhi-leonard-injury-to-be-re-evaluated-in-one-week-540857)); *ESPN est.* 03 Dec. TOR plays at HOU on Tue 1 Dec.
  - From `form.py`: season 40.0 (2), small sample; Rate 43.3, small sample. He has no game in his L7, L15 or L30.
- **Jamal Murray (DEN, in the Mitchell offer):** In Sunday's 118-105 loss at TOR he had 18 pts (7-19, 0-5 3PT), 3 reb, 4 ast, 2 stl and 2 TO in 34 min, 28 FP ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910057); `gamelog.py`).
  - From `form.py`: season 48.3 (18) → 50.7 (17), L7 51.0 (4), L15 46.2 (8), L30 49.6 (14), Rate 49.2, projected 43.9. His L7 is within 5 of his season.
- **Jalen Smith (CHI, in 2 of our 3 offers):** CHI did not play Sunday. Nothing is new since his start against IND on Saturday ([ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910048)). CHI hosts NY on Tue 1 Dec.
  - From `form.py`: season 36.6 (16) → 38.3 (15), L7 38.7 (3), L15 42.4 (5), L30 37.7 (11) → 40.5 (10), Rate 39.1, projected 22.4.

**Our pending trades (players we would receive):**

- **Donovan Mitchell (CLE, Dr White Slong, offered for Murray):** In Sunday's 124-119 loss to MIA he had 27 pts (9-21), 9 ast, 5 stl, 4 reb and 6 TO in 35 min, 55 FP ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910054); `gamelog.py`). He is not on ESPN's injury list. CLE hosts IND on Tue 1 Dec.
  - From `form.py`: season 44.3 (19), L7 54.7 (3), L15 50.5 (6), L30 44.7 (14), Rate 49.7, projected 46.5.
    - His L7 is +10.4 over his season, from 49, 60 and 55 FP (`gamelog.py`). The cause is production on slightly more minutes (35.3 over L7, 33.3 for the season).
- **Ausar Thompson (DET, Lauri Birds, new offer):**
  - Fri 27 Nov vs MIL: 30 FP in 26 min ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909327)).
  - Sun 29 Nov vs ORL: 11 pts, 7 reb, 7 ast, 2 stl, 2 blk and 3 TO in 36 min, 44 FP (`gamelog.py`; [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910055)). The Detroit News called it "another impressive performance" ([The Detroit News via Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/short-handed-pistons-fall-loss-013840626.html)).
  - From `form.py`: season 39.7 (18), L7 45.8 (4), L15 45.8 (8), L30 43.1 (14), Rate 43.5, projected 30.8.
    - His L7 is +6.1 over his season, on more minutes (32.8 over L7, 29.6 for the season) while Cunningham has been out.
- **Kevin Durant (HOU, Lauri Birds, new offer):** HOU did not play Sunday. In Saturday's 131-93 blowout of PHI he had 16 pts (7-13), 2 reb and 4 ast in 25 min, 26 FP ([ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910050); `gamelog.py`). HOU hosts LAL on Mon 30 Nov.
  - From `form.py`: season 35.9 (20), L7 40.3 (3), L15 36.3 (7), L30 34.5 (15), Rate 37.8, projected 42.9.

**New to the lists:**

- **Ty Jerome (MEM, Melbourne poopoo):** In Sunday's 103-95 loss to LAL he had 11 pts (4-15, 1-7 3PT), 3 reb, 4 ast and 3 TO in 27 min, 11 FP (`gamelog.py`) ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910051)). He had 17 FP on Friday.
  - From `form.py`: season 37.7 (16), L7 32.0 (4), L15 32.4 (5), L30 35.4 (11), Rate 33.9.
    - His L7 is 5.7 under his season. The causes are his last two games' shooting and slightly fewer minutes (27.0 over L7, 29.5 for the season).
- **Jalen Brunson (NY, Melbourne poopoo):** In Sunday's 132-108 home loss to ATL he had 20 pts (8-17), 2 reb and 3 ast in 31 min, 32 FP (`gamelog.py`) ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910056)).
  - From `form.py`: season 40.4 (20), L7 32.5 (4), L15 39.5 (8), L30 42.0 (15), Rate 38.0.
    - His L7 is 7.9 under his season, on normal minutes (34.8 over L7, 34.5 for the season).
    - It holds a 20-FP game on 25 Nov and Sunday's 32 in a blowout. I found no other reason.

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
- **Research links:** [ESPN scoreboard, 29 Nov](https://www.espn.com/nba/scoreboard/_/date/20261129) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910051) · [ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909333) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910054) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910055) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/josh-hart-calf-out-sunday-vs-hawks) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/kyrie-irving-knee-removed-from-injury-report) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/hc-dusty-may-expects-irving-to-play-vs-boston) · [NBA injury report, 30 Nov 12:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf) · [CBS Sports/RotoWire, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/warriors-stephen-curry-expected-to-return-next-week/) · [Hoops Rumors, 29 Nov](https://www.hoopsrumors.com/2026/11/stephen-curry-hopes-to-return-by-december-10.html) · [Cavaliers, 16 Nov](https://www.nba.com/cavaliers/news/releases-evan-mobley-261116) · [6abc, 28 Nov](https://6abc.com/post/mri-76ers-star-jaylen-browns-left-hamstring-showed-no-new-injury/20092287/) · [Hoops Rumors, citing ESPN's Kris Rhim, 28 Nov](https://www.hoopsrumors.com/2026/11/atlantic-notes-sixers-injuries-lebron-robinson-walter-nets.html) · [NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/damian-lillard-calf-remains-out-sunday-vs-nor) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910058) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910052) · [Hoops Rumors, citing the San Antonio Express-News' Jeff McDonald, 29 Nov](https://www.hoopsrumors.com/2026/11/southwest-notes-williamson-harris-cisse-harper.html) · [CBS Sports/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/spurs-deaaron-fox-quiet-in-return-to-lineup/) · [Hoops Rumors, 28 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-harper-fox-fears-black-davis-adams.html) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910059) · [Warriors On SI, 30 Nov](https://www.si.com/nba/warriors/onsi/takeaways-from-warriors-win-over-clips-dray-s-3-defensive-plays-set-up-santos-game-winner-01m8n9crt1qj) · [Roundtable Sports via Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/timberwolves-vs-kings-injury-report-235244165.html) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910060) · [CBS Sports, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/timberwolves-lamelo-ball-remains-out-sunday/) · [Hoops Rumors, citing the Chicago Sun-Times, 28 Nov](https://www.hoopsrumors.com/2026/11/bulls-notes-williams-giddey-swain-trade-market.html) · [NBC Sports, citing the Orlando Sentinel's Jason Beede, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/anthony-black-back-available-vs-detroit) · [CBS Sports/RotoWire, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/magics-anthony-black-not-starting-sunday-541544/) · [Orlando Magic Daily, 29 Nov](https://orlandomagicdaily.com/orlando-magic-gut-out-hard-fought-win-against-detroit-pistons-01m8ms4ch79s) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/kevin-porter-jr-reconditioning-remains-out) · [The Detroit News via Yahoo Sports, 29 Nov](https://sports.yahoo.com/nba/articles/pistons-taking-cautionary-approach-amid-160248108.html) · [Hoops Rumors, 29 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-banchero-porter-pistons-clark-edey.html) · [The Detroit News via Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/short-handed-pistons-fall-loss-013840626.html) · [Athlon Sports via Yahoo Sports, 29 Nov](https://sports.yahoo.com/nba/articles/final-injury-report-nuggets-raptors-190000036.html) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910057) · [RotoWire, citing ESPN's Marc J. Spears, 24 Nov](https://rotowire.com/basketball/headlines/kawhi-leonard-injury-to-be-re-evaluated-in-one-week-540857) · [ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910048) · [ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909327) · [ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910050) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910056)
