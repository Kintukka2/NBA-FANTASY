# Injury Watch: 30 Nov 2026

- Generated 2026-11-30 21:56 UTC by `council/injury_watch.py`. This is **a report, not a council verdict**.
- **Injuries:** 112 players in ESPN's injury feed. 98 of them are projected at 10+ FP/g by ESPN, whatever the expected absence, on 27 teams.
- **Method:** each team's last 10 finished games, re-scored from ESPN's box scores. Each teammate's minutes and FP are split into games without the absentees against games with them, or against ESPN's projection when they have been out all season.
  - *Best placed* means 3+ minutes gained, ordered by FP/g in the games without the absentees.
  - A pickup is a free agent or waiver player getting 18+ minutes in those games.
- **Checks:** no NBA game was in progress. All 1103 pool players' current, projected, L7, L15, L30 and 2026 averages re-score with `scripts/league_scoring.py` to ESPN's totals (0 mismatches).
- **L7 / L15 / L30:** FP/g over the last 7, 15 and 30 days, games in brackets, from ESPN's rolling splits, re-scored with `scripts/league_scoring.py`. **A → B** means `council/gamelog.py` dropped an outlier from that window (a bad game 12+ FP under the next worst, or a short game 10+ minutes under the next fewest); B is the average without it.
- **Games** is games left this week (30 Nov–06 Dec) / next week (07 Dec–13 Dec).
- **ESPN est.** is ESPN's estimated return. The skill adds the reported timeline beside it.

## Shortlist

These five pickups are for this week's matchup vs Dr White Slong (Mon 30 Nov–Sun 6 Dec). No game has tipped yet: it is 5 PM ET on Monday.

- **Open lineup slots:** Mon 30: 5 (Murphy, George, Cunningham and Duren are out tonight), Tue 1: 6, Wed 2: 0, Thu 3: 8, Fri 4: 10, Sat 5: 5, Sun 6: 7. A Wednesday game adds nothing.
  - Monday gains a sixth slot if Jamal Murray (questionable) sits.
- **Adds:** **6 left** (`matchup.py`: 1 used of 7 this matchup).
- **Rates:** from `council/form.py` (30 Nov 22:10 UTC). Our five-lowest floor is **33.5** (tonight's injury watch). Only Dieng's Rate clears it, and his rests on one game.
- **Statuses:** from the official report ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)).
  - The 5:15 PM ET report, the latest posted, adds only Miami ([NBA injury report, 30 Nov 5:15 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_15PM.pdf)).
  - For Tuesday, MIN, POR, LAC, PHX, UTAH, GS and HOU had still not submitted.
- **Open-day teams:** Thu 3 has only WSH, MIA, CLE, CHI, UTAH and POR; Fri 4 only PHI, ATL, SA and DAL; Sat 5 only BOS, DET, MEM and POR ([ESPN scoreboard, 3 Dec](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=20261203), [4 Dec](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=20261204), [5 Dec](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=20261205)).
  - CLE and UTAH (Tue, Thu, Sun), POR (Tue, Thu, Sat) and HOU (Mon, Tue, Sun) each have three open-day games.

Add deadlines are each US day's first tip-off, in Melbourne time (`matchup.py`):

| Day | First tip-off | Add by (Melbourne) |
|---|---|---|
| Mon 30 | WSH@CHA, DEN@DET 7:00 PM ET | Tue 1 Dec 11:00 AM |
| Tue 1 | IND@CLE, MEM@PHI 7:00 PM ET | Wed 2 Dec 11:00 AM |
| Wed 2 | MEM@DET, DEN@PHI 7:00 PM ET | Thu 3 Dec 11:00 AM |
| Thu 3 | WSH@MIA 7:30 PM ET | Fri 4 Dec 11:30 AM |
| Fri 4 | PHI@ATL 7:00 PM ET | Sat 5 Dec 11:00 AM |
| Sat 5 | BOS@DET 7:30 PM ET | Sun 6 Dec 11:30 AM |
| Sun 6 | PHX@HOU 3:30 PM ET | Mon 7 Dec 7:30 AM |

