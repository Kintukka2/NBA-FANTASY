# Injury Watch: 01 Dec 2026

- Generated 2026-12-01 07:13 UTC by `council/injury_watch.py`. This is **a report, not a council verdict**.
- **Injuries:** 112 players in ESPN's injury feed. 98 of them are projected at 10+ FP/g by ESPN, whatever the expected absence, on 28 teams.
- **Method:** each team's last 10 finished games, re-scored from ESPN's box scores. Each teammate's minutes and FP are split into games without the absentees against games with them, or against ESPN's projection when they have been out all season.
  - *Best placed* means 3+ minutes gained, ordered by FP/g in the games without the absentees.
  - A pickup is a free agent or waiver player getting 18+ minutes in those games.
- **Checks:** no NBA game was in progress. All 1103 pool players' current, projected, L7, L15, L30 and 2026 averages re-score with `scripts/league_scoring.py` to ESPN's totals (0 mismatches).
- **L7 / L15 / L30:** FP/g over the last 7, 15 and 30 days, games in brackets, from ESPN's rolling splits, re-scored with `scripts/league_scoring.py`. **A → B** means `council/gamelog.py` dropped an outlier from that window (a bad game 12+ FP under the next worst, or a short game 10+ minutes under the next fewest); B is the average without it.
- **Games** is games left this week (30 Nov–06 Dec) / next week (07 Dec–13 Dec).
- **ESPN est.** is ESPN's estimated return. The skill adds the reported timeline beside it.

## Shortlist

These five pickups are for the rest of this week's matchup vs Dr White Slong, which runs to Sun 6 Dec. Monday's games are final, and it is 2:30 AM ET on Tuesday.

- **Open lineup slots:** Tue 1: 6, Wed 2: 0, Thu 3: 8, Fri 4: 10, Sat 5: 6, Sun 6: 7. A Wednesday game adds nothing.
- **Adds:** **5 left** (`matchup.py`: 2 used of 7 this matchup).
- **Rates:** from `council/form.py` (1 Dec 07:16 UTC). **†** marks a window of 1 or 2 games (small sample).
  - Our five-lowest floor is **33.5** (today's injury watch). Of these five, only Isaiah Joe and Aday Mara clear it.
  - Our likeliest slot to stream is Saddiq Bey (Rate 24.5; NO plays only Wed 2) or Daniss Jenkins (Rate 25.5; Wed 2, Sat 5).
- **Statuses:** from the official report ([NBA injury report, 1 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_15AM.pdf)).
  - Every Tuesday team has filed except Houston. No team had filed for Wednesday.
- **Open-day teams** (ESPN scoreboard, [3 Dec](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=20261203), [4 Dec](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=20261204), [5 Dec](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=20261205), [6 Dec](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=20261206)):
  - Thu 3: only WSH, MIA, CLE, CHI, UTAH and POR.
  - Fri 4: only PHI, ATL, SA and DAL.
  - Sat 5: only BOS, DET, MEM and POR.
  - CLE and UTAH (Tue, Thu, Sun) and POR (Tue, Thu, Sat) each have three open-day games.

Add deadlines are each US day's first tip-off, in Melbourne time (`matchup.py`):

| Day | First tip-off | Add by (Melbourne) |
|---|---|---|
| Tue 1 | IND@CLE, MEM@PHI 7:00 PM ET | Wed 2 Dec 11:00 AM |
| Wed 2 | MEM@DET, DEN@PHI 7:00 PM ET | Thu 3 Dec 11:00 AM |
| Thu 3 | WSH@MIA 7:30 PM ET | Fri 4 Dec 11:30 AM |
| Fri 4 | PHI@ATL 7:00 PM ET | Sat 5 Dec 11:00 AM |
| Sat 5 | BOS@DET 7:30 PM ET | Sun 6 Dec 11:30 AM |
| Sun 6 | PHX@HOU 3:30 PM ET | Mon 7 Dec 7:30 AM |

- **Peyton Watson** (CLE, SF, free agent, 38%): Tue + Thu + Sun, all open days. He has the most open-day games of the five.
  - **Opening:**
    - Evan Mobley (left great toe sprain) is out Tuesday (official report above). He was cleared for basketball activities on Monday and "is at least a week from returning" ([Field Level Media via Yardbarker, 30 Nov](https://yardbarker.com/nba/articles/struggling_pacers_to_get_tyrese_haliburton_back_for_visit_to_skidding_cavs/s1_17045_44643788)).
      - The Cavaliers say one to two weeks ([Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/cavs-evan-mobley-toe-expected-to-return-in-1-2-weeks.html)). *ESPN est.* 10 Dec.
    - Nae'Qwan Tomlin (low back stress reaction) is out. No timetable reported; *ESPN est.* 15 Dec.
  - **Role:** NBA.com's preview lists him as a starting forward for Tuesday vs IND, beside Jaylon Tyson ([NBA.com, Pacers–Cavaliers preview, 1 Dec](https://nba.com/pacers/news/preview-pacers-cavaliers-261201)). He has started all 16 of his games (`matchup.py`).
  - **Recent:** 35, 43, 31 and 18 FP in his last four games, in 27–29 min (`gamelog.py`). CLE has not played since Sunday.
  - **Numbers:** Season 26.1 (16), L7 30.7 (3), L15 28.6 (5), L30 25.7 (11). **Rate 28.5**; ESPN proj. 29.3. Minutes 27.6 for the season, 27.7 over L7. His L7 is within 5 of his season.
  - **Games this week:** 3 (**Tue 1 vs IND, Thu 3 @CHI, Sun 6 vs ORL**). For Tuesday, add by Wed 2 Dec 11:00 AM Melbourne.
  - **Script view:** `matchup.py` puts him fourth among single adds (+60.8 against keeping Bey). Its best chain with him is Hachimura through Wed 2, then Watson from Thu 3 (+95.6).
  - **Risk:** our `return` row lets Mobley count from 06 Dec, so the plans have him back for Sun 6 vs ORL. Field Level Media's "at least a week" points later (see *Back soon*).

- **Dominick Barlow** (PHI, PF/C, free agent, 2%): Tue + Fri, both open days (Wed too, a full day).
  - **His own status:** **probable** for Tue 1 vs MEM with "low back injury management" (official report above). He missed Saturday's game, and his last game was 27 Nov (`gamelog.py`). *ESPN est.* 01 Dec.
  - **Opening:**
    - Jaylen Brown and Dean Wade ("left hamstring injury management") are out on Tuesday, their third straight absences ([Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-pistons-nuggets-avdija-ball-curry-more.html)). No timetable reported for either; *ESPN est.* 02 Dec for both.
    - Joel Embiid and LeBron James are off the report, which leaves him less room ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/joel-embiid-foot-removed-from-injury-report)).
  - **Role:** a bench big: 11, 16, 16 and 18 min in his four games (`gamelog.py`). His rate comes from production per minute, not playing time. No minutes figure has been reported.
  - **Numbers:** Season 29.2 (4), L7 31.0 (3), L15 29.2 (4), L30 29.2 (4). **Rate 29.4**; no ESPN projection. Minutes 15.2 for the season, 16.7 over L7.
    - L15 and L30 equal his season because all four games fall in them.
  - **Games this week:** 3 (**Tue 1 vs MEM**, Wed 2 vs DEN on a back-to-back, **Fri 4 @ATL**). For Tuesday, add by Wed 2 Dec 11:00 AM Melbourne.
  - **Script view:** `matchup.py` puts him third among single adds (+63.5).
    - Its best two-add chains all start with him through Fri 4, then switch from Sat 5: Mara (+103.1), Joe (+100.9) or Dieng (+100.4).

- **Buddy Hield** (CHI, SG/SF, free agent, 10%): Tue + Thu, both open days.
  - **Opening:**
    - Norman Powell (mild right hamstring strain) is out on Tuesday ([NBA injury report, 1 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_15AM.pdf)).
      - He has been running and shooting but has not rejoined practice, and he "could miss six straight games" with only two on the schedule this week ([Bulls On SI, 1 Dec](https://www.si.com/nba/bulls/onsi/bulls-injury-updates-josh-giddey-s-status-caleb-wilson-shooting-again-more-30); [Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/bulls-notes-jones-giddey-powell-buzelis-hield-smith.html)).
      - His next chance is Thu 3 vs CLE. No timetable reported; *ESPN est.* 03 Dec.
    - Caleb Wilson (right metacarpal fracture) is out. He has been shooting threes with no covering on his right hand and is "creeping closer to a December return" (Bulls On SI, above). No timetable reported beyond the original four to six weeks; *ESPN est.* 13 Dec.
  - **Role:**
    - He has started the last four games for Powell. Over nine games he averages 15.3 pts in 25.8 min, per the Chicago Sun-Times' Jeff Agrest (Hoops Rumors, above).
    - Josh Giddey (right ankle soreness) is **probable** on Tuesday (official report above); *ESPN est.* 01 Dec. Giddey's return sends Tre Jones, not Hield, back to the bench. Hield started beside Giddey on 22, 23 and 25 Nov.
  - **Numbers:** Season 23.1 (17), L7 36.3 (3), L15 33.0 (7), L30 29.4 (11). **Rate 30.9**; for Tuesday, a role rate of **35.0 ‡** (30 min, row through 01 Dec). ESPN proj. 16.9. Minutes 19.8 for the season, 28.7 over L7.
    - His L7 is 13.3 over his season, from starter minutes.
  - **Games this week:** 2 (**Tue 1 vs NY, Thu 3 vs CLE**). Thursday's start depends on Powell staying out. For Tuesday, add by Wed 2 Dec 11:00 AM Melbourne.
  - **Script view:** `matchup.py`'s best Tuesday stream (+35), and third on Thursday (+31).

- **Isaiah Joe** (DET, SG, free agent, 19%): Sat, an open day (Wed too, a full day).
  - **Monday:** he started the 112-99 win over DEN with 18 pts, 8 reb, 10 ast, 3 stl and 2 blk in 31 min, 72 FP ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910062); [Detroit Free Press via Yahoo Sports, 1 Dec](https://sports.yahoo.com/nba/articles/john-collins-erupts-leads-detroit-024340095.html)).
  - **Opening and threats:**
    - **Cade Cunningham (ours):** missed his fourth straight game with right knee tendinopathy ([Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-pistons-nuggets-avdija-ball-curry-more.html)). No timetable reported; *ESPN est.* 02 Dec.
    - **Jalen Duren (ours):** also missed it, with no timetable reported; *ESPN est.* 02 Dec.
    - **Kevin Huerter (left calf contusion) and Paul Reed (right wrist sprain):** inactive Monday (same post). No timetable reported; *ESPN est.* 02 Dec for both.
    - **Duncan Robinson:** came back Monday from a seven-game absence and started, with 6 pts in 21 min (same post; ESPN box above).
    - Cunningham's return, or Huerter's, would cut Joe's minutes by Saturday.
  - **Numbers:** Season 28.3 (10) → 31.2 (9), L7 45.5 (4), L15 35.7 (7), L30 35.7 (7). **Rate 37.4**; ESPN proj. 20.1. Minutes 22.2 for the season, 30.2 over L7.
    - His L7 is 17.2 over his season, from minutes with Cunningham out (31, 37, 42 and 72 FP).
    - `gamelog.py` drops his 4-minute game of 25 Oct.
  - **Games this week:** 2 (Wed 2 vs MEM, **Sat 5 vs BOS**). For Saturday, add by Sun 6 Dec 11:30 AM Melbourne.
  - **Script view:** `matchup.py`'s best Saturday stream (+37). As a single add now he is worth +50.2.

- **Aday Mara** (OKC, C, free agent, 25%): Sun, an open day (Wed too, a full day).
  - **His own status:** out since 20 Nov with a right shin contusion. He missed Monday's game at BKN, his fifth straight. His next chance is Wed 2 vs BKN ([CBS Sports/RotoWire, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-wont-play-monday/); [ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910063)).
    - **Expected return:** no timetable reported; *ESPN est.* 02 Dec. OKC had not filed for Wednesday (official report above).
  - **Opening:** Chet Holmgren (right knee) is out; no new timetable found, *ESPN est.* 02 Jan. Jaylin Williams (back spasms) also missed Monday; no timetable reported, *ESPN est.* 02 Dec.
  - **Role:** our `role` row gives him 27 min through 5 Dec. RotoWire called him a "fixture in the starting lineup with Chet Holmgren (knee) sidelined" ([CBS Sports/RotoWire, 20 Nov](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-records-2216-double-double/)).
  - **Numbers:** Season 29.5 (16), L7 — (no games), L15 47.7 (3), L30 35.5 (11). **Rate 39.6**; role rate **35.5 ‡** through 05 Dec, so Sunday uses the Rate. No ESPN projection.
  - **Games this week:** 2 (Wed 2 vs BKN, **Sun 6 vs LAL**). For Sunday, add by Mon 7 Dec 7:30 AM Melbourne, after Wednesday shows whether he is back.
  - **Script view:** `matchup.py`'s best Sunday stream (+40).

Not shortlisted:

- **Rui Hachimura** (LAC, Rate 31.6): `matchup.py`'s best single add (+70.3; Tue, Wed, Sun). He is a healthy starter, not an injury opening.
  - **Form:** season 27.2 (17), L7 36.5 (4), L15 31.0 (8), L30 30.8 (13).
- **Ousmane Dieng** (MIL, Rate 36.9): Sun only, as a backup big for Turner. Monday: 17 pts, 7 reb and 7 ast off the bench in 31 min, 43 FP ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910066)).
  - **Form:** season 14.8 (12), L7 50.0 (2) †, L15 50.0 (2) †, L30 19.0 (8). His Rate leans on those two games.
  - He is the Sunday alternative if Mara is not back on Wednesday (`matchup.py` +37).
- **Ryan Rollins** (MIL, Rate 30.1): Sun only. He started Monday with 49 FP in 34 min (`gamelog.py`).
  - **Form:** season 25.9 (20), L7 31.8 (5), L15 30.9 (7), L30 26.7 (15).
- **Tre Jones** (CHI, Rate 31.9): Tue + Thu, but Giddey's return Tuesday (probable) sends him back to the bench.
- **Caleb Martin** (DAL, Rate 30.1): Fri only. He was out Monday with the left ankle sprain. No timetable reported; *ESPN est.* 02 Dec.
  - **Form:** L7 38.5 (2) †.
- **Julian Champagnie** (SA, Rate 28.0): Fri only. He started Monday with 27 pts (7-12 3PT) in 35 min, 45 FP (ESPN box above).
  - Wembanyama and Harper sat Monday; both are day-to-day. No timetable reported; *ESPN est.* 02 Dec.
- **Sidy Cissoko** (POR, Rate 23.8) and **Scoot Henderson** (POR, Rate 23.3): three open-day games each (Tue, Thu, Sat), but rates below 25.
  - Damian Lillard is out on Tuesday, his third straight absence. Rotoworld expects Cissoko to start "until Lillard returns" ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/damian-lillard-calf-remains-out-tuesday-vs-min)). No timetable reported; *ESPN est.* 03 Dec.
