# Slump Watch: 02 Dec 2026

- Generated 2026-12-02 07:16 UTC by `council/slump_watch.py`. This is **a report, not a council verdict**.
- **Flag:** current FP/g **10 or more** below ESPN's projected FP/g. *Near the line* is 5 to 10 below.
- **Data:** all 112 rostered players in league 423671879, through scoring period 43. Teams have played **2 to 22 games**.
- **Checks:** No NBA game was in progress. Every current, projected, L7, L15, L30 and 2026 average re-scored with `scripts/league_scoring.py` matches ESPN's league-scored total (0 mismatches). Scoring period 43 (Tue 01 Dec US) re-scored from ESPN's final NBA box scores: all 52 rostered lines match.
- **L7 / L15 / L30:** FP/g over the last 7, 15 and 30 days, games in brackets, from ESPN's rolling splits, re-scored with `scripts/league_scoring.py`. **A → B** means `council/gamelog.py` dropped an outlier from that window (a bad game 12+ FP under the next worst, or a short game 10+ minutes under the next fewest); B is the average without it.
- **Projection gap:** ESPN's projection carries no `OREB`, `DREB`, `DD` or `TD`; the current average does. Every gap is therefore smaller than a like-for-like gap, by the *bonus* figure on each player's driver line.

## Headline

**3 rostered players are 10+ FP/g under projection, on 2 of 8 teams.**

| Team | Flagged | Top 3 by projection (current / projected) |
|---|---:|---|
| Cream Abdul-Yammar | 2 | Victor Wembanyama 73.5/60.5 · LaMelo Ball 34.4/46.4 · Josh Giddey 34.4/46.2 |
| Matt Wright's Foxies | 1 | Shai Gilgeous-Alexander 48.5/56.8 · Cooper Flagg 51.6/45.4 · Evan Mobley 39.9/43.3 |
| Come-in Cider (us) | 0 | Cade Cunningham 48.8/50.4 · Kawhi Leonard 40.0/45.8 · Jamal Murray 48.3/43.9 |
| Dr White Slong | 0 | Giannis Antetokounmpo 60.4/57.6 · Donovan Mitchell 43.6/46.5 · Joel Embiid 40.0/45.4 |
| Lauri Birds | 0 | Nikola Jokic 63.4/67.2 · Tyrese Haliburton 47.8/48.6 · Stephen Curry 44.4/43.0 |
| Melbourne poopoo | 0 | Anthony Davis 50.8/49.6 · Anthony Edwards 52.5/47.2 · Karl-Anthony Towns 52.4/44.1 |
| Snow Time Lakers | 0 | Jalen Johnson 45.6/50.0 · Jayson Tatum 46.7/48.1 · Kyrie Irving 38.7/44.2 |
| Team Nic Kerr | 0 | Luka Doncic 59.3/60.6 · Domantas Sabonis 43.4/46.7 · Tyrese Maxey 42.4/45.1 |

## Since the last Slump Watch

Compared with [20261201-slump-watch.md](20261201-slump-watch.md) (1 Dec 07:13 UTC). Today's run (2 Dec 07:16 UTC) includes Tuesday 1 Dec: scoring period 43 re-scores from ESPN's final box scores, with all 52 rostered lines matching. The rostered pool went from 111 players to 112.

- **Our roster:** the 2 Dec syncs recorded two moves (`council/roster.csv`):
  - **Saddiq Bey dropped, Rui Hachimura added**;
  - **Daniss Jenkins dropped, Dominick Barlow added**.
  - Neither Hachimura nor Barlow is on any list.
  - The same syncs added **Ryan Rollins** to another team's roster (Cream Abdul-Yammar in today's report) and removed Derik Queen from `council/taken.txt`.
