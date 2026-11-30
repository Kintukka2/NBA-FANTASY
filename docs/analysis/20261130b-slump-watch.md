# Slump Watch: 30 Nov 2026

- Generated 2026-11-30 21:55 UTC by `council/slump_watch.py`. This is **a report, not a council verdict**.
- **Flag:** current FP/g **10 or more** below ESPN's projected FP/g. *Near the line* is 5 to 10 below.
- **Data:** all 110 rostered players in league 423671879, through scoring period 42. Teams have played **2 to 21 games**.
- **Checks:** No NBA game was in progress. Every current, projected, L7, L15, L30 and 2026 average re-scored with `scripts/league_scoring.py` matches ESPN's league-scored total (0 mismatches). Scoring period 41 (Sun 29 Nov US) re-scored from ESPN's final NBA box scores: all 64 rostered lines match.
- **L7 / L15 / L30:** FP/g over the last 7, 15 and 30 days, games in brackets, from ESPN's rolling splits, re-scored with `scripts/league_scoring.py`. **A → B** means `council/gamelog.py` dropped an outlier from that window (a bad game 12+ FP under the next worst, or a short game 10+ minutes under the next fewest); B is the average without it.
- **Projection gap:** ESPN's projection carries no `OREB`, `DREB`, `DD` or `TD`; the current average does. Every gap is therefore smaller than a like-for-like gap, by the *bonus* figure on each player's driver line.

## Headline

**4 rostered players are 10+ FP/g under projection, on 3 of 8 teams.**

| Team | Flagged | Top 3 by projection (current / projected) |
|---|---:|---|
| Cream Abdul-Yammar | 2 | Victor Wembanyama 73.5/60.5 · LaMelo Ball 34.4/46.4 · Josh Giddey 34.6/46.2 |
| Matt Wright's Foxies | 1 | Shai Gilgeous-Alexander 48.5/56.8 · Cooper Flagg 51.7/45.4 · Evan Mobley 39.9/43.3 |
| Melbourne poopoo | 1 | Anthony Davis 50.4/49.6 · Anthony Edwards 52.5/47.2 · Karl-Anthony Towns 52.3/44.1 |
| Come-in Cider (us) | 0 | Cade Cunningham 48.8/50.4 · Kawhi Leonard 40.0/45.8 · Jamal Murray 48.3/43.9 |
| Dr White Slong | 0 | Giannis Antetokounmpo 60.8/57.6 · Donovan Mitchell 44.3/46.5 · Joel Embiid 39.5/45.4 |
| Lauri Birds | 0 | Nikola Jokic 63.4/67.2 · Tyrese Haliburton 53.2/48.6 · Stephen Curry 44.4/43.0 |
| Snow Time Lakers | 0 | Jalen Johnson 45.4/50.0 · Jayson Tatum 46.5/48.1 · Kyrie Irving 39.9/44.2 |
| Team Nic Kerr | 0 | Luka Doncic 60.7/60.6 · Domantas Sabonis 44.9/46.7 · Tyrese Maxey 42.2/45.1 |

## Since the last Slump Watch

Compared with [20261130-slump-watch.md](20261130-slump-watch.md), this morning's run (05:27 UTC, through scoring period 41). No NBA game has finished since then: tonight's run (21:55 UTC) reads scoring period 42, Monday 30 Nov, and Monday's games tip at 7 PM ET. The rostered pool went from 111 players to 110.

- **Our roster:** the 30 Nov sync (19:24 UTC) recorded one move: **Anthony Black dropped, Kel'el Ware added** (`council/roster.csv`).
  - The same sync changed `council/taken.txt` for other teams: De'Andre Hunter and Jakob Poeltl left their rosters, and OG Anunoby rejoined one.
- **Headline:** unchanged at **4 players on 3 teams**.
- **Joined the flagged list:** nobody. **Left it:** nobody. All four gaps are unchanged: Brandon Ingram −15.0, LaMelo Ball −12.1, Josh Giddey −11.6, De'Aaron Fox −11.1. Only the rolling windows moved, with no game played:
  - **Ball:** L15 31.0 (7) → 28.5 (6), L30 36.7 (14) → 35.5 (13). His L7 is unchanged at 36.0 (2).
  - **Giddey:** L7 51.0 (3) → 32.0 (2), L15 38.1 (7) → 40.0 (6), L30 37.3 (13) → 38.7 (12).
    - His 89-FP game of 22 Nov is no longer in the L7 (`gamelog.py`). The report's last-7-days line now reads 2 GP, 28.0 min and 9.0 ast.
  - **Fox and Ingram:** unchanged.