- **Terrence Shannon Jr.** (MIN, Rate 23.3): starts on Tuesday for LaMelo Ball ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/lamelo-ball-ankle-ruled-out-tuesday-vs-portland)), but Ball's next chance is Wednesday.
- **John Collins** (DET, Rate 26.4): scored a season-high 33 in Monday's win, 47 FP, but his Rate is below 30 ([Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/central-notes-collins-pacers-hield-cavs.html)). Sat is his only open-day game.
- **Charles Bassey** (GS, role rate 34.3 ‡): Tue is GS's only game this week.
- **Jalen Slawson** (IND, Rate 24.0): Tyrese Haliburton returns on Tuesday (see *Absentees*).

## Research

New since last night's research (about 22:00 UTC 30 Nov). It covers Monday's box scores and the official report ([NBA injury report, 1 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_15AM.pdf)). *ESPN est.* figures are from `injuries.py` (1 Dec, about 07:20 UTC).

**Absentees**

- **Cade Cunningham (us, DET):** missed Monday's 112-99 win over DEN with right knee tendinopathy, his fourth straight absence ([Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-pistons-nuggets-avdija-ball-curry-more.html)).
  - The Free Press recap gives no return date ([Detroit Free Press via Yahoo Sports, 1 Dec](https://sports.yahoo.com/nba/articles/john-collins-erupts-leads-detroit-024340095.html)).
  - **Timeline:** no timetable reported. His next chance is Wed 2 vs MEM. *ESPN est.* 02 Dec.
  - **This week:** Wed 2 is a full day for us, and Sat 5 vs BOS is open.
- **Jalen Duren (us, DET):** missed Monday. The Pistons assigned him to the G League for the second time in three days, so that he could practise with the Motor City Cruise (Hoops Rumors, above).
  - *Unchanged:* "There is a chance" he returns this week ([Heavy, 30 Nov](https://heavy.com/sports/nba/detroit-pistons/jalen-duren-hamstring-cunningham-out-nuggets/)).
  - **Timeline:** no timetable reported. *ESPN est.* 02 Dec.
  - **Form:** season 33.5 (2) → 44.0 (1), **small sample**. Rate 44.1 (small sample).
- **Jamal Murray (us, DEN):** rested on Monday at DET, the second night of Denver's first back-to-back, with "left knee injury management" ([Heavy, updated 30 Nov](https://heavy.com/sports/nba/denver-nuggets/nuggets-injury-report-murray-gordon/)).
  - Aaron Gordon (same listing), Christian Braun (illness) and DeMar DeRozan (back spasms) sat too. Heavy: Wednesday at PHI gives the "injured regulars another opportunity to return" (same article).
  - **Timeline:** no timetable reported. His next game is Wed 2 at PHI. *ESPN est.* 02 Dec for all four.
  - **This week:** DEN plays Wed 2 (full) and Sun 6 vs SAC (open).
- **Trey Murphy III (us, NO):** sat the second night of the back-to-back at SAC, as expected. NO won 113-105 without him ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910067)).
  - *Unchanged:* RotoWire expects him to keep sitting one half of back-to-backs ([CBS Sports/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/pelicans-trey-murphy-wont-play-monday-541722/)).
  - **Timeline:** expected back Wed 2 vs LAL, not a back-to-back (reported). *ESPN est.* 02 Dec. ESPN moved him from Out to Day-To-Day.
  - **This week:** NO plays only Wed 2, a full day.
- **Paul George (us, BOS):** rested on Monday in the 125-101 win at DAL ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910065)). *Unchanged:* he "should return to action Wednesday" ([CBS Sports/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/celtics-paul-george-resting-monday/)).
  - **Timeline:** Wed 2 (reported). *ESPN est.* 02 Dec. ESPN moved him from Out to Day-To-Day.
  - **This week:** BOS plays Wed 2 (full) and Sat 5 at DET (open).
