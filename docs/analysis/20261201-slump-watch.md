# Slump Watch: 01 Dec 2026

- Generated 2026-12-01 07:13 UTC by `council/slump_watch.py`. This is **a report, not a council verdict**.
- **Flag:** current FP/g **10 or more** below ESPN's projected FP/g. *Near the line* is 5 to 10 below.
- **Data:** all 111 rostered players in league 423671879, through scoring period 42. Teams have played **2 to 22 games**.
- **Checks:** No NBA game was in progress. Every current, projected, L7, L15, L30 and 2026 average re-scored with `scripts/league_scoring.py` matches ESPN's league-scored total (0 mismatches). Scoring period 42 (Mon 30 Nov US) re-scored from ESPN's final NBA box scores: all 43 rostered lines match.
- **L7 / L15 / L30:** FP/g over the last 7, 15 and 30 days, games in brackets, from ESPN's rolling splits, re-scored with `scripts/league_scoring.py`. **A → B** means `council/gamelog.py` dropped an outlier from that window (a bad game 12+ FP under the next worst, or a short game 10+ minutes under the next fewest); B is the average without it.
- **Projection gap:** ESPN's projection carries no `OREB`, `DREB`, `DD` or `TD`; the current average does. Every gap is therefore smaller than a like-for-like gap, by the *bonus* figure on each player's driver line.

## Headline

**4 rostered players are 10+ FP/g under projection, on 3 of 8 teams.**

| Team | Flagged | Top 3 by projection (current / projected) |
|---|---:|---|
| Cream Abdul-Yammar | 2 | Victor Wembanyama 73.5/60.5 · LaMelo Ball 34.4/46.4 · Josh Giddey 34.6/46.2 |
| Matt Wright's Foxies | 1 | Shai Gilgeous-Alexander 48.5/56.8 · Cooper Flagg 51.6/45.4 · Evan Mobley 39.9/43.3 |
| Melbourne poopoo | 1 | Anthony Davis 50.8/49.6 · Anthony Edwards 52.5/47.2 · Karl-Anthony Towns 52.3/44.1 |
| Come-in Cider (us) | 0 | Cade Cunningham 48.8/50.4 · Kawhi Leonard 40.0/45.8 · Jamal Murray 48.3/43.9 |
| Dr White Slong | 0 | Giannis Antetokounmpo 60.8/57.6 · Donovan Mitchell 44.3/46.5 · Joel Embiid 39.5/45.4 |
| Lauri Birds | 0 | Nikola Jokic 63.4/67.2 · Tyrese Haliburton 53.2/48.6 · Stephen Curry 44.4/43.0 |
| Snow Time Lakers | 0 | Jalen Johnson 45.4/50.0 · Jayson Tatum 46.7/48.1 · Kyrie Irving 38.7/44.2 |
| Team Nic Kerr | 0 | Luka Doncic 59.3/60.6 · Domantas Sabonis 43.4/46.7 · Tyrese Maxey 42.2/45.1 |

## Since the last Slump Watch

Compared with [20261130b-slump-watch.md](20261130b-slump-watch.md), last night's run (30 Nov 21:55 UTC, before Monday's games tipped). Today's run (1 Dec 07:13 UTC) includes Monday 30 Nov: scoring period 42 re-scores from ESPN's final box scores, with all 43 rostered lines matching. The rostered pool went from 110 players to 111.

- **Our roster:** the 1 Dec sync (07:13 UTC) recorded one move: **Neemias Queta dropped, Coby White added** (`council/roster.csv`).
  - The same sync added Brook Lopez and Jakob Poeltl to other teams' rosters in `council/taken.txt`.
  - White is on neither the report's flagged list nor its near-the-line list.
- **Headline:** unchanged at **4 players on 3 teams**.
- **Joined the flagged list:** nobody. **Left it:** nobody.
- **Gaps that moved 3+ FP/g:** none. Fox is the only flagged player who played on Monday:
  - **De'Aaron Fox:** GP 18 → 19. Current 27.1 → 27.0, L7 7.5 (2) → 13.7 (3), L15 12.4 (5) → 14.7 (6), L30 22.9 (13) → 23.1 (14). Gap −11.1 → −11.2. Rate 0.77 → 0.76, minutes 28.9 → 29.2.
  - **Ingram, Ball and Giddey:** their figures are unchanged, since none of them played on Monday.