- **Ousmane Dieng** (MIL, SF, free agent, 1%): Mon + Sun. He has the best Rate here, but it rests on one game.
  - **Opening:**
    - Myles Turner has a sprained right MCL, to be re-evaluated in six weeks. The injury "suggests Turner won't require surgery" ([Hoops Rumors, citing the Bucks, 30 Nov](https://www.hoopsrumors.com/2026/11/myles-turner-out-at-least-six-weeks-with-sprained-mcl.html)). Chris Haynes: out "at least six weeks" ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/myles-turner-knee-out-at-least-six-weeks)). *ESPN est.* 12 Jan.
    - Jaime Jaquez Jr. (right ankle impingement) is questionable Monday, with no timetable reported; *ESPN est.* 30 Nov. Kasparas Jakucionis (left ankle tenosynovitis) is out, with no timetable reported; *ESPN est.* 02 Dec (official report, above).
  - **Role:**
    - Rotoworld calls him Milwaukee's "top backup big man" and says he is "worth a look", with Ware starting (NBC Sports, above).
    - Hoops Rumors instead names Pete Nance and Jericho Sims for bigger roles (Hoops Rumors, above).
    - No minutes figure has been reported.
    - Sat 28 vs OKC: 57 FP in 28 min off the bench after Turner left ([ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910049)). It is his only game in the last 15 days (`gamelog.py`).
  - **Numbers:**
    - Season 12.2 (11), L7 57.0 (1), L15 57.0 (1), L30 15.6 (7). **Rate 40.0.** Minutes 13.7 for the season, 28.0 over L7.
    - **L7 +44.8:** one game, a **small sample** and noise. That game drives his Rate. His season and L30 are the steadier read.
  - **Games this week:** 3 (**Mon 30 vs SA**, Wed 2 vs NY, **Sun 6 @UTAH**). For Monday, add by Tue 1 Dec 11:00 AM Melbourne.
  - **Script view:** `matchup.py` ranks him the best single add (+36.0 against keeping Jenkins) and the best stream for Monday and Sunday (+40 each).

- **Peyton Watson** (CLE, SF, free agent, 38%): Tue + Thu + Sun, all open days.
  - **Opening:**
    - Evan Mobley (left great toe sprain) has been cleared for full basketball activities and "is expected to progress toward a return to play" over the next one to two weeks ([Hoops Rumors, citing the Cavaliers, 30 Nov](https://www.hoopsrumors.com/2026/11/cavs-evan-mobley-toe-expected-to-return-in-1-2-weeks.html)). *ESPN est.* 10 Dec.
    - The same post names Watson and Jaylon Tyson as the forwards who "have played increased roles" with Mobley out.
    - Nae'Qwan Tomlin (low back stress reaction) is out, with no timetable reported; *ESPN est.* 15 Dec.
  - **Role:** he has started all 16 of his games (`matchup.py`). He is not on Cleveland's report for Tue 1 vs IND (official report, above).
  - **Recent:** 35, 43, 31 and 18 FP in his last four games, in 27–29 min (`gamelog.py`). Sun vs MIA: 18 FP in 27 min ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910054)).
  - **Numbers:** Season 26.1 (16), L7 30.7 (3), L15 28.6 (5), L30 25.7 (11). **Rate 28.5**; ESPN proj. 29.3. Minutes 27.6 for the season, 27.7 over L7.
  - **Games this week:** 3 (**Tue 1 vs IND, Thu 3 @CHI, Sun 6 vs ORL**), all on open days. For Tuesday, add by Wed 2 Dec 11:00 AM Melbourne.
  - **Why:** he has the most open-day games of the five, on steady starter minutes. `matchup.py`'s best two-add chain is Dieng through Wed 2, then Watson from Thu 3 (+52.9 against keeping Jenkins).

- **Buddy Hield** (CHI, SG/SF, free agent, 8%): Tue + Thu, both open days.
  - **Opening:**
    - Norman Powell has a "mild right hamstring strain". He is ruled out for Tue 1 vs NY, his fifth straight game, and his "next chance to suit up will come Thursday against Cleveland." Hield and Jordan Hawkins are named for more minutes ([CBS Sports/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-ruled-out-for-tuesday/)).
    - Tiago Splitter says Powell is "getting better" but is not yet practising with the team ([Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/tiago-splitter-provides-injury-updates-193003863.html)). No timetable reported; *ESPN est.* 03 Dec.
    - Caleb Wilson (right metacarpal fracture) is out Tuesday. He has not started contact drills, and Splitter gave no timeline (same Yahoo article). No timetable reported beyond the original four to six weeks; *ESPN est.* 13 Dec.
  - **Role:**
    - Josh Giddey practised Monday and is probable for Tuesday (same Yahoo article; official report, above). His return costs Tre Jones the start, not Hield.
    - Hield started beside Giddey on 22, 23 and 25 Nov in his run of four straight starts for Powell (this morning's research).
  - **Numbers:** Season 23.1 (17), L7 36.3 (3), L15 33.0 (7), L30 29.4 (11). **Rate 30.9**; ESPN proj. 16.9. Minutes 19.8 for the season, 28.7 over L7.
    - **L7 +13.3:** starter minutes (27, 27 and 32 in his last three).
    - His 65-FP game of 22 Nov has rolled out of the L7, which was 43.5 (4) this morning.
  - **Games this week:** 2 (**Tue 1 vs NY, Thu 3 vs CLE**). Thursday's start depends on Powell staying out. For Tuesday, add by Wed 2 Dec 11:00 AM Melbourne.

- **Isaiah Joe** (DET, SG, free agent, 15%): Mon + Sat.
  - **Opening:**
    - Cade Cunningham (right knee tendinopathy) is out Monday vs DEN, his fourth straight game (official report, above).
    - Bickerstaff: "it's important he gets right. We have a long season ahead of us." Cunningham's next chance is Wed 2 vs MEM. Heavy expects Joe and Daniss Jenkins to "get more playing time at point guard" while he is out ([Heavy, 30 Nov](https://heavy.com/sports/nba/detroit-pistons/jalen-duren-hamstring-cunningham-out-nuggets/)).
    - No timetable reported; *ESPN est.* 02 Dec.
  - **Threats:** Duncan Robinson (left quadriceps strain) and Kevin Huerter (left calf contusion) are questionable Monday (official report, above). Neither has a timetable reported; *ESPN est.* 30 Nov for both.
  - **Recent:** 31, 37 and 42 FP in 30, 27 and 33 min on 24, 27 and 29 Nov (`gamelog.py`; [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910055)).
  - **Numbers:**
    - Season 23.4 (9) → 26.1 (8), L7 36.7 (3), L15 29.7 (6), L30 29.7 (6). **Rate 30.9**; ESPN proj. 20.1. Minutes 21.2 for the season, 30.0 over L7.
    - **L7 +13.2:** minutes with Cunningham out.
  - **Games this week:** 3 (**Mon 30 vs DEN**, Wed 2 vs MEM, **Sat 5 vs BOS**). For Monday, add by Tue 1 Dec 11:00 AM Melbourne.
    - Saturday's minutes shrink if Cunningham or Robinson is back by then.

- **Daniel Gafford** (DAL, C, free agent, 37%): Mon + Fri. He is the best Friday add.
  - **His own status:** he was upgraded to **probable** for Monday vs BOS with the right shoulder stinger. He was questionable this morning (official report, above). *ESPN est.* 30 Nov.
  - **Opening:** Dereck Lively II (right foot surgery) is out Monday (official report, above). SI expects a G League stint first ([Mavericks On SI, 29 Nov](https://si.com/nba/mavericks/onsi/dallas-mavericks-latest-roster-move-sign-things-come-moussa-cisse-)). No timetable reported; *ESPN est.* 02 Dec.
  - **Role:** he has started every game this season ([Dallas Sports Journal, 29 Nov](https://dallassportsjournal.com/dallas-mavericks-injury-report-daniel-gafford-caleb-martin-kyrie-irving-boston-celtics/)).
  - **Numbers:**
    - Season 28.6 (19), L7 30.0 (2), small sample (noise), L15 29.5 (6), L30 26.6 (13). **Rate 28.9**; ESPN proj. 29.3. Minutes 22.4 for the season, 24.0 over L7.
    - His last two: 36 FP in 27 min on 24 Nov and 24 FP in 21 min on 27 Nov (`gamelog.py`).
  - **Games this week:** 3 (**Mon 30 vs BOS**, Wed 2 vs ORL, **Fri 4 vs SA**). Friday has 10 open slots and only four teams playing.
    - Add by Tue 1 Dec 11:00 AM Melbourne for Monday, or by Sat 5 Dec 11:00 AM for Friday only.

Not shortlisted:

- **Jakob Poeltl** (TOR, Rate 34.5, a free agent since the 30 Nov sync, 41%): Tuesday at HOU is his only open-day game, since Wednesday is full. That makes him a one-day stream (`matchup.py`'s best Tuesday add, +35).
  - **Opening:** RJ Barrett (right hamstring strain) and Kawhi Leonard are out Tuesday (official report, above).
    - Barrett: re-evaluation about 3 Dec ([Yahoo Sports, 19 Nov](https://sports.yahoo.com/nba/article/raptors-rj-barrett-out-with-strained-right-hamstring-collin-murray-boyles-placed-in-concussion-protocol-213115733.html)); *ESPN est.* 13 Dec.
    - Leonard: see *Absentees*.
  - **Form:** season 28.7 (17), L7 39.3 (3), L15 33.1 (7), L30 33.7 (12).
- **Tre Jones** (CHI, Rate 31.9): Giddey's return Tuesday (probable) sends him back to the bench.
  - **Form:** L7 37.3 (3), from the 36-min start on 28 Nov, against a season of 25.5.
- **Coby White** (CHA, Rate 34.6): CHA plays only Mon and Wed, so only Monday counts.
  - **Form:** L7 44.3 (3), against a season of 25.0.
- **Caleb Martin** (DAL, Rate 30.1): doubtful Monday (left ankle sprain; no timetable reported; *ESPN est.* 30 Nov). A Friday-only bet.
  - **Form:** L7 38.5 (2), a small sample.
- **Dominick Barlow** (PHI, Rate 29.4, from 4 games): probable Tuesday (low back injury management); Tue + Fri.
  - Joel Embiid and LeBron James are not on PHI's Tuesday report, which leaves him less room (official report, above).
- **Rui Hachimura** (LAC, Rate 31.6): Tue + Sun, but as a healthy starter, not an injury opening. LAC had not filed for Tuesday.
- **Sidy Cissoko** (POR, Rate 23.8) and **Meleek Thomas** (CLE, Rate 25.5): three open-day games each, but low rates.
  - POR had not filed for Tuesday. Lillard and Avdija are day-to-day (`injuries.py`).
- **Tari Eason** (HOU, Rate 26.3): Mon, Tue and Sun, but no injury opening.
- **Luke Kornet** (SA, Rate 17.7): Wembanyama and Harper sit only Monday, on "injury management" listings.
- **Kris Murray** (MEM, Rate 21.5): Tue + Sat, with Zach Edey out Tuesday.
- **Aday Mara** (OKC, waivers, Rate 39.6): out Monday (right shin contusion). His next chance is Wed vs BKN ([CBS Sports/RotoWire, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-wont-play-monday/)). No timetable reported; *ESPN est.* 02 Dec.
  - Waivers take 24 hours, and only Sun 6 vs LAL is an open day.
- **Kel'el Ware** is ours now (added 30 Nov), so he is not a pickup. See *Absentees*.

## Research

New since this morning's research (about 06:00 UTC). The official report is the 5:00 PM ET one ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). The 5:15 PM ET report, the latest posted (5:30 PM returned 403), only adds Miami. *ESPN est.* figures are from `injuries.py` (30 Nov, about 22:15 UTC).

**Absentees**

- **Cade Cunningham (us, DET):** out Monday vs DEN with right knee tendinopathy, his fourth straight absence (official report).
  - **Team:** Bickerstaff: "we're trying our best to make sure we protect him... it's important he gets right." His next chance is Wed 2 vs MEM ([Heavy, 30 Nov](https://heavy.com/sports/nba/detroit-pistons/jalen-duren-hamstring-cunningham-out-nuggets/)).
  - **Timeline:** no timetable reported. *ESPN est.* 02 Dec, moved from 30 Nov.
  - **Form:** season 48.8 (15), no game in his L7, L15 39.0 (3), L30 52.8 (9). Rate 46.5.
  - **This week:** DET plays Mon 30 (out), Wed 2 (a full day) and Sat 5 vs BOS (an open day).
- **Jalen Duren (us, DET):** out Monday with the right hamstring strain (official report).
  - **Progress:** "There is a chance" he returns this week, per ClutchPoints' Brett Siegel. He has practised with the Pistons and the Motor City Cruise, and he was assigned to the G League again Monday ([Heavy, 30 Nov](https://heavy.com/sports/nba/detroit-pistons/jalen-duren-hamstring-cunningham-out-nuggets/)).
  - **Timeline:** no timetable reported. *ESPN est.* 02 Dec, moved from 30 Nov.
  - **Form:** season 33.5 (2) → 44.0 (1), **small sample**. Rate 44.1 (small sample).
- **Trey Murphy III (us, NO):** out Monday at SAC with bilateral patellar tendinopathy (official report). This is back-to-back management after his 30 points in 35 min on Sunday.
  - RotoWire: it "wouldn't be surprising to see him continue to sit out at least one half of back-to-back sets for the foreseeable future" ([CBS Sports/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/pelicans-trey-murphy-wont-play-monday-541722/)).
  - **Timeline:** expected back Wed 2 vs LAL, which is not a back-to-back. No longer timetable reported. *ESPN est.* 02 Dec.
  - **Form:** season 34.5 (13), L7 44.0 (3), L15 42.5 (4), L30 39.5 (8). Rate 41.3.
  - **Pickup angle:** Jordan Poole (Rate 29.2) gains minutes Monday ([NBC Sports, 30 Nov](https://nbcsports.com/fantasy/basketball/player-news/2026-11-30/trey-murphy-knee-out-monday-vs-kings)). NO plays only Mon and Wed.
- **Paul George (us, BOS):** out Monday at DAL for rest, on the back-to-back's second night. He "should return to action Wednesday" ([CBS Sports/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/celtics-paul-george-resting-monday/)).
  - **Timeline:** Wed 2 (reported). *ESPN est.* 02 Dec.
- **Jamal Murray (us, DEN):** questionable Monday at DET with "left knee injury management" on the second night of a back-to-back (official report; [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/jamal-murray-christian-braun-questionable-vs-det)).
  - Adelman on resting players: "If we make that decision, obviously tomorrow would make sense" ([Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/nuggets-notes-jokic-mondays-game-t-jones-brazile.html)).
  - **Timeline:** a game-time decision. *ESPN est.* 30 Nov.
- **Kawhi Leonard (us, IR, TOR):** out Tue 1 at HOU with "left knee injury management" (official report).
  - The re-evaluation due about 1 Dec has no reported result ([CP24, 24 Nov](https://www.cp24.com/news/sports/2026/11/24/kawhi-leonard-out-at-least-another-week-as-he-recovers-from-knee-swelling/)).
  - **Timeline:** no timetable reported. *ESPN est.* 07 Dec, moved from 03 Dec. TOR's only other game this week is Wed 2 at SA, a full day, so he cannot help this week.
- **Myles Turner (MIL, free agent):** **changed.** An MRI showed a sprained right MCL, to be re-evaluated in six weeks; out "at least six weeks" ([Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/myles-turner-out-at-least-six-weeks-with-sprained-mcl.html); [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/myles-turner-knee-out-at-least-six-weeks)).
  - **Timeline:** a re-evaluation in six weeks (reported). *ESPN est.* 12 Jan, moved from 02 Dec.
  - **For us:** Kel'el Ware (ours since 30 Nov) "seems likely to take Turner's place in the starting lineup over the next several weeks" (Hoops Rumors, above).
    - Ware's form: season 26.9 (21), L7 41.8 (4), L15 34.4 (8), L30 27.0 (16). Rate 34.2. No minutes figure has been reported.
- **Evan Mobley (CLE, rostered):** **changed.** Cleared for full basketball activities and "expected to progress toward a return to play" over one to two weeks ([Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/cavs-evan-mobley-toe-expected-to-return-in-1-2-weeks.html)).
  - **Timeline:** one to two weeks from 30 Nov (reported). *ESPN est.* 10 Dec, moved from 01 Dec.
  - **Flag for the news watch:** our `return` row (2026-12-06) is now earlier than the Cavaliers' window. It lets him count on Sun 6 vs ORL. The day the window opens would be 2026-12-07.
- **Norman Powell, Caleb Wilson and Josh Giddey (CHI):** see the Hield entry.
  - Powell: next chance Thu 3; *ESPN est.* 03 Dec.
  - Wilson: no timetable beyond four to six weeks; *ESPN est.* 13 Dec.
  - Giddey: probable Tuesday; *ESPN est.* 01 Dec.
- **Victor Wembanyama and Dylan Harper (SA, rostered):** out Monday at MIL, listed for "low back injury management" and "left hip external rotator injury management" (official report; [Air Alamo, 30 Nov](https://airalamo.com/spurs-bucks-injury-report-wembanyama-and-harper-are-out-and-bryant-has-minutes-to-earn)).
  - **Timeline:** no timetable reported. *ESPN est.* 02 Dec for both. SA plays Wed 2 vs TOR and Fri 4 at DAL.
- **Tobias Harris (SA, free agent):** out Monday (left calf strain; official report). See *Back soon*.
- **Dereck Lively II (DAL, free agent):** out Monday (official report). No timetable reported; *ESPN est.* 02 Dec.
- **Caleb Martin (DAL, free agent):** doubtful Monday with the left ankle sprain (official report). No timetable reported; *ESPN est.* 30 Nov.
- **Zach Edey (MEM, free agent):** out Tue 1 at PHI with "left ankle injury management" (official report).
  - Memphis said on 29 Nov he is not expected to play both nights of the Tue–Wed back-to-back ([Yahoo Sports, 29 Nov](https://sports.yahoo.com/nba/articles/grizzlies-reveal-zach-edey-isaiah-201410881.html)).
  - **Timeline:** no timetable reported. Wed 2 at DET is the likely return, unconfirmed. *ESPN est.* 01 Dec.
- **Jaylen Brown (PHI, rostered):** out Tue 1 vs MEM ("left hamstring injury management"; official report). No timetable reported; *ESPN est.* 02 Dec, moved from 01 Dec.
- **Josh Hart (NY, Dr White Slong):** questionable Tue 1 at CHI with left calf tightness (official report). No timetable reported; *ESPN est.* 01 Dec.
- **LaMelo Ball (MIN), Damian Lillard and Deni Avdija (POR), all rostered:** ESPN lists all three day-to-day. MIN and POR had not filed for Tue 1. No timetable reported; *ESPN est.* 01 Dec for all three.
  - These are the openings for Terrence Shannon Jr. (Rate 23.3), Sidy Cissoko (Rate 23.8) and Scoot Henderson (Rate 23.3).
- **Jaime Jaquez Jr. (MIL, free agent):** questionable Monday (right ankle impingement; official report). No timetable reported; *ESPN est.* 30 Nov.

**Pickups for us**

- **Ousmane Dieng (MIL; Mon 30, Sun 6):** **New.** Turner's six-week injury (above) opens backup-big minutes. Rotoworld calls him the "top backup big man" ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/myles-turner-knee-out-at-least-six-weeks)).
  - **Form:** season 12.2 (11), L7 57.0 (1), L15 57.0 (1), L30 15.6 (7). Rate 40.0, which rests on one game (a **small sample**).
- **Peyton Watson (CLE; Tue 1, Thu 3, Sun 6):** **New.** Mobley is out one to two more weeks ([Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/cavs-evan-mobley-toe-expected-to-return-in-1-2-weeks.html)).
  - **Form:** season 26.1 (16), L7 30.7 (3), L15 28.6 (5), L30 25.7 (11). Rate 28.5.
- **Buddy Hield (CHI; Tue 1, Thu 3):** **Changed.** He starts Tuesday with Powell ruled out. Thursday depends on Powell ([CBS Sports/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-ruled-out-for-tuesday/)).
  - **Form:** season 23.1 (17), L7 36.3 (3), L15 33.0 (7), L30 29.4 (11). Rate 30.9, down from 32.9 as his 65-FP game of 22 Nov left the L7.
- **Isaiah Joe (DET; Mon 30, Sat 5):** Unchanged. Cunningham and Duren are out Monday; Robinson and Huerter are questionable (official report).
  - **Form:** season 23.4 (9) → 26.1 (8), L7 36.7 (3), L15 29.7 (6), L30 29.7 (6). Rate 30.9.
- **Daniel Gafford (DAL; Mon 30, Fri 4):** **Changed.** Upgraded to probable Monday (official report).
  - **Form:** season 28.6 (19), L7 30.0 (2) (small sample), L15 29.5 (6), L30 26.6 (13). Rate 28.9.
- **Jakob Poeltl (TOR; Tue 1):** **New** to the pool. Dropped in the 30 Nov sync. A Tuesday-only stream at Rate 34.5 (see *Not shortlisted*).
- **Kel'el Ware:** this morning's top pickup is now ours. Turner's six-week MCL sprain makes the start his for the whole matchup.

**Back soon**

- **Kevin Porter Jr. (ORL, free agent):** ESPN moved him to day-to-day ("Not Injury Related"). His first possible game is Wed 2 at DAL ([NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/kevin-porter-jr-reconditioning-remains-out)). No role or minutes have been reported.
  - **Timeline:** Wed 2 at the earliest (reported). *ESPN est.* 02 Dec.
  - **Schedule:** only Sun 6 at CLE helps us. Rate 44.1, from last season only.
- **Norman Powell (CHI, free agent, 74%):** next chance Thu 3 vs CLE ([CBS Sports/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-ruled-out-for-tuesday/)), but not yet practising ([Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/tiago-splitter-provides-injury-updates-193003863.html)).
  - **Timeline:** no timetable reported. *ESPN est.* 03 Dec.
  - **Value:** Thursday is an open day (8 slots), and `matchup.py` ranks him the best Thursday add (+32). Rate 32.1. Not a safe add until CHI lists him available.
- **Tobias Harris (SA, free agent):** out Monday (official report). Earlier reports: "soon" ([NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/tobias-harris-calf-ramping-up-intensity)) and early December ([FantasyPros, 17 Nov](https://www.fantasypros.com/nba/news/620699/tobias-harris-calf-could-return-early-december.php)).
  - **Timeline:** early December (reported). *ESPN est.* 04 Dec.
  - **Schedule:** Fri 4 at DAL is his one open-day chance. Rate 28.0, from last season only.
- **Duncan Robinson (DET, free agent):** questionable Monday (official report). No timetable reported; *ESPN est.* 30 Nov.
  - **Value:** Rate 28.5. His return cuts Isaiah Joe's minutes.
- **Aday Mara (OKC, waivers):** out Monday, next chance Wed 2 (see *Not shortlisted*). No timetable reported; *ESPN est.* 02 Dec. Rate 39.6.
  - His `role` row (27 min through 5 Dec) stands.
- **Zach Edey (MEM, free agent):** out Tuesday; Wed 2 at DET is likely (see *Absentees*). *ESPN est.* 01 Dec.
  - **Schedule:** Sat 5 at POR is an open day. Rate 24.9, below our floor.

## Pickups for us

Free agents and waiver players getting 18+ minutes and 20+ FP/g since an absence opened their role, best first. Waiver players clear in 24 hours. *Also out* names short-term absences in the same games, which inflate the gain until those players return. **†** marks FP/g without the absentees that rests on 1 or 2 games (small sample).

Our five lowest current FP/g: Kel'el Ware 26.9 (L7 41.8), Saddiq Bey 28.3 (L7 22.0), Neemias Queta 28.8 (L7 37.0), Daniss Jenkins 29.1 (L7 26.0), Jalen Duren 33.5 (L7 —). A pickup at or above **33.5** beats all five.

| Player | NBA | Opening | Games without | Min without | Δ min | FP/g without | Season FP/g | L7 | L15 | L30 | League | Owned | Games |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Ousmane Dieng** | MIL | Jaime Jaquez Jr. (30 Nov) | 1 | 28.0 | +16.5 | **57.0** † | 12.2 | 57.0 (1) | 57.0 (1) | 15.6 (7) | Free agent | 1% | 3 / 2 |
| **Buddy Hield** | CHI | Leonard Miller (01 Dec), Norman Powell (03 Dec), Josh Giddey (01 Dec), Caleb Wilson (13 Dec) | 1 | 32.0 | +7.0 | **53.0** † | 23.1 | 36.3 (3) | 33.0 (7) | 29.4 (11) | Free agent | 8% | 2 / 3 |
| **Ryan Rollins** | MIL | Jaime Jaquez Jr. (30 Nov) | 1 | 38.0 | +13.3 | **49.0** † | 24.7 | 27.5 (4) | 27.8 (6) | 25.1 (14) | Free agent | 48% | 3 / 2 |
| **Luke Kornet** | SA | Victor Wembanyama (02 Dec) | 1 | 29.0 | +15.8 | **45.0** † | 14.5 | 20.8 (4) | 14.8 (8) | 16.2 (16) | Free agent | 1% | 3 / 1 |
| **Tre Jones** | CHI | Leonard Miller (01 Dec), Norman Powell (03 Dec), Josh Giddey (01 Dec), Caleb Wilson (13 Dec) | 1 | 36.0 | +14.9 | **45.0** † | 25.5 | 37.3 (3) | 32.4 (7) | 26.2 (13) | Free agent | 11% | 2 / 3 |
| **Kelly Oubre Jr.** | IND | Quenton Jackson (01 Dec), Johnny Furphy (13 Dec), Ben Sheppard (02 Jan) | 1 | 37.0 | +11.0 | **43.0** † | 24.4 | 35.0 (3) | 30.4 (7) | 27.7 (12) | Free agent | 13% | 2 / 3 |
| **Jakob Poeltl** | TOR | RJ Barrett (13 Dec) | 5 | 30.2 | +5.6 | **38.6** | 28.7 | 39.3 (3) | 33.1 (7) | 33.7 (12) | Free agent | 41% | 2 / 3 |
| **Alex Caruso** | OKC | Jaylin Williams (02 Dec), Aday Mara (02 Dec), Nikola Topic (13 Dec), Jalen Williams (02 Mar), Cason Wallace (02 Mar), Chet Holmgren (02 Jan) | 2 | 25.0 | +4.6 | **37.0** † | 24.5 | 37.0 (2) | 28.2 (4) | 22.0 (10) | Free agent | 17% | 3 / 2 |
| **Aaron Nesmith** | IND | Quenton Jackson (01 Dec), Johnny Furphy (13 Dec), Ben Sheppard (02 Jan) | 1 | 35.0 | +5.1 | **37.0** † | 19.6 | 22.5 (2) | 20.8 (6) | 20.4 (12) | Free agent | 3% | 2 / 3 |
| **Kris Murray** | MEM | Zach Edey (01 Dec), Scotty Pippen Jr. (12 Dec), Cameron Boozer (21 Dec), Jerami Grant (12 Dec), GG Jackson (18 Jan) | 1 | 33.0 | +17.3 | **36.0** † | 13.7 | 31.5 (4) | 19.0 (8) | 14.9 (15) | Free agent | 1% | 3 / 1 |
| **Isaiah Joe** | DET | Cade Cunningham (02 Dec) | 4 | 26.5 | +4.5 | **33.2** | 23.4 | 36.7 (3) | 29.7 (6) | 29.7 (6) | Free agent | 15% | 3 / 1 |
| **Sidy Cissoko** | POR | Deni Avdija (01 Dec) | 2 | 31.5 | +3.2 | **31.0** † | 20.9 | 27.5 (4) | 25.1 (8) | 21.2 (16) | Free agent | 1% | 3 / 1 |
| **Terrence Shannon Jr.** | MIN | Rocco Zikarsky (04 Dec), LaMelo Ball (01 Dec), Donte DiVincenzo (03 Jan), Anthony Edwards (21 Dec) | 2 | 30.0 | +5.9 | **31.0** † | 22.1 | 24.2 (4) | 27.2 (8) | 21.9 (12) | Free agent | 7% | 3 / 2 |
| **Anthony Black** | ORL | Kevin Porter Jr. (02 Dec), Paolo Banchero (06 Dec), Jonathan Isaac (06 Dec), Noah Penda (06 Dec) | 9 | 33.1 | +4.2 | **30.9** | 33.9 | 10.0 (2) | 27.3 (6) | 33.4 (12) | Waivers | 62% | 2 / 2 |
| **Javonte Green** | DET | Cade Cunningham (02 Dec) | 4 | 27.0 | +10.0 | **30.5** | 17.3 | 26.3 (3) | 23.1 (7) | 18.0 (13) | Free agent | 1% | 3 / 1 |
| **Coby White** | CHA | Dennis Schroder (12 Dec), Kon Knueppel (12 Dec) | 9 | 23.6 | +5.6 | **29.3** | 25.0 | 44.3 (3) | 36.5 (6) | 25.0 (11) | Free agent | 65% | 2 / 3 |
| **Caleb Martin** (day to day, ESPN est. back 30 Nov) | DAL | Dereck Lively II (02 Dec) | 10 | 23.9 | +6.9 | **28.5** | 22.4 | 38.5 (2) | 33.0 (6) | 23.5 (13) | Free agent | 3% | 3 / 0 |
| **Charles Bassey** | GS | Stephen Curry (07 Dec), Kristaps Porzingis (02 Jan), Moses Moody (07 Dec), Jimmy Butler III (02 Jan) | 8 | 22.1 | +6.6 | **28.1** | 24.0 | 27.7 (3) | 29.7 (7) | 27.6 (14) | Free agent | 5% | 1 / 3 |
| **Jordan Poole** | NO | Trey Murphy III (02 Dec) | 6 | 26.3 | +4.6 | **27.0** | 23.7 | 34.3 (3) | 29.9 (7) | 26.0 (11) | Free agent | 23% | 2 / 3 |
| **Matas Buzelis** | CHI | Leonard Miller (01 Dec), Norman Powell (03 Dec), Josh Giddey (01 Dec), Caleb Wilson (13 Dec) | 1 | 35.0 | +4.4 | **27.0** † | 26.1 | 28.0 (3) | 32.1 (7) | 28.2 (13) | Free agent | 68% | 2 / 3 |
| **Allen Graves** (day to day, ESPN est. back 01 Dec) | TOR | RJ Barrett (13 Dec) | 5 | 30.2 | +15.6 | **27.0** | 16.7 | 18.3 (3) | 23.0 (7) | 15.6 (14) | Free agent | 1% | 2 / 3 |
| **Jordan Goodwin** | PHX | Mark Williams (03 Feb) | 10 | 21.6 | — | **26.5** | 25.8 | 23.5 (4) | 25.6 (8) | 25.3 (11) | Free agent | 2% | 3 / 2 |
| **Jahmai Mashack** | MEM | Zach Edey (01 Dec), Scotty Pippen Jr. (12 Dec), Cameron Boozer (21 Dec), Jerami Grant (12 Dec), GG Jackson (18 Jan) | 1 | 19.0 | +7.5 | **26.0** † | 6.9 | 13.0 (2) | 9.8 (6) | 6.9 (10) | Free agent | 0% | 3 / 1 |
| **Malik Monk** | SAC | Maxime Raynaud (02 Dec), Zach LaVine (02 Dec), Ben Simmons (01 Oct) | 3 | 23.0 | +8.7 | **26.0** | 15.8 | 24.7 (3) | 18.7 (7) | 18.8 (14) | Free agent | 10% | 3 / 2 |
| **Bones Hyland** | MIN | Rocco Zikarsky (04 Dec), LaMelo Ball (01 Dec), Donte DiVincenzo (03 Jan), Anthony Edwards (21 Dec) | 2 | 26.0 | +8.8 | **25.0** † | 21.1 | 27.8 (4) | 20.8 (8) | 23.1 (15) | Free agent | 5% | 3 / 2 |
| **Leaky Black** | SAC | Maxime Raynaud (02 Dec), Zach LaVine (02 Dec), Ben Simmons (01 Oct) | 3 | 22.7 | +8.0 | **25.0** | 17.0 | 13.0 (3) | 16.7 (7) | 18.7 (13) | Free agent | 0% | 3 / 2 |
| **Tristan da Silva** | ORL | Kevin Porter Jr. (02 Dec), Paolo Banchero (06 Dec), Jonathan Isaac (06 Dec), Noah Penda (06 Dec) | 8 | 28.6 | +7.2 | **24.6** | 25.3 | 28.0 (3) | 25.3 (7) | 25.6 (12) | Free agent | 11% | 2 / 2 |
| **Bennett Stirtz** | OKC | Jaylin Williams (02 Dec), Aday Mara (02 Dec), Nikola Topic (13 Dec), Jalen Williams (02 Mar), Cason Wallace (02 Mar), Chet Holmgren (02 Jan) | 4 | 23.0 | +4.0 | **24.0** | 17.2 | 19.0 (3) | 22.1 (7) | 21.3 (15) | Free agent | 1% | 3 / 2 |
| **Luguentz Dort** | ATL | Jock Landale (01 Dec), Asa Newell (17 Mar), CJ McCollum (19 Dec), Mouhamed Gueye (12 Dec) | 5 | 28.4 | +6.8 | **24.0** | 20.3 | 23.0 (2) | 20.3 (6) | 22.2 (13) | Free agent | 3% | 3 / 1 |
| **Obi Toppin** | IND | Quenton Jackson (01 Dec), Johnny Furphy (13 Dec), Ben Sheppard (02 Jan) | 1 | 22.0 | +3.2 | **23.0** † | 19.2 | 18.3 (3) | 14.3 (7) | 15.1 (12) | Free agent | 5% | 2 / 3 |
| **Christian Anderson** | CHA | Dennis Schroder (12 Dec), Kon Knueppel (12 Dec) | 9 | 20.2 | — | **22.7** | 14.9 | 37.7 (3) | 28.5 (6) | 20.4 (11) | Free agent | 2% | 2 / 3 |
| **Daeqwon Plowden** | SAC | Maxime Raynaud (02 Dec), Zach LaVine (02 Dec), Ben Simmons (01 Oct) | 1 | 24.0 | +19.8 | **22.0** † | 5.7 | 0.0 (1) | 7.7 (3) | 4.0 (8) | Free agent | 0% | 3 / 2 |
| **Josh Green** | UTAH | Svi Mykhailiuk (01 Dec), Lauri Markkanen (04 Jan), Jaren Jackson Jr. (14 Dec) | 1 | 29.0 | +7.8 | **21.0** † | 10.7 | 11.7 (3) | 15.0 (8) | 10.8 (16) | Free agent | 0% | 3 / 2 |
| **Goga Bitadze** | ORL | Kevin Porter Jr. (02 Dec), Paolo Banchero (06 Dec), Jonathan Isaac (06 Dec), Noah Penda (06 Dec) | 10 | 19.4 | +6.1 | **20.8** | 16.3 | 24.3 (3) | 20.6 (7) | 17.8 (13) | Free agent | 0% | 2 / 2 |
| **Rayan Rupert** | PHI | Joel Embiid (01 Dec), LeBron James (01 Dec), Dean Wade (01 Dec), Jaylen Brown (01 Dec), Dominick Barlow (01 Dec) | 1 | 27.0 | +24.0 | **20.0** † | 8.0 | 20.0 (1) | 10.0 (2) | 8.0 (4) | Free agent | 0% | 3 / 1 |
| **Pete Nance** | MIL | Jaime Jaquez Jr. (30 Nov) | 1 | 28.0 | +14.3 | **20.0** † | 11.2 | 9.0 (2) | 13.3 (3) | 11.2 (4) | Free agent | 0% | 3 / 2 |

## Injured and available, back soon

Free agents and waiver players ESPN expects back within 14 days, worth 25+ FP/g on their current, projected or last-season average.

- **Our IR slot:** taken by Kawhi Leonard. A stash costs a bench spot until it frees up.

| Player | NBA | Injury | ESPN est. | Days | Current FP/g | L7 | L15 | L30 | Projected | 2026 | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Kevin Porter Jr.** | ORL | Not Injury Related | 02 Dec | 2 | — | — | — | — | 33.1 | 44.1 | Free agent | 38% | 2 / 2 |
| **Zach Edey** | MEM | Left Ankle Soreness | 01 Dec | 1 | 24.2 | 22.0 (3) | 26.5 (6) | 23.3 (12) | 33.2 | 39.5 | Free agent | 38% | 3 / 1 |
| **Dejounte Murray** | NO | Ankle | 07 Dec | 7 | 30.6 | — | — | 20.8 (5) | 39.0 | 36.5 | Free agent | 70% | 2 / 3 |
| **Jaren Jackson Jr.** | UTAH | Right Knee | 14 Dec | 14 | 27.0 | — | — | — | 38.1 | 35.9 | Free agent | 55% | 3 / 2 |
| **Norman Powell** | CHI | Right Hamstring Strain | 03 Dec | 3 | 30.1 | — | 30.3 (3) | 29.7 (7) → 34.0 (6) | 36.0 | 33.0 | Free agent | 74% | 2 / 3 |
| **Kon Knueppel** | CHA | Left Hamstring Strain | 12 Dec | 12 | -2.0 | — | — | -2.0 (1) | 35.2 | 34.1 | Free agent | 76% | 2 / 3 |
| **Caleb Wilson** | CHI | Right Hand | 13 Dec | 13 | 34.9 | — | — | 27.2 (4) | 34.9 | — | Free agent | 77% | 2 / 3 |
| **Julian Reese** | NO | Right Knee | 01 Dec | 1 | 4.3 | — | 0.0 (1) | 4.3 (6) | — | 33.8 | Free agent | 0% | 2 / 3 |
| **DeMar DeRozan** | DEN | Back Spasms | 30 Nov | 0 | 15.3 | 15.0 (3) | 12.4 (7) | 13.3 (12) | 29.8 | 32.7 | Free agent | 50% | 3 / 2 |
| **Zach LaVine** | SAC | Right Knee Soreness | 02 Dec | 2 | 32.6 | 32.0 (1) | 32.2 (4) | 29.4 (11) | 32.0 | 28.3 | Waivers | 79% | 3 / 2 |
| **Jaime Jaquez Jr.** | MIL | Right Ankle | 30 Nov | 0 | 26.8 | 30.7 (3) | 21.6 (7) | 25.3 (15) | 28.2 | 31.3 | Free agent | 55% | 3 / 2 |
| **Aaron Gordon** | DEN | Rest | 30 Nov | 0 | 23.9 | 19.0 (3) | 25.0 (7) | 22.4 (13) | 28.9 | 31.0 | Free agent | 42% | 3 / 2 |
| **Scotty Pippen Jr.** | MEM | Back Soreness | 12 Dec | 12 | 14.2 | — | — | — | 30.6 | 27.1 | Free agent | 7% | 3 / 1 |
| **Mitchell Robinson** | BOS | Illness | 30 Nov | 0 | 18.6 | — | 15.7 (3) | 18.8 (9) | 30.3 | 28.2 | Free agent | 9% | 3 / 1 |
| **Tobias Harris** | SA | Left Calf Strain | 04 Dec | 4 | — | — | — | — | 30.1 | 28.0 | Free agent | 39% | 3 / 1 |
| **Duncan Robinson** | DET | Left Quadriceps Strain | 30 Nov | 0 | 29.8 | — | — | 29.5 (6) | 21.6 | 23.1 | Free agent | 34% | 3 / 1 |
| **Aday Mara** | OKC | Right Lower Leg Bruise | 02 Dec | 2 | 29.5 | — | 47.7 (3) | 35.5 (11) | — | — | Free agent | 25% | 3 / 2 |
| **Daniel Gafford** | DAL | Right Shoulder Stinger | 30 Nov | 0 | 28.6 | 30.0 (2) | 29.5 (6) | 26.6 (13) | 29.3 | 28.2 | Free agent | 37% | 3 / 0 |
| **Dominick Barlow** | PHI | Back | 01 Dec | 1 | 29.2 | 31.0 (3) | 29.2 (4) | 29.2 (4) | — | 22.0 | Free agent | 2% | 3 / 1 |
| **Jerami Grant** | MEM | Left Calf | 12 Dec | 12 | 20.3 | — | 14.3 (3) → 20.5 (2) | 21.4 (10) → 23.6 (9) | 27.0 | 28.8 | Free agent | 7% | 3 / 1 |
| **Maxime Raynaud** | SAC | Right Knee Dislocated | 02 Dec | 2 | — | — | — | — | — | 28.1 | Free agent | 2% | 3 / 2 |
| **Bennedict Mathurin** | NO | Left Foot Plantar Fasciitis | 30 Nov | 0 | 8.8 | — | — | 5.0 (7) | 25.1 | 27.6 | Free agent | 6% | 2 / 3 |
| **Dereck Lively II** | DAL | Right Foot Surgery | 02 Dec | 2 | — | — | — | — | 27.4 | 21.3 | Free agent | 4% | 3 / 0 |
| **Robert Williams III** | POR | Illness | 01 Dec | 1 | 24.0 | 24.0 (3) | 22.0 (6) | 22.4 (13) | 26.9 | 26.6 | Free agent | 3% | 3 / 1 |
| **Yves Missi** | NO | Left Knee Soreness | 02 Dec | 2 | 25.8 | 17.7 (3) | 21.4 (7) | 21.9 (8) | 24.7 | 22.5 | Free agent | 14% | 2 / 3 |
| **Jock Landale** | ATL | Right Toe Sprain | 01 Dec | 1 | 16.8 | — | — | 12.0 (3) → 18.0 (2) | — | 25.8 | Free agent | 0% | 3 / 1 |
| **Bradley Beal** | LAC | Right Knee Inflammation | 06 Dec | 6 | — | — | — | — | 25.6 | 10.5 | Free agent | 1% | 3 / 2 |
| **Keldon Johnson** | SA | Left Knee Soreness | 30 Nov | 0 | 20.2 | 15.0 (4) | 19.5 (8) | 19.8 (16) | 24.0 | 25.3 | Free agent | 9% | 3 / 1 |

## Yet to play this season

Injured players with no game yet this season, worth 25+ FP/g on ESPN's projection or last season, by expected return. None has played this season, so none has an L7, L15 or L30. Their value is last season and the projection. Our five-lowest floor is 33.5.

| Player | NBA | Injury | ESPN est. | Days | Projected FP/g (min) | 2026 FP/g (GP) | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---|---:|---|
| **Dereck Lively II** | DAL | Right Foot Surgery | 02 Dec | 2 | 27.4 (23.6) | 21.3 (7) | Free agent | 4% | 3 / 0 |
| **Kevin Porter Jr.** | ORL | Not Injury Related | 02 Dec | 2 | 33.1 (26.8) | 44.1 (38) | Free agent | 38% | 2 / 2 |
| **Maxime Raynaud** | SAC | Right Knee Dislocated | 02 Dec | 2 | — (—) | 28.1 (74) | Free agent | 2% | 3 / 2 |
| **Tobias Harris** | SA | Left Calf Strain | 04 Dec | 4 | 30.1 (30.5) | 28.0 (63) | Free agent | 39% | 3 / 1 |
| **Bradley Beal** | LAC | Right Knee Inflammation | 06 Dec | 6 | 25.6 (25.3) | 10.5 (6) | Free agent | 1% | 3 / 2 |
| **Jimmy Butler III** | GS | Right Knee Surgery | 02 Jan | 33 | 38.8 (32.4) | 41.6 (38) | Free agent | 27% | 1 / 3 |
| **Kristaps Porzingis** | GS | Illness | 02 Jan | 33 | 36.9 (27.7) | 32.3 (32) | Free agent | 30% | 1 / 3 |
| **Donte DiVincenzo** | MIN | Right Achilles Surgery | 03 Jan | 34 | 23.0 (24.1) | 29.4 (82) | Free agent | 2% | 3 / 2 |
| **Mark Williams** | PHX | Left Shoulder Surgery | 03 Feb | 65 | 31.0 (24.9) | 31.9 (60) | Free agent | 5% | 3 / 2 |
| **Shaedon Sharpe** | POR | Right Knee Surgery | 02 Mar | 92 | 24.8 (25.4) | 31.2 (50) | Free agent | 6% | 3 / 1 |

## Our injured players

- **Paul George** (BOS): Out, Rest; ESPN est. back 02 Dec.
- **Jamal Murray** (DEN): Day-To-Day, Rest; ESPN est. back 30 Nov.
- **Jalen Duren** (DET): Out, Right Hamstring Strain; ESPN est. back 02 Dec.
- **Cade Cunningham** (DET): Out, Knee; ESPN est. back 02 Dec.
- **Trey Murphy III** (NO): Out, Knee; ESPN est. back 02 Dec.
- **Kawhi Leonard** (TOR): Out, Left Knee Inflammation; ESPN est. back 07 Dec.

## Who takes the minutes, team by team

**†** marks FP/g without the absentees that rests on 1 or 2 games (small sample).

### NO

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Trey Murphy III | Knee | 02 Dec | 35.5 | 34.5 | **us** |
| Dejounte Murray | Ankle | 07 Dec | 32.4 | 30.6 | Free agent |
| Julian Reese | Right Knee | 01 Dec | 30.9 | 4.3 | Free agent |
| Bennedict Mathurin | Left Foot Plantar Fasciitis | 30 Nov | 30.0 | 8.8 | Free agent |
| Herbert Jones | Right Knee Tendinitis | 02 Dec | 28.4 | 15.8 | Free agent |
| Yves Missi | Left Knee Soreness | 02 Dec | 25.1 | 25.8 | Free agent |

Last 10 games: 6 game(s) without them, 4 with them. Split on Trey Murphy III alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Jordan Poole | PG/SG | 6 | 26.3 | +4.6 | 0 | **27.0** | 28.0 | 34.3 (3) | 29.9 (7) | 26.0 (11) | Free agent | 23% |
| Bryce McGowens | SG | 1 | 13.0 | +4.5 | 0 | **20.0** † | 11.0 | 11.0 (2) | 11.0 (2) | 10.9 (7) | Free agent | 0% |
| DeAndre Jordan | C | 3 | 12.7 | — | 1 | **14.3** | — | — | 13.0 (1) | 14.3 (3) | Free agent | 0% |
| Jaron Pierre Jr. | SG | 6 | 15.8 | +11.8 | 0 | **10.3** | 5.0 | — | 9.0 (4) | 9.6 (7) | Free agent | 0% |
| Karlo Matkovic | PF | 6 | 16.7 | +8.3 | 1 | **6.8** | 5.0 | 9.5 (2) | 4.7 (6) | 13.8 (15) | Free agent | 0% |

### DET

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Cade Cunningham | Knee | 02 Dec | 34.9 | 48.8 | **us** |
| Jalen Duren | Right Hamstring Strain | 02 Dec | 31.0 | 33.5 | **us** |
| Duncan Robinson | Left Quadriceps Strain | 30 Nov | 30.6 | 29.8 | Free agent |
| Kevin Huerter | Left Calf Bruise | 30 Nov | 27.1 | 22.5 | Free agent |
| Paul Reed | Right Wrist Sprain | 30 Nov | 25.9 | 32.5 | Lauri Birds |
| Taurean Prince | Right Knee Surgery | 26 Dec | 23.6 | 5.3 | Free agent |

Last 10 games: 4 game(s) without them, 6 with them. Split on Cade Cunningham alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Isaiah Joe | SG | 4 | 26.5 | +4.5 | 1 | **33.2** | 22.5 | 36.7 (3) | 29.7 (6) | 29.7 (6) | Free agent | 15% |
| Javonte Green | SF | 4 | 27.0 | +10.0 | 3 | **30.5** | 11.5 | 26.3 (3) | 23.1 (7) | 18.0 (13) | Free agent | 1% |
| Elijah Harkless | SG | 4 | 16.8 | +13.8 | 0 | **20.8** | 1.5 | 21.7 (3) | 17.4 (5) | 14.3 (6) | Free agent | 0% |
| Ronald Holland II | SF/PF | 3 | 19.0 | +3.8 | 0 | **19.7** | 12.5 | 19.7 (3) | 16.8 (4) | 14.2 (10) | Free agent | 1% |

### POR

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Deni Avdija | Right Leg | 01 Dec | 33.7 | 43.3 | Snow Time Lakers |
| Damian Lillard | Right Calf Soreness | 01 Dec | 31.4 | 31.4 | Matt Wright's Foxies |
| Shaedon Sharpe | Right Knee Surgery | 02 Mar | 29.4 | 31.2 | Free agent |
| Vit Krejci | Left Ankle | 12 Jan | 25.7 | 7.0 | Free agent |
| Robert Williams III | Illness | 01 Dec | 20.0 | 24.0 | Free agent |
| Chris Youngblood | Right Heel Bruise | 05 Dec | 13.5 | 10.5 | Free agent |

Last 10 games: 2 game(s) without them, 8 with them. Split on Deni Avdija alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Sidy Cissoko | SG | 2 | 31.5 | +3.2 | 2 | **31.0** † | 21.2 | 27.5 (4) | 25.1 (8) | 21.2 (16) | Free agent | 1% |
| Jayson Kent | PF | 2 | 22.0 | +12.0 | 2 | **13.0** † | 6.0 | 6.3 (3) | 8.0 (7) | 8.2 (9) | Free agent | 0% |
| Branden Carlson | C | 2 | 12.0 | +4.0 | 0 | **3.5** † | 4.1 | -1.3 (3) | 3.3 (7) | 5.0 (13) | Free agent | 0% |
| Yang Hansen (day to day, ESPN est. back 01 Dec) | C | 1 | 12.0 | +7.0 | 0 | **0.0** † | 6.3 | 5.0 (2) | 4.8 (4) | 6.9 (9) | Free agent | 0% |

### DEN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jamal Murray | Rest | 30 Nov | 36.7 | 48.3 | **us** |
| Christian Braun | Illness | 30 Nov | 33.3 | 33.9 | Team Nic Kerr |
| DeMar DeRozan | Back Spasms | 30 Nov | 31.3 | 15.3 | Free agent |
| Aaron Gordon | Rest | 30 Nov | 29.3 | 23.9 | Free agent |
| Spencer Jones | Left Thumb Sprain | 02 Dec | 22.2 | 9.3 | Free agent |

Last 10 games: 0 game(s) without them, 10 with them.

No game yet without them. Same-position teammates by current minutes: Cameron Johnson (SF/PF, 29.1 min, 24.7 FP/g, Free agent), Trevon Brazile (SF/PF, 16.4 min, 14.6 FP/g, Free agent), Julian Strawther (SF, 16.0 min, 12.5 FP/g, Free agent), Bryce Hopkins (SF, 13.0 min, 7.9 FP/g, Free agent).

### PHI

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jaylen Brown | Left Hamstring | 01 Dec | 34.4 | 38.5 | Snow Time Lakers |
| LeBron James | Back | 01 Dec | 33.1 | 42.0 | Cream Abdul-Yammar |
| Joel Embiid | Right Foot Plantar Fasciitis | 01 Dec | 31.7 | 39.5 | Dr White Slong |
| Dean Wade | Hamstring | 01 Dec | 26.7 | 19.5 | Free agent |
| Dominick Barlow | Back | 01 Dec | 23.7 | 29.2 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Rayan Rupert | SG | 1 | 27.0 | +24.0 | 0 | **20.0** † | 2.5 | 20.0 (1) | 10.0 (2) | 8.0 (4) | Free agent | 0% |
| Adem Bona | C | 1 | 27.0 | +16.3 | 1 | **19.0** † | 11.3 | 13.2 (4) | 13.2 (4) | 13.9 (7) | Free agent | 0% |
| Jabari Walker | PF | 1 | 23.0 | +4.7 | 1 | **17.0** † | 18.9 | 16.8 (4) | 20.0 (8) | 17.9 (14) | Free agent | 0% |
| Labaron Philon Jr. | PG/SG | 1 | 21.0 | +14.6 | 0 | **9.0** † | 5.8 | 6.7 (3) | 7.1 (7) | 5.0 (12) | Free agent | 1% |
| Justin Edwards | SF | 1 | 12.0 | +6.0 | 0 | **7.0** † | 2.0 | 6.0 (3) | 5.0 (4) | 2.9 (9) | Free agent | 0% |

### OKC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jalen Williams | Left Leg Fracture | 02 Mar | 32.8 | 26.3 | Free agent |
| Chet Holmgren | Right Knee | 02 Jan | 30.0 | 40.0 | Free agent |
| Cason Wallace | Left Shoulder Surgery | 02 Mar | 26.6 | 18.7 | Free agent |
| Aday Mara | Right Lower Leg Bruise | 02 Dec | 22.4 | 29.5 | Free agent |
| Jaylin Williams | Back Spasms | 02 Dec | 19.7 | 8.1 | Free agent |
| Nikola Topic | Left Hip Strain | 13 Dec | 16.1 | 5.7 | Free agent |

Last 10 games: 4 game(s) without them, 6 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Alex Caruso | PG/SG | 2 | 25.0 | +4.6 | 0 | **37.0** † | 19.2 | 37.0 (2) | 28.2 (4) | 22.0 (10) | Free agent | 17% |
| Bennett Stirtz | PG | 4 | 23.0 | +4.0 | 2 | **24.0** | 17.7 | 19.0 (3) | 22.1 (7) | 21.3 (15) | Free agent | 1% |
| Micah Peavy | SF | 4 | 26.0 | +12.2 | 4 | **18.2** | 5.8 | 15.3 (3) | 15.3 (6) | 13.0 (13) | Free agent | 0% |

### MEM

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Cameron Boozer | Right Ankle Sprain | 21 Dec | 31.7 | 38.9 | Free agent |
| Jerami Grant | Left Calf | 12 Dec | 29.8 | 20.3 | Free agent |
| Zach Edey | Left Ankle Soreness | 01 Dec | 26.4 | 24.2 | Free agent |
| Scotty Pippen Jr. | Back Soreness | 12 Dec | 25.1 | 14.2 | Free agent |
| GG Jackson | Left Foot Surgery | 18 Jan | 23.0 | 12.4 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Kris Murray | PF | 1 | 33.0 | +17.3 | 1 | **36.0** † | 15.8 | 31.5 (4) | 19.0 (8) | 14.9 (15) | Free agent | 1% |
| Jahmai Mashack | SG | 1 | 19.0 | +7.5 | 0 | **26.0** † | 5.5 | 13.0 (2) | 9.8 (6) | 6.9 (10) | Free agent | 0% |

### SA

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Victor Wembanyama | Back | 02 Dec | 32.5 | 73.5 | Cream Abdul-Yammar |
| Dylan Harper | Left Hip | 02 Dec | 30.9 | 36.0 | Melbourne poopoo |
| Tobias Harris | Left Calf Strain | 04 Dec | 30.5 | 28.0 | Free agent |
| Keldon Johnson | Left Knee Soreness | 30 Nov | 25.1 | 20.2 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them. Split on Victor Wembanyama alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Stephon Castle | PG/SG | 1 | 37.0 | +5.6 | 1 | **59.0** † | 43.0 | 49.2 (4) | 45.4 (8) | 37.9 (16) | Melbourne poopoo | 97% |
| Luke Kornet | C | 1 | 29.0 | +15.8 | 1 | **45.0** † | 13.2 | 20.8 (4) | 14.8 (8) | 16.2 (16) | Free agent | 1% |
| Devin Vassell | SG/SF | 1 | 34.0 | +3.4 | 1 | **33.0** † | 24.2 | 25.5 (4) | 26.9 (8) | 25.9 (14) | Team Nic Kerr | 42% |
| Tarris Reed Jr. | C | 1 | 15.0 | +8.8 | 0 | **25.0** † | 4.5 | 12.5 (2) | 9.3 (3) | 8.6 (9) | Free agent | 0% |
| Ja'Kobi Gillespie | PG | 1 | 15.0 | +8.0 | 0 | **18.0** † | 0.0 | 9.0 (2) | 9.0 (2) | 9.0 (2) | Free agent | 0% |

### GS

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jimmy Butler III | Right Knee Surgery | 02 Jan | 32.4 | 41.6 | Free agent |
| Stephen Curry | Right Abdomen | 07 Dec | 32.0 | 44.4 | Lauri Birds |
| Kristaps Porzingis | Illness | 02 Jan | 27.7 | 32.3 | Free agent |
| Moses Moody | Left Knee Surgery | 07 Dec | 25.7 | 24.8 | Free agent |

Last 10 games: 8 game(s) without them, 2 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Charles Bassey | C | 8 | 22.1 | +6.6 | 6 | **28.1** | 28.5 | 27.7 (3) | 29.7 (7) | 27.6 (14) | Free agent | 5% |
| Brandon Williams | PG/SG | 3 | 13.3 | +11.3 | 0 | **16.7** | 5.0 | 16.7 (3) | 16.7 (3) | 18.3 (7) | Free agent | 1% |
| Gary Payton II | SG | 8 | 15.0 | — | 0 | **13.5** | — | 15.7 (3) | 15.3 (7) | 12.7 (12) | Free agent | 0% |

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
| Buddy Hield | SG/SF | 1 | 32.0 | +7.0 | 1 | **53.0** † | 29.8 | 36.3 (3) | 33.0 (7) | 29.4 (11) | Free agent | 8% |
| Tre Jones | PG | 1 | 36.0 | +14.9 | 1 | **45.0** † | 26.7 | 37.3 (3) | 32.4 (7) | 26.2 (13) | Free agent | 11% |
| Matas Buzelis | SF/PF | 1 | 35.0 | +4.4 | 1 | **27.0** † | 30.3 | 28.0 (3) | 32.1 (7) | 28.2 (13) | Free agent | 68% |
| Patrick Williams | PF | 1 | 24.0 | +4.3 | 0 | **19.0** † | 17.1 | 17.7 (3) | 10.6 (7) | 16.6 (12) | Free agent | 1% |
| Dailyn Swain | SF | 1 | 12.0 | +8.0 | 0 | **10.0** † | 0.5 | 10.0 (1) | 3.7 (3) | 4.5 (4) | Free agent | 0% |

### MIN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Anthony Edwards | Right Knee Surgery | 21 Dec | 35.8 | 52.5 | Melbourne poopoo |
| LaMelo Ball | Left Ankle | 01 Dec | 32.9 | 34.4 | Cream Abdul-Yammar |
| Donte DiVincenzo | Right Achilles Surgery | 03 Jan | 30.5 | 29.4 | Free agent |
| Rocco Zikarsky | Left Ankle Sprain | 04 Dec | 7.4 | 0.0 | Free agent |

Last 10 games: 2 game(s) without them, 8 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Ayo Dosunmu | PG/SG | 2 | 37.5 | +5.0 | 2 | **67.0** † | 30.8 | 50.2 (4) | 38.5 (8) | 40.7 (15) | Cream Abdul-Yammar | 86% |
| Terrence Shannon Jr. | SG | 2 | 30.0 | +5.9 | 2 | **31.0** † | 23.4 | 24.2 (4) | 27.2 (8) | 21.9 (12) | Free agent | 7% |
| Jonathan Kuminga | SF/PF | 2 | 36.0 | +4.9 | 2 | **28.0** † | 25.9 | 24.5 (4) | 26.4 (7) | 26.9 (14) | Dr White Slong | 61% |
| Bones Hyland | PG | 2 | 26.0 | +8.8 | 0 | **25.0** † | 23.6 | 27.8 (4) | 20.8 (8) | 23.1 (15) | Free agent | 5% |
| 4592979 |  | 2 | 12.0 | +9.0 | 0 | **8.5** † | 4.5 | — | — | — | — | 0% |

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
| Anthony Black | PG/SG | 9 | 33.1 | +4.2 | 8 | **30.9** | 28.2 | 10.0 (2) | 27.3 (6) | 33.4 (12) | Waivers | 62% |
| Tristan da Silva | SF/PF | 8 | 28.6 | +7.2 | 1 | **24.6** | 17.2 | 28.0 (3) | 25.3 (7) | 25.6 (12) | Free agent | 11% |
| Goga Bitadze | C | 10 | 19.4 | +6.1 | 2 | **20.8** | 16.8 | 24.3 (3) | 20.6 (7) | 17.8 (13) | Free agent | 0% |

### UTAH

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Lauri Markkanen | Right Hand Fracture | 04 Jan | 34.4 | 32.5 | Free agent |
| Jaren Jackson Jr. | Right Knee | 14 Dec | 31.4 | 27.0 | Free agent |
| Svi Mykhailiuk | Left Calf Strain | 01 Dec | 23.1 | 13.8 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Keyonte George | PG/SG | 1 | 39.0 | +4.3 | 1 | **62.0** † | 35.1 | 40.7 (3) | 38.8 (8) | 35.9 (15) | Cream Abdul-Yammar | 90% |
| Jusuf Nurkic | C | 1 | 21.0 | +3.0 | 1 | **60.0** † | 36.0 | 48.0 (2) | 48.0 (2) | 48.0 (2) | **us** | 35% |
| Ace Bailey | SF/PF | 1 | 34.0 | +5.1 | 1 | **32.0** † | 28.7 | 28.7 (3) | 26.2 (8) | 27.2 (16) | Dr White Slong | 64% |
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
| Jakob Poeltl | C | 5 | 30.2 | +5.6 | 5 | **38.6** | 26.6 | 39.3 (3) | 33.1 (7) | 33.7 (12) | Free agent | 41% |
| Allen Graves (day to day, ESPN est. back 01 Dec) | SF | 5 | 30.2 | +15.6 | 4 | **27.0** | 12.6 | 18.3 (3) | 23.0 (7) | 15.6 (14) | Free agent | 1% |
| Jamison Battle | SF | 5 | 22.0 | +3.2 | 1 | **19.8** | 14.8 | 15.7 (3) | 14.1 (7) | 17.0 (14) | Free agent | 0% |

### ATL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| CJ McCollum | Left Calf Strain | 19 Dec | 30.2 | 28.9 | Free agent |
| Jock Landale | Right Toe Sprain | 01 Dec | 22.2 | 16.8 | Free agent |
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

Last 10 games: 3 game(s) without them, 7 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Malik Monk | PG/SG | 3 | 23.0 | +8.7 | 1 | **26.0** | 11.9 | 24.7 (3) | 18.7 (7) | 18.8 (14) | Free agent | 10% |
| Leaky Black | SF | 3 | 22.7 | +8.0 | 0 | **25.0** | 11.0 | 13.0 (3) | 16.7 (7) | 18.7 (13) | Free agent | 0% |
| Daeqwon Plowden | SG | 1 | 24.0 | +19.8 | 0 | **22.0** † | 1.2 | 0.0 (1) | 7.7 (3) | 4.0 (8) | Free agent | 0% |
| Emanuel Sharp | SG | 3 | 24.7 | +11.7 | 2 | **16.3** | 8.0 | 11.7 (3) | 10.7 (7) | 11.5 (14) | Free agent | 0% |
| Gabe Vincent | PG | 1 | 13.0 | +10.0 | 0 | **11.0** † | -2.0 | 4.5 (2) | 4.5 (2) | 4.5 (2) | Free agent | 0% |

### MIL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jaime Jaquez Jr. | Right Ankle | 30 Nov | 28.3 | 26.8 | Free agent |
| Myles Turner | Right Knee Sprain | 12 Jan | 27.4 | 28.2 | Free agent |
| Kasparas Jakucionis | Left Ankle | 02 Dec | 22.6 | 17.9 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them. Split on Jaime Jaquez Jr. alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Kel'el Ware | C | 1 | 31.0 | +9.3 | 0 | **67.0** † | 29.9 | 41.8 (4) | 34.4 (8) | 27.0 (16) | **us** | 58% |
| Ousmane Dieng | SF | 1 | 28.0 | +16.5 | 0 | **57.0** † | 12.0 | 57.0 (1) | 57.0 (1) | 15.6 (7) | Free agent | 1% |
| Ryan Rollins | PG/SG | 1 | 38.0 | +13.3 | 1 | **49.0** † | 22.4 | 27.5 (4) | 27.8 (6) | 25.1 (14) | Free agent | 48% |
| Brayden Burries | SG | 1 | 37.0 | +11.6 | 1 | **45.0** † | 28.9 | 31.5 (4) | 33.9 (8) | 29.1 (16) | Lauri Birds | 24% |
| Pete Nance | PF | 1 | 28.0 | +14.3 | 0 | **20.0** † | 8.3 | 9.0 (2) | 13.3 (3) | 11.2 (4) | Free agent | 0% |

### DAL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Dereck Lively II | Right Foot Surgery | 02 Dec | 23.6 | 21.3 | Free agent |
| Daniel Gafford | Right Shoulder Stinger | 30 Nov | 22.5 | 28.6 | Free agent |
| Caleb Martin | Left Ankle Sprain | 30 Nov | 22.0 | 22.4 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection. Split on Dereck Lively II alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Caleb Martin (day to day, ESPN est. back 30 Nov) | SG | 10 | 23.9 | +6.9 | 10 | **28.5** | 12.4 | 38.5 (2) | 33.0 (6) | 23.5 (13) | Free agent | 3% |

### CHA

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Kon Knueppel | Left Hamstring Strain | 12 Dec | 34.2 | -2.0 | Free agent |
| Dennis Schroder | Left Hamstring Strain | 12 Dec | 30.0 | 19.1 | Free agent |

Last 10 games: 9 game(s) without them, 1 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Moussa Diabate | PF/C | 6 | 33.2 | +4.2 | 6 | **40.8** | 15.0 | 46.5 (2) | 43.8 (5) | 37.8 (9) | Team Nic Kerr | 54% |
| Coby White | PG/SG | 9 | 23.6 | +5.6 | 9 | **29.3** | 8.0 | 44.3 (3) | 36.5 (6) | 25.0 (11) | Free agent | 65% |
| Brandon Miller | SG/SF | 7 | 29.3 | +3.3 | 7 | **24.9** | 2.0 | 26.7 (3) | 27.0 (6) | 24.8 (10) | Matt Wright's Foxies | 86% |
| Christian Anderson | PG | 9 | 20.2 | — | 0 | **22.7** | — | 37.7 (3) | 28.5 (6) | 20.4 (11) | Free agent | 2% |
| Tidjane Salaun | PF | 8 | 13.1 | +3.1 | 0 | **9.8** | 13.0 | 11.0 (2) | 6.6 (5) | 10.6 (11) | Free agent | 0% |

### IND

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Quenton Jackson | Personal | 01 Dec | 21.6 | 22.6 | Free agent |
| Ben Sheppard | Left Knee | 02 Jan | 21.4 | 5.0 | Free agent |
| Johnny Furphy | Right Knee Surgery | 13 Dec | 18.3 | 14.2 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Ivica Zubac | C | 1 | 34.0 | +7.4 | 1 | **45.0** † | 31.4 | 33.7 (3) | 31.3 (7) | 30.6 (12) | Lauri Birds | 70% |
| Kelly Oubre Jr. | SG/SF | 1 | 37.0 | +11.0 | 1 | **43.0** † | 29.2 | 35.0 (3) | 30.4 (7) | 27.7 (12) | Free agent | 13% |
| Aaron Nesmith | SG/SF | 1 | 35.0 | +5.1 | 1 | **37.0** † | 18.5 | 22.5 (2) | 20.8 (6) | 20.4 (12) | Free agent | 3% |
| Obi Toppin | PF | 1 | 22.0 | +3.2 | 0 | **23.0** † | 14.0 | 18.3 (3) | 14.3 (7) | 15.1 (12) | Free agent | 5% |
| Andrew Nembhard | PG/SG | 1 | 38.0 | +6.0 | 1 | **18.0** † | 29.3 | 26.3 (3) | 25.2 (5) | 28.6 (11) | Matt Wright's Foxies | 68% |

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

### BOS

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Paul George | Rest | 02 Dec | 33.2 | 38.5 | **us** |
| Mitchell Robinson | Illness | 30 Nov | 25.4 | 18.6 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Jayson Tatum | SF/PF | 1 | 38.0 | +3.1 | 1 | **48.0** † | 45.2 | 49.0 (3) | 46.9 (7) | 46.1 (13) | Snow Time Lakers | 100% |
| Neemias Queta | C | 1 | 30.0 | +4.5 | 1 | **25.0** † | 34.0 | 37.0 (3) | 34.4 (7) | 31.0 (14) | **us** | 30% |
| Mike Conley | PG | 1 | 16.0 | +3.5 | 0 | **21.0** † | 30.5 | 15.0 (1) | 27.3 (3) | 16.3 (6) | Free agent | 0% |
| Luka Garza | C | 1 | 17.0 | +3.4 | 0 | **17.0** † | 10.0 | 11.3 (3) | 11.9 (8) | 15.7 (15) | Free agent | 0% |
| Hugo Gonzalez | SF | 1 | 22.0 | +8.2 | 1 | **10.0** † | 11.8 | 9.3 (3) | 10.4 (8) | 11.2 (15) | Free agent | 0% |

### WSH

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jamir Watkins | Left Knee Surgery | 02 Apr | 20.6 | 19.4 | Free agent |
| Justin Champagnie | Right Foot | 25 Feb | 20.0 | 25.0 | Free agent |
| Tristan Vukcevic | Left Hip Pinched Nerve | 03 Dec | 13.8 | 17.3 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| AJ Dybantsa | SF | 10 | 36.2 | +4.0 | 10 | **33.3** | 32.9 | 38.0 (2) | 38.4 (7) | 31.9 (14) | Dr White Slong | 87% |
| Kyshawn George | SG/SF | 10 | 34.7 | +5.3 | 10 | **33.2** | 30.2 | 37.5 (2) | 35.9 (7) | 37.9 (14) | Snow Time Lakers | 82% |

### NY

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Josh Hart | Left Calf | 01 Dec | 31.5 | 27.4 | Dr White Slong |
| Andre Drummond | Concussion | 02 Dec | 19.6 | 17.1 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| James Wiseman | C | 1 | 15.0 | +3.0 | 0 | **24.0** † | 14.8 | 18.0 (3) | 16.6 (5) | 17.4 (7) | Free agent | 0% |
| Pacome Dadiet | SF | 1 | 19.0 | +6.2 | 0 | **14.0** † | 10.6 | 16.0 (3) | 13.4 (5) | 10.5 (8) | Free agent | 0% |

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

### BKN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Nolan Traore | Right Hamstring Strain | 27 Jan | 25.0 | 24.9 | Free agent |
| Moritz Wagner | Left Knee Soreness | 02 Dec | 17.1 | 18.8 | Free agent |

Last 10 games: 2 game(s) without them, 8 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| 4702670 |  | 2 | 20.5 | +10.0 | 0 | **18.0** † | 11.0 | — | — | — | — | 0% |
| Keon Ellis | SG/SF | 2 | 20.5 | +4.5 | 0 | **11.5** † | 14.5 | 13.0 (4) | 12.6 (7) | 12.3 (13) | Free agent | 1% |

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
| Ben Simmons | SAC | Out | Right Achilles Surgery | 01 Oct | 305 | Free agent |
| Ariel Hukporti | PHI | Out | Right Achilles Surgery | 01 Oct | 305 | Free agent |
| Henri Veesaar | ATL | Out | Right Knee | 01 Jul | 213 | Free agent |
| Jamir Watkins | WSH | Out | Left Knee Surgery | 02 Apr | 123 | Free agent |
| Asa Newell | ATL | Out | Left Toe | 17 Mar | 107 | Free agent |
| Shaedon Sharpe | POR | Out | Right Knee Surgery | 02 Mar | 92 | Free agent |
| Jordan Miller | LAC | Out | Left Shoulder Surgery | 02 Mar | 92 | Free agent |
| Jalen Williams | OKC | Out | Left Leg Fracture | 02 Mar | 92 | Free agent |
| Cason Wallace | OKC | Out | Left Shoulder Surgery | 02 Mar | 92 | Free agent |
| Justin Champagnie | WSH | Out | Right Foot | 25 Feb | 87 | Free agent |
| Mark Williams | PHX | Out | Left Shoulder Surgery | 03 Feb | 65 | Free agent |
| Thomas Sorber | OKC | Out | Knee | 31 Jan | 62 | Free agent |
| Nolan Traore | BKN | Out | Right Hamstring Strain | 27 Jan | 58 | Free agent |
| Richie Saunders | MEM | Out | Right Knee Surgery | 18 Jan | 49 | Free agent |
| GG Jackson | MEM | Out | Left Foot Surgery | 18 Jan | 49 | Free agent |
| Vit Krejci | POR | Out | Left Ankle | 12 Jan | 43 | Free agent |
| Myles Turner | MIL | Out | Right Knee Sprain | 12 Jan | 43 | Free agent |
| Lauri Markkanen | UTAH | Out | Right Hand Fracture | 04 Jan | 35 | Free agent |
| Donte DiVincenzo | MIN | Out | Right Achilles Surgery | 03 Jan | 34 | Free agent |
| Kristaps Porzingis | GS | Out | Illness | 02 Jan | 33 | Free agent |
| Jimmy Butler III | GS | Out | Right Knee Surgery | 02 Jan | 33 | Free agent |
| Chet Holmgren | OKC | Out | Right Knee | 02 Jan | 33 | Free agent |
| Ben Sheppard | IND | Out | Left Knee | 02 Jan | 33 | Free agent |
| Taurean Prince | DET | Out | Right Knee Surgery | 26 Dec | 26 | Free agent |
| Cameron Boozer | MEM | Out | Right Ankle Sprain | 21 Dec | 21 | Free agent |
| Anthony Edwards | MIN | Out | Right Knee Surgery | 21 Dec | 21 | Melbourne poopoo |
| CJ McCollum | ATL | Out | Left Calf Strain | 19 Dec | 19 | Free agent |
| Nae'Qwan Tomlin | CLE | Out | Back | 15 Dec | 15 | Free agent |
| Sergio de Larrea | DAL | Out | Right Knee Strain | 14 Dec | 14 | Free agent |
| Jaren Jackson Jr. | UTAH | Out | Right Knee | 14 Dec | 14 | Free agent |
| RJ Barrett | TOR | Out | Right Hamstring Strain | 13 Dec | 13 | Dr White Slong |
| Nikola Topic | OKC | Out | Left Hip Strain | 13 Dec | 13 | Free agent |
| Johnny Furphy | IND | Out | Right Knee Surgery | 13 Dec | 13 | Free agent |
| Ebuka Okorie | DET | Out | Left Oblique Strain | 13 Dec | 13 | Free agent |
| Caleb Wilson | CHI | Out | Right Hand | 13 Dec | 13 | Free agent |
| Scotty Pippen Jr. | MEM | Out | Back Soreness | 12 Dec | 12 | Free agent |
| Mouhamed Gueye | ATL | Out | Left Foot Fracture | 12 Dec | 12 | Free agent |
| Kon Knueppel | CHA | Out | Left Hamstring Strain | 12 Dec | 12 | Free agent |
| Jerami Grant | MEM | Out | Left Calf | 12 Dec | 12 | Free agent |
| Felix Okpara | WSH | Suspension | Suspension | 12 Dec | 12 | Free agent |
| Dennis Schroder | CHA | Out | Left Hamstring Strain | 12 Dec | 12 | Free agent |
| Jaylen Clark | MIN | Out | Right Hamstring Strain | 10 Dec | 10 | Free agent |
| Evan Mobley | CLE | Out | Left Toe Sprain | 10 Dec | 10 | Matt Wright's Foxies |
| Stephen Curry | GS | Out | Right Abdomen | 07 Dec | 7 | Lauri Birds |
| Moses Moody | GS | Out | Left Knee Surgery | 07 Dec | 7 | Free agent |
| Kawhi Leonard | TOR | Out | Left Knee Inflammation | 07 Dec | 7 | **us** |
| Dejounte Murray | NO | Out | Ankle | 07 Dec | 7 | Free agent |
| Paolo Banchero | ORL | Out | Right Ankle Sprain | 06 Dec | 6 | Dr White Slong |
| Noah Penda | ORL | Out | Right Hamstring Strain | 06 Dec | 6 | Free agent |
| Jonathan Isaac | ORL | Out | Left Knee | 06 Dec | 6 | Free agent |
| Izaiyah Nelson | ORL | Out | Left Ankle Surgery | 06 Dec | 6 | Free agent |
| Bradley Beal | LAC | Out | Right Knee Inflammation | 06 Dec | 6 | Free agent |
| Chris Youngblood | POR | Out | Right Heel Bruise | 05 Dec | 5 | Free agent |
| Tobias Harris | SA | Out | Left Calf Strain | 04 Dec | 4 | Free agent |
| Tarik Biberovic | DAL | Out | Right Heel Inflammation | 04 Dec | 4 | Free agent |
| Rocco Zikarsky | MIN | Day-To-Day | Left Ankle Sprain | 04 Dec | 4 | Free agent |
| Jayden Quaintance | SA | Out | Right Knee Surgery | 04 Dec | 4 | Free agent |
| Tristan Vukcevic | WSH | Out | Left Hip Pinched Nerve | 03 Dec | 3 | Free agent |
| Norman Powell | CHI | Out | Right Hamstring Strain | 03 Dec | 3 | Free agent |
| Zach LaVine | SAC | Out | Right Knee Soreness | 02 Dec | 2 | Waivers |
| Yves Missi | NO | Out | Left Knee Soreness | 02 Dec | 2 | Free agent |
| Victor Wembanyama | SA | Out | Back | 02 Dec | 2 | Cream Abdul-Yammar |
| Trey Murphy III | NO | Out | Knee | 02 Dec | 2 | **us** |
| Tobi Lawal | DAL | Out | Right Groin Strain | 02 Dec | 2 | Free agent |
| Spencer Jones | DEN | Out | Left Thumb Sprain | 02 Dec | 2 | Free agent |
| Paul George | BOS | Out | Rest | 02 Dec | 2 | **us** |
| Moritz Wagner | BKN | Out | Left Knee Soreness | 02 Dec | 2 | Free agent |
| Maxime Raynaud | SAC | Out | Right Knee Dislocated | 02 Dec | 2 | Free agent |
| Kevin Porter Jr. | ORL | Day-To-Day | Not Injury Related | 02 Dec | 2 | Free agent |
| Kasparas Jakucionis | MIL | Out | Left Ankle | 02 Dec | 2 | Free agent |
| Jaylin Williams | OKC | Out | Back Spasms | 02 Dec | 2 | Free agent |
| Jalen Duren | DET | Out | Right Hamstring Strain | 02 Dec | 2 | **us** |
| Herbert Jones | NO | Out | Right Knee Tendinitis | 02 Dec | 2 | Free agent |
| Dylan Harper | SA | Out | Left Hip | 02 Dec | 2 | Melbourne poopoo |
| Dereck Lively II | DAL | Out | Right Foot Surgery | 02 Dec | 2 | Free agent |
| Cade Cunningham | DET | Out | Knee | 02 Dec | 2 | **us** |
| Andre Drummond | NY | Day-To-Day | Concussion | 02 Dec | 2 | Free agent |
| Aday Mara | OKC | Out | Right Lower Leg Bruise | 02 Dec | 2 | Free agent |
| Zach Edey | MEM | Day-To-Day | Left Ankle Soreness | 01 Dec | 1 | Free agent |
| Yanic Konan Niederhauser | LAC | Day-To-Day | Right Toe Soreness | 01 Dec | 1 | Free agent |
| Yang Hansen | POR | Day-To-Day | Left Ankle Sprain | 01 Dec | 1 | Free agent |
| Svi Mykhailiuk | UTAH | Day-To-Day | Left Calf Strain | 01 Dec | 1 | Free agent |
| Robert Williams III | POR | Day-To-Day | Illness | 01 Dec | 1 | Free agent |
| Quenton Jackson | IND | Day-To-Day | Personal | 01 Dec | 1 | Free agent |
| Leonard Miller | CHI | Day-To-Day | Right Hamstring Soreness | 01 Dec | 1 | Free agent |
| LeBron James | PHI | Day-To-Day | Back | 01 Dec | 1 | Cream Abdul-Yammar |
| LaMelo Ball | MIN | Day-To-Day | Left Ankle | 01 Dec | 1 | Cream Abdul-Yammar |
| Julian Reese | NO | Day-To-Day | Right Knee | 01 Dec | 1 | Free agent |
| Josh Hart | NY | Day-To-Day | Left Calf | 01 Dec | 1 | Dr White Slong |
| Josh Giddey | CHI | Day-To-Day | Right Ankle Soreness | 01 Dec | 1 | Cream Abdul-Yammar |
| Joel Embiid | PHI | Day-To-Day | Right Foot Plantar Fasciitis | 01 Dec | 1 | Dr White Slong |
| Jock Landale | ATL | Out | Right Toe Sprain | 01 Dec | 1 | Free agent |
| Jaylen Brown | PHI | Day-To-Day | Left Hamstring | 01 Dec | 1 | Snow Time Lakers |
| Isaiah Crawford | HOU | Out | Left Knee | 01 Dec | 1 | Free agent |
| Dominick Barlow | PHI | Day-To-Day | Back | 01 Dec | 1 | Free agent |
| Deni Avdija | POR | Day-To-Day | Right Leg | 01 Dec | 1 | Snow Time Lakers |
| Dean Wade | PHI | Day-To-Day | Hamstring | 01 Dec | 1 | Free agent |
| Damian Lillard | POR | Day-To-Day | Right Calf Soreness | 01 Dec | 1 | Matt Wright's Foxies |
| Allen Graves | TOR | Day-To-Day | Left Hip | 01 Dec | 1 | Free agent |
| Paul Reed | DET | Day-To-Day | Right Wrist Sprain | 30 Nov | 0 | Lauri Birds |
| Mitchell Robinson | BOS | Out | Illness | 30 Nov | 0 | Free agent |
| Kevin Huerter | DET | Day-To-Day | Left Calf Bruise | 30 Nov | 0 | Free agent |
| Keldon Johnson | SA | Day-To-Day | Left Knee Soreness | 30 Nov | 0 | Free agent |
| Jamal Murray | DEN | Day-To-Day | Rest | 30 Nov | 0 | **us** |
| Jaime Jaquez Jr. | MIL | Day-To-Day | Right Ankle | 30 Nov | 0 | Free agent |
| Duncan Robinson | DET | Out | Left Quadriceps Strain | 30 Nov | 0 | Free agent |
| DeMar DeRozan | DEN | Day-To-Day | Back Spasms | 30 Nov | 0 | Free agent |
| Daniel Gafford | DAL | Day-To-Day | Right Shoulder Stinger | 30 Nov | 0 | Free agent |
| Christian Braun | DEN | Day-To-Day | Illness | 30 Nov | 0 | Team Nic Kerr |
| Caleb Martin | DAL | Day-To-Day | Left Ankle Sprain | 30 Nov | 0 | Free agent |
| Bennedict Mathurin | NO | Out | Left Foot Plantar Fasciitis | 30 Nov | 0 | Free agent |
| Aaron Gordon | DEN | Day-To-Day | Rest | 30 Nov | 0 | Free agent |

## Sources

- ESPN NBA injury feed and box scores (`site.api.espn.com`); ESPN fantasy API, league 423671879 (`kona_player_info`, `mTeam`, `mRoster`, `proTeamSchedules_wl`), read 2026-11-30 21:56 UTC.
- **Research links:** [NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf) · [NBA injury report, 30 Nov 5:15 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_15PM.pdf) · [ESPN scoreboard, 3 Dec](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=20261203) · [4 Dec](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=20261204) · [5 Dec](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard?dates=20261205) · [Hoops Rumors, citing the Bucks, 30 Nov](https://www.hoopsrumors.com/2026/11/myles-turner-out-at-least-six-weeks-with-sprained-mcl.html) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/myles-turner-knee-out-at-least-six-weeks) · [ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910049) · [Hoops Rumors, citing the Cavaliers, 30 Nov](https://www.hoopsrumors.com/2026/11/cavs-evan-mobley-toe-expected-to-return-in-1-2-weeks.html) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910054) · [CBS Sports/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-ruled-out-for-tuesday/) · [Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/tiago-splitter-provides-injury-updates-193003863.html) · [Heavy, 30 Nov](https://heavy.com/sports/nba/detroit-pistons/jalen-duren-hamstring-cunningham-out-nuggets/) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910055) · [Mavericks On SI, 29 Nov](https://si.com/nba/mavericks/onsi/dallas-mavericks-latest-roster-move-sign-things-come-moussa-cisse-) · [Dallas Sports Journal, 29 Nov](https://dallassportsjournal.com/dallas-mavericks-injury-report-daniel-gafford-caleb-martin-kyrie-irving-boston-celtics/) · [Yahoo Sports, 19 Nov](https://sports.yahoo.com/nba/article/raptors-rj-barrett-out-with-strained-right-hamstring-collin-murray-boyles-placed-in-concussion-protocol-213115733.html) · [CBS Sports/RotoWire, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-wont-play-monday/) · [CBS Sports/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/pelicans-trey-murphy-wont-play-monday-541722/) · [NBC Sports, 30 Nov](https://nbcsports.com/fantasy/basketball/player-news/2026-11-30/trey-murphy-knee-out-monday-vs-kings) · [CBS Sports/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/celtics-paul-george-resting-monday/) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/jamal-murray-christian-braun-questionable-vs-det) · [Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/nuggets-notes-jokic-mondays-game-t-jones-brazile.html) · [CP24, 24 Nov](https://www.cp24.com/news/sports/2026/11/24/kawhi-leonard-out-at-least-another-week-as-he-recovers-from-knee-swelling/) · [Air Alamo, 30 Nov](https://airalamo.com/spurs-bucks-injury-report-wembanyama-and-harper-are-out-and-bryant-has-minutes-to-earn) · [Yahoo Sports, 29 Nov](https://sports.yahoo.com/nba/articles/grizzlies-reveal-zach-edey-isaiah-201410881.html) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/kevin-porter-jr-reconditioning-remains-out) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/tobias-harris-calf-ramping-up-intensity) · [FantasyPros, 17 Nov](https://www.fantasypros.com/nba/news/620699/tobias-harris-calf-could-return-early-december.php)