- **Kawhi Leonard (us, IR, TOR):** out for Tue 1 at HOU with "left knee injury management" (official report).
  - The re-evaluation due about 1 Dec has no reported result ([CBS Sports/RotoWire, 24 Nov](https://www.cbssports.com/fantasy/basketball/news/raptors-kawhi-leonard-to-be-re-evaluated-in-one-week-540857/)).
  - **Timeline:** no timetable reported. *ESPN est.* 07 Dec. TOR plays only Tue 1 and Wed 2 this week, so he cannot help this week.
- **Evan Mobley (CLE, rostered):** see the Watson entry. Out on Tuesday, and "at least a week from returning" (Field Level Media, 30 Nov).
  - **Timeline:** one to two weeks from 30 Nov (reported). *ESPN est.* 10 Dec.
  - **Flag for the news watch, again:** our `return` row (2026-12-06) is earlier than both reports. It lets him count on Sun 6 vs ORL, which cuts Watson's Sunday in the plans.
- **Norman Powell and Caleb Wilson (CHI, free agents):** see the Hield entry.
  - Powell: next chance Thu 3. No timetable reported; *ESPN est.* 03 Dec.
  - Wilson: no timetable beyond four to six weeks; *ESPN est.* 13 Dec.
- **Josh Giddey (CHI, rostered):** probable on Tuesday; *ESPN est.* 01 Dec.
- **Jaylen Brown and Dean Wade (PHI):** out on Tuesday, both their third straight absences (Hoops Rumors, above). No timetable reported; *ESPN est.* 02 Dec for both.
  - ESPN moved Brown from Day-To-Day to Out.
- **Tyrese Haliburton (IND, rostered):** Rick Carlisle says he returns on Tuesday at CLE, his first game since 26 Oct (left hamstring strain) ([Field Level Media via Yardbarker, 30 Nov](https://yardbarker.com/nba/articles/struggling_pacers_to_get_tyrese_haliburton_back_for_visit_to_skidding_cavs/s1_17045_44643788)).
  - He is probable on the official report.
  - **Timeline:** Tue 1 (reported). *ESPN est.* 01 Dec.
  - T.J. McConnell (left hamstring injury management) is questionable. No timetable reported; *ESPN est.* 01 Dec.
- **Giannis Antetokounmpo (MIA, Dr White Slong, our opponent):** **questionable** for Tue 1 vs ATL with left posterior tibialis tightness.
  - On Sunday Miami cited "left Achilles discomfort", but he played over 32 minutes and scored 36 ([Heat Nation, 30 Nov](https://heatnation.com/team-news/heat-list-giannis-antetokounmpo-and-pelle-larsson-as-questionable-vs-hawks/)).
  - **Timeline:** no timetable reported. *ESPN est.* 01 Dec. Their only other game this week is Thu 3 vs WSH.
  - Pelle Larsson (left hip inflammation) is questionable too. No timetable reported; *ESPN est.* 01 Dec.
- **LaMelo Ball (MIN, rostered):** out for Tue 1 at POR, his third straight absence. "The starting point guard's next chance to return will arrive Wednesday against the Clippers" ([CBS Sports/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/timberwolves-lamelo-ball-listed-out-for-tuesday/)).
  - **Timeline:** no timetable reported. *ESPN est.* 02 Dec, moved from 01 Dec.
  - Anthony Edwards (right knee arthroscopy) is out too. No new timetable reported; *ESPN est.* 21 Dec.
- **Damian Lillard and Deni Avdija (POR, rostered):**
  - Lillard is out on Tuesday with the right calf, his third straight absence ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/damian-lillard-calf-remains-out-tuesday-vs-min)). No timetable reported; *ESPN est.* 03 Dec, moved from 01 Dec.
  - Avdija (right quad contusion) is questionable; "it doesn't appear the injury is significant" (Hoops Rumors, above). No timetable reported; *ESPN est.* 01 Dec.
- **Zach Edey (MEM, free agent):** out on Tuesday at PHI, his second straight game, with soreness in his surgically repaired left ankle (Hoops Rumors, above).
  - **Timeline:** no timetable reported. *ESPN est.* 02 Dec. Our `sit` row for 01 Dec matches.
  - Cameron Boozer (right ankle sprain) is out too. No new timetable reported; *ESPN est.* 21 Dec.
- **Stephen Curry (GS, rostered):** Steve Kerr expects him back in full practice "at the end of this week". Golden State will then decide whether he returns Mon 7 Dec at NO (Hoops Rumors, above).
  - **Timeline:** 7 Dec at the earliest (reported). *ESPN est.* 07 Dec.
- **Victor Wembanyama and Dylan Harper (SA, rostered):** sat Monday's 132-125 loss at MIL on "injury management" listings ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910066)). ESPN moved both from Out to Day-To-Day.
  - **Timeline:** no timetable reported. *ESPN est.* 02 Dec for both. SA plays Wed 2 vs TOR and Fri 4 at DAL.
- **Myles Turner (MIL, free agent):** unchanged. To be re-evaluated in six weeks ([Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/myles-turner-out-at-least-six-weeks-with-sprained-mcl.html)). *ESPN est.* 12 Jan.
  - Jaime Jaquez Jr. (right ankle) and Kasparas Jakucionis (left ankle) were out on Monday. No timetable reported; *ESPN est.* 02 Dec for both.
- **Kon Knueppel and Dennis Schroder (CHA, free agents):** both out on Monday with left hamstring strains ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910061)).
  - Knueppel: to be re-evaluated four weeks after 8 Nov ([Yahoo Sports, 8 Nov](https://sports.yahoo.com/nba/breaking-news/article/hornets-kon-knueppel-out-for-4-weeks-with-left-hamstring-strain-dennis-schroder-to-also-miss-time-222804266.html)). *ESPN est.* 12 Dec.
  - Schroder: re-evaluation two weeks after 8 Nov (same article), with no later timetable found. *ESPN est.* 12 Dec.
  - This is Coby White's (ours) opening. He scored 32 in 31 min on Monday, 40 FP, but CHA plays only Wed 2 this week.
- **Caleb Martin and Dereck Lively II (DAL, free agents):** out on Monday ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910065)). No timetable reported; *ESPN est.* 02 Dec for both.

**Pickups for us**

- **Peyton Watson (CLE; Tue 1, Thu 3, Sun 6):** listed as a starter for Tuesday ([NBA.com, 1 Dec](https://nba.com/pacers/news/preview-pacers-cavaliers-261201)). Mobley is at least a week away (Field Level Media, 30 Nov).
  - **Form:** season 26.1 (16), L7 30.7 (3), L15 28.6 (5), L30 25.7 (11). Rate 28.5.
- **Dominick Barlow (PHI; Tue 1, Fri 4):** **New** to the shortlist. He is probable on Tuesday, with Brown and Wade out. Embiid and LeBron are off the report ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/joel-embiid-foot-removed-from-injury-report)).
  - **Form:** season 29.2 (4), L7 31.0 (3), L15 29.2 (4), L30 29.2 (4). Rate 29.4.
- **Buddy Hield (CHI; Tue 1, Thu 3):** unchanged for Tuesday. Thursday depends on Powell, who had not practised as of Monday ([Bulls On SI, 1 Dec](https://www.si.com/nba/bulls/onsi/bulls-injury-updates-josh-giddey-s-status-caleb-wilson-shooting-again-more-30)).
  - **Form:** season 23.1 (17), L7 36.3 (3), L15 33.0 (7), L30 29.4 (11). Rate 30.9 (role rate 35.0 ‡ Tuesday).
- **Isaiah Joe (DET; Sat 5):** **Changed.** His 72-FP game on Monday lifted his Rate from 30.9 to 37.4. His Saturday depends on Cunningham staying out.
  - **Form:** season 28.3 (10) → 31.2 (9), L7 45.5 (4), L15 35.7 (7), L30 35.7 (7). Rate 37.4.
- **Aday Mara (OKC; Sun 6):** unchanged. Next chance Wed 2, so wait for Wednesday before adding him for Sunday.
  - **Form:** season 29.5 (16), L15 47.7 (3), L30 35.5 (11). Rate 39.6.
- **Ousmane Dieng (MIL; Sun 6):** a second big game off the bench on Monday (43 FP), but his Rate of 36.9 still rests on L7 and L15 windows of 2 games (small sample).
- **Daniel Gafford (DAL), last night's Friday pick:** dropped from the shortlist. He had 2 pts in 18 min on Monday, 6 FP ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910065); `gamelog.py`).
  - His Rate fell from 28.9 to 24.9 (`form.py`: season 27.4 (20), L7 22.0 (3), L15 26.1 (7), L30 25.1 (14)).

**Back soon**

- **Kevin Porter Jr. (ORL, free agent):** unchanged since 29 Nov. His first possible game is Wed 2 at DAL ([NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/kevin-porter-jr-reconditioning-remains-out)), and ORL had not filed for Wednesday (official report).
  - **Timeline:** Wed 2 at the earliest (reported). *ESPN est.* 02 Dec.
  - **Schedule:** only Sun 6 at CLE helps us. Rate 44.1, from last season only.
- **Norman Powell (CHI, free agent, 74%):** not yet practising (Bulls On SI, above). His next chance is Thu 3 vs CLE.
  - **Timeline:** no timetable reported. *ESPN est.* 03 Dec.
  - **Value:** Thursday has 8 open slots, and `matchup.py` ranks him the best Thursday add (+32). Rate 32.1. Not a safe add until CHI lists him available.
- **Aday Mara (OKC, free agent):** see the shortlist. *ESPN est.* 02 Dec.
- **Tobias Harris (SA, free agent):** nothing new since "soon" ([NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/tobias-harris-calf-ramping-up-intensity)). He was out on Monday.
  - **Timeline:** early December (reported, [FantasyPros, 17 Nov](https://www.fantasypros.com/nba/news/620699/tobias-harris-calf-could-return-early-december.php)). *ESPN est.* 04 Dec.
  - **Schedule:** Fri 4 at DAL is his one open-day chance. Rate 28.0, from last season only.
- **Caleb Martin (DAL, free agent):** out Monday (left ankle sprain). No timetable reported; *ESPN est.* 02 Dec.
  - **Schedule:** Fri 4 vs SA is an open day. Rate 30.1.
- **Zach Edey (MEM, free agent):** out on Tuesday. No timetable reported; *ESPN est.* 02 Dec.
  - **Schedule:** Sat 5 at POR is an open day. Rate 24.9, below our floor.
- **Duncan Robinson (DET, free agent):** back on Monday. He started and scored 6 pts in 21 min (ESPN box, DEN@DET above). Rate 20.5. He is now a threat to Joe's minutes, not a pickup.

## Pickups for us

Free agents and waiver players getting 18+ minutes and 20+ FP/g since an absence opened their role, best first. Waiver players clear in 24 hours. *Also out* names short-term absences in the same games, which inflate the gain until those players return. **†** marks FP/g without the absentees that rests on 1 or 2 games (small sample).

Our five lowest current FP/g: Coby White 26.2 (L7 43.2), Saddiq Bey 27.5 (L7 19.2), Daniss Jenkins 28.1 (L7 21.8), Kel'el Ware 28.8 (L7 47.2), Jalen Duren 33.5 (L7 —). A pickup at or above **33.5** beats all five.

| Player | NBA | Opening | Games without | Min without | Δ min | FP/g without | Season FP/g | L7 | L15 | L30 | League | Owned | Games |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Isaiah Joe** | DET | Paul Reed (02 Dec), Kevin Huerter (02 Dec), Jalen Duren (02 Dec), Cade Cunningham (02 Dec), Taurean Prince (26 Dec) | 1 | 31.0 | +6.0 | **72.0** † | 28.3 | 45.5 (4) | 35.7 (7) | 35.7 (7) | Free agent | 19% | 2 / 1 |
| **Buddy Hield** | CHI | Leonard Miller (01 Dec), Norman Powell (03 Dec), Josh Giddey (01 Dec), Caleb Wilson (13 Dec) | 1 | 32.0 | +7.0 | **53.0** † | 23.1 | 36.3 (3) | 33.0 (7) | 29.4 (11) | Free agent | 10% | 2 / 3 |
| **Ryan Rollins** | MIL | Jaime Jaquez Jr. (02 Dec), Kasparas Jakucionis (02 Dec), Myles Turner (12 Jan) | 1 | 34.0 | +7.3 | **49.0** † | 25.9 | 31.8 (5) | 30.9 (7) | 26.7 (15) | Free agent | 50% | 2 / 2 |
| **John Collins** | DET | Paul Reed (02 Dec), Kevin Huerter (02 Dec), Jalen Duren (02 Dec), Cade Cunningham (02 Dec), Taurean Prince (26 Dec) | 1 | 30.0 | +5.4 | **47.0** † | 24.9 | 26.8 (4) | 27.0 (8) | 25.6 (14) | Free agent | 57% | 2 / 1 |
| **Pelle Larsson** (day to day, ESPN est. back 01 Dec) | MIA | Giannis Antetokounmpo (01 Dec) | 1 | 30.0 | +4.0 | **47.0** † | 24.7 | 21.3 (3) | 23.8 (5) | 22.8 (10) | Free agent | 7% | 2 / 3 |
| **Tre Jones** | CHI | Leonard Miller (01 Dec), Norman Powell (03 Dec), Josh Giddey (01 Dec), Caleb Wilson (13 Dec) | 1 | 36.0 | +14.9 | **45.0** † | 25.5 | 37.3 (3) | 32.4 (7) | 26.2 (13) | Free agent | 12% | 2 / 3 |
| **Julian Champagnie** | SA | Victor Wembanyama (02 Dec), Dylan Harper (02 Dec), Tobias Harris (04 Dec) | 2 | 32.5 | +3.9 | **43.0** † | 25.6 | 32.2 (5) | 27.3 (9) | 24.3 (17) | Free agent | 43% | 2 / 1 |
| **Ousmane Dieng** | MIL | Jaime Jaquez Jr. (02 Dec), Kasparas Jakucionis (02 Dec), Myles Turner (12 Jan) | 1 | 31.0 | +14.5 | **43.0** † | 14.8 | 50.0 (2) | 50.0 (2) | 19.0 (8) | Free agent | 4% | 2 / 2 |
| **Alex Caruso** | OKC | Jaylin Williams (02 Dec), Aday Mara (02 Dec), Nikola Topic (13 Dec), Jalen Williams (02 Mar), Cason Wallace (02 Mar), Chet Holmgren (02 Jan) | 3 | 25.0 | +4.2 | **38.0** | 25.5 | 38.0 (3) | 30.6 (5) | 23.6 (11) | Free agent | 17% | 2 / 2 |
| **Santi Aldama** | DAL | Caleb Martin (02 Dec), Dereck Lively II (02 Dec) | 1 | 22.0 | +9.8 | **37.0** † | 12.7 | 18.3 (3) | 11.0 (6) | 12.7 (11) | Free agent | 4% | 2 / 0 |
| **Nikola Jovic** | MIA | Giannis Antetokounmpo (01 Dec) | 1 | 19.0 | +6.5 | **36.0** † | 12.0 | — | 24.0 (2) | 13.0 (5) | Free agent | 1% | 2 / 3 |
| **Max Christie** | DAL | Caleb Martin (02 Dec), Dereck Lively II (02 Dec) | 1 | 22.0 | +10.0 | **35.0** † | 13.8 | 21.0 (3) | 19.7 (6) | 12.1 (11) | Free agent | 1% | 2 / 0 |
| **Jalen Slawson** | IND | T.J. McConnell (01 Dec), Tyrese Haliburton (01 Dec), Johnny Furphy (13 Dec), Ben Sheppard (02 Jan) | 3 | 18.3 | +5.8 | **34.3** | 17.7 | 27.0 (3) | 25.6 (7) | 20.3 (13) | Free agent | 0% | 2 / 3 |
| **Trevon Brazile** | DEN | Jamal Murray (02 Dec), Aaron Gordon (02 Dec), DeMar DeRozan (02 Dec), Christian Braun (02 Dec), Spencer Jones (02 Dec) | 1 | 28.0 | +15.4 | **34.0** † | 15.6 | 12.0 (4) | 12.8 (8) | 13.4 (14) | Free agent | 2% | 2 / 2 |
| **Kentavious Caldwell-Pope** | PHI | Dean Wade (02 Dec), Dominick Barlow (01 Dec), Jaylen Brown (02 Dec) | 2 | 28.5 | +3.9 | **33.0** † | 17.9 | 19.0 (4) | 18.5 (8) | 17.1 (15) | Free agent | 2% | 3 / 1 |
| **Cameron Johnson** | DEN | Jamal Murray (02 Dec), Aaron Gordon (02 Dec), DeMar DeRozan (02 Dec), Christian Braun (02 Dec), Spencer Jones (02 Dec) | 1 | 36.0 | +6.2 | **32.0** † | 25.1 | 27.2 (4) | 26.4 (8) | 26.0 (14) | Free agent | 15% | 2 / 2 |
| **Luke Kornet** | SA | Victor Wembanyama (02 Dec), Dylan Harper (02 Dec), Tobias Harris (04 Dec) | 2 | 26.0 | +12.9 | **31.5** † | 14.6 | 20.2 (5) | 15.1 (9) | 16.4 (17) | Free agent | 2% | 2 / 1 |
| **Baylor Scheierman** | BOS | Paul George (02 Dec) | 3 | 21.7 | +6.1 | **31.3** | 16.4 | 18.2 (4) | 15.8 (9) | 18.2 (16) | Free agent | 1% | 2 / 1 |
| **Sidy Cissoko** | POR | Deni Avdija (01 Dec) | 2 | 31.5 | +3.2 | **31.0** † | 20.9 | 27.5 (4) | 25.1 (8) | 21.2 (16) | Free agent | 2% | 3 / 1 |
| **Bryce McGowens** | NO | Yves Missi (02 Dec), Trey Murphy III (02 Dec), Herbert Jones (02 Dec), Julian Reese (01 Dec), Dejounte Murray (07 Dec) | 1 | 34.0 | +25.5 | **31.0** † | 12.3 | 17.7 (3) | 17.7 (3) | 13.4 (8) | Free agent | 0% | 1 / 3 |
| **Tolu Smith** | DET | Paul Reed (02 Dec), Kevin Huerter (02 Dec), Jalen Duren (02 Dec), Cade Cunningham (02 Dec), Taurean Prince (26 Dec) | 1 | 18.0 | +14.3 | **31.0** † | 6.5 | 17.0 (2) | 12.3 (3) | 9.7 (6) | Free agent | 0% | 2 / 1 |
| **Terrence Shannon Jr.** | MIN | LaMelo Ball (02 Dec), Donte DiVincenzo (03 Jan), Anthony Edwards (21 Dec) | 2 | 30.0 | +5.9 | **31.0** † | 22.1 | 24.2 (4) | 27.2 (8) | 21.9 (12) | Free agent | 8% | 3 / 2 |
| **AJ Green** | MIL | Jaime Jaquez Jr. (02 Dec), Kasparas Jakucionis (02 Dec), Myles Turner (12 Jan) | 1 | 23.0 | +13.8 | **31.0** † | 10.1 | 6.6 (5) | 7.8 (8) | 8.9 (16) | Free agent | 1% | 2 / 2 |
| **Anthony Black** | ORL | Kevin Porter Jr. (02 Dec), Paolo Banchero (06 Dec), Jonathan Isaac (06 Dec), Noah Penda (06 Dec) | 9 | 33.1 | +4.2 | **30.9** | 33.9 | 10.0 (2) | 27.3 (6) | 33.4 (12) | Waivers | 61% | 2 / 2 |
| **Precious Achiuwa** | SAC | Maxime Raynaud (02 Dec), Zach LaVine (02 Dec), Ben Simmons (01 Oct) | 3 | 24.0 | +10.5 | **30.0** | 25.4 | 27.0 (4) | 20.5 (6) | 21.6 (12) | Free agent | 12% | 2 / 2 |
| **Charles Bassey** | GS | Jimmy Butler III (02 Jan) | 10 | 20.8 | +9.5 | **28.2** | 24.0 | 27.7 (3) | 29.7 (7) | 27.6 (14) | Free agent | 5% | 1 / 3 |
| **Kris Murray** | MEM | Cameron Boozer (21 Dec) | 5 | 27.6 | +20.4 | **28.0** | 13.7 | 31.5 (4) | 19.0 (8) | 14.9 (15) | Free agent | 2% | 3 / 1 |
| **Matas Buzelis** | CHI | Leonard Miller (01 Dec), Norman Powell (03 Dec), Josh Giddey (01 Dec), Caleb Wilson (13 Dec) | 1 | 35.0 | +4.4 | **27.0** † | 26.1 | 28.0 (3) | 32.1 (7) | 28.2 (13) | Free agent | 68% | 2 / 3 |
| **Allen Graves** (day to day, ESPN est. back 01 Dec) | TOR | RJ Barrett (13 Dec) | 5 | 30.2 | +15.6 | **27.0** | 16.7 | 18.3 (3) | 23.0 (7) | 15.6 (14) | Free agent | 1% | 2 / 3 |
| **Jordan Goodwin** | PHX | Mark Williams (03 Feb) | 10 | 21.6 | — | **26.5** | 25.8 | 23.5 (4) | 25.6 (8) | 25.3 (11) | Free agent | 2% | 3 / 2 |
| **Malik Monk** | SAC | Maxime Raynaud (02 Dec), Zach LaVine (02 Dec), Ben Simmons (01 Oct) | 3 | 23.0 | +9.8 | **26.0** | 15.8 | 24.7 (3) | 18.7 (7) | 18.8 (14) | Free agent | 10% | 2 / 2 |
| **Julian Strawther** | DEN | Jamal Murray (02 Dec), Aaron Gordon (02 Dec), DeMar DeRozan (02 Dec), Christian Braun (02 Dec), Spencer Jones (02 Dec) | 1 | 28.0 | +12.0 | **25.0** † | 16.7 | 16.7 (3) | 16.7 (3) | 16.7 (3) | Free agent | 0% | 2 / 2 |
| **Bones Hyland** | MIN | LaMelo Ball (02 Dec), Donte DiVincenzo (03 Jan), Anthony Edwards (21 Dec) | 2 | 26.0 | +8.8 | **25.0** † | 21.1 | 27.8 (4) | 20.8 (8) | 23.1 (15) | Free agent | 5% | 3 / 2 |
| **Bennett Stirtz** | OKC | Jaylin Williams (02 Dec), Aday Mara (02 Dec), Nikola Topic (13 Dec), Jalen Williams (02 Mar), Cason Wallace (02 Mar), Chet Holmgren (02 Jan) | 5 | 23.8 | +4.6 | **24.8** | 17.7 | 21.2 (4) | 22.9 (8) | 21.8 (16) | Free agent | 1% | 2 / 2 |
| **Tristan da Silva** | ORL | Kevin Porter Jr. (02 Dec), Paolo Banchero (06 Dec), Jonathan Isaac (06 Dec), Noah Penda (06 Dec) | 8 | 28.6 | +7.2 | **24.6** | 25.3 | 28.0 (3) | 25.3 (7) | 25.6 (12) | Free agent | 10% | 2 / 2 |
| **Luguentz Dort** | ATL | Jock Landale (04 Dec), Asa Newell (17 Mar), CJ McCollum (19 Dec), Mouhamed Gueye (12 Dec) | 5 | 28.4 | +6.8 | **24.0** | 20.3 | 23.0 (2) | 20.3 (6) | 22.2 (13) | Free agent | 3% | 3 / 1 |
| **Mikel Brown Jr.** | BKN | Moritz Wagner (07 Dec), Nolan Traore (27 Jan) | 3 | 27.3 | +3.8 | **23.3** | 19.1 | 21.8 (5) | 18.6 (8) | 19.7 (12) | Free agent | 7% | 1 / 3 |
| **Christian Anderson** | CHA | Dennis Schroder (12 Dec), Kon Knueppel (12 Dec) | 10 | 20.5 | — | **22.6** | 15.3 | 33.8 (4) | 27.6 (7) | 20.5 (12) | Free agent | 2% | 1 / 3 |
| **Leaky Black** | SAC | Maxime Raynaud (02 Dec), Zach LaVine (02 Dec), Ben Simmons (01 Oct) | 4 | 19.2 | +5.4 | **22.0** | 16.8 | 13.0 (4) | 16.2 (8) | 18.3 (14) | Free agent | 0% | 2 / 2 |
| **DeAndre Jordan** | NO | Yves Missi (02 Dec), Trey Murphy III (02 Dec), Herbert Jones (02 Dec), Julian Reese (01 Dec), Dejounte Murray (07 Dec) | 1 | 26.0 | +12.5 | **21.0** † | 17.2 | 21.0 (1) | 17.0 (2) | 16.0 (4) | Free agent | 0% | 1 / 3 |
| **Josh Green** | UTAH | Svi Mykhailiuk (03 Dec), Lauri Markkanen (04 Jan), Jaren Jackson Jr. (14 Dec) | 1 | 29.0 | +7.8 | **21.0** † | 10.7 | 11.7 (3) | 15.0 (8) | 10.8 (16) | Free agent | 0% | 3 / 2 |
| **Goga Bitadze** | ORL | Kevin Porter Jr. (02 Dec), Paolo Banchero (06 Dec), Jonathan Isaac (06 Dec), Noah Penda (06 Dec) | 10 | 19.4 | +6.1 | **20.8** | 16.3 | 24.3 (3) | 20.6 (7) | 17.8 (13) | Free agent | 0% | 2 / 2 |
| **Chaz Lanier** | DET | Paul Reed (02 Dec), Kevin Huerter (02 Dec), Jalen Duren (02 Dec), Cade Cunningham (02 Dec), Taurean Prince (26 Dec) | 1 | 20.0 | +6.6 | **20.0** † | 7.1 | 11.0 (3) | 8.7 (6) | 7.2 (8) | Free agent | 0% | 2 / 1 |
| **Anfernee Simons** | PHI | Dean Wade (02 Dec), Dominick Barlow (01 Dec), Jaylen Brown (02 Dec) | 2 | 28.0 | +7.2 | **20.0** † | 17.8 | 15.0 (4) | 17.9 (8) | 17.3 (15) | Free agent | 12% | 3 / 1 |
| **Rayan Rupert** | PHI | Dean Wade (02 Dec), Dominick Barlow (01 Dec), Jaylen Brown (02 Dec) | 1 | 27.0 | +24.0 | **20.0** † | 8.0 | 20.0 (1) | 10.0 (2) | 8.0 (4) | Free agent | 0% | 3 / 1 |

## Injured and available, back soon

Free agents and waiver players ESPN expects back within 14 days, worth 25+ FP/g on their current, projected or last-season average.

- **Our IR slot:** taken by Kawhi Leonard. A stash costs a bench spot until it frees up.

| Player | NBA | Injury | ESPN est. | Days | Current FP/g | L7 | L15 | L30 | Projected | 2026 | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Kevin Porter Jr.** | ORL | Not Injury Related | 02 Dec | 1 | — | — | — | — | 33.1 | 44.1 | Free agent | 38% | 2 / 2 |
| **Zach Edey** | MEM | Left Ankle Soreness | 02 Dec | 1 | 24.2 | 22.0 (3) | 26.5 (6) | 23.3 (12) | 33.2 | 39.5 | Free agent | 38% | 3 / 1 |
| **Dejounte Murray** | NO | Ankle | 07 Dec | 6 | 30.6 | — | — | 20.8 (5) | 39.0 | 36.5 | Free agent | 70% | 1 / 3 |
| **Jaren Jackson Jr.** | UTAH | Right Knee | 14 Dec | 13 | 27.0 | — | — | — | 38.1 | 35.9 | Free agent | 54% | 3 / 2 |
| **Norman Powell** | CHI | Right Hamstring Strain | 03 Dec | 2 | 30.1 | — | 30.3 (3) | 29.7 (7) → 34.0 (6) | 36.0 | 33.0 | Free agent | 74% | 2 / 3 |
| **Kon Knueppel** | CHA | Left Hamstring Strain | 12 Dec | 11 | -2.0 | — | — | -2.0 (1) | 35.2 | 34.1 | Free agent | 76% | 1 / 3 |
| **Caleb Wilson** | CHI | Right Hand | 13 Dec | 12 | 34.9 | — | — | 27.2 (4) | 34.9 | — | Free agent | 77% | 2 / 3 |
| **Julian Reese** | NO | Right Knee | 01 Dec | 0 | 4.3 | — | 0.0 (1) | 4.3 (6) | — | 33.8 | Free agent | 0% | 1 / 3 |
| **DeMar DeRozan** | DEN | Back Spasms | 02 Dec | 1 | 15.3 | 15.0 (3) | 12.4 (7) | 13.3 (12) | 29.8 | 32.7 | Free agent | 49% | 2 / 2 |
| **Zach LaVine** | SAC | Right Knee Soreness | 02 Dec | 1 | 32.6 | 32.0 (1) | 32.2 (4) | 29.4 (11) | 32.0 | 28.3 | Waivers | 78% | 2 / 2 |
| **Jaime Jaquez Jr.** | MIL | Right Ankle | 02 Dec | 1 | 26.8 | 30.7 (3) | 21.6 (7) | 25.3 (15) | 28.2 | 31.3 | Free agent | 54% | 2 / 2 |
| **Aaron Gordon** | DEN | Rest | 02 Dec | 1 | 23.9 | 19.0 (3) | 25.0 (7) | 22.4 (13) | 28.9 | 31.0 | Free agent | 40% | 2 / 2 |
| **Scotty Pippen Jr.** | MEM | Back Soreness | 12 Dec | 11 | 14.2 | — | — | — | 30.6 | 27.1 | Free agent | 7% | 3 / 1 |
| **Tobias Harris** | SA | Left Calf Strain | 04 Dec | 3 | — | — | — | — | 30.1 | 28.0 | Free agent | 39% | 2 / 1 |
| **Aday Mara** | OKC | Right Lower Leg Bruise | 02 Dec | 1 | 29.5 | — | 47.7 (3) | 35.5 (11) | — | — | Free agent | 25% | 2 / 2 |
| **Dominick Barlow** | PHI | Back | 01 Dec | 0 | 29.2 | 31.0 (3) | 29.2 (4) | 29.2 (4) | — | 22.0 | Free agent | 2% | 3 / 1 |
| **Jerami Grant** | MEM | Left Calf | 12 Dec | 11 | 20.3 | — | 14.3 (3) → 20.5 (2) | 21.4 (10) → 23.6 (9) | 27.0 | 28.8 | Free agent | 7% | 3 / 1 |
| **Maxime Raynaud** | SAC | Right Knee Dislocated | 02 Dec | 1 | — | — | — | — | — | 28.1 | Free agent | 2% | 2 / 2 |
| **Dereck Lively II** | DAL | Right Foot Surgery | 02 Dec | 1 | — | — | — | — | 27.4 | 21.3 | Free agent | 4% | 2 / 0 |
| **Robert Williams III** | POR | Illness | 01 Dec | 0 | 24.0 | 24.0 (3) | 22.0 (6) | 22.4 (13) | 26.9 | 26.6 | Free agent | 3% | 3 / 1 |
| **Yves Missi** | NO | Left Knee Soreness | 02 Dec | 1 | 25.8 | 17.7 (3) | 21.4 (7) | 21.9 (8) | 24.7 | 22.5 | Free agent | 13% | 1 / 3 |
| **Jock Landale** | ATL | Right Toe Sprain | 04 Dec | 3 | 16.8 | — | — | 12.0 (3) → 18.0 (2) | — | 25.8 | Free agent | 0% | 3 / 1 |
| **Bradley Beal** | LAC | Right Knee Inflammation | 06 Dec | 5 | — | — | — | — | 25.6 | 10.5 | Free agent | 1% | 3 / 2 |
| **T.J. McConnell** | IND | Left Hamstring | 01 Dec | 0 | 20.0 | 20.0 (1) | 22.5 (4) | 20.0 (8) | 24.4 | 25.5 | Free agent | 7% | 2 / 3 |
| **Isaiah Stewart** | MEM | Right Hip | 01 Dec | 0 | 21.7 | 23.7 (3) | 22.0 (5) | 22.5 (11) | 25.3 | 25.1 | Free agent | 3% | 3 / 1 |
| **De'Anthony Melton** | GS | Right Ankle Soreness | 01 Dec | 0 | 25.0 | 39.7 (3) | 25.7 (7) | 24.8 (14) | 24.0 | 24.7 | Free agent | 9% | 1 / 3 |

## Yet to play this season

Injured players with no game yet this season, worth 25+ FP/g on ESPN's projection or last season, by expected return. None has played this season, so none has an L7, L15 or L30. Their value is last season and the projection. Our five-lowest floor is 33.5.

| Player | NBA | Injury | ESPN est. | Days | Projected FP/g (min) | 2026 FP/g (GP) | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---|---:|---|
| **Dereck Lively II** | DAL | Right Foot Surgery | 02 Dec | 1 | 27.4 (23.6) | 21.3 (7) | Free agent | 4% | 2 / 0 |
| **Kevin Porter Jr.** | ORL | Not Injury Related | 02 Dec | 1 | 33.1 (26.8) | 44.1 (38) | Free agent | 38% | 2 / 2 |
| **Maxime Raynaud** | SAC | Right Knee Dislocated | 02 Dec | 1 | — (—) | 28.1 (74) | Free agent | 2% | 2 / 2 |
| **Tobias Harris** | SA | Left Calf Strain | 04 Dec | 3 | 30.1 (30.5) | 28.0 (63) | Free agent | 39% | 2 / 1 |
| **Bradley Beal** | LAC | Right Knee Inflammation | 06 Dec | 5 | 25.6 (25.3) | 10.5 (6) | Free agent | 1% | 3 / 2 |
| **Jimmy Butler III** | GS | Right Knee Surgery | 02 Jan | 32 | 38.8 (32.4) | 41.6 (38) | Free agent | 27% | 1 / 3 |
| **Kristaps Porzingis** | GS | Illness | 02 Jan | 32 | 36.9 (27.7) | 32.3 (32) | Free agent | 30% | 1 / 3 |
| **Donte DiVincenzo** | MIN | Right Achilles Surgery | 03 Jan | 33 | 23.0 (24.1) | 29.4 (82) | Free agent | 2% | 3 / 2 |
| **Mark Williams** | PHX | Left Shoulder Surgery | 03 Feb | 64 | 31.0 (24.9) | 31.9 (60) | Free agent | 5% | 3 / 2 |
| **Shaedon Sharpe** | POR | Right Knee Surgery | 02 Mar | 91 | 24.8 (25.4) | 31.2 (50) | Free agent | 6% | 3 / 1 |

## Our injured players

- **Paul George** (BOS): Day-To-Day, Rest; ESPN est. back 02 Dec.
- **Jamal Murray** (DEN): Day-To-Day, Knee; ESPN est. back 02 Dec.
- **Jalen Duren** (DET): Out, Right Hamstring Strain; ESPN est. back 02 Dec.
- **Cade Cunningham** (DET): Out, Knee; ESPN est. back 02 Dec.
- **Trey Murphy III** (NO): Day-To-Day, Knee; ESPN est. back 02 Dec.
- **Kawhi Leonard** (TOR): Out, Left Knee Inflammation; ESPN est. back 07 Dec.

## Who takes the minutes, team by team

**†** marks FP/g without the absentees that rests on 1 or 2 games (small sample).

### GS

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Brandin Podziemski | Left Knee Bruise | 01 Dec | 32.6 | 32.1 | Matt Wright's Foxies |
| Jimmy Butler III | Right Knee Surgery | 02 Jan | 32.4 | 41.6 | Free agent |
| Stephen Curry | Right Abdomen | 07 Dec | 32.0 | 44.4 | Lauri Birds |
| Kristaps Porzingis | Illness | 02 Jan | 27.7 | 32.3 | Free agent |
| Moses Moody | Left Knee Surgery | 07 Dec | 25.7 | 24.8 | Free agent |
| Gui Santos | Left Knee Soreness | 01 Dec | 23.9 | 16.5 | Free agent |
| De'Anthony Melton | Right Ankle Soreness | 01 Dec | 23.1 | 25.0 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection. Split on Jimmy Butler III alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Yaxel Lendeborg | SF/PF | 10 | 31.6 | +3.0 | 10 | **34.6** | 33.7 | 39.7 (3) | 36.6 (7) | 38.3 (14) | **us** | 96% |
| Charles Bassey | C | 10 | 20.8 | +9.5 | 6 | **28.2** | 14.5 | 27.7 (3) | 29.7 (7) | 27.6 (14) | Free agent | 5% |
| Will Richard | SG/SF | 9 | 21.2 | — | 1 | **16.7** | — | 8.7 (3) | 17.4 (7) | 15.5 (13) | Free agent | 0% |
| LJ Cryer | PG | 8 | 16.2 | — | 2 | **14.6** | — | 1.0 (1) | 8.2 (5) | 10.5 (11) | Free agent | 0% |
| Gary Payton II | SG | 8 | 15.0 | — | 0 | **13.5** | — | 15.7 (3) | 15.3 (7) | 12.7 (12) | Free agent | 0% |

### MEM

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Cameron Boozer | Right Ankle Sprain | 21 Dec | 31.7 | 38.9 | Free agent |
| Jerami Grant | Left Calf | 12 Dec | 29.8 | 20.3 | Free agent |
| Zach Edey | Left Ankle Soreness | 02 Dec | 26.4 | 24.2 | Free agent |
| Scotty Pippen Jr. | Back Soreness | 12 Dec | 25.1 | 14.2 | Free agent |
| Isaiah Stewart | Right Hip | 01 Dec | 24.7 | 21.7 | Free agent |
| GG Jackson | Left Foot Surgery | 18 Jan | 23.0 | 12.4 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them. Split on Cameron Boozer alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Kris Murray | PF | 5 | 27.6 | +20.4 | 4 | **28.0** | 7.6 | 31.5 (4) | 19.0 (8) | 14.9 (15) | Free agent | 2% |
| Jahmai Mashack | SG | 3 | 15.0 | +4.2 | 1 | **12.3** | 5.5 | 13.0 (2) | 9.8 (6) | 6.9 (10) | Free agent | 0% |
| Lawson Lovering | C | 2 | 16.5 | — | 1 | **8.0** † | — | 8.0 (2) | 8.0 (2) | 5.2 (4) | Free agent | 0% |

### POR

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Deni Avdija | Right Quadriceps Bruise | 01 Dec | 33.7 | 43.3 | Snow Time Lakers |
| Damian Lillard | Right Calf Soreness | 03 Dec | 31.4 | 31.4 | Matt Wright's Foxies |
| Shaedon Sharpe | Right Knee Surgery | 02 Mar | 29.4 | 31.2 | Free agent |
| Vit Krejci | Left Ankle | 12 Jan | 25.7 | 7.0 | Free agent |
| Robert Williams III | Illness | 01 Dec | 20.0 | 24.0 | Free agent |
| Chris Youngblood | Right Heel Bruise | 01 Dec | 13.5 | 10.5 | Free agent |

Last 10 games: 2 game(s) without them, 8 with them. Split on Deni Avdija alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Sidy Cissoko | SG | 2 | 31.5 | +3.2 | 2 | **31.0** † | 21.2 | 27.5 (4) | 25.1 (8) | 21.2 (16) | Free agent | 2% |
| Jayson Kent | PF | 2 | 22.0 | +12.0 | 2 | **13.0** † | 6.0 | 6.3 (3) | 8.0 (7) | 8.2 (9) | Free agent | 0% |
| Branden Carlson | C | 2 | 12.0 | +4.0 | 0 | **3.5** † | 4.1 | -1.3 (3) | 3.3 (7) | 5.0 (13) | Free agent | 0% |
| Yang Hansen (out, ESPN est. back 03 Dec) | C | 1 | 12.0 | +7.0 | 0 | **0.0** † | 6.3 | 5.0 (2) | 4.8 (4) | 6.9 (9) | Free agent | 0% |

### DEN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jamal Murray | Knee | 02 Dec | 36.7 | 48.3 | **us** |
| Christian Braun | Illness | 02 Dec | 33.3 | 33.9 | Team Nic Kerr |
| DeMar DeRozan | Back Spasms | 02 Dec | 31.3 | 15.3 | Free agent |
| Aaron Gordon | Rest | 02 Dec | 29.3 | 23.9 | Free agent |
| Spencer Jones | Left Thumb Sprain | 02 Dec | 22.2 | 9.3 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Trevon Brazile | SF/PF | 1 | 28.0 | +15.4 | 1 | **34.0** † | 10.1 | 12.0 (4) | 12.8 (8) | 13.4 (14) | Free agent | 2% |
| Cameron Johnson | SF/PF | 1 | 36.0 | +6.2 | 1 | **32.0** † | 27.2 | 27.2 (4) | 26.4 (8) | 26.0 (14) | Free agent | 15% |
| Julian Strawther | SF | 1 | 28.0 | +12.0 | 1 | **25.0** † | 12.5 | 16.7 (3) | 16.7 (3) | 16.7 (3) | Free agent | 0% |
| Ryan Nembhard | PG/SG | 1 | 35.0 | +24.5 | 1 | **16.0** † | 7.0 | 10.0 (3) | 10.0 (3) | 6.8 (4) | Free agent | 0% |
| Marvin Bagley III | PF/C | 1 | 27.0 | +16.1 | 0 | **13.0** † | 14.7 | 14.0 (4) | 14.2 (8) | 14.5 (14) | Free agent | 1% |

### NO

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Trey Murphy III | Knee | 02 Dec | 35.5 | 34.5 | **us** |
| Dejounte Murray | Ankle | 07 Dec | 32.4 | 30.6 | Free agent |
| Julian Reese | Right Knee | 01 Dec | 30.9 | 4.3 | Free agent |
| Herbert Jones | Right Knee Tendinitis | 02 Dec | 28.4 | 15.8 | Free agent |
| Yves Missi | Left Knee Soreness | 02 Dec | 25.1 | 25.8 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Zion Williamson | PF/C | 1 | 38.0 | +5.3 | 1 | **70.0** † | 40.1 | 49.0 (3) | 43.8 (6) | 42.2 (14) | Melbourne poopoo | 97% |
| Bryce McGowens | SG | 1 | 34.0 | +25.5 | 1 | **31.0** † | 11.0 | 17.7 (3) | 17.7 (3) | 13.4 (8) | Free agent | 0% |
| Jeremiah Fears | PG/SG | 1 | 37.0 | +3.2 | 1 | **23.0** † | 36.4 | 29.2 (4) | 34.5 (8) | 34.3 (17) | Cream Abdul-Yammar | 75% |
| DeAndre Jordan | C | 1 | 26.0 | +12.5 | 1 | **21.0** † | 16.0 | 21.0 (1) | 17.0 (2) | 16.0 (4) | Free agent | 0% |

### OKC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jalen Williams | Left Leg Fracture | 02 Mar | 32.8 | 26.3 | Free agent |
| Chet Holmgren | Right Knee | 02 Jan | 30.0 | 40.0 | Free agent |
| Cason Wallace | Left Shoulder Surgery | 02 Mar | 26.6 | 18.7 | Free agent |
| Aday Mara | Right Lower Leg Bruise | 02 Dec | 22.4 | 29.5 | Free agent |
| Jaylin Williams | Back Spasms | 02 Dec | 19.7 | 8.1 | Free agent |
| Nikola Topic | Left Hip Strain | 13 Dec | 16.1 | 5.7 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Alex Caruso | PG/SG | 3 | 25.0 | +4.2 | 0 | **38.0** | 22.8 | 38.0 (3) | 30.6 (5) | 23.6 (11) | Free agent | 17% |
| Bennett Stirtz | PG | 5 | 23.8 | +4.6 | 3 | **24.8** | 17.2 | 21.2 (4) | 22.9 (8) | 21.8 (16) | Free agent | 1% |
| Micah Peavy | SF | 5 | 23.8 | +12.5 | 5 | **15.6** | 7.3 | 12.8 (4) | 13.9 (7) | 12.4 (14) | Free agent | 0% |

### DET

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Cade Cunningham | Knee | 02 Dec | 34.9 | 48.8 | **us** |
| Jalen Duren | Right Hamstring Strain | 02 Dec | 31.0 | 33.5 | **us** |
| Kevin Huerter | Left Calf Bruise | 02 Dec | 27.1 | 22.5 | Free agent |
| Paul Reed | Right Wrist Sprain | 02 Dec | 25.9 | 32.5 | Lauri Birds |
| Taurean Prince | Right Knee Surgery | 26 Dec | 23.6 | 5.3 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Isaiah Joe | SG | 1 | 31.0 | +6.0 | 1 | **72.0** † | 29.7 | 45.5 (4) | 35.7 (7) | 35.7 (7) | Free agent | 19% |
| John Collins | PF/C | 1 | 30.0 | +5.4 | 1 | **47.0** † | 21.0 | 26.8 (4) | 27.0 (8) | 25.6 (14) | Free agent | 57% |
| Tolu Smith | PF | 1 | 18.0 | +14.3 | 0 | **31.0** † | 4.0 | 17.0 (2) | 12.3 (3) | 9.7 (6) | Free agent | 0% |
| Elijah Harkless | SG | 1 | 16.0 | +3.8 | 0 | **22.0** † | 14.3 | 21.8 (4) | 18.2 (6) | 15.4 (7) | Free agent | 0% |
| Chaz Lanier | SG | 1 | 20.0 | +6.6 | 0 | **20.0** † | 6.4 | 11.0 (3) | 8.7 (6) | 7.2 (8) | Free agent | 0% |

### CHI

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Josh Giddey | Right Ankle Soreness | 01 Dec | 35.5 | 34.6 | Cream Abdul-Yammar |
| Norman Powell | Right Hamstring Strain | 03 Dec | 33.8 | 30.1 | Free agent |
| Caleb Wilson | Right Hand | 13 Dec | 32.1 | 34.9 | Free agent |
| Leonard Miller | Right Hamstring Soreness | 01 Dec | 15.7 | 13.7 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Buddy Hield | SG/SF | 1 | 32.0 | +7.0 | 1 | **53.0** † | 29.8 | 36.3 (3) | 33.0 (7) | 29.4 (11) | Free agent | 10% |
| Tre Jones | PG | 1 | 36.0 | +14.9 | 1 | **45.0** † | 26.7 | 37.3 (3) | 32.4 (7) | 26.2 (13) | Free agent | 12% |
| Matas Buzelis | SF/PF | 1 | 35.0 | +4.4 | 1 | **27.0** † | 30.3 | 28.0 (3) | 32.1 (7) | 28.2 (13) | Free agent | 68% |
| Patrick Williams | PF | 1 | 24.0 | +4.3 | 0 | **19.0** † | 17.1 | 17.7 (3) | 10.6 (7) | 16.6 (12) | Free agent | 0% |
| Dailyn Swain | SF | 1 | 12.0 | +8.0 | 0 | **10.0** † | 0.5 | 10.0 (1) | 3.7 (3) | 4.5 (4) | Free agent | 0% |

### MIN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Anthony Edwards | Right Knee Surgery | 21 Dec | 35.8 | 52.5 | Melbourne poopoo |
| LaMelo Ball | Left Ankle | 02 Dec | 32.9 | 34.4 | Cream Abdul-Yammar |
| Donte DiVincenzo | Right Achilles Surgery | 03 Jan | 30.5 | 29.4 | Free agent |

Last 10 games: 2 game(s) without them, 8 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Ayo Dosunmu | PG/SG | 2 | 37.5 | +5.0 | 2 | **67.0** † | 30.8 | 50.2 (4) | 38.5 (8) | 40.7 (15) | Cream Abdul-Yammar | 86% |
| Terrence Shannon Jr. | SG | 2 | 30.0 | +5.9 | 2 | **31.0** † | 23.4 | 24.2 (4) | 27.2 (8) | 21.9 (12) | Free agent | 8% |
| Jonathan Kuminga | SF/PF | 2 | 36.0 | +4.9 | 2 | **28.0** † | 25.9 | 24.5 (4) | 26.4 (7) | 26.9 (14) | Dr White Slong | 61% |
| Bones Hyland | PG | 2 | 26.0 | +8.8 | 0 | **25.0** † | 23.6 | 27.8 (4) | 20.8 (8) | 23.1 (15) | Free agent | 5% |
| 4592979 |  | 2 | 12.0 | +9.0 | 0 | **8.5** † | 4.5 | — | — | — | — | 0% |

### SA

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Victor Wembanyama | Back | 02 Dec | 32.5 | 73.5 | Cream Abdul-Yammar |
| Dylan Harper | Left Hip | 02 Dec | 30.9 | 36.0 | Melbourne poopoo |
| Tobias Harris | Left Calf Strain | 04 Dec | 30.5 | 28.0 | Free agent |

Last 10 games: 2 game(s) without them, 8 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Stephon Castle | PG/SG | 2 | 36.5 | +4.8 | 2 | **62.0** † | 45.9 | 52.4 (5) | 47.6 (9) | 39.5 (17) | Melbourne poopoo | 98% |
| Devin Vassell | SG/SF | 2 | 35.0 | +4.4 | 2 | **53.0** † | 24.2 | 35.0 (5) | 32.0 (9) | 29.1 (15) | Team Nic Kerr | 43% |
| Julian Champagnie | SF/PF | 2 | 32.5 | +3.9 | 2 | **43.0** † | 22.9 | 32.2 (5) | 27.3 (9) | 24.3 (17) | Free agent | 43% |
| Luke Kornet | C | 2 | 26.0 | +12.9 | 2 | **31.5** † | 12.9 | 20.2 (5) | 15.1 (9) | 16.4 (17) | Free agent | 2% |
| De'Aaron Fox | PG/SG | 1 | 34.0 | +6.5 | 1 | **26.0** † | 12.2 | 13.7 (3) | 14.7 (6) | 23.1 (14) | Matt Wright's Foxies | 90% |

### ORL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Paolo Banchero | Right Ankle Sprain | 06 Dec | 35.2 | 47.0 | Dr White Slong |
| Kevin Porter Jr. | Not Injury Related | 02 Dec | 33.2 | 44.1 | Free agent |
| Noah Penda | Right Hamstring Strain | 06 Dec | 12.9 | 12.1 | Free agent |
| Jonathan Isaac | Left Knee | 06 Dec | 11.3 | 9.4 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Wendell Carter Jr. | C | 10 | 31.5 | +6.1 | 10 | **30.9** | 23.0 | 37.3 (3) | 31.4 (7) | 32.1 (14) | Team Nic Kerr | 56% |
| Anthony Black | PG/SG | 9 | 33.1 | +4.2 | 8 | **30.9** | 28.2 | 10.0 (2) | 27.3 (6) | 33.4 (12) | Waivers | 61% |
| Tristan da Silva | SF/PF | 8 | 28.6 | +7.2 | 1 | **24.6** | 17.2 | 28.0 (3) | 25.3 (7) | 25.6 (12) | Free agent | 10% |
| Goga Bitadze | C | 10 | 19.4 | +6.1 | 2 | **20.8** | 16.8 | 24.3 (3) | 20.6 (7) | 17.8 (13) | Free agent | 0% |

### IND

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Tyrese Haliburton | Left Hamstring Strain | 01 Dec | 33.1 | 53.2 | Lauri Birds |
| Ben Sheppard | Left Knee | 02 Jan | 21.4 | 5.0 | Free agent |
| Johnny Furphy | Right Knee Surgery | 13 Dec | 18.3 | 14.2 | Free agent |
| T.J. McConnell | Left Hamstring | 01 Dec | 17.8 | 20.0 | Free agent |

Last 10 games: 3 game(s) without them, 7 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Jalen Slawson | SF | 3 | 18.3 | +5.8 | 0 | **34.3** | 15.3 | 27.0 (3) | 25.6 (7) | 20.3 (13) | Free agent | 0% |
| Braden Smith | PG | 3 | 21.0 | +8.0 | 1 | **9.7** | 18.3 | 6.5 (2) | 16.0 (5) | 17.6 (10) | Free agent | 0% |

### UTAH

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Lauri Markkanen | Right Hand Fracture | 04 Jan | 34.4 | 32.5 | Free agent |
| Jaren Jackson Jr. | Right Knee | 14 Dec | 31.4 | 27.0 | Free agent |
| Svi Mykhailiuk | Left Calf Strain | 03 Dec | 23.1 | 13.8 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Keyonte George | PG/SG | 1 | 39.0 | +4.3 | 1 | **62.0** † | 35.1 | 40.7 (3) | 38.8 (8) | 35.9 (15) | Cream Abdul-Yammar | 90% |
| Jusuf Nurkic | C | 1 | 21.0 | +3.0 | 1 | **60.0** † | 36.0 | 48.0 (2) | 48.0 (2) | 48.0 (2) | **us** | 39% |
| Ace Bailey | SF/PF | 1 | 34.0 | +5.1 | 1 | **32.0** † | 28.7 | 28.7 (3) | 26.2 (8) | 27.2 (16) | Dr White Slong | 65% |
| Josh Green | SG | 1 | 29.0 | +7.8 | 1 | **21.0** † | 11.7 | 11.7 (3) | 15.0 (8) | 10.8 (16) | Free agent | 0% |
| Josh Okogie | SF | 1 | 20.0 | +3.0 | 0 | **19.0** † | 11.1 | 6.3 (3) | 11.5 (8) | 11.8 (16) | Free agent | 0% |

### TOR

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| RJ Barrett | Right Hamstring Strain | 13 Dec | 34.1 | 36.4 | Dr White Slong |
| Kawhi Leonard | Left Knee Inflammation | 07 Dec | 32.8 | 40.0 | **us** |
| Allen Graves | Left Hip | 01 Dec | 18.1 | 16.7 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them. Split on RJ Barrett alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Jakob Poeltl | C | 5 | 30.2 | +5.6 | 5 | **38.6** | 26.6 | 39.3 (3) | 33.1 (7) | 33.7 (12) | Snow Time Lakers | 41% |
| Allen Graves (day to day, ESPN est. back 01 Dec) | SF | 5 | 30.2 | +15.6 | 4 | **27.0** | 12.6 | 18.3 (3) | 23.0 (7) | 15.6 (14) | Free agent | 1% |
| Jamison Battle | SF | 5 | 22.0 | +3.2 | 1 | **19.8** | 14.8 | 15.7 (3) | 14.1 (7) | 17.0 (14) | Free agent | 0% |

### PHI

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jaylen Brown | Left Hamstring | 02 Dec | 34.4 | 38.5 | Snow Time Lakers |
| Dean Wade | Left Hamstring | 02 Dec | 26.7 | 19.5 | Free agent |
| Dominick Barlow | Back | 01 Dec | 23.7 | 29.2 | Free agent |

Last 10 games: 2 game(s) without them, 8 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Joel Embiid | C | 1 | 36.0 | +5.4 | 1 | **56.0** † | 41.4 | 41.0 (1) | 54.0 (4) | 39.0 (10) | Dr White Slong | 95% |
| Kentavious Caldwell-Pope | SG/SF | 2 | 28.5 | +3.9 | 2 | **33.0** † | 15.8 | 19.0 (4) | 18.5 (8) | 17.1 (15) | Free agent | 2% |
| Anfernee Simons | PG/SG | 2 | 28.0 | +7.2 | 1 | **20.0** † | 20.0 | 15.0 (4) | 17.9 (8) | 17.3 (15) | Free agent | 12% |
| Rayan Rupert | SG | 1 | 27.0 | +24.0 | 0 | **20.0** † | 2.5 | 20.0 (1) | 10.0 (2) | 8.0 (4) | Free agent | 0% |
| Adem Bona | C | 1 | 27.0 | +16.3 | 1 | **19.0** † | 11.3 | 13.2 (4) | 13.2 (4) | 13.9 (7) | Free agent | 0% |

### ATL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| CJ McCollum | Left Calf Strain | 19 Dec | 30.2 | 28.9 | Free agent |
| Jock Landale | Right Toe Sprain | 04 Dec | 22.2 | 16.8 | Free agent |
| Mouhamed Gueye | Left Foot Fracture | 12 Dec | 15.4 | 15.3 | Free agent |
| Asa Newell | Left Toe | 17 Mar | 14.1 | 8.8 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Dyson Daniels | PG/SG | 5 | 35.4 | +3.4 | 5 | **50.0** | 47.8 | 47.0 (2) | 47.2 (6) | 45.5 (13) | Snow Time Lakers | 97% |
| Luguentz Dort | SG/SF | 5 | 28.4 | +6.8 | 0 | **24.0** | 21.6 | 23.0 (2) | 20.3 (6) | 22.2 (13) | Free agent | 3% |
| Kingston Flemings | PG/SG | 3 | 27.3 | +4.1 | 3 | **16.0** | 16.2 | 12.0 (2) | 16.0 (3) | 19.7 (9) | Free agent | 4% |
| Zuby Ejiofor | PF | 5 | 16.2 | +3.9 | 0 | **13.2** | 17.0 | 19.0 (2) | 13.0 (6) | 15.6 (11) | Free agent | 0% |

### SAC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Zach LaVine | Right Knee Soreness | 02 Dec | 32.9 | 32.6 | Waivers |
| Maxime Raynaud | Right Knee Dislocated | 02 Dec | 26.6 | 28.1 | Free agent |
| Ben Simmons | Right Achilles Surgery | 01 Oct | 21.2 | — | Free agent |

Last 10 games: 4 game(s) without them, 6 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Precious Achiuwa | PF/C | 3 | 24.0 | +10.5 | 1 | **30.0** | 12.8 | 27.0 (4) | 20.5 (6) | 21.6 (12) | Free agent | 12% |
| Malik Monk | PG/SG | 3 | 23.0 | +9.8 | 1 | **26.0** | 11.7 | 24.7 (3) | 18.7 (7) | 18.8 (14) | Free agent | 10% |
| Leaky Black | SF | 4 | 19.2 | +5.4 | 0 | **22.0** | 8.8 | 13.0 (4) | 16.2 (8) | 18.3 (14) | Free agent | 0% |
| Dylan Cardwell | C | 4 | 18.5 | +5.0 | 1 | **19.2** | 11.5 | 15.8 (4) | 13.8 (8) | 16.3 (13) | Free agent | 0% |
| Emanuel Sharp | SG | 4 | 21.5 | +8.3 | 2 | **17.0** | 7.0 | 13.5 (4) | 11.8 (8) | 12.0 (15) | Free agent | 0% |

### MIL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jaime Jaquez Jr. | Right Ankle | 02 Dec | 28.3 | 26.8 | Free agent |
| Myles Turner | Right Knee Sprain | 12 Jan | 27.4 | 28.2 | Free agent |
| Kasparas Jakucionis | Left Ankle | 02 Dec | 22.6 | 17.9 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Kel'el Ware | C | 1 | 29.0 | +6.4 | 1 | **69.0** † | 33.9 | 47.2 (5) | 38.2 (9) | 29.5 (17) | **us** | 60% |
| Ryan Rollins | PG/SG | 1 | 34.0 | +7.3 | 1 | **49.0** † | 26.6 | 31.8 (5) | 30.9 (7) | 26.7 (15) | Free agent | 50% |
| Ousmane Dieng | SF | 1 | 31.0 | +14.5 | 0 | **43.0** † | 28.0 | 50.0 (2) | 50.0 (2) | 19.0 (8) | Free agent | 4% |
| AJ Green | SG | 1 | 23.0 | +13.8 | 0 | **31.0** † | 4.2 | 6.6 (5) | 7.8 (8) | 8.9 (16) | Free agent | 1% |
| Caris LeVert | SG/SF | 1 | 16.0 | +7.7 | 0 | **12.0** † | 7.5 | 5.5 (4) | 8.1 (7) | 8.1 (7) | Free agent | 0% |

### NY

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Josh Hart | Left Calf | 01 Dec | 31.5 | 27.4 | Dr White Slong |
| Andre Drummond | Concussion | 02 Dec | 19.6 | 17.1 | Free agent |
| Jordan Clarkson | Right Foot | 01 Dec | 19.0 | 9.3 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them. Split on Josh Hart alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| James Wiseman | C | 1 | 15.0 | +3.0 | 0 | **24.0** † | 14.8 | 18.0 (3) | 16.6 (5) | 17.4 (7) | Free agent | 0% |
| Pacome Dadiet | SF | 1 | 19.0 | +6.2 | 0 | **14.0** † | 10.6 | 16.0 (3) | 13.4 (5) | 10.5 (8) | Free agent | 0% |

### CHA

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Kon Knueppel | Left Hamstring Strain | 12 Dec | 34.2 | -2.0 | Free agent |
| Dennis Schroder | Left Hamstring Strain | 12 Dec | 30.0 | 19.1 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Moussa Diabate | PF/C | 7 | 32.7 | +8.1 | 7 | **40.1** | 24.0 | 43.0 (3) | 42.5 (6) | 37.6 (10) | Team Nic Kerr | 54% |
| Christian Anderson | PG | 10 | 20.5 | — | 0 | **22.6** | — | 33.8 (4) | 27.6 (7) | 20.5 (12) | Free agent | 2% |
| Sion James | SF | 10 | 27.7 | — | 7 | **15.2** | — | 11.5 (4) | 12.6 (7) | 15.6 (13) | Free agent | 0% |
| Tidjane Salaun | PF | 9 | 12.9 | — | 0 | **10.6** | — | 13.0 (3) | 8.3 (6) | 11.2 (12) | Free agent | 0% |

### MIA

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Giannis Antetokounmpo | Left Lower Leg | 01 Dec | 33.6 | 60.8 | Dr White Slong |
| Pelle Larsson | Left Hip Inflammation | 01 Dec | 28.6 | 24.7 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them. Split on Giannis Antetokounmpo alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Bam Adebayo | PF/C | 1 | 37.0 | +3.6 | 1 | **97.0** † | 42.2 | 40.7 (3) | 44.7 (6) | 48.6 (13) | Lauri Birds | 100% |
| Pelle Larsson (day to day, ESPN est. back 01 Dec) | SG/SF | 1 | 30.0 | +4.0 | 1 | **47.0** † | 21.3 | 21.3 (3) | 23.8 (5) | 22.8 (10) | Free agent | 7% |
| Nikola Jovic | PF | 1 | 19.0 | +6.5 | 0 | **36.0** † | 12.5 | — | 24.0 (2) | 13.0 (5) | Free agent | 1% |
| Ryan Conwell | SG | 1 | 29.0 | +5.0 | 0 | **18.0** † | 18.9 | 16.0 (3) | 19.7 (6) | 18.2 (13) | Free agent | 0% |
| Bobby Portis | PF/C | 1 | 21.0 | +3.4 | 1 | **17.0** † | 15.1 | 16.3 (3) | 17.7 (6) | 14.6 (13) | Free agent | 10% |

### LAC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Bradley Beal | Right Knee Inflammation | 06 Dec | 25.3 | 10.5 | Free agent |
| Jordan Miller | Left Shoulder Surgery | 02 Mar | 22.0 | 20.4 | Free agent |
| Yanic Konan Niederhauser | Right Toe Soreness | 01 Dec | 12.6 | 9.8 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Isaiah Jackson | PF/C | 5 | 16.8 | +7.2 | 0 | **23.2** | 17.4 | 19.2 (4) | 21.6 (8) | 20.3 (13) | Free agent | 3% |
| Keaton Wagler | PG/SG | 5 | 21.2 | +3.6 | 0 | **17.8** | 9.8 | 6.5 (4) | 12.8 (8) | 15.6 (14) | Free agent | 8% |
| Gradey Dick | SG/SF | 4 | 18.5 | +7.2 | 0 | **15.0** | 9.3 | 5.0 (1) | 9.0 (5) | 14.4 (11) | Free agent | 1% |
| Kobe Sanders | SG | 5 | 17.0 | +6.4 | 0 | **13.0** | 5.6 | 2.5 (4) | 7.5 (8) | 12.4 (14) | Free agent | 0% |

### WSH

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jamir Watkins | Left Knee Surgery | 02 Apr | 20.6 | 19.4 | Free agent |
| Justin Champagnie | Right Foot | 25 Feb | 20.0 | 25.0 | Free agent |
| Tristan Vukcevic | Left Hip Pinched Nerve | 03 Dec | 13.8 | 17.3 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Anthony Davis | PF/C | 9 | 35.6 | +3.4 | 9 | **52.3** | 49.6 | 62.0 (2) | 51.7 (7) | 55.4 (12) | Melbourne poopoo | 100% |
| Kyshawn George | SG/SF | 10 | 34.5 | +5.1 | 10 | **34.6** | 30.2 | 35.3 (3) | 35.2 (8) | 37.4 (15) | Snow Time Lakers | 82% |
| AJ Dybantsa | SF | 10 | 35.8 | +3.6 | 10 | **32.9** | 32.9 | 33.7 (3) | 36.8 (8) | 31.4 (15) | Dr White Slong | 87% |

### CLE

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Evan Mobley | Left Toe Sprain | 10 Dec | 33.3 | 39.9 | Matt Wright's Foxies |
| Nae'Qwan Tomlin | Back | 15 Dec | 15.7 | 15.5 | Free agent |

Last 10 games: 8 game(s) without them, 2 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Donovan Mitchell | PG/SG | 7 | 34.1 | +4.6 | 7 | **48.6** | 36.0 | 54.7 (3) | 50.5 (6) | 44.7 (14) | Dr White Slong | 100% |
| James Harden | PG/SG | 7 | 36.0 | +7.0 | 7 | **41.4** | 36.0 | 29.7 (3) | 39.5 (6) | 36.9 (14) | Team Nic Kerr | 100% |
| Jarrett Allen | C | 7 | 31.0 | +5.5 | 7 | **35.9** | 37.5 | 38.3 (3) | 37.0 (6) | 34.3 (12) → 37.5 (11) | Dr White Slong | 89% |
| Mario Hezonja | SF | 8 | 17.4 | +5.4 | 2 | **19.8** | 12.0 | 5.3 (3) | 18.0 (6) | 19.9 (15) | Free agent | 1% |
| Jaylon Tyson | SG/SF | 5 | 26.0 | +3.0 | 3 | **18.0** | 5.0 | 11.3 (3) | 11.3 (3) | 15.8 (6) | Free agent | 2% |

### DAL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Dereck Lively II | Right Foot Surgery | 02 Dec | 23.6 | 21.3 | Free agent |
| Caleb Martin | Left Ankle Sprain | 02 Dec | 22.0 | 22.4 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Santi Aldama | SF/PF | 1 | 22.0 | +9.8 | 0 | **37.0** † | 8.4 | 18.3 (3) | 11.0 (6) | 12.7 (11) | Free agent | 4% |
| Max Christie | SG | 1 | 22.0 | +10.0 | 1 | **35.0** † | 13.6 | 21.0 (3) | 19.7 (6) | 12.1 (11) | Free agent | 1% |
| Morez Johnson Jr. | PF/C | 1 | 23.0 | +4.1 | 0 | **19.0** † | 14.2 | 20.0 (3) | 18.4 (7) | 18.3 (13) | Free agent | 3% |

### BKN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Nolan Traore | Right Hamstring Strain | 27 Jan | 25.0 | 24.9 | Free agent |
| Moritz Wagner | Left Knee Soreness | 07 Dec | 17.1 | 18.8 | Free agent |

Last 10 games: 3 game(s) without them, 7 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Michael Porter Jr. | SF/PF | 3 | 35.3 | +3.0 | 3 | **36.0** | 28.3 | 30.6 (5) | 29.6 (8) | 31.6 (14) | Team Nic Kerr | 95% |
| Mikel Brown Jr. | PG | 3 | 27.3 | +3.8 | 3 | **23.3** | 16.2 | 21.8 (5) | 18.6 (8) | 19.7 (12) | Free agent | 7% |
| 4702670 |  | 3 | 20.7 | +10.2 | 0 | **16.7** | 11.0 | — | — | — | — | 0% |
| Chaney Johnson | SF | 1 | 12.0 | +3.5 | 0 | **14.0** † | 8.8 | 14.0 (1) | 8.7 (3) | 8.4 (10) | Free agent | 0% |
| Keon Ellis | SG/SF | 3 | 20.7 | +5.5 | 0 | **10.0** | 14.6 | 11.8 (5) | 11.9 (8) | 11.9 (14) | Free agent | 1% |

### BOS

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Paul George | Rest | 02 Dec | 33.2 | 38.5 | **us** |

Last 10 games: 3 game(s) without them, 7 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Baylor Scheierman | SG | 3 | 21.7 | +6.1 | 2 | **31.3** | 12.6 | 18.2 (4) | 15.8 (9) | 18.2 (16) | Free agent | 1% |
| Jordan Walsh | SF | 3 | 14.7 | +3.7 | 1 | **17.7** | 8.0 | 18.5 (2) | 11.4 (7) | 10.1 (14) | Free agent | 1% |
| Hugo Gonzalez | SF | 3 | 20.0 | +6.1 | 1 | **11.7** | 10.4 | 13.8 (4) | 12.2 (9) | 12.2 (16) | Free agent | 0% |

### PHX

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Mark Williams | Left Shoulder Surgery | 03 Feb | 24.9 | 31.9 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Jordan Goodwin | PG/SG | 10 | 21.6 | — | 0 | **26.5** | — | 23.5 (4) | 25.6 (8) | 25.3 (11) | Free agent | 2% |

## Every injury

All 112 players in ESPN's injury feed, longest expected absence first.

| Player | NBA | Status | Injury | ESPN est. | Days | League |
|---|---|---|---|---|---:|---|
| Ben Simmons | SAC | Out | Right Achilles Surgery | 01 Oct | 304 | Free agent |
| Ariel Hukporti | PHI | Out | Right Achilles Surgery | 01 Oct | 304 | Free agent |
| Henri Veesaar | ATL | Out | Right Knee | 01 Jul | 212 | Free agent |
| Jamir Watkins | WSH | Out | Left Knee Surgery | 02 Apr | 122 | Free agent |
| Asa Newell | ATL | Out | Left Toe | 17 Mar | 106 | Free agent |
| Shaedon Sharpe | POR | Out | Right Knee Surgery | 02 Mar | 91 | Free agent |
| Jordan Miller | LAC | Out | Left Shoulder Surgery | 02 Mar | 91 | Free agent |
| Jalen Williams | OKC | Out | Left Leg Fracture | 02 Mar | 91 | Free agent |
| Cason Wallace | OKC | Out | Left Shoulder Surgery | 02 Mar | 91 | Free agent |
| Justin Champagnie | WSH | Out | Right Foot | 25 Feb | 86 | Free agent |
| Mark Williams | PHX | Out | Left Shoulder Surgery | 03 Feb | 64 | Free agent |
| Thomas Sorber | OKC | Out | Knee | 31 Jan | 61 | Free agent |
| Nolan Traore | BKN | Out | Right Hamstring Strain | 27 Jan | 57 | Free agent |
| Richie Saunders | MEM | Out | Right Knee Surgery | 18 Jan | 48 | Free agent |
| GG Jackson | MEM | Out | Left Foot Surgery | 18 Jan | 48 | Free agent |
| Vit Krejci | POR | Out | Left Ankle | 12 Jan | 42 | Free agent |
| Myles Turner | MIL | Out | Right Knee Sprain | 12 Jan | 42 | Free agent |
| Lauri Markkanen | UTAH | Out | Right Hand Fracture | 04 Jan | 34 | Free agent |
| Donte DiVincenzo | MIN | Out | Right Achilles Surgery | 03 Jan | 33 | Free agent |
| Kristaps Porzingis | GS | Out | Illness | 02 Jan | 32 | Free agent |
| Jimmy Butler III | GS | Out | Right Knee Surgery | 02 Jan | 32 | Free agent |
| Chet Holmgren | OKC | Out | Right Knee | 02 Jan | 32 | Free agent |
| Ben Sheppard | IND | Out | Left Knee | 02 Jan | 32 | Free agent |
| Taurean Prince | DET | Out | Right Knee Surgery | 26 Dec | 25 | Free agent |
| Cameron Boozer | MEM | Out | Right Ankle Sprain | 21 Dec | 20 | Free agent |
| Anthony Edwards | MIN | Out | Right Knee Surgery | 21 Dec | 20 | Melbourne poopoo |
| CJ McCollum | ATL | Out | Left Calf Strain | 19 Dec | 18 | Free agent |
| Nae'Qwan Tomlin | CLE | Out | Back | 15 Dec | 14 | Free agent |
| Sergio de Larrea | DAL | Out | Right Knee Strain | 14 Dec | 13 | Free agent |
| Jaren Jackson Jr. | UTAH | Out | Right Knee | 14 Dec | 13 | Free agent |
| RJ Barrett | TOR | Out | Right Hamstring Strain | 13 Dec | 12 | Dr White Slong |
| Nikola Topic | OKC | Out | Left Hip Strain | 13 Dec | 12 | Free agent |
| Johnny Furphy | IND | Out | Right Knee Surgery | 13 Dec | 12 | Free agent |
| Ebuka Okorie | DET | Out | Left Oblique Strain | 13 Dec | 12 | Free agent |
| Caleb Wilson | CHI | Out | Right Hand | 13 Dec | 12 | Free agent |
| Scotty Pippen Jr. | MEM | Out | Back Soreness | 12 Dec | 11 | Free agent |
| Mouhamed Gueye | ATL | Out | Left Foot Fracture | 12 Dec | 11 | Free agent |
| Kon Knueppel | CHA | Out | Left Hamstring Strain | 12 Dec | 11 | Free agent |
| Jerami Grant | MEM | Out | Left Calf | 12 Dec | 11 | Free agent |
| Felix Okpara | WSH | Suspension | Suspension | 12 Dec | 11 | Free agent |
| Dennis Schroder | CHA | Out | Left Hamstring Strain | 12 Dec | 11 | Free agent |
| Jaylen Clark | MIN | Out | Right Hamstring Strain | 10 Dec | 9 | Free agent |
| Evan Mobley | CLE | Out | Left Toe Sprain | 10 Dec | 9 | Matt Wright's Foxies |
| Stephen Curry | GS | Out | Right Abdomen | 07 Dec | 6 | Lauri Birds |
| Moses Moody | GS | Out | Left Knee Surgery | 07 Dec | 6 | Free agent |
| Moritz Wagner | BKN | Out | Left Knee Soreness | 07 Dec | 6 | Free agent |
| Kawhi Leonard | TOR | Out | Left Knee Inflammation | 07 Dec | 6 | **us** |
| Dejounte Murray | NO | Out | Ankle | 07 Dec | 6 | Free agent |
| Paolo Banchero | ORL | Out | Right Ankle Sprain | 06 Dec | 5 | Dr White Slong |
| Noah Penda | ORL | Out | Right Hamstring Strain | 06 Dec | 5 | Free agent |
| Jonathan Isaac | ORL | Out | Left Knee | 06 Dec | 5 | Free agent |
| Izaiyah Nelson | ORL | Out | Left Ankle Surgery | 06 Dec | 5 | Free agent |
| Bradley Beal | LAC | Out | Right Knee Inflammation | 06 Dec | 5 | Free agent |
| Tobias Harris | SA | Out | Left Calf Strain | 04 Dec | 3 | Free agent |
| Tarik Biberovic | DAL | Out | Right Heel Inflammation | 04 Dec | 3 | Free agent |
| Jock Landale | ATL | Out | Right Toe Sprain | 04 Dec | 3 | Free agent |
| Jayden Quaintance | SA | Out | Right Knee Surgery | 04 Dec | 3 | Free agent |
| Yang Hansen | POR | Out | Left Ankle Sprain | 03 Dec | 2 | Free agent |
| Tristan Vukcevic | WSH | Out | Left Hip Pinched Nerve | 03 Dec | 2 | Free agent |
| Svi Mykhailiuk | UTAH | Out | Left Calf Strain | 03 Dec | 2 | Free agent |
| Norman Powell | CHI | Out | Right Hamstring Strain | 03 Dec | 2 | Free agent |
| Damian Lillard | POR | Out | Right Calf Soreness | 03 Dec | 2 | Matt Wright's Foxies |
| Zach LaVine | SAC | Out | Right Knee Soreness | 02 Dec | 1 | Waivers |
| Zach Edey | MEM | Out | Left Ankle Soreness | 02 Dec | 1 | Free agent |
| Yves Missi | NO | Day-To-Day | Left Knee Soreness | 02 Dec | 1 | Free agent |
| Victor Wembanyama | SA | Day-To-Day | Back | 02 Dec | 1 | Cream Abdul-Yammar |
| Trey Murphy III | NO | Day-To-Day | Knee | 02 Dec | 1 | **us** |
| Tobi Lawal | DAL | Out | Right Groin Strain | 02 Dec | 1 | Free agent |
| Spencer Jones | DEN | Out | Left Thumb Sprain | 02 Dec | 1 | Free agent |
| Paul Reed | DET | Day-To-Day | Right Wrist Sprain | 02 Dec | 1 | Lauri Birds |
| Paul George | BOS | Day-To-Day | Rest | 02 Dec | 1 | **us** |
| Maxime Raynaud | SAC | Out | Right Knee Dislocated | 02 Dec | 1 | Free agent |
| LaMelo Ball | MIN | Out | Left Ankle | 02 Dec | 1 | Cream Abdul-Yammar |
| Kevin Porter Jr. | ORL | Day-To-Day | Not Injury Related | 02 Dec | 1 | Free agent |
| Kevin Huerter | DET | Day-To-Day | Left Calf Bruise | 02 Dec | 1 | Free agent |
| Kasparas Jakucionis | MIL | Out | Left Ankle | 02 Dec | 1 | Free agent |
| Jaylin Williams | OKC | Out | Back Spasms | 02 Dec | 1 | Free agent |
| Jaylen Brown | PHI | Out | Left Hamstring | 02 Dec | 1 | Snow Time Lakers |
| Jamal Murray | DEN | Day-To-Day | Knee | 02 Dec | 1 | **us** |
| Jalen Duren | DET | Out | Right Hamstring Strain | 02 Dec | 1 | **us** |
| Jaime Jaquez Jr. | MIL | Day-To-Day | Right Ankle | 02 Dec | 1 | Free agent |
| Herbert Jones | NO | Day-To-Day | Right Knee Tendinitis | 02 Dec | 1 | Free agent |
| Dylan Harper | SA | Day-To-Day | Left Hip | 02 Dec | 1 | Melbourne poopoo |
| Dereck Lively II | DAL | Out | Right Foot Surgery | 02 Dec | 1 | Free agent |
| Dean Wade | PHI | Out | Left Hamstring | 02 Dec | 1 | Free agent |
| DeMar DeRozan | DEN | Day-To-Day | Back Spasms | 02 Dec | 1 | Free agent |
| Christian Braun | DEN | Day-To-Day | Illness | 02 Dec | 1 | Team Nic Kerr |
| Caleb Martin | DAL | Day-To-Day | Left Ankle Sprain | 02 Dec | 1 | Free agent |
| Cade Cunningham | DET | Out | Knee | 02 Dec | 1 | **us** |
| Andre Drummond | NY | Out | Concussion | 02 Dec | 1 | Free agent |
| Aday Mara | OKC | Out | Right Lower Leg Bruise | 02 Dec | 1 | Free agent |
| Aaron Gordon | DEN | Day-To-Day | Rest | 02 Dec | 1 | Free agent |
| Yanic Konan Niederhauser | LAC | Day-To-Day | Right Toe Soreness | 01 Dec | 0 | Free agent |
| Tyrese Haliburton | IND | Out | Left Hamstring Strain | 01 Dec | 0 | Lauri Birds |
| T.J. McConnell | IND | Day-To-Day | Left Hamstring | 01 Dec | 0 | Free agent |
| Robert Williams III | POR | Day-To-Day | Illness | 01 Dec | 0 | Free agent |
| Pelle Larsson | MIA | Day-To-Day | Left Hip Inflammation | 01 Dec | 0 | Free agent |
| Leonard Miller | CHI | Day-To-Day | Right Hamstring Soreness | 01 Dec | 0 | Free agent |
| Julian Reese | NO | Day-To-Day | Right Knee | 01 Dec | 0 | Free agent |
| Josh Hart | NY | Day-To-Day | Left Calf | 01 Dec | 0 | Dr White Slong |
| Josh Giddey | CHI | Day-To-Day | Right Ankle Soreness | 01 Dec | 0 | Cream Abdul-Yammar |
| Jordan Clarkson | NY | Day-To-Day | Right Foot | 01 Dec | 0 | Free agent |
| Isaiah Stewart | MEM | Day-To-Day | Right Hip | 01 Dec | 0 | Free agent |
| Isaiah Crawford | HOU | Day-To-Day | Left Knee | 01 Dec | 0 | Free agent |
| Gui Santos | GS | Day-To-Day | Left Knee Soreness | 01 Dec | 0 | Free agent |
| Giannis Antetokounmpo | MIA | Day-To-Day | Left Lower Leg | 01 Dec | 0 | Dr White Slong |
| Dominick Barlow | PHI | Day-To-Day | Back | 01 Dec | 0 | Free agent |
| Deni Avdija | POR | Day-To-Day | Right Quadriceps Bruise | 01 Dec | 0 | Snow Time Lakers |
| De'Anthony Melton | GS | Day-To-Day | Right Ankle Soreness | 01 Dec | 0 | Free agent |
| Chris Youngblood | POR | Out | Right Heel Bruise | 01 Dec | 0 | Free agent |
| Brandin Podziemski | GS | Day-To-Day | Left Knee Bruise | 01 Dec | 0 | Matt Wright's Foxies |
| Allen Graves | TOR | Day-To-Day | Left Hip | 01 Dec | 0 | Free agent |

## Sources

- ESPN NBA injury feed and box scores (`site.api.espn.com`); ESPN fantasy API, league 423671879 (`kona_player_info`, `mTeam`, `mRoster`, `proTeamSchedules_wl`), read 2026-12-01 07:13 UTC.
- **Research links:** [NBA injury report, 1 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_15AM.pdf) · [3 Dec](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=20261203) · [4 Dec](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=20261204) · [5 Dec](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=20261205) · [6 Dec](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=20261206) · [Field Level Media via Yardbarker, 30 Nov](https://yardbarker.com/nba/articles/struggling_pacers_to_get_tyrese_haliburton_back_for_visit_to_skidding_cavs/s1_17045_44643788) · [Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/cavs-evan-mobley-toe-expected-to-return-in-1-2-weeks.html) · [NBA.com, Pacers–Cavaliers preview, 1 Dec](https://nba.com/pacers/news/preview-pacers-cavaliers-261201) · [Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-pistons-nuggets-avdija-ball-curry-more.html) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/joel-embiid-foot-removed-from-injury-report) · [Bulls On SI, 1 Dec](https://www.si.com/nba/bulls/onsi/bulls-injury-updates-josh-giddey-s-status-caleb-wilson-shooting-again-more-30) · [Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/bulls-notes-jones-giddey-powell-buzelis-hield-smith.html) · [ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910062) · [Detroit Free Press via Yahoo Sports, 1 Dec](https://sports.yahoo.com/nba/articles/john-collins-erupts-leads-detroit-024340095.html) · [CBS Sports/RotoWire, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-wont-play-monday/) · [ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910063) · [CBS Sports/RotoWire, 20 Nov](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-records-2216-double-double/) · [ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910066) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/damian-lillard-calf-remains-out-tuesday-vs-min) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/lamelo-ball-ankle-ruled-out-tuesday-vs-portland) · [Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/central-notes-collins-pacers-hield-cavs.html) · [Heavy, 30 Nov](https://heavy.com/sports/nba/detroit-pistons/jalen-duren-hamstring-cunningham-out-nuggets/) · [Heavy, updated 30 Nov](https://heavy.com/sports/nba/denver-nuggets/nuggets-injury-report-murray-gordon/) · [ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910067) · [CBS Sports/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/pelicans-trey-murphy-wont-play-monday-541722/) · [ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910065) · [CBS Sports/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/celtics-paul-george-resting-monday/) · [CBS Sports/RotoWire, 24 Nov](https://www.cbssports.com/fantasy/basketball/news/raptors-kawhi-leonard-to-be-re-evaluated-in-one-week-540857/) · [Heat Nation, 30 Nov](https://heatnation.com/team-news/heat-list-giannis-antetokounmpo-and-pelle-larsson-as-questionable-vs-hawks/) · [CBS Sports/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/timberwolves-lamelo-ball-listed-out-for-tuesday/) · [Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/myles-turner-out-at-least-six-weeks-with-sprained-mcl.html) · [ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910061) · [Yahoo Sports, 8 Nov](https://sports.yahoo.com/nba/breaking-news/article/hornets-kon-knueppel-out-for-4-weeks-with-left-hamstring-strain-dennis-schroder-to-also-miss-time-222804266.html) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/kevin-porter-jr-reconditioning-remains-out) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/tobias-harris-calf-ramping-up-intensity) · [FantasyPros, 17 Nov](https://www.fantasypros.com/nba/news/620699/tobias-harris-calf-could-return-early-december.php)