- **Headline:** **4 players on 3 teams → 3 players on 2 teams.**
- **Joined the flagged list:** nobody.
- **Left it (1):** **Brandon Ingram** (Melbourne poopoo), −15.0 → **−8.3**, now near the line (#7, minutes, L7 32.0).
  - He scored 57 FP on Tuesday. Season 23.5 (4) → 30.2 (5) (`form.py`; see *Research*).
- **Gaps that moved 3+ FP/g:** Ingram only (+6.7). Among the three still flagged:
  - **Josh Giddey:** −11.6 → −11.8. GP 18 → 19, current 34.6 → 34.4, L7 32.0 (2) → 35.5 (2), L15 40.0 (6) → 38.7 (7), L30 38.7 (12) → 38.1 (13). Minutes 28.6 → 28.7. ESPN status Day-to-day → **Active**.
  - **LaMelo Ball:** −12.1, unchanged, as he did not play. As the windows rolled, L7 went 36.0 (2) → 43.0 (1) and L30 35.5 (13) → 36.4 (12).
  - **De'Aaron Fox:** −11.2, unchanged, as SA did not play. L30 went 23.1 (14) → 21.3 (13) as the window rolled.
- **Drivers:** Ingram's *both* row is gone. Ball and Giddey are *minutes*, Fox is *efficiency*.
- **Flagged and not active on ESPN:** Giddey and Ball last time; now **only Ball** (Out, ESPN est. 02 Dec).
- **Near the line:** 19 names last time, 22 now.
  - **Joined (3):**
    - **Brandon Ingram** (Melbourne poopoo), −8.3 (#7, minutes, L7 32.0), down from the flagged list;
    - **Coby White** (us), −6.6 (#10, minutes, L7 48.0). The last report did not list him, though he joined our roster in the 1 Dec sync. He has not played since Monday, so his figures have not changed;
    - **Ryan Rollins** (Cream Abdul-Yammar), −5.9 (#12, efficiency, L7 37.5). He is newly rostered: yesterday's injury watch had him as a free agent.
  - **Left:** nobody.
  - **Gap moved (under 3):**
    - Ivica Zubac −5.9 → −7.3 (L7 33.7 → 23.3);
    - Darius Garland −7.9 → −7.0 (L7 31.2 → 32.5);
    - Ty Jerome −5.8 → −6.5 (L7 32.0 → 27.8);
    - Kevin Durant −7.7 → −7.1 (L7 35.5 → 33.2);
    - Joel Embiid −5.9 → −5.4 (L7 41.0 → 44.5).
  - **Same gap, L7 moved:** Shai Gilgeous-Alexander 48.8 → 46.3; Brandon Miller 31.2 → 30.7; Damian Lillard 40.0 (2) → 49.0 (1); James Harden 29.7 → 33.0; Michael Porter Jr. 30.6 → 34.8.
  - **Unchanged:** Reaves, Bane, Derrick White, Hart, Irving, Sarr, Young, and our Jalen Duren (−8.7) and Kawhi Leonard (−5.8).
- **Last 7 days lists:**
  - *Flagged, but within 10 of projection over the last 7 days:* still **none**.
  - *Not flagged, but 10+ under projection over the last 7 days:* 12 names last time, **10** now.
    - **Joined (4):**
      - Ivica Zubac (Lauri Birds), L7 23.3 in 3, an L7 gap of −12.1;
      - Shai Gilgeous-Alexander (Matt Wright's Foxies), L7 46.3 in 3, −10.5;
      - Miles Bridges (Matt Wright's Foxies), L7 23.5 in 4, −10.4;
      - Devin Booker (Snow Time Lakers), L7 33.0 in 4, −10.2.
    - **Left (6):**
      - Pascal Siakam, L7 23.0 (3) → 31.3 (3);
      - Onyeka Okongwu, 23.0 (2) → 31.3 (3);
      - Jalen Brunson, 32.7 (3) → 34.0 (4);
      - Luka Doncic, 48.8 (4) → 52.3 (3);
      - James Harden, 29.7 (3) → 33.0 (2), a small sample;
      - Jaylen Brown, whose L7 now holds one game (`form.py`: 5.0 (1), dropped as an outlier), under the list's 2-game floor.
    - **Still listed (6):**
      - moved: Ty Jerome 32.0 (4) → 27.8 (4); Tyrese Maxey 29.0 (4) → 33.2 (4);
      - unchanged: Alex Sarr 16.0 (3), Kyrie Irving 24.0 (2), Nikola Jokic 52.2 (4), Austin Reaves 29.0 (3).
- **Under 2026, not under projection:** 5 names → **6**.
  - **Joined:** Ryan Rollins (newly rostered): 25.9 (20), L7 37.5 (4), L15 30.9 (7), L30 26.8 (14), projected 31.9, 2026 37.5.
  - **Moved:**
    - Tyrese Maxey: GP 20 → 21, current 42.2 → 42.4, L7 29.0 (4) → 34.0 (3) last time, now 33.2 (4) → 39.7 (3);
    - Alex Sarr: L15 25.0 (8) → 20.9 (7);
    - James Harden: L7 29.7 (3) → 33.0 (2), L30 36.9 (14) → 37.0 (13).
  - **Unchanged:** Jalen Duren and Nikola Jokic.
- **Headline table:** only the figures moved.
  - Josh Giddey 34.6 → 34.4; Giannis Antetokounmpo 60.8 → 60.4; Donovan Mitchell 44.3 → 43.6; Joel Embiid 39.5 → 40.0;
  - Tyrese Haliburton 53.2 → 47.8 (he returned on Tuesday; see *Research*);
  - Jalen Johnson 45.4 → 45.6; Karl-Anthony Towns 52.3 → 52.4; Tyrese Maxey 42.2 → 42.4.
- **ESPN status** (`injuries.py`, 2 Dec, about 07:20 UTC; timelines under *Research*):
  - **In the report:** Giddey Day-to-day → **Active**. Ball is still **Out**, ESPN est. 02 Dec.
  - **Other players the report names:**
    - **Jalen Duren (us): Out, ESPN est. 02 Dec → 13 Dec** (ESPN updated it 1 Dec).
    - James Harden: **new to the list**, Out (illness), ESPN est. 03 Dec.
    - Tyrese Haliburton: Out (left hamstring strain), ESPN est. 01 Dec → **Out (Rest)**, ESPN est. 02 Dec, after playing on Tuesday.
    - Josh Hart (Dr White Slong): Day-To-Day, ESPN est. 01 Dec → **Out**, ESPN est. 02 Dec.
    - Off the list: Giannis Antetokounmpo (played Tuesday) and Victor Wembanyama.
    - Unchanged: Jaylen Brown (Out, 02 Dec), Damian Lillard (Out, 03 Dec), Kawhi Leonard (Out, 07 Dec), Stephen Curry (Out, 07 Dec), Evan Mobley (Out, 10 Dec), Anthony Edwards (Out, 21 Dec).
  - **Ours, not in the report:**
    - Cade Cunningham: still Out, ESPN est. 02 Dec. He is **questionable** on the official report for Wednesday.
    - Trey Murphy III: Day-To-Day, ESPN est. 02 Dec, unchanged.
    - Jamal Murray and Paul George: off ESPN's list (both were Day-To-Day, ESPN est. 02 Dec).
- **Our pending trades:** none, as in the last run.

## Research

New since the last research (about 07:30 UTC 1 Dec). It covers Tuesday's box scores and the official reports ([NBA injury report, 1 Dec 8:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_08_30PM.pdf); [NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)).

- At 2:15 AM ET, these Wednesday teams had not submitted: PHI, MEM, NY, IND, ATL, TOR, PHX, MIN and LAC. No Thursday team had submitted.
- *ESPN est.* figures are from `injuries.py` (2 Dec, about 07:20 UTC). Form figures are from `form.py` (2 Dec, 07:19 UTC). FP for Tuesday's games is from `gamelog.py`.

**Flagged:**

- **LaMelo Ball (MIN, Cream Abdul-Yammar):** missed Tuesday's 113-104 win at POR with the left ankle sprain, his third straight absence ([NBA injury report, 1 Dec 8:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_08_30PM.pdf); [ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910074)).
  - Chris Finch has called him day-to-day ([Basketnews, 28 Nov](https://basketnews.com/news-260362-lamelo-ball-injury-timeline-of-absence-for-timberwolves-confirmed.html)).
  - His next chance is Wed 2 at LAC. Minnesota had not filed for Wednesday ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)).
  - **Expected return:** no timetable reported; *ESPN est.* 02 Dec.
  - **What explains the gap:** minutes (28.5 against 32.9 projected), unchanged.
  - **From `form.py`:** season 34.4 (19), L7 43.0 (1), L15 28.5 (6), L30 36.4 (12), Rate 36.5.
    - His L7 is 8.6 over his season, but it rests on one game (25 Nov), which is noise (small sample).
- **Josh Giddey (CHI, Cream Abdul-Yammar):** back from right ankle soreness. He was listed available for Tuesday ([NBA injury report, 1 Dec 8:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_08_30PM.pdf)).
  - **Tuesday:** he started the 123-117 win over NY with 6 pts (2-9), 4 reb and 12 ast in 31 min, 31 FP ([ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910071); [AP via TSN, 1 Dec](https://www.tsn.ca/nba/article/buzelis-smith-each-score-26-as-bulls-beat-knicks-for-fourth-straight-win/)).
  - **What explains the gap:** minutes, plus low scoring (10.2 pts against 18.5 projected), the same pattern on Tuesday. I found no report of a minutes limit.
  - **From `form.py`:** season 34.4 (19), L7 35.5 (2), a small sample, L15 38.7 (7), L30 38.1 (13), Rate 37.4. His L7 is within 5 of his season.
  - CHI plays only Thu 3 vs CLE this week.
- **De'Aaron Fox (SA, Matt Wright's Foxies):** SA did not play on Tuesday, so the cause is unchanged: shooting, with no injury.
  - *Unchanged:* he told reporters "No, just make a shot... Got to make shots", and he was 1-of-25 from three over his last seven games ([Basketnews, citing the San Antonio Express-News' Tom Orsborn, 1 Dec](https://basketnews.com/news-260515-deaaron-fox-makes-blunt-admission-amid-horrible-struggles-for-spurs.html)).
  - **Teammates for Wed 2 vs TOR:**
    - Stephon Castle is out with "right hip injury management". No timetable reported; *ESPN est.* 04 Dec.
    - Victor Wembanyama and Dylan Harper are not on SA's report ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)).
  - **From `form.py`:** season 27.0 (19), L7 13.7 (3), L15 14.7 (6), L30 21.3 (13), Rate 18.8, projected 38.2.
    - His L7 is 13.3 under his season.
    - The cause is shooting, not minutes: 30.0 over L7 against 29.2 for the season.
  - SA plays Wed 2 vs TOR and Fri 4 at DAL.

**Off the flagged list:**

- **Brandon Ingram (LAC, Melbourne poopoo):** Tuesday's 104-94 win at PHX was his best game since his return.
  - **Tuesday:** 18 pts (6-16, 4-6 3PT), 6 reb, 9 ast, 4 stl, 2 blk and 4 TO in 34 min, 57 FP ([ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910073)).
  - **Minutes:** 27, 26, 32, 30 and 34 in his five games back (`gamelog.py`). No minutes limit has been reported.
  - **From `form.py`:** season 30.2 (5), L7 32.0 (4), L15 30.2 (5), L30 30.2 (5), Rate 31.2, projected 38.5.
    - His L15 and L30 equal his season, because all five games fall in them.
    - His L7 is within 5 of his season.
  - LAC plays Wed 2 vs MIN and Sun 6 at MIN.

**Our near-the-line players:**

- **Jalen Duren (DET, −8.7):** out for Wed 2 vs MEM with the right hamstring strain ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)).
  - RotoWire: "Duren doesn't have a timeline for a return", though his recent G League practices suggest he is "closing in on getting back into the lineup" ([CBS Sports/RotoWire, 1 Dec 6:53 PM ET](https://www.cbssports.com/fantasy/basketball/news/pistons-jalen-duren-not-ready-to-return/)).
  - The last team timeline was 8 Nov: re-evaluation "in another two weeks" ([Detroit News via Yahoo Sports, 8 Nov](https://sports.yahoo.com/articles/pistons-star-jalen-duren-another-161245170.html)).
  - **Expected return:** no timetable reported. *ESPN est.* moved from 02 Dec to **13 Dec**. I found no report behind the new date.
    - DET's other game this week is Sat 5 vs BOS, and `matchup.py` already has him out for it.
  - **From `form.py`:** season 33.5 (2) → 44.0 (1), a small sample; Rate 44.1 (small sample). He has no game in his L7, L15 or L30.
- **Coby White (CHA, −6.6, new near the line):** a *minutes* gap from November, when Charlotte "continues to limit his minutes" ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/coby-white-drops-game-high-32-points-vs-wizards)).
  - **Minutes:** 25, 31 and 31 in his last three games (`gamelog.py`).
  - **Status:** he is not on Charlotte's report for Wed 2 at BOS. Kon Knueppel and Dennis Schroder (left hamstring strains) are out ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)).
    - **Knueppel:** to be re-evaluated four weeks after 8 Nov ([Yahoo Sports, 8 Nov](https://sports.yahoo.com/nba/breaking-news/article/hornets-kon-knueppel-out-for-4-weeks-with-left-hamstring-strain-dennis-schroder-to-also-miss-time-222804266.html)); *ESPN est.* 12 Dec.
    - **Schroder:** no later timetable reported; *ESPN est.* 12 Dec.
  - **From `form.py`:** season 26.2 (12), L7 48.0 (3), L15 39.5 (6), L30 26.2 (12), Rate 37.1, projected 32.9.
    - His L30 equals his season, because all 12 games fall in it.
    - His L7 is 21.8 over his season, from minutes (29.0 over L7, 23.1 for the season) with Knueppel and Schroder out, and shooting: 72 FP on 28 Nov.
  - CHA plays only Wed 2 at BOS this week. `matchup.py` notes that dropping him also costs his 3 games next week.
- **Kawhi Leonard (TOR, IR, −5.8):** Darko Rajakovic said on Tuesday that Leonard is expected to be cleared for live contact this week. He has not played since 23 Oct because of left knee swelling ([NBC Sports, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/kawhi-knee-to-be-cleared-for-contact-this-week)).
  - **Expected return:** no timetable reported; *ESPN est.* 07 Dec.
  - TOR's only game left this week is Wed 2 at SA, and TOR had not filed for it (official report above). Its next game is Mon 7 Dec vs CHA ([ESPN scoreboard, 7 Dec](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=20261207)).
  - **From `form.py`:** season 40.0 (2), a small sample; Rate 43.3 (small sample). He has no game in his L7, L15 or L30.

**New on the lists:**

- **Ryan Rollins (MIL, Cream Abdul-Yammar, our opponent next week), new near the line and under 2026:** he has started with Jaime Jaquez Jr. out. His last three games were 44, 49 and 49 FP in 30, 38 and 34 min (`gamelog.py`).
  - **Jaquez:** **questionable** for Wed 2 vs NY with a right ankle impingement ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf); [NBC Sports, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/jaime-jaquez-jr-ankle-questionable-vs-new-york)). No timetable reported; *ESPN est.* 02 Dec.
  - **From `form.py`:** season 25.9 (20), L7 37.5 (4), L15 30.9 (7), L30 26.8 (14), Rate 32.0, projected 31.9.
    - His L7 is 11.6 over his season, from starter minutes: 30.2 over L7 against 25.1 for the season.
- **Ivica Zubac (IND, Lauri Birds), new on the Last 7 days list:** Tuesday's 124-107 win at CLE was a poor night.
  - **Tuesday:** 5 pts (1-3), 11 reb and 4 TO in 30 min, 8 FP ([ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910068); `gamelog.py`).
  - His 39-FP game of 23 Nov has left the window. He is not on ESPN's injury list.
  - **From `form.py`:** season 28.2 (16) → 29.7 (15), L7 23.3 (3), L15 30.1 (7), L30 28.8 (13), Rate 28.0. His L7 is within 5 of his season.
- **Shai Gilgeous-Alexander (OKC, Matt Wright's Foxies), new on the Last 7 days list:** OKC did not play on Tuesday. His 56-FP game of 23 Nov has left the window (`gamelog.py`).
  - **From `form.py`:** season 48.5 (20), L7 46.3 (3), L15 51.0 (6), L30 50.6 (14), Rate 49.4.
    - His L7 is within 5 of his season, on normal minutes (36.0 over L7, 34.1 for the season). He is not injured.
- **Miles Bridges (PHX, Matt Wright's Foxies), new on the Last 7 days list:** on Tuesday vs LAC he had 18 pts, 6 reb and 4 ast in 32 min, 36 FP ([ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910073); `gamelog.py`).
  - He joined the list because his 43-FP game of 23 Nov left the window, not because of Tuesday.
  - **From `form.py`:** season 34.5 (20), L7 23.5 (4), L15 32.9 (8), L30 34.2 (16), Rate 30.2.
    - His L7 is 11.0 under his season, from 14 and 18 FP on 25 and 27 Nov.
    - His minutes are normal (29.5 over L7, 29.4 for the season). He is not injured, and I found no report explaining it.
- **Devin Booker (PHX, Snow Time Lakers), new on the Last 7 days list:** Tuesday vs LAC: 13 pts (5-16, 2-8 3PT) and 6 ast in 36 min, 21 FP ([ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910073); `gamelog.py`). His 50-FP game of 23 Nov has left the window.
  - **From `form.py`:** season 38.8 (20), L7 33.0 (4), L15 36.0 (8), L30 39.0 (16), Rate 36.3.
    - His L7 is 5.8 under his season.
    - His minutes are up (36.2 over L7, 34.8 for the season), so the cause is shooting. He is not injured, and I found no other report.

**Headline and list players: status news:**

- **Tyrese Haliburton (IND, Lauri Birds, headline):** he returned on Tuesday from the left hamstring strain that cost him 16 games, with 12 pts and 6 ast in 16 min.
  - Rick Carlisle is easing him back in a "phase-in situation", and he will likely miss Wed 2 at ATL ([Hoops Rumors, 1 Dec 10:50 PM](https://www.hoopsrumors.com/2026/12/haliburton-returns-from-hamstring-strain-in-phase-in-situation.html)).
  - `gamelog.py` drops his 16-minute game as a short game (26 FP).
  - **Expected return to a full workload:** no timetable reported. *ESPN est.* 02 Dec (listed Out, "Rest").
- **James Harden (CLE, Team Nic Kerr), off the Last 7 days list:** ruled out on Tuesday vs IND with an illness after being listed questionable ([ESPN, 1 Dec](https://www.espn.com/nba/story/_/id/50657850/cavaliers-james-harden-vs-pacers-illness)).
  - **Expected return:** no timetable reported; *ESPN est.* 03 Dec. CLE plays Thu 3 at CHI.
  - **From `form.py`:** L7 33.0 (2), a small sample.
- **Jaylen Brown (PHI, Snow Time Lakers), off the Last 7 days list:** out Tuesday vs MEM ([NBA injury report, 1 Dec 8:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_08_30PM.pdf)), his third straight absence. PHI had not filed for Wednesday.
  - **Expected return:** no timetable reported; *ESPN est.* 02 Dec.
- **Off the Last 7 days list, after Tuesday's games:**
  - **Siakam:** 38 pts (17-23) in 33 min at CLE ([ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910068)).
  - **Okongwu:** 15 pts, 10 reb, 2 stl and 2 blk at MIA ([ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910070)).
  - **Brunson:** 27 pts (13-30) at CHI ([ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910071)).
  - **Doncic:** LAL did not play. His 38-FP game of 23 Nov has left the window (`gamelog.py`); L7 52.3 (3).
- **Josh Hart (NY, Dr White Slong, near the line):** out Tuesday at CHI with left calf tightness ([NBA injury report, 1 Dec 8:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_08_30PM.pdf); [Hoops Rumors, 1 Dec](https://www.hoopsrumors.com/2026/12/knicks-notes-wiseman-injuries-towns-dadiet.html)).
  - NY had not filed for Wed 2 at MIL.
  - **Expected return:** no timetable reported; *ESPN est.* 02 Dec.
  - **From `form.py`:** L7 41.0 (2), a small sample.
- **Damian Lillard (POR, Matt Wright's Foxies, near the line):** did not play on Tuesday vs MIN ("sore right calf") ([ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910074)).
  - **Expected return:** no timetable reported; *ESPN est.* 03 Dec. POR plays Thu 3 vs UTAH.
  - **From `form.py`:** L7 49.0 (1), one game, which is noise.
- **Ty Jerome (MEM, Melbourne poopoo, near the line and on the Last 7 days list):** Tuesday at PHI: 12 pts (5-14), 4 reb, 4 ast, 3 stl and 4 TO in 27 min ([ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910069)).
  - **From `form.py`:** season 37.1 (17), L7 27.8 (4), L15 31.5 (6), L30 34.7 (12), Rate 32.0.
    - His L7 is 9.3 under his season, on fewer minutes (26.5 over L7, 29.4 for the season). He is not injured, and I found no report on the minutes.

**Research links:** [NBA injury report, 1 Dec 8:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_08_30PM.pdf) · [NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf) · [ESPN box, 1 Dec, MIN@POR](https://www.espn.com/nba/boxscore/_/gameId/401910074) · [Basketnews, 28 Nov](https://basketnews.com/news-260362-lamelo-ball-injury-timeline-of-absence-for-timberwolves-confirmed.html) · [ESPN box, 1 Dec, NY@CHI](https://www.espn.com/nba/boxscore/_/gameId/401910071) · [AP via TSN, 1 Dec](https://www.tsn.ca/nba/article/buzelis-smith-each-score-26-as-bulls-beat-knicks-for-fourth-straight-win/) · [Basketnews, 1 Dec](https://basketnews.com/news-260515-deaaron-fox-makes-blunt-admission-amid-horrible-struggles-for-spurs.html) · [ESPN box, 1 Dec, LAC@PHX](https://www.espn.com/nba/boxscore/_/gameId/401910073) · [CBS Sports/RotoWire, 1 Dec](https://www.cbssports.com/fantasy/basketball/news/pistons-jalen-duren-not-ready-to-return/) · [Detroit News via Yahoo Sports, 8 Nov](https://sports.yahoo.com/articles/pistons-star-jalen-duren-another-161245170.html) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/coby-white-drops-game-high-32-points-vs-wizards) · [Yahoo Sports, 8 Nov](https://sports.yahoo.com/nba/breaking-news/article/hornets-kon-knueppel-out-for-4-weeks-with-left-hamstring-strain-dennis-schroder-to-also-miss-time-222804266.html) · [NBC Sports, 1 Dec (Leonard)](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/kawhi-knee-to-be-cleared-for-contact-this-week) · [ESPN scoreboard, 7 Dec](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=20261207) · [NBC Sports, 1 Dec (Jaquez)](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/jaime-jaquez-jr-ankle-questionable-vs-new-york) · [ESPN box, 1 Dec, IND@CLE](https://www.espn.com/nba/boxscore/_/gameId/401910068) · [Hoops Rumors, 1 Dec (Haliburton)](https://www.hoopsrumors.com/2026/12/haliburton-returns-from-hamstring-strain-in-phase-in-situation.html) · [ESPN, 1 Dec (Harden)](https://www.espn.com/nba/story/_/id/50657850/cavaliers-james-harden-vs-pacers-illness) · [ESPN box, 1 Dec, ATL@MIA](https://www.espn.com/nba/boxscore/_/gameId/401910070) · [Hoops Rumors, 1 Dec (Knicks)](https://www.hoopsrumors.com/2026/12/knicks-notes-wiseman-injuries-towns-dadiet.html) · [ESPN box, 1 Dec, MEM@PHI](https://www.espn.com/nba/boxscore/_/gameId/401910069)

## By team

**Rank** is the player's rank on their fantasy roster by projection. **Min** is current / projected minutes. **Rate** is current FP/min as a share of projected FP/min. The driver line splits the gap into category shortfalls, in FP/g.

### Cream Abdul-Yammar: 2

| Player | NBA | Rank | GP | Min | Rate | Current | L7 | L15 | L30 | Projected | Gap | 2026 | ESPN status |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| LaMelo Ball | MIN | #2 | 19 | 28.5 / 32.9 | 0.85 | 34.4 (19) | 43.0 (1) | 28.5 (6) | 36.4 (12) | 46.4 | **−12.1** | 41.1 | **Out**, ESPN est. back 02 Dec |
| Josh Giddey | CHI | #3 | 19 | 28.7 / 35.5 | 0.92 | 34.4 (19) | 35.5 (2) | 38.7 (7) | 38.1 (13) | 46.2 | **−11.8** | 46.2 | Active |

- **LaMelo Ball** (minutes): scoring −6.7, reb −1.2, ast −5.1, stocks +0.4, TO −0.0; bonus +0.7.
  - Current: 28.5 min, 17.3 pts, 6.2-15.3 FG, 1.6-2.1 FT, 4.4 reb, 5.7 ast, 1.6 stl, 0.2 blk, 3.3 TO
  - Last 7 days (1 GP): 29.0 min, 19.0 pts, 7.0-18.0 FG, 0.0-0.0 FT, 7.0 reb, 8.0 ast, 1.0 stl, 0.0 blk, 3.0 TO
  - Projected: 32.9 min, 23.9 pts, 8.3-20.5 FG, 2.8-3.2 FT, 5.6 reb, 8.3 ast, 1.4 stl, 0.3 blk, 3.3 TO
- **Josh Giddey** (minutes): scoring −9.3, reb −2.9, ast −0.5, stocks −3.2, TO +1.3; bonus +2.8.
  - Current: 28.7 min, 10.2 pts, 4.0-9.7 FG, 1.2-1.9 FT, 6.3 reb, 9.4 ast, 0.4 stl, 0.6 blk, 3.2 TO
  - Last 7 days (2 GP): 32.5 min, 9.0 pts, 3.5-10.0 FG, 2.0-3.0 FT, 7.5 reb, 9.5 ast, 0.5 stl, 0.5 blk, 1.5 TO
  - Projected: 35.5 min, 18.5 pts, 6.6-14.5 FG, 3.4-4.4 FT, 9.2 reb, 9.6 ast, 1.2 stl, 0.6 blk, 3.8 TO
- **Near the line:** Austin Reaves −6.1 (#4, efficiency, L7 29.0), Ryan Rollins −5.9 (#12, efficiency, L7 37.5), Desmond Bane −5.5 (#8, efficiency, L7 28.7).

### Matt Wright's Foxies: 1

| Player | NBA | Rank | GP | Min | Rate | Current | L7 | L15 | L30 | Projected | Gap | 2026 | ESPN status |
|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| De'Aaron Fox | SA | #7 | 19 | 29.2 / 31.3 | 0.76 | 27.0 (19) | 13.7 (3) | 14.7 (6) | 21.3 (13) | 38.2 | **−11.2** | 37.6 | Active |

- **De'Aaron Fox** (efficiency): scoring −9.5, reb −0.2, ast −0.5, stocks −1.1, TO −0.5; bonus +0.5.
  - Current: 29.2 min, 12.1 pts, 4.1-9.0 FG, 3.2-3.8 FT, 3.8 reb, 5.4 ast, 1.1 stl, 0.4 blk, 2.5 TO
  - Last 7 days (3 GP): 30.0 min, 10.3 pts, 4.3-11.7 FG, 1.3-1.7 FT, 3.0 reb, 3.3 ast, 0.0 stl, 0.3 blk, 2.7 TO
  - Projected: 31.3 min, 20.6 pts, 7.7-16.3 FG, 3.2-4.2 FT, 4.0 reb, 5.6 ast, 1.4 stl, 0.3 blk, 2.3 TO
- **Near the line:** Shai Gilgeous-Alexander −8.3 (#1, efficiency, L7 46.3), Brandon Miller −7.3 (#8, efficiency, L7 30.7), Damian Lillard −7.2 (#6, efficiency, L7 49.0).

### Come-in Cider (us): 0

No one flagged.

- **Near the line:** Jalen Duren −8.7 (#5, minutes, L7 —), Coby White −6.6 (#10, minutes, L7 48.0), Kawhi Leonard −5.8 (#2, minutes, L7 —).

### Dr White Slong: 0

No one flagged.

- **Near the line:** Derrick White −7.3 (#7, minutes, L7 28.8), Josh Hart −5.6 (#10, efficiency, L7 41.0), Joel Embiid −5.4 (#3, efficiency, L7 44.5).

### Lauri Birds: 0

No one flagged.

- **Near the line:** Ivica Zubac −7.3 (#7, minutes, L7 23.3), Kevin Durant −7.1 (#4, efficiency, L7 33.2), Darius Garland −7.0 (#5, efficiency, L7 32.5).

### Melbourne poopoo: 0

No one flagged.

- **Near the line:** Brandon Ingram −8.3 (#7, minutes, L7 32.0), Ty Jerome −6.5 (#5, efficiency, L7 27.8).

### Snow Time Lakers: 0

No one flagged.

- **Near the line:** Kyrie Irving −5.5 (#3, minutes, L7 24.0).

### Team Nic Kerr: 0

No one flagged.

- **Near the line:** Alex Sarr −8.4 (#7, efficiency, L7 16.0), James Harden −7.0 (#5, efficiency, L7 33.0), Trae Young −6.4 (#4, efficiency, L7 48.3), Michael Porter Jr. −5.5 (#6, efficiency, L7 34.8).

## Drivers

- *minutes*: 3+ minutes short of projection while producing at least 85% of the projected rate.
- *efficiency*: within 3 minutes of projection, so the shortfall is production.
- *both*: minutes short and the rate down too.

| Driver | Flagged players |
|---|---|
| minutes | LaMelo Ball, Josh Giddey |
| efficiency | De'Aaron Fox |
| both | — |

- **Flagged and not active on ESPN:** LaMelo Ball (**Out**, ESPN est. back 02 Dec).

## Last 7 days

Players with 2+ games in the last 7 days whose L7 FP/g tells a different story from the season.

- **Flagged, but within 10 of projection over the last 7 days:** none.
- **Not flagged, but 10+ under projection over the last 7 days:** Alex Sarr (Team Nic Kerr, L7 16.0 in 3 vs projected 36.6, L7 gap −20.6, season gap −8.4), Kyrie Irving (Snow Time Lakers, L7 24.0 in 2 vs projected 44.2, L7 gap −20.2, season gap −5.5), Ty Jerome (Melbourne poopoo, L7 27.8 in 4 vs projected 43.5, L7 gap −15.8, season gap −6.5), Nikola Jokic (Lauri Birds, L7 52.2 in 4 vs projected 67.2, L7 gap −14.9, season gap −3.8), Austin Reaves (Cream Abdul-Yammar, L7 29.0 in 3 vs projected 43.3, L7 gap −14.3, season gap −6.1), Ivica Zubac (Lauri Birds, L7 23.3 in 3 vs projected 35.5, L7 gap −12.1, season gap −7.3), Tyrese Maxey (Team Nic Kerr, L7 33.2 in 4 vs projected 45.1, L7 gap −11.9, season gap −2.7), Shai Gilgeous-Alexander (Matt Wright's Foxies, L7 46.3 in 3 vs projected 56.8, L7 gap −10.5, season gap −8.3), Miles Bridges (Matt Wright's Foxies, L7 23.5 in 4 vs projected 33.9, L7 gap −10.4, season gap 0.6), Devin Booker (Snow Time Lakers, L7 33.0 in 4 vs projected 43.2, L7 gap −10.2, season gap −4.4).

## Under 2026, not under projection

10+ under last season's average, but within 10 of projection.

| Player | Team | GP | Min | Current | L7 | L15 | L30 | Projected | 2026 |
|---|---|---:|---|---:|---:|---:|---:|---:|---:|
| Jalen Duren | Come-in Cider (us) | 2 | 19.0 / 31.0 | 33.5 | — | — | — | 42.2 | 44.3 |
| Ryan Rollins | Cream Abdul-Yammar | 20 | 25.1 / 28.0 | 25.9 | 37.5 (4) | 30.9 (7) | 26.8 (14) | 31.9 | 37.5 |
| Nikola Jokic | Lauri Birds | 19 | 36.9 / 35.6 | 63.4 | 52.2 (4) | 60.4 (8) | 64.7 (14) | 67.2 | 74.9 |
| Alex Sarr | Team Nic Kerr | 20 | 26.4 / 28.6 | 28.2 | 16.0 (3) | 20.9 (7) | 28.9 (14) | 36.6 | 39.4 |
| Tyrese Maxey | Team Nic Kerr | 21 | 35.4 / 34.2 | 42.4 | 33.2 (4) → 39.7 (3) | 33.7 (7) → 37.0 (6) | 39.1 (14) → 41.1 (13) | 45.1 | 52.8 |
| James Harden | Team Nic Kerr | 19 | 33.8 / 33.6 | 35.1 | 33.0 (2) | 39.5 (6) | 37.0 (13) | 42.1 | 45.1 |

## Our pending trades

None.

## Sources

- ESPN fantasy API, league 423671879: `mRoster`, `mTeam`, `mSettings`, `mStatus` and `mPendingTransactions` views, read 2026-12-02 07:16 UTC.
- ESPN NBA scoreboard and box scores (`site.api.espn.com`) for the live-game guard and the box-score check.
- **Research links:** [NBA injury report, 1 Dec 8:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_08_30PM.pdf) · [NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf) · [ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910074) · [Basketnews, 28 Nov](https://basketnews.com/news-260362-lamelo-ball-injury-timeline-of-absence-for-timberwolves-confirmed.html) · [ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910071) · [AP via TSN, 1 Dec](https://www.tsn.ca/nba/article/buzelis-smith-each-score-26-as-bulls-beat-knicks-for-fourth-straight-win/) · [Basketnews, citing the San Antonio Express-News' Tom Orsborn, 1 Dec](https://basketnews.com/news-260515-deaaron-fox-makes-blunt-admission-amid-horrible-struggles-for-spurs.html) · [ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910073) · [CBS Sports/RotoWire, 1 Dec 6:53 PM ET](https://www.cbssports.com/fantasy/basketball/news/pistons-jalen-duren-not-ready-to-return/) · [Detroit News via Yahoo Sports, 8 Nov](https://sports.yahoo.com/articles/pistons-star-jalen-duren-another-161245170.html) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/coby-white-drops-game-high-32-points-vs-wizards) · [Yahoo Sports, 8 Nov](https://sports.yahoo.com/nba/breaking-news/article/hornets-kon-knueppel-out-for-4-weeks-with-left-hamstring-strain-dennis-schroder-to-also-miss-time-222804266.html) · [NBC Sports, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/kawhi-knee-to-be-cleared-for-contact-this-week) · [ESPN scoreboard, 7 Dec](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=20261207) · [NBC Sports, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/jaime-jaquez-jr-ankle-questionable-vs-new-york) · [ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910068) · [Hoops Rumors, 1 Dec 10:50 PM](https://www.hoopsrumors.com/2026/12/haliburton-returns-from-hamstring-strain-in-phase-in-situation.html) · [ESPN, 1 Dec](https://www.espn.com/nba/story/_/id/50657850/cavaliers-james-harden-vs-pacers-illness) · [ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910070) · [Hoops Rumors, 1 Dec](https://www.hoopsrumors.com/2026/12/knicks-notes-wiseman-injuries-towns-dadiet.html) · [ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910069)