- **Drivers:** unchanged. Ball and Giddey are *minutes*, Fox is *efficiency* and Ingram is *both*.
- **Flagged and not active on ESPN:** LaMelo Ball went **Day-to-day → Out**, with ESPN est. 01 Dec → **02 Dec**. Josh Giddey is still Day-to-day (ESPN est. 01 Dec).
- **Near the line:** 18 names last night, 19 today.
  - **Joined (2):**
    - Austin Reaves (Cream Abdul-Yammar), −6.1 (#4, efficiency, L7 29.0);
    - Kyrie Irving (Snow Time Lakers), −5.5 (#3, minutes, L7 24.0).
  - **Left (1):** Kel'el Ware (us), −6.9 last night. His season average rose from 26.9 (21) to 28.8 (22) after Monday's 69 FP (`form.py`), which took him out of the 5-to-10 band.
  - **Gap moved (under 3):**
    - Brandon Miller −8.2 → −7.3 (L7 26.7 → 31.2);
    - Kevin Durant −7.0 → −7.7 (L7 40.3 → 35.5);
    - Alex Sarr −8.0 → −8.4 (L7 13.0 → 16.0);
    - Trae Young −7.4 → −6.4 (L7 44.5 → 48.3);
    - Michael Porter Jr. −6.3 → −5.5 (L7 26.2 → 30.6);
    - Derrick White −7.4 → −7.3 (L7 28.0 → 28.8).
  - **Same gap, L7 moved:** Shai Gilgeous-Alexander, L7 49.0 → 48.8.
  - **Unchanged:** Bane, Lillard, Jerome, Embiid, Hart, Garland, Zubac, Harden, and our Jalen Duren (−8.7) and Kawhi Leonard (−5.8).
- **Last 7 days lists:**
  - *Flagged, but within 10 of projection over the last 7 days:* still **none**.
  - *Not flagged, but 10+ under projection over the last 7 days:* 11 names last night, 12 today.
    - **Joined (3):**
      - Kyrie Irving (Snow Time Lakers), L7 24.0 in 2, an L7 gap of −20.2;
      - Austin Reaves (Cream Abdul-Yammar), L7 29.0 in 3, an L7 gap of −14.3;
      - Luka Doncic (Team Nic Kerr), L7 48.8 in 4, an L7 gap of −11.9.
    - **Left (2):** Michael Porter Jr., L7 26.2 (4) → 30.6 (5), and Brandon Miller, L7 26.7 (3) → 31.2 (4). Both scored well on Monday (see *Research*).
    - **Still listed (9):**
      - moved: Alex Sarr 13.0 (2) → 16.0 (3); Nikola Jokic 48.7 (3) → 52.2 (4);
      - unchanged: Pascal Siakam 23.0 (3), Tyrese Maxey 29.0 (4), Jaylen Brown 22.5 (2), James Harden 29.7 (3), Onyeka Okongwu 23.0 (2), Ty Jerome 32.0 (4), Jalen Brunson 32.7 (3).
- **Under 2026, not under projection:** the same five names.
  - Nikola Jokic: GP 18 → 19, L7 48.7 (3) → 52.2 (4), L15 60.0 (7) → 60.4 (8), L30 64.8 (13) → 64.7 (14).
  - Alex Sarr: GP 19 → 20, current 28.6 → 28.2, L7 13.0 (2) → 16.0 (3), L15 25.4 (7) → 25.0 (8), L30 29.5 (13) → 28.9 (14).
  - Jalen Duren, Tyrese Maxey and James Harden are unchanged.
- **Headline table:** only the figures moved. Cooper Flagg 51.7 → 51.6, Anthony Davis 50.4 → 50.8, Jayson Tatum 46.5 → 46.7, Kyrie Irving 39.9 → 38.7, Luka Doncic 60.7 → 59.3, Domantas Sabonis 44.9 → 43.4.
- **ESPN status** (timelines under *Research*):
  - **In the report:** LaMelo Ball, Day-to-day → **Out** (above).
  - **From `injuries.py` (1 Dec, about 07:20 UTC), for other players the report names:**
    - Damian Lillard (Matt Wright's Foxies, near the line): Day-To-Day, ESPN est. 01 Dec → **Out, ESPN est. 03 Dec**.
    - Jaylen Brown (Snow Time Lakers, Last 7 days): Day-To-Day → **Out**, ESPN est. 02 Dec (unchanged).
    - Victor Wembanyama (Cream Abdul-Yammar, headline): Out → **Day-To-Day**, ESPN est. 02 Dec.
    - Giannis Antetokounmpo (Dr White Slong, our opponent, headline): **new to ESPN's list**, Day-To-Day (left lower leg), ESPN est. 01 Dec.
    - Tyrese Haliburton (Lauri Birds, headline): **new to ESPN's list**, Out (left hamstring strain), ESPN est. 01 Dec.
    - Unchanged: Cade Cunningham (Out, ESPN est. 02 Dec), Jalen Duren (Out, 02 Dec), Kawhi Leonard (Out, 07 Dec), Evan Mobley (Out, 10 Dec), Stephen Curry (Out, 07 Dec), Anthony Edwards (Out, 21 Dec) and Josh Hart (Day-To-Day, 01 Dec). Joel Embiid and Kyrie Irving are still off the list.
  - **Ours, not in the report:**
    - Jamal Murray, who was in last night's pending-trade table: Day-To-Day, now listed for his knee rather than rest, ESPN est. 30 Nov → **02 Dec**.
    - Trey Murphy III and Paul George: Out → **Day-To-Day**, ESPN est. 02 Dec for both.
- **Our pending trades:** 1 offer last night, **none** today.
  - The offer of Donovan Mitchell (Dr White Slong) for Jamal Murray expired at 30 Nov 22:32 UTC, and today's `mPendingTransactions` read no longer lists it.

## Research

New since last night's research (about 22:00 UTC 30 Nov). It covers Monday's box scores and Tuesday's official report ([NBA injury report, 1 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_15AM.pdf)).

- That report covers all of Tuesday's teams except Houston, which had not submitted. No team had submitted for Wednesday.
- *ESPN est.* figures are from `injuries.py` (1 Dec, about 07:20 UTC). Form figures are from `form.py` (1 Dec, 07:16 UTC).

**Flagged:**

- **De'Aaron Fox (SA, Matt Wright's Foxies):** another poor shooting night, with no injury.
  - **Monday's game:** in the 132-125 loss at MIL he had 17 pts (7-21, 1-9 3PT), 4 reb, 5 ast and 2 TO in 34 min, 26 FP ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910066); `gamelog.py`).
  - **Fox:** asked whether health explained the slump, he said "No, just make a shot... Got to make shots." Over his last seven games he is 1-of-25 from three ([Basketnews, citing the San Antonio Express-News' Tom Orsborn, 1 Dec](https://basketnews.com/news-260515-deaaron-fox-makes-blunt-admission-amid-horrible-struggles-for-spurs.html)).
  - **Teammates:** Wembanyama ("low back injury management") and Harper ("left hip external rotator injury management") sat Monday ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910066)).
    - ESPN now lists both day-to-day. No timetable reported for either; *ESPN est.* 02 Dec for both.
    - SA plays Wed 2 vs TOR, and had not submitted its report (official report above).
  - *Unchanged:* RotoWire wrote that Fox "doesn't seem able to find a role he's comfortable in when he's not the primary ball-handler" ([CBS Sports/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/spurs-deaaron-fox-quiet-in-return-to-lineup/)). He came back on 27 Nov from a bruised right shin ([Hoops Rumors, 28 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-harper-fox-fears-black-davis-adams.html)).
  - **From `form.py`:** season 27.0 (19), L7 13.7 (3), L15 14.7 (6), L30 23.1 (14), Rate 19.2, projected 38.2.
    - His L7 is 13.3 under his season (15, 0 and 26 FP).
    - The cause is shooting, not minutes: 30.0 over L7 against 29.2 for the season.
- **Brandon Ingram (LAC, Melbourne poopoo):** unchanged. LAC did not play on Monday.
  - He is not on the Clippers' report for Tue 1 at PHX (official report above).
  - His minutes in his four games back are 27, 26, 32 and 30 (`gamelog.py`). No minutes limit has been reported.
  - **From `form.py`:** season, L7, L15 and L30 are all 23.5 (4); Rate 24.4; projected 38.5. His L7 equals his season because all four games fall in it.
  - LAC plays Tue 1 at PHX, Wed 2 vs MIN and Sun 6 at MIN.
- **LaMelo Ball (MIN, Cream Abdul-Yammar):** ESPN moved him from day-to-day to **Out**.
  - He is out for Tue 1 at POR with the left ankle sprain, his third straight absence. "The starting point guard's next chance to return will arrive Wednesday against the Clippers" ([CBS Sports/RotoWire, 30 Nov 5:49 PM ET](https://www.cbssports.com/fantasy/basketball/news/timberwolves-lamelo-ball-listed-out-for-tuesday/); official report above).
  - Terrence Shannon Jr. starts in his place ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/lamelo-ball-ankle-ruled-out-tuesday-vs-portland)).
  - **Expected return:** no timetable reported; his earliest game is Wed 2 at LAC. *ESPN est.* 02 Dec.
  - **From `form.py`:** season 34.4 (19), L7 36.0 (2), a small sample, L15 28.5 (6), L30 35.5 (13), Rate 34.0, projected 46.4. His L7 is within 5 of his season.
- **Josh Giddey (CHI, Cream Abdul-Yammar):** **probable** for Tue 1 vs NY with right ankle soreness (official report above). He practised on Monday ([Hoops Rumors, citing The Athletic's Joel Lorenzi, 30 Nov](https://www.hoopsrumors.com/2026/11/bulls-notes-jones-giddey-powell-buzelis-hield-smith.html)).
  - **Expected return:** Tue 1 vs NY (probable); *ESPN est.* 01 Dec.
  - **From `form.py`:** season 34.6 (18), L7 32.0 (2), a small sample, L15 40.0 (6), L30 38.7 (12), Rate 36.8, projected 46.2. His L7 is within 5 of his season.

**Our players:**

- **Jalen Duren (DET, near the line, −8.7):** out for Monday's 112-99 win over DEN. He was assigned to the G League for the second time in three days, so that he could practise with the Motor City Cruise ([Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-pistons-nuggets-avdija-ball-curry-more.html)).
  - *Unchanged:* "There is a chance" he returns this week ([Heavy, 30 Nov](https://heavy.com/sports/nba/detroit-pistons/jalen-duren-hamstring-cunningham-out-nuggets/)).
  - **Expected return:** no timetable reported; *ESPN est.* 02 Dec. Detroit had not submitted its report for Wed 2 vs MEM (official report above).
  - **From `form.py`:** season 33.5 (2) → 44.0 (1), a small sample; Rate 44.1 (small sample). He has no game in his L7, L15 or L30.
- **Cade Cunningham (DET, headline):** missed Monday, his fourth straight game, with right knee tendinopathy ([Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-pistons-nuggets-avdija-ball-curry-more.html)).
  - The Detroit Free Press recap gives no return date ([Detroit Free Press via Yahoo Sports, 1 Dec](https://sports.yahoo.com/nba/articles/john-collins-erupts-leads-detroit-024340095.html)).
  - **Expected return:** no timetable reported. His next chance is Wed 2 vs MEM. *ESPN est.* 02 Dec.
  - **From `form.py`:** season 48.8 (15), no game in his L7, L15 39.0 (3), L30 52.8 (9), Rate 46.5.
- **Kawhi Leonard (TOR, IR, near the line, −5.8):** out for Tue 1 at HOU with "left knee injury management" (official report above).
  - The re-evaluation due about 1 Dec has no reported result ([CBS Sports/RotoWire, 24 Nov](https://www.cbssports.com/fantasy/basketball/news/raptors-kawhi-leonard-to-be-re-evaluated-in-one-week-540857/)).
  - **Expected return:** no timetable reported; *ESPN est.* 07 Dec. TOR's only other game this week is Wed 2 at SA.
  - **From `form.py`:** season 40.0 (2), a small sample; Rate 43.3 (small sample). He has no game in his L7, L15 or L30.
- **Kel'el Ware (MIL), who left the near-the-line list:** he started Monday for the injured Myles Turner ([CBS Sports/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/bucks-kelel-ware-starting-monday/)).
  - **Monday's game:** in the 132-125 win over SA he had 20 pts (7-13), 11 reb, 5 ast, 2 stl and 2 blk in 29 min, 69 FP ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910066); `gamelog.py`).
  - **Role:** Rotoworld: "Ware should be the Bucks' starting center for the foreseeable future", though that "will depend on his production" ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/kelel-ware-starts-records-20-10-5-2-2-line)).
  - **Myles Turner:** to be re-evaluated in six weeks (reported); *ESPN est.* 12 Jan ([Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/myles-turner-out-at-least-six-weeks-with-sprained-mcl.html)).
  - **From `form.py`:** season 28.8 (22), L7 47.2 (5), L15 38.2 (9), L30 29.5 (17), Rate 37.8, projected 33.8.
    - His L7 is 18.4 over his season.
    - The cause is minutes as the starter: 25.0 over L7 against 20.2 for the season, with 67 and 69 FP in his last two games.
  - MIL plays Wed 2 vs NY and Sun 6 at UTAH.
- **Coby White (CHA), added 1 Dec and not in the report's lists:** he scored 32 pts (11-20, 7-12 3PT) in 31 min as a starter in the 115-103 win over WSH, 40 FP ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910061); [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/coby-white-drops-game-high-32-points-vs-wizards)).
  - **Opening:** Kon Knueppel and Dennis Schroder (both left hamstring strains) were out (ESPN box, above). Earlier in November, Rotoworld said the team "continues to limit his minutes" (NBC Sports, above).
    - **Knueppel:** to be re-evaluated four weeks after 8 Nov ([Yahoo Sports, 8 Nov](https://sports.yahoo.com/nba/breaking-news/article/hornets-kon-knueppel-out-for-4-weeks-with-left-hamstring-strain-dennis-schroder-to-also-miss-time-222804266.html)); *ESPN est.* 12 Dec.
    - **Schroder:** re-evaluated two weeks after 8 Nov (same article), with no later timetable found; *ESPN est.* 12 Dec.
  - **From `form.py`:** season 26.2 (12), L7 43.2 (4), L15 37.0 (7), L30 26.2 (12), Rate 34.8, projected 32.9.
    - His L30 equals his season because all 12 games fall in it.
    - His L7 is 17.0 over his season, from minutes (28.8 over L7, 23.1 for the season) and shooting: 72 FP on 28 Nov and 40 on Monday.
  - CHA plays only Wed 2 at BOS this week.
- **Jamal Murray (DEN), out of the report now that the Mitchell offer has expired:** Denver rested him on Monday at DET, the second night of its first back-to-back. Aaron Gordon (also "left knee injury management"), Christian Braun (illness) and DeMar DeRozan (back spasms) sat too ([Heavy, updated 30 Nov](https://heavy.com/sports/nba/denver-nuggets/nuggets-injury-report-murray-gordon/)).
  - Heavy: Wednesday at PHI gives Denver's "injured regulars another opportunity to return" (same article).
  - **Expected return:** Wed 2 at PHI is his next game. No timetable reported. *ESPN est.* 02 Dec.
  - **From `form.py`:** season 48.3 (18) → 50.7 (17), L7 38.0 (3), L15 45.9 (7), L30 48.5 (13), Rate 44.5.
    - His L7 is 10.3 under his season, on steady minutes (35.0 over L7, 36.7 for the season).
    - *Unchanged:* the cause is shooting. The 90-FP game of 22 Nov has rolled out of the window (`gamelog.py`).

**New on the lists:**

- **Austin Reaves (LAL, Cream Abdul-Yammar), new near the line and on the Last 7 days list:** in Monday's 110-105 loss at HOU he had 18 pts (6-19, 3-10 3PT), 0 reb and 4 ast in 40 min, 20 FP ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910064); `gamelog.py`).
  - He came back on 27 Nov from a five-game absence with a left heel bruise, with no minutes limit ([Basketnews, 28 Nov](https://basketnews.com/news-260357-jj-redick-shares-good-news-about-austin-reaves-ahead-of-lakers-return-vs-spurs.html)). He is not on ESPN's injury list.
  - **From `form.py`:** season 37.3 (15), L7 29.0 (3), L15 29.0 (3), L30 35.9 (9), Rate 32.3, projected 43.3.
    - His L7 is 8.3 under his season.
    - The cause is shooting, not minutes: 37.7 over L7, 35.7 for the season. His L7 and L15 hold the same three games since his return (24, 43 and 20 FP).
- **Kyrie Irving (DAL, Snow Time Lakers), new near the line and on the Last 7 days list:** in Monday's 125-101 loss to BOS he had 15 pts (3-11, 8-9 FT), 4 ast and 2 TO in 29 min, 21 FP ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910065); `gamelog.py`).
  - He has shot 32.8% over his last four games ([ClutchPoints via Yahoo Sports, 1 Dec](https://sports.yahoo.com/nba/articles/kyrie-irving-makes-mavericks-fans-063640686.html)).
  - Dallas rested him on Fri 27 Nov at PHX "to manage his surgically repaired left knee" ([CBS Sports/RotoWire, 27 Nov](https://www.cbssports.com/fantasy/basketball/news/mavericks-kyrie-irving-wont-play-friday-541197/)). He is not on ESPN's injury list now.
  - **From `form.py`:** season 38.7 (16), L7 24.0 (2), a small sample, L15 32.6 (5), L30 37.1 (11), Rate 32.2, projected 44.2.
    - His L7 is 14.7 under his season, on two games, a small sample: 27 FP on 24 Nov and 21 on Monday.
    - His minutes are normal (31.5 over L7, 30.8 for the season), so the cause is shooting.
- **Luka Doncic (LAL, Team Nic Kerr), new to the Last 7 days list:** in the same loss at HOU he had 26 pts (9-26, 2-11 3PT), 1 reb, 9 ast and 5 TO in 37 min, 33 FP ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910064); `gamelog.py`).
  - **From `form.py`:** season 59.3 (19) → 61.4 (18), L7 48.8 (4), L15 48.2 (8), L30 59.1 (14), Rate 53.3, projected 60.6.
    - His L7 is 10.5 under his season. It holds 38 FP on 23 Nov and Monday's 33, around 56 and 68.
    - His minutes are normal (36.2 over L7, 36.3 for the season), so the cause is shooting. He is not injured, and I found no other reason.

**Still on the lists:**

- **Nikola Jokic (DEN, Lauri Birds):** Monday at DET: 28 pts (11-18), 18 reb, 5 ast and 5 TO in 36 min, 63 FP ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910062); `gamelog.py`).
  - **From `form.py`:** season 63.4 (19) → 65.6 (18), L7 52.2 (4), L15 60.4 (8), L30 64.7 (14), Rate 60.2, projected 67.2.
    - His L7 is 11.2 under his season, on normal minutes (36.0 over L7, 36.9 for the season).
    - The cause is still the 37-FP night of 24 Nov and the rolling window. He is not injured, and I found no other reason.
- **Alex Sarr (WSH, Team Nic Kerr):** Monday at CHA, interim coach Adam Caporn's debut: 9 pts (4-5) and 5 reb in 21 min, 22 FP ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910061); `gamelog.py`).
  - **From `form.py`:** season 28.2 (20), L7 16.0 (3), L15 25.0 (8), L30 28.9 (14), Rate 24.2, projected 36.6.
    - His L7 is 12.2 under his season.
    - The cause is production on fewer minutes: 24.7 over L7, 26.4 for the season. He is not injured, and I found no other reason.
- **Jaylen Brown (PHI, Snow Time Lakers):** ESPN moved him from day-to-day to **Out**. He is out for Tue 1 vs MEM with "left hamstring injury management", his third straight absence ([Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-pistons-nuggets-avdija-ball-curry-more.html); official report above).
  - **Expected return:** no timetable reported; *ESPN est.* 02 Dec.
  - **From `form.py`:** L7 22.5 (2) → 40.0 (1), a small sample, after `gamelog.py` dropped his 5-FP game of 25 Nov.
- **Ty Jerome, Jalen Brunson, Pascal Siakam, Tyrese Maxey, James Harden and Onyeka Okongwu:** their teams did not play on Monday, and last night's notes stand.
  - New York is on Tuesday's report with Josh Hart (Dr White Slong) **questionable** at CHI with left calf tightness. No timetable reported; *ESPN est.* 01 Dec (official report above).
- **Off the Last 7 days list:**
  - Michael Porter Jr. had 24 pts and 8 reb in 38 min at home to OKC, 48 FP ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910063)).
  - Brandon Miller had 24 pts and 6 ast in 32 min vs WSH, 45 FP ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910061)).

**Headline and near-the-line players: status news:**

- **Giannis Antetokounmpo (MIA, Dr White Slong, our opponent):** **questionable** for Tue 1 vs ATL with left posterior tibialis tightness (official report above).
  - On Sunday at CLE, Miami cited "left Achilles discomfort" when he asked for more time to warm up. He then played over 32 minutes and scored 36 points ([Heat Nation, 30 Nov](https://heatnation.com/team-news/heat-list-giannis-antetokounmpo-and-pelle-larsson-as-questionable-vs-hawks/)).
  - **Expected return:** a game-time decision for Tuesday. No timetable reported. *ESPN est.* 01 Dec. MIA also plays Thu 3 vs WSH.
- **Tyrese Haliburton (IND, Lauri Birds):** Rick Carlisle says he returns Tue 1 at CLE. He has not played since 26 Oct (left hamstring strain) ([Field Level Media via Yardbarker, 30 Nov](https://yardbarker.com/nba/articles/struggling_pacers_to_get_tyrese_haliburton_back_for_visit_to_skidding_cavs/s1_17045_44643788)).
  - He is **probable** on the official report.
  - **Expected return:** Tue 1 (reported); *ESPN est.* 01 Dec.
- **Damian Lillard (POR, Matt Wright's Foxies, near the line):** out for Tue 1 vs MIN, his third straight absence, with right calf tightness or soreness ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/damian-lillard-calf-remains-out-tuesday-vs-min); official report above).
  - **Expected return:** no timetable reported; *ESPN est.* 03 Dec, moved from 01 Dec.
  - **From `form.py`:** L7 40.0 (2), a small sample.
- **Stephen Curry (GS, Lauri Birds):** Steve Kerr expects him to resume full practices "at the end of this week". Golden State will then decide on a return as soon as Mon 7 Dec at NO ([Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-pistons-nuggets-avdija-ball-curry-more.html)).
  - **Expected return:** 7 Dec at the earliest (reported); *ESPN est.* 07 Dec.
- **Evan Mobley (CLE, Matt Wright's Foxies):** he was cleared for basketball activities on Monday and "is at least a week from returning" ([Field Level Media via Yardbarker, 30 Nov](https://yardbarker.com/nba/articles/struggling_pacers_to_get_tyrese_haliburton_back_for_visit_to_skidding_cavs/s1_17045_44643788)). Out for Tue 1 (official report above).
  - **Expected return:** one to two weeks from 30 Nov (reported, [Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/cavs-evan-mobley-toe-expected-to-return-in-1-2-weeks.html)); *ESPN est.* 10 Dec.
- **Joel Embiid (PHI, Dr White Slong, near the line):** off the injury report for Tue 1 vs MEM ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/joel-embiid-foot-removed-from-injury-report)).
- **Anthony Edwards (MIN, Melbourne poopoo):** out for Tue 1 after right knee arthroscopy (official report above). No new timetable reported; *ESPN est.* 21 Dec.

## By team

**Rank** is the player's rank on their fantasy roster by projection. **Min** is current / projected minutes. **Rate** is current FP/min as a share of projected FP/min. The driver line splits the gap into category shortfalls, in FP/g.

### Cream Abdul-Yammar: 2

| Player | NBA | Rank | GP | Min | Rate | Current | L7 | L15 | L30 | Projected | Gap | 2026 | ESPN status |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| LaMelo Ball | MIN | #2 | 19 | 28.5 / 32.9 | 0.85 | 34.4 (19) | 36.0 (2) | 28.5 (6) | 35.5 (13) | 46.4 | **−12.1** | 41.1 | **Out**, ESPN est. back 02 Dec |
| Josh Giddey | CHI | #3 | 18 | 28.6 / 35.5 | 0.93 | 34.6 (18) | 32.0 (2) | 40.0 (6) | 38.7 (12) | 46.2 | **−11.6** | 46.2 | Day-to-day, ESPN est. back 01 Dec |

- **LaMelo Ball** (minutes): scoring −6.7, reb −1.2, ast −5.1, stocks +0.4, TO −0.0; bonus +0.7.
  - Current: 28.5 min, 17.3 pts, 6.2-15.3 FG, 1.6-2.1 FT, 4.4 reb, 5.7 ast, 1.6 stl, 0.2 blk, 3.3 TO
  - Last 7 days (2 GP): 29.5 min, 18.0 pts, 6.5-17.0 FG, 1.5-1.5 FT, 4.5 reb, 5.5 ast, 1.0 stl, 0.5 blk, 2.0 TO
  - Projected: 32.9 min, 23.9 pts, 8.3-20.5 FG, 2.8-3.2 FT, 5.6 reb, 8.3 ast, 1.4 stl, 0.3 blk, 3.3 TO
- **Josh Giddey** (minutes): scoring −8.7, reb −2.8, ast −0.8, stocks −3.5, TO +1.1; bonus +3.0.
  - Current: 28.6 min, 10.4 pts, 4.1-9.7 FG, 1.2-1.8 FT, 6.4 reb, 9.2 ast, 0.4 stl, 0.6 blk, 3.2 TO
  - Last 7 days (2 GP): 28.0 min, 8.0 pts, 3.5-11.0 FG, 1.0-1.0 FT, 6.5 reb, 9.0 ast, 0.5 stl, 0.5 blk, 2.0 TO
  - Projected: 35.5 min, 18.5 pts, 6.6-14.5 FG, 3.4-4.4 FT, 9.2 reb, 9.6 ast, 1.2 stl, 0.6 blk, 3.8 TO
- **Near the line:** Austin Reaves −6.1 (#4, efficiency, L7 29.0), Desmond Bane −5.5 (#8, efficiency, L7 28.7).

### Matt Wright's Foxies: 1

| Player | NBA | Rank | GP | Min | Rate | Current | L7 | L15 | L30 | Projected | Gap | 2026 | ESPN status |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| De'Aaron Fox | SA | #7 | 19 | 29.2 / 31.3 | 0.76 | 27.0 (19) | 13.7 (3) | 14.7 (6) | 23.1 (14) | 38.2 | **−11.2** | 37.6 | Active |

- **De'Aaron Fox** (efficiency): scoring −9.5, reb −0.2, ast −0.5, stocks −1.1, TO −0.5; bonus +0.5.
  - Current: 29.2 min, 12.1 pts, 4.1-9.0 FG, 3.2-3.8 FT, 3.8 reb, 5.4 ast, 1.1 stl, 0.4 blk, 2.5 TO
  - Last 7 days (3 GP): 30.0 min, 10.3 pts, 4.3-11.7 FG, 1.3-1.7 FT, 3.0 reb, 3.3 ast, 0.0 stl, 0.3 blk, 2.7 TO
  - Projected: 31.3 min, 20.6 pts, 7.7-16.3 FG, 3.2-4.2 FT, 4.0 reb, 5.6 ast, 1.4 stl, 0.3 blk, 2.3 TO
- **Near the line:** Shai Gilgeous-Alexander −8.3 (#1, efficiency, L7 48.8), Brandon Miller −7.3 (#8, efficiency, L7 31.2), Damian Lillard −7.2 (#6, efficiency, L7 40.0).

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

- **Near the line:** Derrick White −7.3 (#7, minutes, L7 28.8), Joel Embiid −5.9 (#3, efficiency, L7 41.0), Josh Hart −5.6 (#10, efficiency, L7 41.0).

### Lauri Birds: 0

No one flagged.

- **Near the line:** Darius Garland −7.9 (#5, efficiency, L7 31.2), Kevin Durant −7.7 (#4, efficiency, L7 35.5), Ivica Zubac −5.9 (#7, minutes, L7 33.7).

### Snow Time Lakers: 0

No one flagged.

- **Near the line:** Kyrie Irving −5.5 (#3, minutes, L7 24.0).

### Team Nic Kerr: 0

No one flagged.

- **Near the line:** Alex Sarr −8.4 (#7, efficiency, L7 16.0), James Harden −7.0 (#5, efficiency, L7 29.7), Trae Young −6.4 (#4, efficiency, L7 48.3), Michael Porter Jr. −5.5 (#6, efficiency, L7 30.6).

## Drivers

- *minutes*: 3+ minutes short of projection while producing at least 85% of the projected rate.
- *efficiency*: within 3 minutes of projection, so the shortfall is production.
- *both*: minutes short and the rate down too.

| Driver | Flagged players |
|---|---|
| minutes | LaMelo Ball, Josh Giddey |
| efficiency | De'Aaron Fox |
| both | Brandon Ingram |

- **Flagged and not active on ESPN:** Josh Giddey (Day-to-day, ESPN est. back 01 Dec), LaMelo Ball (**Out**, ESPN est. back 02 Dec).

## Last 7 days

Players with 2+ games in the last 7 days whose L7 FP/g tells a different story from the season.

- **Flagged, but within 10 of projection over the last 7 days:** none.
- **Not flagged, but 10+ under projection over the last 7 days:** Alex Sarr (Team Nic Kerr, L7 16.0 in 3 vs projected 36.6, L7 gap −20.6, season gap −8.4), Kyrie Irving (Snow Time Lakers, L7 24.0 in 2 vs projected 44.2, L7 gap −20.2, season gap −5.5), Pascal Siakam (Matt Wright's Foxies, L7 23.0 in 3 vs projected 41.1, L7 gap −18.1, season gap −4.6), Tyrese Maxey (Team Nic Kerr, L7 29.0 in 4 vs projected 45.1, L7 gap −16.1, season gap −2.9), Jaylen Brown (Snow Time Lakers, L7 22.5 in 2 vs projected 38.6, L7 gap −16.1, season gap −0.1), Nikola Jokic (Lauri Birds, L7 52.2 in 4 vs projected 67.2, L7 gap −14.9, season gap −3.8), Austin Reaves (Cream Abdul-Yammar, L7 29.0 in 3 vs projected 43.3, L7 gap −14.3, season gap −6.1), James Harden (Team Nic Kerr, L7 29.7 in 3 vs projected 42.1, L7 gap −12.4, season gap −7.0), Luka Doncic (Team Nic Kerr, L7 48.8 in 4 vs projected 60.6, L7 gap −11.9, season gap −1.4), Onyeka Okongwu (Cream Abdul-Yammar, L7 23.0 in 2 vs projected 34.8, L7 gap −11.8, season gap −0.4), Ty Jerome (Melbourne poopoo, L7 32.0 in 4 vs projected 43.5, L7 gap −11.5, season gap −5.8), Jalen Brunson (Melbourne poopoo, L7 32.7 in 3 vs projected 43.8, L7 gap −11.2, season gap −3.5).

## Under 2026, not under projection

10+ under last season's average, but within 10 of projection.

| Player | Team | GP | Min | Current | L7 | L15 | L30 | Projected | 2026 |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|
| Jalen Duren | Come-in Cider (us) | 2 | 19.0 / 31.0 | 33.5 | — | — | — | 42.2 | 44.3 |
| Nikola Jokic | Lauri Birds | 19 | 36.9 / 35.6 | 63.4 | 52.2 (4) | 60.4 (8) | 64.7 (14) | 67.2 | 74.9 |
| Alex Sarr | Team Nic Kerr | 20 | 26.4 / 28.6 | 28.2 | 16.0 (3) | 25.0 (8) | 28.9 (14) | 36.6 | 39.4 |
| Tyrese Maxey | Team Nic Kerr | 20 | 35.2 / 34.2 | 42.2 | 29.0 (4) → 34.0 (3) | 34.0 (7) → 37.3 (6) | 40.1 (14) → 42.2 (13) | 45.1 | 52.8 |
| James Harden | Team Nic Kerr | 19 | 33.8 / 33.6 | 35.1 | 29.7 (3) | 39.5 (6) | 36.9 (14) | 42.1 | 45.1 |

## Our pending trades

None.

## Sources

- ESPN fantasy API, league 423671879: `mRoster`, `mTeam`, `mSettings`, `mStatus` and `mPendingTransactions` views, read 2026-12-01 07:13 UTC.
- ESPN NBA scoreboard and box scores (`site.api.espn.com`) for the live-game guard and the box-score check.
- **Research links:** [NBA injury report, 1 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_15AM.pdf) · [ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910066) · [Basketnews, citing the San Antonio Express-News' Tom Orsborn, 1 Dec](https://basketnews.com/news-260515-deaaron-fox-makes-blunt-admission-amid-horrible-struggles-for-spurs.html) · [CBS Sports/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/spurs-deaaron-fox-quiet-in-return-to-lineup/) · [Hoops Rumors, 28 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-harper-fox-fears-black-davis-adams.html) · [CBS Sports/RotoWire, 30 Nov 5:49 PM ET](https://www.cbssports.com/fantasy/basketball/news/timberwolves-lamelo-ball-listed-out-for-tuesday/) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/lamelo-ball-ankle-ruled-out-tuesday-vs-portland) · [Hoops Rumors, citing The Athletic's Joel Lorenzi, 30 Nov](https://www.hoopsrumors.com/2026/11/bulls-notes-jones-giddey-powell-buzelis-hield-smith.html) · [Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-pistons-nuggets-avdija-ball-curry-more.html) · [Heavy, 30 Nov](https://heavy.com/sports/nba/detroit-pistons/jalen-duren-hamstring-cunningham-out-nuggets/) · [Detroit Free Press via Yahoo Sports, 1 Dec](https://sports.yahoo.com/nba/articles/john-collins-erupts-leads-detroit-024340095.html) · [CBS Sports/RotoWire, 24 Nov](https://www.cbssports.com/fantasy/basketball/news/raptors-kawhi-leonard-to-be-re-evaluated-in-one-week-540857/) · [CBS Sports/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/bucks-kelel-ware-starting-monday/) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/kelel-ware-starts-records-20-10-5-2-2-line) · [Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/myles-turner-out-at-least-six-weeks-with-sprained-mcl.html) · [ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910061) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/coby-white-drops-game-high-32-points-vs-wizards) · [Yahoo Sports, 8 Nov](https://sports.yahoo.com/nba/breaking-news/article/hornets-kon-knueppel-out-for-4-weeks-with-left-hamstring-strain-dennis-schroder-to-also-miss-time-222804266.html) · [Heavy, updated 30 Nov](https://heavy.com/sports/nba/denver-nuggets/nuggets-injury-report-murray-gordon/) · [ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910064) · [Basketnews, 28 Nov](https://basketnews.com/news-260357-jj-redick-shares-good-news-about-austin-reaves-ahead-of-lakers-return-vs-spurs.html) · [ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910065) · [ClutchPoints via Yahoo Sports, 1 Dec](https://sports.yahoo.com/nba/articles/kyrie-irving-makes-mavericks-fans-063640686.html) · [CBS Sports/RotoWire, 27 Nov](https://www.cbssports.com/fantasy/basketball/news/mavericks-kyrie-irving-wont-play-friday-541197/) · [ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910062) · [ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910063) · [Heat Nation, 30 Nov](https://heatnation.com/team-news/heat-list-giannis-antetokounmpo-and-pelle-larsson-as-questionable-vs-hawks/) · [Field Level Media via Yardbarker, 30 Nov](https://yardbarker.com/nba/articles/struggling_pacers_to_get_tyrese_haliburton_back_for_visit_to_skidding_cavs/s1_17045_44643788) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/damian-lillard-calf-remains-out-tuesday-vs-min) · [Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/cavs-evan-mobley-toe-expected-to-return-in-1-2-weeks.html) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/joel-embiid-foot-removed-from-injury-report)