- **Gaps that moved 3+ FP/g:** none. Every player in both reports' flagged, near-the-line and trade tables has the same gap as this morning.
- **Drivers:** unchanged. Ball and Giddey are *minutes*, Fox is *efficiency* and Ingram is *both*.
- **Flagged and not active on ESPN:** LaMelo Ball went **Out → Day-to-day** (ESPN est. back 01 Dec, unchanged). Josh Giddey is still Day-to-day (ESPN est. 01 Dec).
- **Near the line:** 18 names this morning, 18 tonight.
  - **Joined (1):** Kel'el Ware (us), −6.9 (#8, minutes, L7 41.8). He was a free agent this morning.
  - **Left (1):** John Collins (DET), −8.0 this morning. `form.py` lists him as a free agent, which answers this morning's question about where he was rostered.
  - **Same gap, L7 moved:**
    - Desmond Bane, L7 30.0 → 28.7;
    - Shai Gilgeous-Alexander, 49.3 → 49.0;
    - Derrick White, 26.8 → 28.0 (rank #6 → #7);
    - Josh Hart, 43.0 → 41.0 (rank #9 → #10);
    - Ivica Zubac, 32.5 → 33.7;
    - Alex Sarr, 21.7 → 13.0;
    - Trae Young, 42.0 → 44.5.
  - **Our other near-the-line players** are unchanged: Jalen Duren (−8.7) and Kawhi Leonard (−5.8).
- **Last 7 days lists:**
  - *Flagged, but within 10 of projection over the last 7 days:* Josh Giddey (L7 51.0 in 3) → **none**. His L7 is now 32.0 (2).
  - *Not flagged, but 10+ under projection over the last 7 days:* 13 names this morning, 11 tonight.
    - **Joined (1):** Nikola Jokic (Lauri Birds), L7 48.7 in 3 against a projection of 67.2, an L7 gap of −18.5. This morning his L7 was 61.0 (4).
    - **Left (3):**
      - Anthony Black, whom we dropped. He is on waivers, with an L7 of 10.0 (2) (`form.py`).
      - Kyrie Irving (Snow Time Lakers). His L7 is now 27.0 in 1 game (`form.py`), under the list's 2-game minimum.
      - Derrick White (Dr White Slong). His L7 went from 26.8 (4) to 28.0 (3), now within 10 of his 37.0 projection.
    - **Still listed (10):**
      - moved: Alex Sarr 21.7 (3) → 13.0 (2); Pascal Siakam 26.5 (4) → 23.0 (3); Onyeka Okongwu 21.7 (3) → 23.0 (2); Jalen Brunson 32.5 (4) → 32.7 (3);
      - unchanged: Tyrese Maxey 29.0 (4), Jaylen Brown 22.5 (2), Michael Porter Jr. 26.2 (4), James Harden 29.7 (3), Ty Jerome 32.0 (4), Brandon Miller 26.7 (3).
- **Under 2026, not under projection:** the same five names.
  - Nikola Jokic: L7 61.0 (4) → 48.7 (3), L15 60.9 (8) → 60.0 (7), L30 64.2 (14) → 64.8 (13).
  - Alex Sarr: L7 21.7 (3) → 13.0 (2), L30 27.5 (14) → 29.5 (13).
  - Tyrese Maxey: his L30 went from 40.4 (15) → 42.3 (14) to 40.1 (14) → 42.2 (13).
  - Jalen Duren and James Harden are unchanged.
- **ESPN status** (the timelines are under *Research*):
  - **In the report:**
    - LaMelo Ball: Out → **Day-to-day**.
    - **Jamal Murray (us), in the pending offer:** Active → **Day-to-day** (ESPN est. back 30 Nov).
  - **From `injuries.py` (30 Nov, about 22:15 UTC), for other players the report names:**
    - Cade Cunningham (us, headline): Out, ESPN est. 30 Nov → **02 Dec**.
    - Jalen Duren (us, near the line): Out, ESPN est. 30 Nov → **02 Dec**.
    - Kawhi Leonard (us, near the line): Out, ESPN est. 03 Dec → **07 Dec**.
    - Evan Mobley (Matt Wright's Foxies, headline): Out, ESPN est. 01 Dec → **10 Dec**.
    - Josh Hart (Dr White Slong, near the line): Out → **Day-To-Day**, left calf, ESPN est. 01 Dec.
    - Damian Lillard (Matt Wright's Foxies, near the line): Out → **Day-To-Day**, right calf soreness, ESPN est. 01 Dec.
    - Joel Embiid (Dr White Slong, near the line): Day-To-Day → **off ESPN's injury list** (`form.py`: active).
    - Jaylen Brown (Snow Time Lakers, Last 7 days): Day-To-Day, ESPN est. 01 Dec → **02 Dec**.
    - Unchanged: Stephen Curry (Lauri Birds, headline), Out, ESPN est. 07 Dec. Kyrie Irving is still off the list.
  - **Ours, not in the report:** Trey Murphy III (Out, knee) and Paul George (Out, rest) are new to ESPN's list, both with ESPN est. 02 Dec. Both sit on Monday 30 (see *Research*).
- **Our pending trades:** 3 offers this morning, **1** tonight.
  - **Still open:** Donovan Mitchell (Dr White Slong, our opponent this week) for Jamal Murray. Dr White Slong proposed it, and it expires 30 Nov 22:32 UTC.
    - Murray's figures moved without a game: L7 51.0 (4) → 38.0 (3), L15 46.2 (8) → 45.9 (7), L30 49.6 (14) → 48.5 (13).
    - His gap is unchanged at +4.4, and his ESPN status went Active → Day-to-day (ESPN est. back 30 Nov).
    - Mitchell's figures are unchanged.
  - **Gone (2):** both offers we made to Lauri Birds, which were due 02 Dec: Ausar Thompson, and Kevin Durant, each for Jalen Smith and Anthony Black.
    - Black left our roster in the 30 Nov sync, and tonight's `mPendingTransactions` read no longer lists either offer.

## Research

New since this morning's research (about 06:00 UTC). Bullets marked *unchanged* still hold as written this morning. The official report cited is the 5:00 PM ET one ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)).

- The 5:15 PM ET report, the latest posted (5:30 PM returned 403), changes only one thing: it adds Miami. It lists **Giannis Antetokounmpo** (Dr White Slong, headline table) **questionable** for Tue 1 vs ATL with left posterior tibialis tightness ([NBA injury report, 30 Nov 5:15 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_15PM.pdf)). No timetable reported; ESPN lists him active, with no estimate.
- For Tuesday, MIN, POR, LAC, PHX, UTAH, GS and HOU had still not submitted.

**Flagged:**

- **De'Aaron Fox (SA, Matt Wright's Foxies):** unchanged except for Monday's lineup.
  - **New:** San Antonio has ruled out Victor Wembanyama ("low back injury management") and Dylan Harper ("left hip external rotator injury management") for Monday at MIL. Fox is not on the report ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf); [Air Alamo, 30 Nov](https://airalamo.com/spurs-bucks-injury-report-wembanyama-and-harper-are-out-and-bryant-has-minutes-to-earn)).
    - Mitch Johnson had floated Harper returning to the starting five as early as Monday ([Hoops Rumors, citing the San Antonio Express-News' Jeff McDonald, 29 Nov](https://www.hoopsrumors.com/2026/11/southwest-notes-williamson-harris-cisse-harper.html)). That now waits until at least Wed 2 vs TOR.
    - Harper and Wembanyama: no timetable reported; *ESPN est.* 02 Dec for both.
  - *Unchanged:* in Sunday's 126-105 win over BOS he had 2 pts (1-4, 0-2 3PT), 0 reb, 3 ast and 3 TO in 26 min, 0 FP (`gamelog.py`) ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910052)).
  - *Unchanged:* after Friday's game, RotoWire wrote that Fox "doesn't seem able to find a role he's comfortable in when he's not the primary ball-handler" ([CBS Sports/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/spurs-deaaron-fox-quiet-in-return-to-lineup/)).
  - *Unchanged:* he is not injured. He came back on Friday from a bruised right shin ([Hoops Rumors, 28 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-harper-fox-fears-black-davis-adams.html)).
  - From `form.py`: season 27.1 (18), L7 7.5 (2), small sample, L15 12.4 (5), L30 22.9 (13), Rate 16.5, projected 38.2.
    - His L7 is 19.6 under his season, on two games, a small sample: 15 FP on Friday and 0 on Sunday.
    - The cause is production, not minutes: 28.0 over L7 against 28.9 for the season.
- **Brandon Ingram (LAC, Melbourne poopoo):** unchanged.
  - His minutes in four games back are 27, 26, 32 and 30 (`gamelog.py`), and no minutes limit has been reported. Sunday at GS: 8 pts (4-13) and 23 FP in 30 min ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910059)).
  - LAC had not submitted its report for Tue 1 at PHX by 5:00 PM ET (official report above).
  - From `form.py`: season, L7, L15 and L30 are all 23.5 (4); Rate 24.4; projected 38.5. His L7 equals his season because all four games fall in it.
- **LaMelo Ball (MIN, Cream Abdul-Yammar):** ESPN moved him from Out to **Day-to-day** (tonight's report; `injuries.py`). He missed Friday and Sunday with the left ankle sprain.
  - MIN won Sunday's game at SAC without him ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910060)). MIN had not submitted its report for Tue 1 at POR by 5:00 PM ET (official report above).
  - **Expected return:** no timetable reported. His earliest game is Tue 1 Dec at POR ([CBS Sports, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/timberwolves-lamelo-ball-remains-out-sunday/)); *ESPN est.* 01 Dec.
  - From `form.py`: season 34.4 (19), L7 36.0 (2), small sample, L15 28.5 (6), L30 35.5 (13), Rate 34.0, projected 46.4. His L7 is within 5 of his season.
- **Josh Giddey (CHI, Cream Abdul-Yammar):** he practised with the team on Monday after missing Saturday with right ankle soreness ([Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/tiago-splitter-provides-injury-updates-193003863.html)).
  - Chicago lists him **probable** for Tue 1 vs NY (official report above).
  - **Expected return:** Tue 1 Dec vs NY (probable on the official report); *ESPN est.* 01 Dec.
  - From `form.py`: season 34.6 (18), L7 32.0 (2), small sample, L15 40.0 (6), L30 38.7 (12), Rate 36.8, projected 46.2.
    - His L7 is now within 5 of his season.
    - This morning's +16.4 note no longer applies: the 89-FP game of 22 Nov has rolled out of the window (`gamelog.py`).

**Our players in the report:**

- **Kel'el Ware (MIL, added 30 Nov, new near the line at −6.9):** his gap is a *minutes* gap: 19.8 min for the season, against a projection built for a starter. The starting job is now his for weeks.
  - **Myles Turner's injury:** an MRI showed a sprained right MCL. Turner will be re-evaluated in six weeks, and the injury "suggests Turner won't require surgery" ([Hoops Rumors, citing the Bucks, 30 Nov](https://www.hoopsrumors.com/2026/11/myles-turner-out-at-least-six-weeks-with-sprained-mcl.html)).
    - Chris Haynes: out "at least six weeks". Rotoworld: Ware should start "until Turner is back" ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/myles-turner-knee-out-at-least-six-weeks)).
    - Turner: re-evaluation in six weeks (reported); *ESPN est.* 12 Jan.
    - No minutes figure has been reported for Ware.
  - From `form.py`: season 26.9 (21), L7 41.8 (4), L15 34.4 (8), L30 27.0 (16), Rate 34.2, projected 33.8.
    - His L7 is +14.8 over his season, from minutes (24.0 over L7, 19.8 for the season).
    - It holds 67 FP in 31 min on 28 Nov, after Turner left ([ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910049)), and 47 FP in 22 min on 25 Nov (`gamelog.py`).
  - MIL plays Mon 30 vs SA, Wed 2 vs NY and Sun 6 at UTAH.
- **Cade Cunningham (DET, Out):** ruled out for Monday vs DEN with right knee tendinopathy, his fourth straight absence (official report above).
  - Bickerstaff: "It's one of those things that we're trying our best to make sure we protect him... But it's important he gets right. We have a long season ahead of us." His next chance is Wed 2 vs MEM ([Heavy, 30 Nov](https://heavy.com/sports/nba/detroit-pistons/jalen-duren-hamstring-cunningham-out-nuggets/)).
  - *Unchanged:* "Cunningham's return remains uncertain" ([The Detroit News via Yahoo Sports, 29 Nov](https://sports.yahoo.com/nba/articles/pistons-taking-cautionary-approach-amid-160248108.html)).
  - **Expected return:** no timetable reported; *ESPN est.* 02 Dec, moved from 30 Nov.
  - From `form.py`: season 48.8 (15), no game in his L7, L15 39.0 (3), L30 52.8 (9), Rate 46.5, projected 50.4.
- **Jalen Duren (DET, Out):** ruled out for Monday with the right hamstring strain (official report above).
  - Heavy, citing ClutchPoints' Brett Siegel: "There is a chance" he returns this week. He has practised with the Pistons and the Motor City Cruise, and he was assigned to the G League again on Monday ([Heavy, 30 Nov](https://heavy.com/sports/nba/detroit-pistons/jalen-duren-hamstring-cunningham-out-nuggets/)).
  - *Unchanged:* "the Pistons are poised to welcome Duren back soon" ([The Detroit News via Yahoo Sports, 29 Nov](https://sports.yahoo.com/nba/articles/pistons-taking-cautionary-approach-amid-160248108.html)).
  - **Expected return:** no timetable reported; *ESPN est.* 02 Dec, moved from 30 Nov. DET plays Wed 2 vs MEM and Sat 5 vs BOS.
  - From `form.py`: season 33.5 (2) → 44.0 (1), small sample; Rate 44.1, small sample. He has no game in his L7, L15 or L30.
- **Kawhi Leonard (TOR, Out, IR):** Toronto has ruled him out for Tue 1 at HOU with "left knee injury management" (official report above).
  - The re-evaluation due about 1 Dec has no reported result ([RotoWire, citing ESPN's Marc J. Spears, 24 Nov](https://rotowire.com/basketball/headlines/kawhi-leonard-injury-to-be-re-evaluated-in-one-week-540857)).
  - **Expected return:** no timetable reported; *ESPN est.* 07 Dec, moved from 03 Dec. TOR plays Tue 1 at HOU and Wed 2 at SA, then Mon 7 vs CHA.
  - From `form.py`: season 40.0 (2), small sample; Rate 43.3, small sample. He has no game in his L7, L15 or L30.
- **Jamal Murray (DEN, in the Mitchell offer, Day-to-day):** **questionable** for Monday at DET with "left knee injury management", on the second night of a back-to-back (official report above; [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/jamal-murray-christian-braun-questionable-vs-det)).
  - Aaron Gordon has the same listing, and Braun and DeRozan are questionable too.
  - David Adelman on resting players: "If we make that decision, obviously tomorrow would make sense" ([Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/nuggets-notes-jokic-mondays-game-t-jones-brazile.html)).
  - Tyus Jones would start if Murray sits (NBC Sports, above).
  - **Expected return:** a game-time decision for Monday. DEN's Wed 2 and Sun 6 games are not back-to-backs. *ESPN est.* 30 Nov.
  - *Unchanged:* in Sunday's 118-105 loss at TOR he had 18 pts (7-19, 0-5 3PT), 3 reb, 4 ast, 2 stl and 2 TO in 34 min, 28 FP ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910057); `gamelog.py`).
  - From `form.py`: season 48.3 (18) → 50.7 (17), L7 38.0 (3), L15 45.9 (7), L30 48.5 (13), Rate 44.5, projected 43.9.
    - His L7 is 10.3 under his season.
    - The window holds 29 FP on 24 Nov, 57 on 27 Nov and Sunday's 28. His 90-FP game of 22 Nov has rolled out (`gamelog.py`).
    - His minutes are steady (35.0 over L7, 36.7 for the season), so the cause is shooting.
- **Trey Murphy III and Paul George (ours, not in the report):** both sit Monday on the second night of a back-to-back, and both are expected back Wednesday.
  - **Murphy:** out at SAC with bilateral patellar tendinopathy (official report above). He played 35 min and scored 30 on Sunday.
    - RotoWire: he "will take a seat for the second half of New Orleans' back-to-back set". It "wouldn't be surprising to see him continue to sit out at least one half of back-to-back sets for the foreseeable future" ([CBS Sports/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/pelicans-trey-murphy-wont-play-monday-541722/)).
    - **Expected return:** Wed 2 vs LAL, which is not a back-to-back. No longer timetable has been reported. *ESPN est.* 02 Dec.
  - **George:** out at DAL for rest. He "should return to action Wednesday" ([CBS Sports/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/celtics-paul-george-resting-monday/); [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/paul-george-rest-out-monday-vs-mavericks)).
    - **Expected return:** Wed 2 (reported); *ESPN est.* 02 Dec.

**Our pending trade (the player we would receive):**

- **Donovan Mitchell (CLE, Dr White Slong, offered for Murray):** unchanged. The offer expires 30 Nov 22:32 UTC.
  - In Sunday's 124-119 loss to MIA he had 27 pts (9-21), 9 ast, 5 stl, 4 reb and 6 TO in 35 min, 55 FP ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910054); `gamelog.py`).
  - He is not on Cleveland's report for Tue 1 vs IND (official report above).
  - From `form.py`: season 44.3 (19), L7 54.7 (3), L15 50.5 (6), L30 44.7 (14), Rate 49.7, projected 46.5.
    - His L7 is +10.4 over his season, from 49, 60 and 55 FP (`gamelog.py`).
    - The cause is production on slightly more minutes: 35.3 over L7, 33.3 for the season.

**On the lists:**

- **Nikola Jokic (DEN, Lauri Birds), new to the Last 7 days list:**
  - His L7 of 48.7 (3) holds 37 FP in 33 min on 24 Nov, 60 on 27 Nov and 49 in 39 min on Sunday at TOR (`gamelog.py`; [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910057)). His 98-FP game of 22 Nov has rolled out.
  - He is not injured. He is not on Denver's report for Monday at DET (official report above).
  - From `form.py`: season 63.4 (18) → 65.7 (17), L7 48.7 (3), L15 60.0 (7), L30 64.8 (13), Rate 58.9, projected 67.2.
    - His L7 is 14.8 under his season, on normal minutes (36.0 over L7, 36.9 for the season).
    - The cause is the 37-FP night and the rolling window. I found no other reason.
- **Alex Sarr (WSH, Team Nic Kerr):** his L7 is now 13.0 (2), a small sample (noise): 15 FP on 24 Nov and 11 in 29 min on 28 Nov (`gamelog.py`).
  - Washington fired coach Brian Keefe on Saturday, and Adam Caporn is the interim coach ([Hoops Rumors, citing Marc Stein, 30 Nov](https://www.hoopsrumors.com/2026/11/steins-latest-keefe-jenkins-lavine-cisse-bates-highsmith.html)).
  - From `form.py`: season 28.6 (19), L15 25.4 (7), L30 29.5 (13), Rate 23.4, projected 36.6.
- **Ty Jerome (MEM, Melbourne poopoo):** *unchanged.* In Sunday's 103-95 loss to LAL he had 11 pts (4-15, 1-7 3PT) and 11 FP in 27 min ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910051); `gamelog.py`).
  - From `form.py`: season 37.7 (16), L7 32.0 (4), L15 32.4 (5), L30 35.4 (11), Rate 33.9.
    - His L7 is 5.7 under his season.
    - The causes are his last two games' shooting and slightly fewer minutes: 27.0 over L7, 29.5 for the season.
- **Jalen Brunson (NY, Melbourne poopoo):** In Sunday's 132-108 home loss to ATL he had 20 pts (8-17) and 32 FP in 31 min ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910056); `gamelog.py`).
  - From `form.py`: season 40.4 (20), L7 32.7 (3), L15 39.5 (8), L30 42.0 (14), Rate 38.1.
    - His L7 is 7.7 under his season, on normal minutes (35.7 over L7, 34.5 for the season).
    - It holds Sunday's 32 in a blowout and a 20-FP game on 25 Nov. I found no other reason.
  - New York is not on Monday's slate. NY's report for Tue 1 at CHI lists only Andre Drummond (out) and Josh Hart (questionable, left calf tightness; no timetable reported; *ESPN est.* 01 Dec) (official report above).

## By team

**Rank** is the player's rank on their fantasy roster by projection. **Min** is current / projected minutes. **Rate** is current FP/min as a share of projected FP/min. The driver line splits the gap into category shortfalls, in FP/g.

### Cream Abdul-Yammar: 2

| Player | NBA | Rank | GP | Min | Rate | Current | L7 | L15 | L30 | Projected | Gap | 2026 | ESPN status |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| LaMelo Ball | MIN | #2 | 19 | 28.5 / 32.9 | 0.85 | 34.4 (19) | 36.0 (2) | 28.5 (6) | 35.5 (13) | 46.4 | **−12.1** | 41.1 | Day-to-day, ESPN est. back 01 Dec |
| Josh Giddey | CHI | #3 | 18 | 28.6 / 35.5 | 0.93 | 34.6 (18) | 32.0 (2) | 40.0 (6) | 38.7 (12) | 46.2 | **−11.6** | 46.2 | Day-to-day, ESPN est. back 01 Dec |

- **LaMelo Ball** (minutes): scoring −6.7, reb −1.2, ast −5.1, stocks +0.4, TO −0.0; bonus +0.7.
  - Current: 28.5 min, 17.3 pts, 6.2-15.3 FG, 1.6-2.1 FT, 4.4 reb, 5.7 ast, 1.6 stl, 0.2 blk, 3.3 TO
  - Last 7 days (2 GP): 29.5 min, 18.0 pts, 6.5-17.0 FG, 1.5-1.5 FT, 4.5 reb, 5.5 ast, 1.0 stl, 0.5 blk, 2.0 TO
  - Projected: 32.9 min, 23.9 pts, 8.3-20.5 FG, 2.8-3.2 FT, 5.6 reb, 8.3 ast, 1.4 stl, 0.3 blk, 3.3 TO
- **Josh Giddey** (minutes): scoring −8.7, reb −2.8, ast −0.8, stocks −3.5, TO +1.1; bonus +3.0.
  - Current: 28.6 min, 10.4 pts, 4.1-9.7 FG, 1.2-1.8 FT, 6.4 reb, 9.2 ast, 0.4 stl, 0.6 blk, 3.2 TO
  - Last 7 days (2 GP): 28.0 min, 8.0 pts, 3.5-11.0 FG, 1.0-1.0 FT, 6.5 reb, 9.0 ast, 0.5 stl, 0.5 blk, 2.0 TO
  - Projected: 35.5 min, 18.5 pts, 6.6-14.5 FG, 3.4-4.4 FT, 9.2 reb, 9.6 ast, 1.2 stl, 0.6 blk, 3.8 TO
- **Near the line:** Desmond Bane −5.5 (#8, efficiency, L7 28.7).

### Matt Wright's Foxies: 1

| Player | NBA | Rank | GP | Min | Rate | Current | L7 | L15 | L30 | Projected | Gap | 2026 | ESPN status |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| De'Aaron Fox | SA | #7 | 18 | 28.9 / 31.3 | 0.77 | 27.1 (18) | 7.5 (2) | 12.4 (5) | 22.9 (13) | 38.2 | **−11.1** | 37.6 | Active |

- **De'Aaron Fox** (efficiency): scoring −9.4, reb −0.2, ast −0.4, stocks −1.0, TO −0.5; bonus +0.5.
  - Current: 28.9 min, 11.8 pts, 3.9-8.3 FG, 3.3-3.9 FT, 3.8 reb, 5.4 ast, 1.1 stl, 0.3 blk, 2.6 TO
  - Last 7 days (2 GP): 28.0 min, 7.0 pts, 3.0-7.0 FG, 1.0-1.5 FT, 2.5 reb, 2.5 ast, 0.0 stl, 0.0 blk, 3.0 TO
  - Projected: 31.3 min, 20.6 pts, 7.7-16.3 FG, 3.2-4.2 FT, 4.0 reb, 5.6 ast, 1.4 stl, 0.3 blk, 2.3 TO
- **Near the line:** Shai Gilgeous-Alexander −8.3 (#1, efficiency, L7 49.0), Brandon Miller −8.2 (#8, efficiency, L7 26.7), Damian Lillard −7.2 (#6, efficiency, L7 40.0).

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

- **Near the line:** Jalen Duren −8.7 (#5, minutes, L7 —), Kel'el Ware −6.9 (#8, minutes, L7 41.8), Kawhi Leonard −5.8 (#2, minutes, L7 —).

### Dr White Slong: 0

No one flagged.

- **Near the line:** Derrick White −7.4 (#7, minutes, L7 28.0), Joel Embiid −5.9 (#3, efficiency, L7 41.0), Josh Hart −5.6 (#10, efficiency, L7 41.0).

### Lauri Birds: 0

No one flagged.

- **Near the line:** Darius Garland −7.9 (#5, efficiency, L7 31.2), Kevin Durant −7.0 (#4, efficiency, L7 40.3), Ivica Zubac −5.9 (#7, minutes, L7 33.7).

### Snow Time Lakers: 0

No one flagged.


### Team Nic Kerr: 0

No one flagged.

- **Near the line:** Alex Sarr −8.0 (#7, efficiency, L7 13.0), Trae Young −7.4 (#4, efficiency, L7 44.5), James Harden −7.0 (#5, efficiency, L7 29.7), Michael Porter Jr. −6.3 (#6, efficiency, L7 26.2).

## Drivers

- *minutes*: 3+ minutes short of projection while producing at least 85% of the projected rate.
- *efficiency*: within 3 minutes of projection, so the shortfall is production.
- *both*: minutes short and the rate down too.

| Driver | Flagged players |
|---|---|
| minutes | LaMelo Ball, Josh Giddey |
| efficiency | De'Aaron Fox |
| both | Brandon Ingram |

- **Flagged and not active on ESPN:** Josh Giddey (Day-to-day, ESPN est. back 01 Dec), LaMelo Ball (Day-to-day, ESPN est. back 01 Dec).

## Last 7 days

Players with 2+ games in the last 7 days whose L7 FP/g tells a different story from the season.

- **Flagged, but within 10 of projection over the last 7 days:** none.
- **Not flagged, but 10+ under projection over the last 7 days:** Alex Sarr (Team Nic Kerr, L7 13.0 in 2 vs projected 36.6, L7 gap −23.6, season gap −8.0), Nikola Jokic (Lauri Birds, L7 48.7 in 3 vs projected 67.2, L7 gap −18.5, season gap −3.8), Pascal Siakam (Matt Wright's Foxies, L7 23.0 in 3 vs projected 41.1, L7 gap −18.1, season gap −4.6), Tyrese Maxey (Team Nic Kerr, L7 29.0 in 4 vs projected 45.1, L7 gap −16.1, season gap −2.9), Jaylen Brown (Snow Time Lakers, L7 22.5 in 2 vs projected 38.6, L7 gap −16.1, season gap −0.1), Michael Porter Jr. (Team Nic Kerr, L7 26.2 in 4 vs projected 38.9, L7 gap −12.7, season gap −6.3), James Harden (Team Nic Kerr, L7 29.7 in 3 vs projected 42.1, L7 gap −12.4, season gap −7.0), Onyeka Okongwu (Cream Abdul-Yammar, L7 23.0 in 2 vs projected 34.8, L7 gap −11.8, season gap −0.4), Ty Jerome (Melbourne poopoo, L7 32.0 in 4 vs projected 43.5, L7 gap −11.5, season gap −5.8), Jalen Brunson (Melbourne poopoo, L7 32.7 in 3 vs projected 43.8, L7 gap −11.2, season gap −3.5), Brandon Miller (Matt Wright's Foxies, L7 26.7 in 3 vs projected 37.4, L7 gap −10.7, season gap −8.2).

## Under 2026, not under projection

10+ under last season's average, but within 10 of projection.

| Player | Team | GP | Min | Current | L7 | L15 | L30 | Projected | 2026 |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|
| Jalen Duren | Come-in Cider (us) | 2 | 19.0 / 31.0 | 33.5 | — | — | — | 42.2 | 44.3 |
| Nikola Jokic | Lauri Birds | 18 | 36.9 / 35.6 | 63.4 | 48.7 (3) | 60.0 (7) | 64.8 (13) | 67.2 | 74.9 |
| Alex Sarr | Team Nic Kerr | 19 | 26.7 / 28.6 | 28.6 | 13.0 (2) | 25.4 (7) | 29.5 (13) | 36.6 | 39.4 |
| Tyrese Maxey | Team Nic Kerr | 20 | 35.2 / 34.2 | 42.2 | 29.0 (4) → 34.0 (3) | 34.0 (7) → 37.3 (6) | 40.1 (14) → 42.2 (13) | 45.1 | 52.8 |
| James Harden | Team Nic Kerr | 19 | 33.8 / 33.6 | 35.1 | 29.7 (3) | 39.5 (6) | 36.9 (14) | 42.1 | 45.1 |

## Our pending trades

With **Dr White Slong**, proposed to us, expires 30 Nov 22:32 UTC.

| Player | Side | GP | Min | Current | L7 | L15 | L30 | Projected | Gap | ESPN status |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| Donovan Mitchell | we receive | 19 | 33.3 / 33.9 | 44.3 | 54.7 (3) | 50.5 (6) | 44.7 (14) | 46.5 | −2.2 | Active |
| Jamal Murray | we send | 18 | 36.7 / 35.0 | 48.3 | 38.0 (3) | 45.9 (7) | 48.5 (13) | 43.9 | +4.4 | Day-to-day, ESPN est. back 30 Nov |

## Sources

- ESPN fantasy API, league 423671879: `mRoster`, `mTeam`, `mSettings`, `mStatus` and `mPendingTransactions` views, read 2026-11-30 21:55 UTC.
- ESPN NBA scoreboard and box scores (`site.api.espn.com`) for the live-game guard and the box-score check.
- **Research links:** [NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf) · [NBA injury report, 30 Nov 5:15 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_15PM.pdf) · [Air Alamo, 30 Nov](https://airalamo.com/spurs-bucks-injury-report-wembanyama-and-harper-are-out-and-bryant-has-minutes-to-earn) · [Hoops Rumors, citing the San Antonio Express-News' Jeff McDonald, 29 Nov](https://www.hoopsrumors.com/2026/11/southwest-notes-williamson-harris-cisse-harper.html) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910052) · [CBS Sports/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/spurs-deaaron-fox-quiet-in-return-to-lineup/) · [Hoops Rumors, 28 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-harper-fox-fears-black-davis-adams.html) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910059) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910060) · [CBS Sports, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/timberwolves-lamelo-ball-remains-out-sunday/) · [Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/tiago-splitter-provides-injury-updates-193003863.html) · [Hoops Rumors, citing the Bucks, 30 Nov](https://www.hoopsrumors.com/2026/11/myles-turner-out-at-least-six-weeks-with-sprained-mcl.html) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/myles-turner-knee-out-at-least-six-weeks) · [ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910049) · [Heavy, 30 Nov](https://heavy.com/sports/nba/detroit-pistons/jalen-duren-hamstring-cunningham-out-nuggets/) · [The Detroit News via Yahoo Sports, 29 Nov](https://sports.yahoo.com/nba/articles/pistons-taking-cautionary-approach-amid-160248108.html) · [RotoWire, citing ESPN's Marc J. Spears, 24 Nov](https://rotowire.com/basketball/headlines/kawhi-leonard-injury-to-be-re-evaluated-in-one-week-540857) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/jamal-murray-christian-braun-questionable-vs-det) · [Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/nuggets-notes-jokic-mondays-game-t-jones-brazile.html) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910057) · [CBS Sports/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/pelicans-trey-murphy-wont-play-monday-541722/) · [CBS Sports/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/celtics-paul-george-resting-monday/) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/paul-george-rest-out-monday-vs-mavericks) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910054) · [Hoops Rumors, citing Marc Stein, 30 Nov](https://www.hoopsrumors.com/2026/11/steins-latest-keefe-jenkins-lavine-cisse-bates-highsmith.html) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910051) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910056)
