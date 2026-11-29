# News watch: 29 Nov 2026

- Generated 2026-11-29 06:38 UTC by `council/news_watch.py`. This is **data, not a verdict**: each flag is a question for the research step.
- **Scope:** 14 on our roster, 56 free agents and waiver players (the top 40 by rate, and injured ones worth 25+ FP/g last season or on projection), and 97 on other teams' rosters (injury flags only, except this week's and next week's opponents: Matt Wright's Foxies, Dr White Slong). News is ESPN's fantasy feed (RotoWire's notes); role, minutes and rest read the last 4 days.
- **Flags:** 36 players. *injury*: ESPN's label or date disagrees with the news; *role*: into or out of the starting lineup; *minutes*: last 3 games 5+ min off the season, or a minutes limit; *rest*: a back-to-back in the next 7 days with a rest signal; *gap*: out with no date, or no news in 5 days.
- **Rate** is the weighted, outlier-adjusted rate (`council/gamelog.py`). **Role rate** is FP per minute this season (outliers out) times his minutes in the new role. The plans use it only once the research confirms the role and records it in `council/news_overrides.csv`.

## What changed for us

- **Our players:**
  - **Jusuf Nurkic** (added today for Turner) is cleared. He started Fri vs DEN: 18 min, 36 FP (1 game, small sample). He is not on Sunday's report, so he plays vs PHX tonight. Next week he plays Tue 1, Thu 3 and Sun 6. The expired return row is removed.
  - **Cade Cunningham** is out Sun with right knee tendinopathy. The Pistons want to give him "time to recover" ([NBC Sports, 27 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-27/pistons-want-to-give-cunningham-time-to-recover)). No timetable reported; *ESPN est.* 30 Nov.
  - **Jalen Duren** missed Fri and is out Sun ([official report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)). He practised with the G League again Sat. No timetable reported; *ESPN est.* 30 Nov.
  - **Kawhi Leonard** is not cleared for contact; the next update is about 1 Dec ([CP24, 24 Nov](https://www.cp24.com/news/sports/2026/11/24/kawhi-leonard-out-at-least-another-week-as-he-recovers-from-knee-swelling/)). *ESPN est.* 3 Dec. Toronto plays only Tue 1 and Wed 2 next week, so expect no Kawhi games next week.
  - **Anthony Black** missed Sat with back soreness and is unlikely to play Sun. No timetable reported; *ESPN est.* 29 Nov. L7 16.0 (2), a small sample.
  - **Jalen Smith** is back and still starting (30 min Sat).
  - **Neemias Queta** starts Sun; Mitchell Robinson is questionable (illness).
  - **Rest risks next week:**
    - **Paul George**, Mon 30 @DAL: a strong pattern risk. He sat the second night of all 3 back-to-backs.
    - **Queta**, Mon 30.
    - **Trey Murphy III**, Mon 30 @SAC: knee management.
    - **Scottie Barnes**, Wed 2 @SA.
    - Nothing has been announced for any of them.
- **Next week's schedule is final and thin.** Thursday has 3 games, and Friday and Saturday have only the NBA Cup quarterfinals: PHI@ATL and SA@DAL on Fri; BOS@DET and MEM@POR on Sat ([NBA.com Cup FAQ, 28 Nov](https://www.nba.com/news/nba-cup-frequently-asked-questions)). None of our players plays Friday.
- **Targets:**
  - **Daniel Gafford** starts at C for Dallas (Mon, Wed, Fri) while Dereck Lively is out (no timetable reported; *ESPN est.* 30 Nov).
  - **Buddy Hield** keeps starting while Norman Powell is out: 4th straight game, no re-evaluation result, *ESPN est.* 1 Dec.
  - **Tre Jones** starts whenever Josh Giddey (ankle; *ESPN est.* 1 Dec) sits.
  - **Isaiah Joe** plays 26–30 min while Cunningham and Duncan Robinson are out.
  - **Dominick Barlow's** start ends when Jaylen Brown returns (earliest Tue 1; *ESPN est.* 1 Dec).
  - **Ousmane Dieng's** 57-FP game was a one-off: Kuzma and Jaquez are expected back Mon.
  - **Ja Morant** is questionable Sun, but a return "would be surprising", and a minutes limit is likely (*ESPN est.* 29 Nov).
  - **Zach Edey** is doubtful Sun with his ankle.
  - **Rudy Gobert** has new right foot soreness (questionable Sun; *ESPN est.* 29 Nov).
  - **Rui Hachimura** is healthy at 37–38 min.
- **Next week's opponent (Dr White Slong):**
  - **Joel Embiid** has sat one night of every back-to-back, so expect him to miss Tue 1 or Wed 2 (*ESPN est.* 1 Dec).
  - **Paolo Banchero:** no timetable reported; his first possible game under the floor row is Wed 2 (*ESPN est.* 29 Nov).
  - **RJ Barrett** misses next week. New row: earliest return 4 Dec (*ESPN est.* 13 Dec).
  - **Jonathan Kuminga** and **Derrick White** are healthy.
- **This week's opponent (Matt Wright's Foxies):** **Evan Mobley** is out again Sun. New row: earliest return 6 Dec.
- **Overrides:**
  - **Added:** Barrett (return 4 Dec), Mobley (6 Dec), Jerami Grant (8 Dec), Kon Knueppel (7 Dec).
  - **Moved:** Dejounte Murray to 6 Dec.
  - **Removed:** the expired Hield and Jenkins role rows, and the Nurkic and Morant return rows.
- **Re-run the matchup:** yes. Done: next week's plan uses these rows.

## Overrides (`council/news_overrides.csv`)

| Player | Kind | Value | Until | Source | State |
|---|---|---|---|---|---|
| Aday Mara | role | 27 | 2026-12-05 | [link](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-records-2216-double-double/) | in force |
| Maxime Raynaud | return | 2026-12-02 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-25_04_00AM.pdf) | in force |
| Dejounte Murray | return | 2026-11-30 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-23_11_45PM.pdf) | in force |
| Charles Bassey | role | 24 | 2026-12-08 | [link](https://sports.yahoo.com/nba/articles/steve-kerr-addresses-warriors-look-221429191.html) | in force |
| Paolo Banchero | return | 2026-12-01 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-24_05_30PM.pdf) | in force |
| Buddy Hield | role | 30 | 2026-11-27 | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-25_03_30AM.pdf) | expired: remove it |
| Jusuf Nurkic | return | 2026-11-28 | — | [link](https://www.nba.com/jazz/news/jusuf-nurkic-injury-update-3) | expired: remove it |
| Ja Morant | return | 2026-11-28 | — | [link](https://www.blazersedge.com/trail-blazers-news/118895/portland-trail-blazers-ja-morant-nba-injury-news-return-micah-nori-spurs-grizzlies) | expired: remove it |
| Daniss Jenkins | role | 37 | 2026-11-27 | [link](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-24/daniss-jenkins-dishes-out-10-assists-vs-orlando) | expired: remove it |

## Summary

| Player | NBA | League | Flags | Rate | Role rate | ESPN status |
|---|---|---|---|---:|---:|---|
| **Kawhi Leonard** | TOR | us | injury | 43.3 † | — | out, ESPN est. 03 Dec |
| **Jalen Smith** | CHI | us | role | 39.0 | — | active |
| **Neemias Queta** | BOS | us | minutes, rest | 34.3 | 35.8 | active |
| **Scottie Barnes** | TOR | us | rest | 56.9 | — | active |
| **Trey Murphy III** | NO | us | rest | 38.2 | — | active |
| **Paul George** | BOS | us | rest | 37.6 | — | active |
| **Maxime Raynaud** | SAC | free agent | injury | 28.1 | — | out, ESPN est. 02 Dec |
| **Dejounte Murray** | NO | free agent | injury, minutes, gap | 26.7 | 24.0 | out, ESPN est. 29 Nov |
| **Buddy Hield** | CHI | free agent | role, minutes | 32.9 | 36.8 | active |
| **Ousmane Dieng** | MIL | free agent | role | 32.3 | 4.4 | active |
| **Tre Jones** | CHI | free agent | role, minutes | 29.9 | 45.4 | active |
| **Isaiah Joe** | DET | free agent | role, minutes | 29.4 | 32.5 | active |
| **Dominick Barlow** | PHI | free agent | role, rest | 28.8 | 34.5 | day-to-day, ESPN est. 01 Dec |
| **Jakob Poeltl** | TOR | free agent | minutes | 36.7 | 36.5 | active |
| **Coby White** | CHA | free agent | minutes | 34.6 | 31.5 | active |
| **Caleb Wilson** | CHI | free agent | minutes, gap | 33.2 | 26.1 | out, ESPN est. 13 Dec |
| **Collin Murray-Boyles** | TOR | free agent | minutes | 25.9 | 18.6 | day-to-day, ESPN est. 29 Nov |
| **Zach Edey** | MEM | free agent | minutes, rest | 24.9 | 17.9 | day-to-day, ESPN est. 29 Nov |
| **Rui Hachimura** | LAC | free agent | rest | 29.8 | — | active |
| **Rudy Gobert** | MIN | free agent | rest | 29.5 | — | day-to-day, ESPN est. 29 Nov |
| **Julian Reese** | NO | free agent | rest | 6.0 | — | day-to-day, ESPN est. 01 Dec |
| **Tobias Harris** | SA | free agent | gap | 28.0 | — | out, ESPN est. 03 Dec |
| **Jerami Grant** | MEM | free agent | gap | 23.1 | — | out, ESPN est. 12 Dec |
| **Kon Knueppel** | CHA | free agent | gap | 4.0 † | — | out, ESPN est. 12 Dec |
| **Paolo Banchero** | ORL | Dr White Slong | injury, gap | 56.8 † | — | out, ESPN est. 29 Nov |
| **Evan Mobley** | CLE | Matt Wright's Foxies | injury, gap | 38.9 | — | out, ESPN est. 29 Nov |
| **Joel Embiid** | PHI | Dr White Slong | rest | 47.6 | — | day-to-day, ESPN est. 01 Dec |
| **Amen Thompson** | HOU | Matt Wright's Foxies | rest | 40.9 | — | active |
| **Pascal Siakam** | IND | Matt Wright's Foxies | rest | 31.6 | — | active |
| **Derrick White** | BOS | Dr White Slong | rest | 27.0 | — | active |
| **Andrew Nembhard** | IND | Matt Wright's Foxies | rest | 26.6 | — | active |
| **Jonathan Kuminga** | MIN | Dr White Slong | rest | 24.7 | — | active |
| **RJ Barrett** | TOR | Dr White Slong | gap | 33.6 | — | out, ESPN est. 13 Dec |
| **Karl-Anthony Towns** | NY | Melbourne poopoo | injury | 55.7 | — | active |
| **Jaylen Brown** | PHI | Snow Time Lakers | injury | 42.8 | — | day-to-day, ESPN est. 01 Dec |
| **Kyrie Irving** | DAL | Snow Time Lakers | injury | 38.9 | — | out, ESPN est. 30 Nov |

† Small sample: the rate rests on 2 games or fewer this season (after any dropped outlier).

## Our roster

### Kawhi Leonard (TOR, SF/PF, us)

- Rate **43.3** (small sample) · season 40.0 (2) · L7 — · L15 — · L30 — · projected 45.8
- ESPN: out, ESPN est. 03 Dec (Left Knee Inflammation, updated 2026-11-24)
- **Injury:** ESPN est. 03 Dec (Out, Left Knee Inflammation, updated 24 Nov), but the news said on 24 Nov: "Leonard has begun individual on-court workouts following treatment to address swelling in his left knee, and he will be re-evaluated in one week, Marc J."
- News (24 Nov): Leonard has begun individual on-court workouts following treatment to address swelling in his left knee, and he will be re-evaluated in one week, Marc J. Spears of ESPN.com reports.
- News (20 Nov): Leonard (knee) could return in the next few weeks, per Shams Charania of ESPN.
- **Research:**
  - No new timeline since 24 Nov. He is doing individual on-court workouts only, is out "at least another week", and the next update is due about Tue 1 Dec ([CP24, 24 Nov](https://www.cp24.com/news/sports/2026/11/24/kawhi-leonard-out-at-least-another-week-as-he-recovers-from-knee-swelling/)). Rajakovic said he does one on-court workout a day and is "reacting very well". He is not cleared for contact or team practice ([Yahoo/EssentiallySports, 27 Nov](https://sports.yahoo.com/nba/articles/latest-kawhi-leonard-footage-sparks-031329597.html)). He is Out for Sun 29 vs DEN ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)).
  - Correction to the 26 Nov block: Toronto plays Tue 1 @HOU and Wed 2 @SA, a back-to-back, and then nothing until Mon 7 Dec vs CHA. So ESPN's 3 Dec means no game next week. The day after the ~1 Dec update is 2 Dec, Wed @SA, the second night of the back-to-back. Playing then would need clearance at the update with no contact work done. Form: season 40.0 (2), small sample; no L7/L15/L30 games; rate 43.3, small sample; projected 45.8.
  - **Expected return:** out at least until the next update (about 1 Dec). No game timetable has been reported. *ESPN est.* 3 Dec, so his first Toronto game would be Mon 7 Dec vs CHA.
  - **Verdict:** ESPN confirmed. No row: the rule's floor (2026-12-02) would count him for Wed 2 @SA, and nothing supports that while he has not been cleared for contact. Add that row only if the ~1 Dec update clears him.

### Jalen Smith (CHI, PF/C, us)

- Rate **39.0** · season 36.6 (16) → 38.3 (15) · L7 38.7 (3) · L15 42.2 (6) · L30 37.7 (11) → 40.5 (10) · projected 22.4
- ESPN: active
- **Role:** news on 28 Nov: "Smith is in the starting lineup for Saturday's game against the Pacers."
- News (28 Nov): Smith is in the starting lineup for Saturday's game against the Pacers.
- News (28 Nov): Smith is available for Saturday's game against the Pacers.
- **Research:**
  - This is not a role change. Smith has started all 15 of his appearances. Claxton started only Wed 25 vs CHA, which Smith missed with a GI illness. Smith was upgraded to available Sat 28 vs IND and started over Claxton ([CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/bulls-jalen-smith-getting-start-saturday/)). He had 12 reb in 30 min (24 FP) in the 108-107 win ([CBS box score, 28 Nov](https://www.cbssports.com/nba/gametracker/boxscore/NBA_20261128_IND@CHI/)). No limit was mentioned, and he is off the report.
  - Next week: Tue 1 vs NY and Thu 3 vs CLE, no back-to-back. Form: season 36.6 (16) → 38.3 (15), L7 38.7 (3), L15 42.2 (6), L30 37.7 (11) → 40.5 (10), rate 39.0, projected 22.4.
  - **Verdict:** ESPN confirmed: active starting center. The flag is his usual start resuming after one illness game.

### Neemias Queta (BOS, C, us)

- Rate **34.3** · role rate 35.8 · season 29.3 (18) · L7 36.2 (4) · L15 36.8 (6) · L30 31.3 (14) · projected 27.2
- ESPN: active
- **Minutes:** 29.3 min over his last 3 games against 23.9 for the season (+5.4)
- **Rest:** back-to-back Sun 29–Mon 30 Nov; sat the second night of the 15–16 Nov back-to-back, playing the games either side
- News (27 Nov): Queta posted 11 points (4-8 FG, 0-1 3Pt, 3-6 FT), 22 rebounds, three assists, two blocks and one steal in 33 minutes during Friday's 87-86 loss to the Hawks.
- News (25 Nov): Queta ended Tuesday's 131-116 victory over Washington with 21 points (9-11 FG, 3-3 FT), five rebounds, two assists, two blocks and one steal across 25 minutes.
- **Research:**
  - Minutes: his last four games (30, 30, 25 and 33 min) came with Mitchell Robinson out ill. Robinson has missed four straight and is **Questionable** for Sun 29 at SA ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf); [CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/celtics-mitchell-robinson-questionable-for-sunday-541376/)). Expected return for **Mitchell Robinson**: no timetable reported, *ESPN est.* 29 Nov. Queta had a career-high 22 reb in 33 min (43 FP) Fri 27 vs ATL ([Celtics.com, 27 Nov](https://www.nba.com/celtics/news/gamerecap-keys-20261127-atlbos)). With Robinson playing, he was at 23–27 min.
  - Rest: Sun 29 @SA (4:00 PM ET) is the first night of the back-to-back and Mon 30 @DAL the second, next week. Nothing has been announced, and BOS had not filed its Mon 30 report (same report). He played both nights of 4 of 5 back-to-backs. He sat only 16 Nov (rest), when Robinson was available.
  - Form: L7 36.2 (4) is 7.0 over his season 29.3 (18), because of the extra minutes (29.5 L7 against 23.9). L15 36.8 (6), L30 31.3 (14), rate 34.3, role rate 35.8.
  - **Verdict:** ESPN confirmed: active starter for Sun 29. No role row, because Robinson could return Sun 29. No sit row. Mon 30 is a mild rest risk, higher if Robinson is back.

### Scottie Barnes (TOR, SG/SF, us)

- Rate **56.9** · season 49.5 (13) → 52.7 (12) · L7 64.5 (2) · L15 55.4 (5) · L30 52.4 (9) · projected 43.7
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 17–18 Nov back-to-back, playing the games either side
- News (28 Nov): Barnes produced 34 points (11-20 FG, 2-4 3Pt, 10-10 FT), one rebound, five assists and three blocks in 36 minutes during Friday's 124-100 victory over the Nets.
- News (23 Nov): Barnes totaled 31 points (12-25 FG, 2-4 3Pt, 5-6 FT), five rebounds, eight assists, three steals and four blocks in 38 minutes during Monday's 116-111 loss to Milwaukee.
- **Research:**
  - Healthy: 34 pts and 3 blk in 36 min (56 FP) Fri 27 vs BKN ([CBS/RotoWire, 28 Nov](https://cbssports.com/fantasy/basketball/news/raptors-scottie-barnes-explodes-for-34-points-friday)). He is not on the Sun 29 vs DEN report ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf); [Yahoo/RaptorsHQ, 28 Nov](https://sports.yahoo.com/nba/articles/barrett-miss-fifth-consecutive-game-232842380.html)).
  - Rest: Toronto's back-to-back is Tue 1 @HOU (8:30 PM ET) and Wed 2 @SA (8:00 PM ET), its only games next week. He played both nights of 1–2 Nov. After a four-game groin absence, he sat 18 Nov, the second night of 17–18 Nov, for "groin injury management" ([CP24, 18 Nov](https://www.cp24.com/news/sports/2026/11/18/raptors-forward-barnes-out-against-wizards-barrett-questionable/)). He has played 36–38 min in each of the four games since. Nothing has been announced for Wed 2.
  - Form: L7 64.5 (2), small sample, is 15.0 over his season 49.5 (13) → 52.7 (12), from 31 and 34 pts with 7 blk. L15 55.4 (5), L30 52.4 (9), rate 56.9.
  - **Verdict:** ESPN confirmed: plays Sun 29 and Tue 1. Wed 2 @SA is a groin-management risk with nothing announced, so no sit row.

### Trey Murphy III (NO, SG/SF, us)

- Rate **38.2** · season 33.0 (12) · L7 39.5 (2) · L15 39.0 (3) · L30 37.1 (8) · projected 36.8
- ESPN: active
- **Rest:** back-to-back Sun 29–Mon 30 Nov; sat the second night of the 20–21 Nov back-to-back, playing the games either side
- News (28 Nov): Murphy accumulated 25 points (9-16 FG, 3-9 3Pt, 4-4 FT), two rebounds and six steals across 34 minutes during Friday's 105-104 win over the Clippers.
- News (24 Nov): Murphy totaled nine points (4-14 FG, 1-6 3Pt), nine rebounds, two assists and two steals across 35 minutes during Monday's 123-119 overtime loss to the Suns.
- **Research:**
  - Rest: no decision has been announced for the Sun 29 @POR / Mon 30 @SAC back-to-back. He is "completely off the report" after weeks of jumper's knee. Pelicans On SI wrote "it'll be interesting to see how they approach the upcoming back-to-back" ([Yahoo/Pelicans On SI, 27 Nov](https://sports.yahoo.com/nba/articles/two-orleans-pelicans-upgraded-injury-015115028.html)). He is not listed for Sun 29 ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)), and NOP had not filed its Mon 30 report. Fri 27 at LAC: 34 min, 25 pts, 6 stl (54 FP), no limit.
  - Pattern: he played both nights of 23–24 Oct and 28–29 Oct. He sat Sat 21 Nov, the second night, "to ease him back" from bilateral patellar tendinopathy ([CBS/RotoWire, 23 Nov](https://www.cbssports.com/fantasy/basketball/news/pelicans-trey-murphy-returning-to-starting-five/)). So Mon 30 @SAC (10:00 PM ET) is a knee-management risk, not a set pattern. NOP's only other game next week is Wed 2 vs LAL.
  - Form: L7 39.5 (2), small sample, is 6.5 over his season 33.0 (12), on Friday's 6 steals. L15 39.0 (3), L30 37.1 (8), rate 38.2, projected 36.8.
  - **Verdict:** nothing new found: he plays Sun 29. Mon 30 is an open rest risk with nothing announced, so no sit row.

### Paul George (BOS, SF/PF, us)

- Rate **37.6** · season 39.8 (16) · L7 38.0 (3) · L15 35.0 (6) · L30 39.2 (12) · projected 38.5
- ESPN: active
- **Rest:** back-to-back Sun 29–Mon 30 Nov; news on 27 Nov: "George is averaging 18.8 points, 5.1 rebounds, 3.7 assists, 2.0 steals and 3.5 threes over 30.1 minutes per game this month, but he figures to sit out for one leg of the Celtics' upcoming back-to-back set against the Spurs and Mavericks on Sunday and Monday, respectively."; sat the second night of the 01–02 Nov back-to-back, playing the games either side; sat the second night of the 10–11 Nov back-to-back, playing the games either side; sat the second night of the 21–22 Nov back-to-back, playing the games either side
- News (27 Nov): George logged eight points (3-8 FG, 2-6 3Pt), three rebounds, one assist and two steals over 29 minutes during Friday's 87-86 loss to Atlanta.
- News (25 Nov): George closed Tuesday's 131-116 victory over the Wizards with 28 points (11-20 FG, 6-9 3Pt), four rebounds, nine assists and one steal in 33 minutes.
- **Research:**
  - Rest: Boston did not list him for Sun 29 @SA, so he plays the first night ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)). Boston's report for Mon 30 @DAL was not yet submitted. RotoWire says he "figures to sit out for one leg" of the SA–DAL set. That is a projection; neither the team nor a beat writer has said it ([CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/celtics-paul-george-coughs-up-ball-six-times-friday/)).
  - Pattern: he has sat the second night of all 3 back-to-backs so far: 2 Nov rest ([HoopsHype, 2 Nov](https://www.hoopshype.com/story/sports/nba/rumors/2026/11/02/paul-george-rest-out/92568567007/)), 11 Nov illness, 22 Nov rest ([NBC Sports, 22 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-22/paul-george-rest-ruled-out-vs-golden-state)). That makes **Mon 30 @DAL** a strong rest risk. It has not been announced, so there is no sit row.
  - Form: rate 37.6; L7 38.0 (3), L15 35.0 (6), L30 39.2 (12), season 39.8 (16). No window is 5+ off his average. Fri 27 vs ATL was a 9-FP game (8 pts, 6 turnovers, 29 min).
  - **Verdict:** ESPN confirmed. He is active and plays Sun 29; Mon 30 @DAL is a likely rest night, not yet announced.

## Free agents and waivers

### Maxime Raynaud (SAC, C, free agent)

- Rate **28.1** · season — · L7 — · L15 — · L30 —
- ESPN: out, ESPN est. 02 Dec (Right Knee Dislocated, updated 2026-11-25)
- **Injury:** ESPN est. 02 Dec (Out, Right Knee Dislocated, updated 25 Nov), but the news said on 25 Nov: "He's recovering from a right patellar subluxation and remains without a timetable to return, and while it's encouraging that he's getting reps with Stockton, the big man can be considered week-to-week until the Kings offer another update on his status."
- News (25 Nov): Raynaud (knee) was recalled from the G League's Stockton Kings on Wednesday, Marc J. Spears of ESPN.com reports.
- News (25 Nov): Raynaud (knee) was assigned to the G League's Stockton Kings on Wednesday, James Ham of ESPN 1320 Sacramento reports.
- **Research:**
  - Sacramento lists him Out for Sun 29 vs MIN (right patella subluxation) ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)). There is no Kings timetable. The last news is his 25 Nov practice with Stockton, where he was a full participant including 5v5 ([Kings On SI, 25 Nov](https://www.si.com/nba/kings/onsi/kings-maxime-raynaud-gets-promising-injury-update-after-17-game-absence)). RotoWire still calls him week-to-week ([CBS/RotoWire, 25 Nov](https://www.cbssports.com/fantasy/basketball/news/kings-maxime-raynaud-recalled-to-nba-540983/)). Beyond the new out listing, unchanged since 26 Nov.
  - **Expected return:** no timetable reported. The floor is 2 Dec @PHX, 7 days after the 25 Nov week-to-week note, and it has not passed yet. Sacramento also plays Mon 30 vs NO, and its report for that game is not yet submitted. *ESPN est.* 2 Dec.
  - Form: no games this season (rate 28.1).
  - **Verdict:** ESPN confirmed as a floor. He is still out with no timetable; the 2 Dec row stays.
  - Override proposed: return 2026-12-02

### Dejounte Murray (NO, PG/SG, free agent)

- Rate **26.7** · role rate 24.0 · season 30.6 (9) · L7 — · L15 — · L30 20.8 (5) · projected 39.0
- ESPN: out, ESPN est. 29 Nov (Ankle, updated 2026-11-13)
- **Injury:** ESPN est. 29 Nov (Out, Ankle, updated 13 Nov), but the news said on 13 Nov: "Shams Charania of ESPN noted Friday that the star guard won't be available for New Orleans for the time being, so Murray can be considered out indefinitely while the team tries to find him another home."
- **Minutes:** 24.7 min over his last 3 games against 31.4 for the season (−6.8)
- **Gap:** listed out, and no news in 5 days (ESPN est. 29 Nov)
- News (13 Nov): Murray (ankle) is out for Friday's game against Memphis.
- News (13 Nov): Murray (ankle) requested a trade from the Pelicans on Friday, per Shams Charania of ESPN.
- **Research:**
  - New Orleans lists him Out for Sun 29 @POR (left ankle sprain) ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)). There has been no trade. HoopsHype's 27 Nov trade roundup still had his demand unmet ([HoopsHype, 27 Nov](https://hoopshype.com/story/sports/nba/2026/11/27/nba-trade-machine-rankings-anthony-davis-tyler-herro-naz-reid/92981745007)). He is sitting until he is traded, and the Pelicans "aren't going to be in a hurry" (Rod Walker via [Bleacher Report, 22 Nov](https://bleacherreport.com/articles/25536410-dejounte-murray-hasnt-been-pelicans-arena-trade-request-latest-nba-rumors-suns-talks)).
  - Gap and minutes: the standoff continues. The minutes flag comes from his 8–11 Nov games and does not matter while he is not playing. Form: L30 20.8 (5), no games in L7 or L15, season 30.6 (9), rate 26.7 (role rate 24.0).
  - **Expected return:** no timetable reported; he is out until traded. New Orleans plays next on Mon 30 @SAC and Wed 2 vs LAL. *ESPN est.* 29 Nov, a placeholder: he is out that day.
  - **Verdict:** ESPN corrected. The 30 Nov floor arrives with him still out and no timetable, so the row moves to 7 days after the 29 Nov out listing.
  - Override proposed: return 2026-12-06

### Buddy Hield (CHI, SG/SF, free agent)

- Rate **32.9** · role rate 36.8 · season 23.1 (17) · L7 43.5 (4) · L15 32.3 (9) · L30 28.2 (12) · projected 16.9
- ESPN: active
- **Role:** started 2 of his last 2 games after 2 of 15 before; 31.5 min in his starts, against 19.8 for the season
- **Minutes:** 28.7 min over his last 3 games against 19.8 for the season (+8.9)
- News (26 Nov): Hield posted nine points (3-7 FG, 3-6 3Pt), four rebounds, four assists and one steal over 27 minutes during Wednesday's 107-105 win over the Hornets.
- News (23 Nov): Hield finished Sunday's 151-145 overtime loss to Denver with 33 points (13-19 FG, 7-13 3Pt), seven rebounds, six assists and one steal in 40 minutes.
- **Research:**
  - Role: on Sat 28 vs IND he made his fourth straight start (Jones, Hield, Okoro, Buzelis, Smith; [NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/chi-starts-jones-hield-okoro-buzelis-smith)). He had 19 pts, a season-high 8 ast, 6 reb and 5 threes in 32 min (53 FP). Rotoworld calls him worth rostering "until Powell returns" ([NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/buddy-hield-hits-five-three-pointers-scores-19)).
  - Powell did **not** return Sat 28: it was his fourth straight absence ([CBS/RotoWire, 27 Nov](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-out-vs-indiana/); [NBA injury report, 28 Nov 11:45 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-28_11_45PM.pdf)). Norman Powell (right hamstring strain) was to be re-evaluated "later this week" ([Bulls, 22 Nov](https://www.nba.com/bulls/news/norman-powell-medical-update)); no result was reported and there is no timetable. *ESPN est.* 1 Dec. Josh Giddey (right ankle soreness, day-to-day, no timetable reported, *ESPN est.* 1 Dec) also sat Sat 28.
  - Minutes: 27, 27 and 32 in his last 3 games (+8.9 on his season), all as a starter. That holds while Powell is out. Chicago plays only Tue 1 vs NY and Thu 3 vs CLE next week, and its Tue 1 report (due Mon 30) will settle it. If it lists Powell out, add `Buddy Hield,role,30,2026-12-01`.
  - Form: L7 43.5 (4) is 20.4 over his 23.1 season average because he is starting. L15 32.3 (9), L30 28.2 (12), rate 32.9, role rate 36.8.
  - **Verdict:** ESPN confirmed. He is active, and the starting role continues while Powell is out. There is no row yet because Powell's status for Tue 1 is unknown.

### Ousmane Dieng (MIL, SF, free agent)

- Rate **32.3** · role rate 4.4 · season 12.2 (11) · L7 57.0 (1) · L15 28.0 (2) · L30 15.6 (7)
- ESPN: active
- **Role:** started 1 of his last 2 games after 0 of 9 before; 5.0 min in his starts, against 13.7 for the season
- News (23 Nov): Dieng (finger) is available for Monday's game against the Raptors.
- News (22 Nov): Dieng (finger) is questionable for Monday's game against the Raptors.
- **Research:**
  - Role: a one-off. The flagged start was 13 Nov (5 min). He did not play (coach's decision) in Milwaukee's previous 3 games, all with a full roster: 23 Nov @TOR, 25 Nov vs BKN and 27 Nov @DET ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909327)). On Sat 28 vs OKC, the second night of a back-to-back, Tyler Herro, Kyle Kuzma, Jaime Jaquez Jr. and Kasparas Jakucionis were all out. Dieng came off the bench for 28 min: 13 pts, 9 reb, 9 ast, 2 blk, 3 threes, 57 FP ([ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910049); [NBA injury report, 28 Nov 11:45 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-28_11_45PM.pdf)).
  - Length: Rotoworld expects Jaquez and Kuzma back Mon 30 vs SA and says "there's no need to add Dieng" ([NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/ousmane-dieng-finishes-with-13-9-9-1-2-stat-line)). Herro (right foot soreness), Kuzma (left foot soreness), Jaquez (right ankle impingement) and Jakucionis (left ankle tenosynovitis) are all day-to-day, no timetable reported, *ESPN est.* 30 Nov. Milwaukee has no back-to-back next week (Mon 30, Wed 2, Sun 6).
  - Form: L7 57.0 (1) is one game, which is noise (small sample). L15 28.0 (2) is also a small sample. L30 15.6 (7), season 12.2 (11). His rate of 32.3 leans on those small samples, and the role rate of 4.4 comes from the 5-min start.
  - **Verdict:** ESPN confirmed. He is active, but the 28 Nov role came from four absences and should end when Jaquez and Kuzma return Mon 30. No row.

### Tre Jones (CHI, PG, free agent)

- Rate **29.9** · role rate 45.4 · season 25.5 (19) · L7 32.8 (4) · L15 29.9 (9) · L30 27.2 (14) · projected 25.8
- ESPN: active
- **Role:** started 1 of his last 2 games after 0 of 17 before; 36.0 min in his starts, against 20.3 for the season
- **Role:** news on 28 Nov: "Jones is in the starting lineup ahead of Saturday's game against the Pacers."
- **Minutes:** 27.7 min over his last 3 games against 20.3 for the season (+7.4)
- News (28 Nov): Jones is in the starting lineup ahead of Saturday's game against the Pacers.
- News (23 Nov): Jones finished with 16 points (4-12 G, 1-5 3Pt, 7-8 FT), four rebounds, nine assists, two steals and one block in 27 minutes during Monday's 122-108 victory over Cleveland.
- **Research:**
  - Role: he made his first start of the season Sat 28 vs IND because Josh Giddey (right ankle soreness; no timetable reported; *ESPN est.* 1 Dec) was ruled out. Jones played a career-high 36 min, with 19 pts and 8 ast (45 FP). The Sun-Times says it is uncertain how long Giddey will be out ([Chicago Sun-Times, 28 Nov](https://chicago.suntimes.com/bulls/2026/11/28/tre-jones-josh-giddey-chicago-bulls-indiana-pacers-tiago-splitter-dailyn-swain-buddy-hield-matas-buzelis-jordan-hawkins)). Splitter sat Giddey for "precautionary reasons", citing an "accumulation of soreness" in the ankle that had arthroscopic surgery in May ([Particle, 28 Nov](https://particle.news/story/giddey-ruled-out-with-sore-ankle-as-bulls-turn-to-g-league-call-up-and-rally-to-beat-pacers); [CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/bulls-josh-giddey-ruled-out-saturday/)).
  - Minutes: the +7.4 comes from that one start (36 min) and 27 min vs CLE on 23 Nov. Off the bench he has played 12–27 min (20.3 for the season). Giddey's return ends the start. No source calls it ongoing. CHI plays Tue 1 vs NY and Thu 3 vs CLE (2 games on ESPN's schedule). Expect about 20–25 min off the bench if Giddey plays, or 30–36 min as a starter if he sits.
  - **Verdict:** ESPN confirmed. The start fills in for Giddey for one game; it is not a new role. No row.

### Isaiah Joe (DET, SG, free agent)

- Rate **29.4** · role rate 32.5 · season 21.1 (8) → 23.9 (7) · L7 36.3 (3) · L15 27.2 (5) · L30 27.2 (5) · projected 20.1
- ESPN: active
- **Role:** started 1 of his last 2 games after 0 of 6 before; 30.0 min in his starts, against 19.8 for the season
- **Role:** news on 27 Nov: "Joe is not in the starting lineup for Friday's game against the Bucks."
- **Minutes:** 27.7 min over his last 3 games against 22.0 for the season (+5.7)
- News (27 Nov): Joe put up 22 points (7-14 FG, 5-12 3Pt, 3-3 FT), one rebound, three assists and a steal across 27 minutes during Friday's 113-98 win over the Bucks.
- News (27 Nov): Joe is not in the starting lineup for Friday's game against the Bucks.
- **Research:**
  - Role: he started Tue 24 vs ORL with Cade Cunningham out (right knee tendinopathy; no timetable reported; *ESPN est.* 30 Nov). He was announced as the starter for Fri 27 vs MIL, but a late switch, with no reason given, put Javonte Green in his place. Joe came off the bench for 27 min and 22 pts ([NBC Sports, 27 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-27/isaiah-joe-scores-22-off-the-bench-in-win-vs-bucks)). Cunningham is out Sun 29 vs ORL ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)). Bickerstaff wants to give Cunningham time so his knee does not become "back-and-forth" ([NBC Sports, 27 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-27/pistons-want-to-give-cunningham-time-to-recover)). Rotoworld says Joe should start until Cunningham returns ([NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/cade-cunningham-knee-remains-out-sunday-vs-orl)).
  - Minutes: 26, 30 and 27 in his last 3 games, all with Duncan Robinson out (left quad strain; *ESPN est.* 29 Nov). Robinson is listed Doubtful for Sun 29 vs ORL ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)) and was called "close to returning" by Omari Sankofa ([Detroit Jock City, 24 Nov](https://detroitjockcity.com/pistons-injury-report-magic-latest-cunningham-duren-robinson-01m87k7thznw)). Cunningham's return ends the start, and Robinson's return is the bigger threat to his minutes. DET plays Mon 30 vs DEN, Wed 2 vs MEM and Sat 5 vs BOS (3 games). Expect about 24–28 min while both are out, and about 18–20 once they are back.
  - **Verdict:** ESPN confirmed. The extra minutes depend on Cunningham's and Robinson's absences, and the start is not settled. No row.

### Dominick Barlow (PHI, PF/C, free agent)

- Rate **28.8** · role rate 34.5 · season 29.2 (4) · L7 29.2 (4) · L15 29.2 (4) · L30 29.2 (4)
- ESPN: day-to-day, ESPN est. 01 Dec (Back, updated 2026-11-29)
- **Role:** started 1 of his last 2 games after 0 of 2 before; 18.0 min in his starts, against 15.2 for the season
- **Role:** news on 27 Nov: "Barlow is in the starting lineup for Friday's game against Indiana, Austin Krell of Vertical 76 reports."
- **Rest:** back-to-back Tue 01–Wed 02 Dec; news on 28 Nov: "Barlow is out for Saturday's game against the Rockets due to lower-back injury management."
- News (28 Nov): Barlow is out for Saturday's game against the Rockets due to lower-back injury management.
- News (28 Nov): Barlow finished with 12 points (6-7 FG), eight rebounds, one assist, two blocks and two steals in 18 minutes during Friday's 111-87 victory over the Pacers.
- **Research:**
  - Role: he started Fri 27 at IND at power forward because Jaylen Brown (left hamstring; *ESPN est.* 1 Dec) was out. Barlow posted 12 pts, 8 reb, 2 stl and 2 blk in 18 min (46 FP) ([CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/76ers-dominick-barlow-wont-play-saturday/)). RotoWire (ESPN's feed, 28 Nov) says the start "could be temporary once Brown returns". Brown's MRI showed no new damage, he skipped the road trip, and Nurse said "we'll just see when we get back" ([Inquirer, 27 Nov](https://www.inquirer.com/sixers/sixers-jaylen-brown-hamstring-injury-mri-20261127.html)). His earliest return is Tue 1 vs MEM ([Yahoo, 27 Nov](https://sports.yahoo.com/nba/articles/jaylen-brown-injury-return-timeline-060641026.html)).
  - Rest: he was held out Sat 28 at HOU, the second night of a back-to-back, for "lower back injury management" ([NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/dominick-barlow-back-out-saturday-vs-rockets)). The injury had cost him the first 16 games ([NBC Sports Philadelphia, 28 Nov](https://www.nbcsportsphiladelphia.com/nba/philadelphia-76ers/sixers-vs-rockets-injury-report-lebron-james-joel-embiid-jaylen-brown/770282/)). That was his only back-to-back since his 21 Nov debut. The team has said nothing about the Tue 1 vs MEM and Wed 2 vs DEN back-to-back. PHI also plays Fri 4 at ATL.
  - **Expected return:** no timetable reported (day-to-day, injury management). PHI's next game is Tue 1 vs MEM. *ESPN est.* 1 Dec.
  - Minutes: 11–18 min since his debut, with no stated cap. Expect about 14–18 min off the bench once Brown returns. He may sit one night of the Tue–Wed back-to-back.
  - **Verdict:** ESPN confirmed. Day-to-day with an estimate of 1 Dec fits PHI's next game, and the start ends with Brown's return. No row: PHI has not announced a sit.

### Jakob Poeltl (TOR, C, free agent)

- Rate **36.7** · role rate 36.5 · season 28.7 (16) · L7 44.5 (2) · L15 33.8 (6) · L30 34.8 (12) · projected 31.7
- ESPN: active
- **Minutes:** 31.7 min over his last 3 games against 24.9 for the season (+6.8)
- News (28 Nov): Poeltl ended with 17 points (7-12 FG, 3-4 FT), nine rebounds, two assists and three steals over 35 minutes during Friday's 124-100 win over the Nets.
- News (24 Nov): Poeltl recorded 15 points (5-10 FG, 5-6 FT), 10 rebounds, three assists, one block and one steal in 28 minutes before fouling out of Monday's 116-111 loss to the Bucks.
- **Research:**
  - Minutes: unchanged since 26 Nov: he is TOR's starting center. He started again Fri 27 vs BKN with 35 min, 17 pts, 9 reb and 3 stl (48 FP). RotoWire says he "continues to make the most of his opportunities in Toronto's starting lineup" and played 35 min although Murray-Boyles also played a lot ([CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/raptors-jakob-poeltl-flirts-with-double-double-friday/)). The +6.8 comes from three starts (32, 28 after fouling out, 35), not from blowouts.
  - Collin Murray-Boyles (left knee contusion/bone bruise; *ESPN est.* 29 Nov) has come off the bench behind rookie Allen Graves and is questionable for Sun 29 vs DEN ([NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/collin-murray-boyles-knee-questionable-sunday); [NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)). Barrett (*ESPN est.* 13 Dec) and Leonard (*ESPN est.* 3 Dec) are still out. If Murray-Boyles returns to the starting lineup, Poeltl's minutes would fall back to 18–20, as on 15–17 Nov.
  - TOR plays Tue 1 at HOU and Wed 2 at SA (a back-to-back; he played both nights of 17–18 Nov), so 2 games next week. Expect about 28–33 min.
  - **Verdict:** ESPN confirmed. No source says the minutes will last, and his rate (36.7) already equals the role rate (36.5). No row.

### Coby White (CHA, PG/SG, free agent)

- Rate **34.6** · role rate 31.5 · season 25.0 (11) · L7 44.3 (3) · L15 36.5 (6) · L30 25.0 (11) · projected 32.9
- ESPN: active
- **Minutes:** 28.0 min over his last 3 games against 22.4 for the season (+5.6)
- News (28 Nov): White posted 37 points (12-18 FG, 5-9 3Pt, 8-9 FT), three rebounds, four assists, three steals and one block across 31 minutes during Saturday's 118-116 loss to the Nets.
- News (26 Nov): White finished with 11 points (3-13 FG, 0-5 3Pt, 5-5 FT), five rebounds, six assists, one block and one steal in 25 minutes during Wednesday's 107-105 loss to the Bulls.
- **Research:**
  - Minutes: he played 31 min Sat 28 vs BKN, with a season-high 37 pts (72 FP) in a close game the Hornets nearly won from 27 down. It was his first game over 30 min this season ([CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/hornets-coby-white-pours-in-season-high-37-points-in-loss/)). He has been on a minutes limit since returning from a left calf strain on 2 Nov. His minutes have risen from 20 (15 Nov) to 25–28 (17–25 Nov) and now 31. On 20 Nov he said of the limit: "I don't know. I'm here day-by-day and game-by-game" ([Hoops Rumors, 20 Nov](https://www.hoopsrumors.com/2026/11/hornets-notes-white-james-allen-steinbach.html)). No source reports the limit lifted.
  - The rise reflects a steady ramp-up, not a teammate's absence. CHA plays Mon 30 vs WSH and Wed 2 at BOS (2 games on ESPN's schedule). Expect about 26–31 min.
  - **Verdict:** ESPN confirmed: active, with no injury listing. No source gives a minutes figure, so no row.

### Caleb Wilson (CHI, SF, free agent)

- Rate **33.2** · role rate 26.1 · season 34.9 (10) · L7 — · L15 — · L30 31.4 (5) · projected 34.9
- ESPN: out, ESPN est. 13 Dec (Right Hand, updated 2026-11-12)
- **Minutes:** 23.0 min over his last 3 games against 30.7 for the season (−7.7)
- **Gap:** listed out, and no news in 5 days (ESPN est. 13 Dec)
- News (12 Nov): Wilson is undergoing surgery for a fractured right hand and will miss at least four to six weeks, Shams Charania of ESPN reports.
- News (11 Nov): Wilson won't return to Wednesday's game against the Spurs due to a right hand injury. He'll finish with 15 points (5-7 FG, 2-2 3Pt, 3-3 FT), five rebounds and one steal in 15 minutes.
- **Research:**
  - Gap: still out. The official report listed him out for Sat 28 vs IND with a right metacarpal fracture ([NBA injury report, 28 Nov 11:45 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-28_11_45PM.pdf)). The Sun-Times says he "isn't close to returning". He has started dribbling and some light form shooting at practice, and the coach said he is doing all he can tolerate ([Chicago Sun-Times, 28 Nov](https://chicago.suntimes.com/bulls/2026/11/28/josh-giddey-chicago-bulls-caleb-wilson-norman-powell-nba-cup-schedule)). The Bulls set a re-evaluation for three weeks after his 12 Nov surgery, so about 3 Dec ([Bulls, 12 Nov](https://www.nba.com/bulls/news/caleb-wilson-medical-update)). Charania reported four to six weeks ([ESPN, 12 Nov](https://www.espn.com/nba/story/_/id/50464091/sources-bulls-wilson-surgery-hand-4-6-weeks)).
  - Minutes: the low last-3 figure comes from his 15-min injury exit on 11 Nov. It does not matter while he is out. Unchanged since 26 Nov.
  - **Expected return:** four to six weeks from 12 Nov (10 to 24 Dec), with a re-evaluation about 3 Dec, a checkpoint and not a return date. He will not play next week (CHI: Tue 1 vs NY, Thu 3 vs CLE). *ESPN est.* 13 Dec.
  - **Verdict:** ESPN confirmed. 13 Dec falls inside the reported range. I added no return row because a 4 Dec date would contradict "not close to returning".

### Collin Murray-Boyles (TOR, PF, free agent)

- Rate **25.9** · role rate 18.6 · season 24.5 (16) · L7 28.0 (2) · L15 23.8 (5) · L30 26.2 (12) · projected 24.8
- ESPN: day-to-day, ESPN est. 29 Nov (Left Knee Bruise, updated 2026-11-29)
- **Minutes:** 18.0 min over his last 3 games against 23.7 for the season (−5.7)
- News (28 Nov): Murray-Boyles is questionable for Sunday's game against the Nuggets due to a left knee contusion, Josh Lewenberg of TSN.ca reports.
- News (28 Nov): Murray-Boyles amassed 19 points (4-9 FG, 1-2 3Pt, 10-11 FT), seven rebounds, one assist and two steals over 25 minutes during Friday's 124-100 win over the Nets.
- **Research:**
  - Injury (new): he is questionable for Sun 29 vs DEN with a left knee contusion / bone bruise ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf); [RotoWire, citing Lewenberg of TSN, 28 Nov](https://www.rotowire.com/basketball/headlines/collin-murray-boyles-injury-questionable-to-play-sunday-541389)). On Friday he also looked hurt in the neck and shoulder after a horse-collar foul ([Raptors Republic, 27 Nov](https://raptorsrepublic.com/2026/11/27/quick-reaction-nets-100-raptors-124/)).
  - Minutes / role: he has not taken Poeltl's start. Poeltl started Fri 27 vs BKN and played 35 min ([CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/raptors-jakob-poeltl-flirts-with-double-double-friday/)), and Allen Graves has started the last three games ([NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/collin-murray-boyles-knee-questionable-sunday)). Murray-Boyles has come off the bench in both games since the concussion protocol, playing 24 and 25 min (19 pts, 7 reb, 34 FP on Friday) ([CBS/RotoWire, 23 Nov](https://www.cbssports.com/fantasy/basketball/news/raptors-collin-murray-boyles-manning-bench-role-in-return/)). Rotoworld says he "may eventually return to the starting unit" (NBC, 28 Nov). The 18.0-min figure includes his 5-min concussion exit on 18 Nov. Off the bench he plays about 24–25 min, close to his 23.7 season average.
  - **Expected return:** no timetable reported. Questionable Sun 29. After that TOR plays Tue 1 @HOU and Wed 2 @SA. *ESPN est.* 29 Nov.
  - **Verdict:** ESPN confirmed: day-to-day. He is a bench player at about 24–25 min. I added no role row: the sample is two games, and no source calls the bench role ongoing.

### Zach Edey (MEM, C, free agent)

- Rate **24.9** · role rate 17.9 · season 24.2 (16) · L7 21.8 (4) · L15 26.5 (6) · L30 23.6 (13) · projected 33.2
- ESPN: day-to-day, ESPN est. 29 Nov (Left Ankle Soreness, updated 2026-11-28)
- **Minutes:** 14.7 min over his last 3 games against 19.8 for the season (−5.1)
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the first night of the 25–26 Oct back-to-back, playing the games either side; sat the second night of the 18–19 Nov back-to-back, playing the games either side
- News (28 Nov): Edey is doubtful for Sunday's game against the Lakers due to left ankle soreness.
- News (27 Nov): Edey (ankle) is available for Friday's game against the Timberwolves.
- **Research:**
  - Minutes: the drop is the injury and foul trouble. He played 9 min on 25 Nov before the ankle forced him out, then fouled out after 12:26 on Fri 27 @MIN ([NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/zach-edey-ankle-doubtful-sunday-vs-lakers); [SI box score, 27 Nov](https://www.si.com/nba/scoreboard/grizzlies-vs-timberwolves-11-27-2026-1766)). Neither game reflects a new limit. His standing cap of 25 min or fewer is unchanged since 26 Nov ([Hoops Rumors, 24 Nov](https://www.hoopsrumors.com/2026/11/grizzlies-notes-boozer-edey-lineups-jerome.html)), and his rate already reflects 21–23 min.
  - Injury: he is doubtful for Sun 29 vs LAL with left ankle soreness, and Isaiah Stewart (hip) is questionable ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf); [RotoWire, 28 Nov](https://www.rotowire.com/basketball/headlines/zach-edey-injury-doubtful-to-play-sunday-541375)). This ankle has had two surgeries.
  - Rest: Memphis plays a back-to-back on Tue 1 @PHI and Wed 2 @DET, and no sit has been announced. He sat one night of each earlier back-to-back (25 Oct, 19 Nov) and both nights of 13–14 Nov (ESPN box scores). The listed reason was "left ankle injury management" ([NBA injury report, 19 Nov 5:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-19_05_30PM.pdf)). Expect him to miss one of the two nights, and the sore ankle makes that more likely.
  - **Expected return:** no timetable reported. He is unlikely to play Sun 29. His next chance is Tue 1 Dec @PHI. *ESPN est.* 29 Nov.
  - **Verdict:** ESPN confirmed: day-to-day, but Sunday is unlikely. Plan for one game of the 1–2 Dec back-to-back at 25 min or fewer. I added no sit row because no source names the night.

### Rui Hachimura (LAC, SF/PF, free agent)

- Rate **29.8** · season 26.4 (16) · L7 34.2 (4) · L15 28.8 (8) · L30 29.2 (13) · projected 24.0
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 01–02 Nov back-to-back, playing the games either side
- News (28 Nov): Hachimura had 14 points (5-12 FG, 4-8 3Pt), seven rebounds, four assists and one block across 38 minutes during Friday's 105-104 loss to the Pelicans.
- News (26 Nov): Hachimura posted 14 points (5-13 FG, 1-5 3Pt, 3-5 FT), 12 rebounds and five assists in 37 minutes during Wednesday's 115-97 loss to the Grizzlies.
- **Research:**
  - Rest: LAC plays a back-to-back on Tue 1 @PHX and Wed 2 vs MIN, and no sit has been announced. His one missed back-to-back night, 2 Nov, was left quad soreness, not rest ([NBA injury report, 2 Nov 8:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-02_08_00PM.pdf)). That is the Clippers' only back-to-back so far (ESPN box scores). He is not on the report for Sun 29 @GSW ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)).
  - Role: he played 37 and 38 min in his last two starts. On Fri 27 vs NOP he had 14 pts (4-8 3Pt), 7 reb and 4 ast, his sixth straight game in double figures, for 34 FP ([ESPN player news, 28 Nov](https://www.espn.com/nba/player/_/id/4066648/rui-hachimura)).
  - **Verdict:** nothing new found. He is a healthy starter at about 29–38 min, with no rest pattern.

### Rudy Gobert (MIN, C, free agent)

- Rate **29.5** · season 26.8 (19) · L7 32.0 (4) · L15 26.1 (8) · L30 28.9 (14) · projected 34.3
- ESPN: day-to-day, ESPN est. 29 Nov (Right Foot Soreness, updated 2026-11-29)
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 30–31 Oct back-to-back, playing the games either side
- News (28 Nov): Gobert (foot) is questionable for Sunday's game against the Kings.
- News (26 Nov): Gobert ended Wednesday's 113-106 victory over the Thunder with nine points (4-6 FG, 1-6 FT), seven rebounds and one steal across 32 minutes.
- **Research:**
  - Injury (new): he is questionable for Sun 29 @SAC with right foot inflammation/soreness. He was first listed late on 28 Nov, after playing 35 min (36 FP) on Fri 27 vs MEM ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf); [CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/timberwolves-rudy-gobert-iffy-for-sunday-541405/)). Beringer would start if he sits.
  - Rest: MIN plays a back-to-back on Tue 1 @POR and Wed 2 @LAC, and no sit has been announced. He played both nights of 25–26 Oct and 16–17 Nov (ESPN box scores). His 31 Oct absence was low back spasms ([NBA injury report, 31 Oct 6:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-10-31_06_00PM.pdf)). The foot adds some risk to the back-to-back, but nothing has been reported.
  - **Expected return:** no timetable reported. Day-to-day, game-time decision Sun 29. *ESPN est.* 29 Nov.
  - **Verdict:** ESPN confirmed: day-to-day. He has no rest pattern on back-to-backs, so I added no sit row.

### Julian Reese (NO, PF, free agent)

- Rate **6.0** · season 4.3 (6) · L7 — · L15 1.0 (2) · L30 4.3 (6)
- ESPN: day-to-day, ESPN est. 01 Dec (Right Knee, updated 2026-11-25)
- **Rest:** back-to-back Sun 29–Mon 30 Nov; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (16 Nov): The Pelicans transferred Reese from the G League's Laketown Squadron, and he will be available for New Orleans' game against the Warriors on Monday.
- News (24 Sep): Reese agreed to a two-way contract with the Pelicans on Thursday, Keith Smith of Spotrac.com reports.
- **Research:**
  - Rest: the flag does not apply. He is on G League duty: listed Out "G League - Two-Way" for Sun 29 @POR ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)). On 14 Nov, the night he "sat", he was listed Available and simply did not play (unchanged since 26 Nov). His NBA minutes have been 3–9 a game, so there is no role to rest.
  - Knee: he sat out the Squadron's 24 Nov game with a right knee contusion that "may not" mean a long absence ([RotoWire, 25 Nov](https://www.rotowire.com/basketball/headlines/julian-reese-injury-sidelined-due-to-injury-540924)). Nothing newer was found.
  - **Expected return:** no timetable reported (minor knee contusion; he is with the G League anyway). *ESPN est.* 1 Dec.
  - **Verdict:** nothing new found. A fringe two-way big on G League assignment, with no rest pattern and no streaming value.

### Tobias Harris (SA, SF/PF, free agent)

- Rate **28.0** · season — · L7 — · L15 — · L30 — · projected 30.1
- ESPN: out, ESPN est. 03 Dec (Left Calf Strain, updated 2026-11-16)
- **Gap:** listed out, and no news in 5 days (ESPN est. 03 Dec)
- News (16 Nov): Harris (calf) is likely to be sidelined until early December, per Jeff Garcia of KENS 5 San Antonio.
- News (10 Nov): Harris (calf) is out for Wednesday's game against Chicago, Jared Weiss of The Athletic reports.
- **Research:**
  - Gap: still out. Listed Out (left calf strain) for Fri 27 vs LAL ([Heavy, 27 Nov](https://heavy.com/sports/nba/san-antonio-spurs/spurs-great-news-showdown-lakers)) and for Sun 29 vs BOS ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf); [Air Alamo, 28 Nov](https://airalamo.com/spurs-celtics-injury-report-keldon-johnson-s-knee-could-open-the-door-for-carter-bryant)). The only progress reported is a first pregame on-court workout on 22 Nov (AP's Raul Dominguez, via [Heavy, 22 Nov](https://sports.yahoo.com/articles/spurs-good-news-tobias-harris-233454425.html)). No practice with contact has been reported. Haynes's "as early as early December, if everything goes as planned" ([ClutchPoints, 14 Nov](https://clutchpoints.com/nba/san-antonio-spurs/spurs-news-tobias-harris-gets-crucial-injury-update-after-warriors-game)) and Mitch Johnson's "later than he wanted" ([Hoops Rumors, 18 Nov](https://www.hoopsrumors.com/2026/11/southwest-notes-harper-harris-johnson-sengun.html)) still stand.
  - **Expected return:** early December at the earliest (Haynes); the team has given no date. *ESPN est.* 3 Dec, which would make Fri 4 @DAL (Cup quarterfinal) his first game. That is optimistic: no practice has been reported.
  - **Verdict:** nothing new found (unchanged since 26 Nov, apart from two more Out listings). No row: there is no sourced date, and the 7-day rule (6 Dec) would be a guess.

### Jerami Grant (MEM, PF, free agent)

- Rate **23.1** · season 20.3 (15) → 21.6 (14) · L7 — · L15 18.2 (4) → 23.7 (3) · L30 19.6 (11) → 21.4 (10) · projected 27.0
- ESPN: out, ESPN est. 12 Dec (Left Calf, updated 2026-11-23)
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (22 Nov): Grant was diagnosed with a grade 1 left calf strain and will be re-evaluated in two weeks.
- News (22 Nov): Grant (calf) has been ruled out for Monday's game against the Hornets.
- **Research:**
  - Gap: still out. The team release says "grade 1 left calf strain ... will be reevaluated in two weeks" ([Grizzlies medical update, 23 Nov](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49)), which puts the re-evaluation at about 7 Dec. He is listed Out for Sun 29 vs LAL ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)). Nothing newer has been reported.
  - **Expected return:** re-evaluation about 7 Dec, so 8 Dec at the earliest. That is a floor, not a clearance. MEM's first game after it depends on the Cup: the semifinal on 8/9 Dec if they win at POR on Sat 5, or else a consolation game on 9 or 10 Dec. *ESPN est.* 12 Dec. He is out for all of next week (30 Nov–6 Dec) either way.
  - **Verdict:** ESPN corrected. The team's two-week re-evaluation (day after: 8 Dec) comes before ESPN's 12 Dec.
  - Override proposed: return 2026-12-08

### Kon Knueppel (CHA, SG/SF, free agent)

- Rate **4.0** (small sample) · season -2.0 (1) · L7 — · L15 — · L30 -2.0 (1) · projected 35.2
- ESPN: out, ESPN est. 12 Dec (Left Hamstring Strain, updated 2026-11-08)
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (08 Nov): Knueppel (hamstring) was diagnosed with a left hamstring strain Sunday and will be re-evaluated in four weeks.
- News (05 Nov): Knueppel (hamstring) is out for Friday's game against the Celtics.
- **Research:**
  - Gap: still out. On 8 Nov the Hornets announced a left hamstring strain and said he "will be reevaluated in four weeks" ([Yardbarker, 8 Nov](https://www.yardbarker.com/nba/articles/hornets_announce_hamstring_injuries_for_kon_knueppel_dennis_schroder/s1_13132_44534366)), so about 6 Dec. He is listed Out for Sat 28 vs BKN ([NBA injury report, 28 Nov 5:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-28_05_30PM.pdf)). No rehab update since 8 Nov was found. The G League practice stories date from before the setback (31 Oct).
  - **Expected return:** re-evaluation about 6 Dec, so 7 Dec at the earliest. That is a floor, not a clearance (this is a re-aggravation). CHA's first game after it is Mon 7 Dec @TOR. *ESPN est.* 12 Dec. He is out for all of next week.
  - **Verdict:** ESPN corrected. The team's four-week re-evaluation (day after: 7 Dec) comes before ESPN's 12 Dec.
  - Override proposed: return 2026-12-07

## Opponents: this week and next

### Paolo Banchero (ORL, SF/PF, Dr White Slong)

- Rate **56.8** (small sample) · season 47.0 (2) → 65.0 (1) · L7 — · L15 — · L30 — · projected 39.0
- ESPN: out, ESPN est. 29 Nov (Right Ankle Sprain, updated 2026-10-24)
- **Injury:** ESPN est. 29 Nov (Out, Right Ankle Sprain, updated 24 Oct), but the news said on 24 Oct: "Banchero is expected to be sidelined for the next four-to-six weeks due to a right high-ankle sprain, Shams Charania of ESPN reports."
- **Gap:** listed out, and no news in 5 days (ESPN est. 29 Nov)
- News (24 Oct): Banchero is expected to be sidelined for the next four-to-six weeks due to a right high-ankle sprain, Shams Charania of ESPN reports.
- News (23 Oct): Banchero didn't check back in during the fourth quarter of Friday's 115-93 loss to the Timberwolves after being deemed doubtful to return. He finished with 14 points (5-11 FG, 0-2 3Pt, 2-4 FT), six rebounds, five assists and one steal across 26 minutes.
- **Research:**
  - Injury/gap: no update since 24 Nov. He was Out (right high ankle sprain) for Sat 28 @WAS ([NBA injury report, 28 Nov 5:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-28_05_30PM.pdf)), with "still no timetable for his return" ([Yahoo, 28 Nov](https://sports.yahoo.com/nba/articles/final-injury-report-magic-wizards-180000038.html)). For Sun 29 @DET, ORL's official report was "not yet submitted" as of 29 Nov 1:45 AM ET; previews list him Out ([iHeart, 29 Nov](https://957wdae.iheart.com/content/2026-11-29-magic-vs-pistons-injury-report-nov-29/)). The last coach and player comments are still Sweeney's "no timeline right now" (18 Nov) and Banchero's "within the next couple of weeks" ([RealGM, 19 Nov](https://basketball.realgm.com/wiretap/288198/Paolo-Banchero-Hopes-To-Return-Within-Next-Couple-Of-Weeks)). No practice or contact work has been reported. Pages that give "29 Nov at DET" are repeating ESPN's estimate.
  - **Expected return:** no timetable reported. The 1 Dec floor has not passed, so Wed 2 Dec @DAL stays his first possible game; ORL also plays Sun 6 @CLE. *ESPN est.* 29 Nov. If ORL lists him Out for Wed 2 with still no timetable, the rule moves the floor to 9 Dec, and that would take Sun 6 off Dr White Slong's projection too.
  - **Verdict:** ESPN corrected (unchanged since 26 Nov). The existing row stays as it is: the floor has not passed.
  - Override proposed: return 2026-12-01

### Evan Mobley (CLE, PF/C, Matt Wright's Foxies)

- Rate **38.9** · season 39.9 (12) · L7 — · L15 — · L30 36.4 (8) · projected 43.3
- ESPN: out, ESPN est. 29 Nov (Left Toe Sprain, updated 2026-11-16)
- **Injury:** ESPN est. 29 Nov (Out, Left Toe Sprain, updated 16 Nov), but the news said on 16 Nov: "Mobley will receive treatment and participate in rehab after the team confirmed a diagnosis of a left great toe sprain, and he'll be re-evaluated in the next 7-to-10 days."
- **Gap:** listed out, and no news in 5 days (ESPN est. 29 Nov)
- News (16 Nov): Mobley will receive treatment and participate in rehab after the team confirmed a diagnosis of a left great toe sprain, and he'll be re-evaluated in the next 7-to-10 days.
- News (15 Nov): Mobley (toe) has been ruled out for Monday's game against the Bulls.
- **Research:**
  - Injury/gap: he is out Sun 29 vs MIA (3:30 PM ET) with a left great toe sprain ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)). That is his eighth straight missed game. "Saturday's report did not include a timeline for his return" ([Yahoo, 28 Nov](https://sports.yahoo.com/nba/articles/cavaliers-rule-evan-mobley-heat-220818325.html)). The 7–10-day re-evaluation window from 16 Nov ([Cavaliers, 16 Nov](https://www.nba.com/cavaliers/news/releases-evan-mobley-261116)) has passed with no result announced.
  - Before the game on Wed 25, Atkinson said Mobley would move on to live one-on-one and two-on-two work. He gave no date, and as of Thu 26 he had not been cleared for full practice ([Cavaliers Nation, 26 Nov](https://cavaliersnation.com/2026/11/26/kenny-atkinson-provides-optimistic-update-on-evan-mobley-return/)). CLE's games next week are Tue 1 vs IND, Thu 3 @CHI and Sun 6 vs ORL.
  - **Expected return:** no timetable reported. Following the floor rule, his first game is Sun 6 vs ORL, and he could be back sooner. *ESPN est.* 29 Nov.
  - **Verdict:** ESPN corrected. Its 29 Nov estimate is already wrong, because he is ruled out today.
  - Override proposed: return 2026-12-06

### Joel Embiid (PHI, C, Dr White Slong)

- Rate **47.6** · season 39.5 (15) · L7 52.0 (2) · L15 54.0 (4) · L30 37.7 (11) · projected 45.4
- ESPN: day-to-day, ESPN est. 01 Dec (Right Foot Plantar Fasciitis, updated 2026-11-29)
- **Rest:** back-to-back Tue 01–Wed 02 Dec; news on 28 Nov: "Embiid missed two games due to an illness before returning to the floor Friday to face the Pacers, but he is now in line for yet another absence to close out this back-to-back set."; sat the second night of the 24–25 Oct back-to-back, playing the games either side; sat the second night of the 30–31 Oct back-to-back, playing the games either side; sat the first night of the 15–16 Nov back-to-back, playing the games either side
- News (28 Nov): Embiid (foot) chipped in 14 points (5-14 FG, 1-3 3Pt, 3-4 FT), 11 rebounds, three assists and three steals in 28 minutes during Friday's 111-87 victory over the Pacers.
- News (28 Nov): Embiid has been ruled out for Saturday's game against the Rockets due to right foot plantar fasciitis management, Kris Rhim of ESPN.com reports.
- **Research:**
  - Illness is over. He returned Fri 27 at IND (28 min, 41 FP), then was Out Sat 28 at HOU for "Right Foot Plantar Fascia Injury Management", the second night of the back-to-back ([NBA injury report, 28 Nov 5:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-28_05_30PM.pdf); [NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/joel-embiid-ruled-out-against-rockets-on-saturday)). PHI is off until Tue 1 Dec vs MEM.
  - Rest: that was PHI's fourth back-to-back, and he has sat one night of every one of them ([PhillyVoice, 28 Nov](https://phillyvoice.com/sixers-vs-rockets-injury-report-lebron-james-status-joel-embiid-jaylen-brown-hamstring-nba-76ers-news-analysis); [HoopsHype via Yahoo, 28 Nov](https://sports.yahoo.com/nba/articles/joel-embiid-lebron-james-jaylen-085659977.html)). Embiid said he hopes to play both nights of a back-to-back "sooner rather than later" (Sixers Wire, relayed by [World Today News, 28 Nov](https://www.world-today-news.com/76ers-star-joel-embiid-lebron-james-and-jaylen-brown-ruled-out-against-rockets/)). No sit has been announced for Tue 1 vs MEM or Wed 2 vs DEN. Expect him to miss one of the two (4 of 4 so far), but which one is unknown.
  - **Expected return:** day-to-day (plantar fascia management). No timetable reported, and he is expected to play Tue 1 Dec vs MEM. *ESPN est.* 1 Dec.
  - **Verdict:** ESPN confirmed. 1 Dec fits, but plan on him playing one game of the Tue 1–Wed 2 Dec back-to-back. There is no row without a team statement.

### Amen Thompson (HOU, SG/SF, Matt Wright's Foxies)

- Rate **40.9** · season 37.7 (19) · L7 43.7 (3) · L15 41.4 (7) · L30 36.4 (14) · projected 40.0
- ESPN: active
- **Rest:** back-to-back Mon 30–Tue 01 Dec; sat the second night of the 15–16 Nov back-to-back, playing the games either side
- News (28 Nov): Thompson finished with 20 points (8-11 FG, 0-1 3Pt, 4-5 FT), five rebounds, five assists and one steal across 26 minutes in Saturday's 131-93 victory over Philadelphia.
- News (26 Nov): Thompson posted 18 points (7-14 FG, 4-9 FT), 10 rebounds, four assists and two blocks across 36 minutes during Wednesday's 116-104 win over Phoenix.
- **Research:**
  - Rest: he is healthy. He played 26 min in Sat 28's 131-93 rout of PHI (20 pts on 8-11 FG, 5 reb, 5 ast; 41 FP) ([ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910050)). HOU has no game Sun 29. HOU's report for Mon 30 vs LAL was still "not yet submitted" ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)).
  - Unchanged since 26 Nov: his only second-night absence (16 Nov) was for left knee soreness, not rest ([ClutchPoints, 16 Nov](https://clutchpoints.com/nba/houston-rockets/rockets-news-amen-thompson-out-heat-game-concerning-injury-update)). No sit has been announced for Mon 30 vs LAL or Tue 1 vs TOR. His L7 of 43.7 (3) is 6.0 over his season 37.7, from efficient scoring (20+ points in 3 of his last 4 games).
  - **Verdict:** ESPN confirmed. No game Sun 29, and no rest risk reported for next week's back-to-back.

### Pascal Siakam (IND, PF, Matt Wright's Foxies)

- Rate **31.6** · season 36.5 (19) · L7 26.5 (4) · L15 30.5 (8) · L30 35.2 (14) · projected 41.1
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 01–02 Nov back-to-back, playing the games either side
- News (28 Nov): Siakam contributed 11 points (3-14 FG, 0-4 3Pt, 5-6 FT), two rebounds, two assists and one steal over 25 minutes during Friday's 111-87 loss to Philadelphia.
- News (23 Nov): Siakam (hip) will play in Monday's game against the Thunder, Justin Martinez of The Oklahoman reports.
- **Research:**
  - Rest: IND has no game Sun 29. Next week's back-to-back is Tue 1 @CLE and Wed 2 @ATL; the ATL game was moved up from 3 Dec ([Roundtable via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/pacers-rick-carlisle-gives-vague-011143066.html)). He was not on IND's injury report for Sat 28 (same source) and played both nights, 25 and 30 min. No sit has been announced. His only second-night absence was 2 Nov.
  - Form: his L7 of 26.5 (4) is 10.0 under his season 36.5. The cause is shooting, not minutes or an injury. He went 3-14 for 11 pts in Fri's 111-87 loss to PHI (25 min) ([ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909328)), then 6-14 for 14 pts, 5 reb and 4 ast in Sat's 108-107 loss @CHI (30 min) ([ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910048)).
  - **Verdict:** ESPN confirmed. Active, with no rest announced for 1–2 Dec.

### Derrick White (BOS, PG/SG, Dr White Slong)

- Rate **27.0** · season 29.3 (18) · L7 23.7 (3) · L15 25.5 (6) · L30 29.0 (14) · projected 37.0
- ESPN: active
- **Rest:** back-to-back Sun 29–Mon 30 Nov; sat the first night of the 21–22 Nov back-to-back, playing the games either side
- News (27 Nov): White logged 13 points (4-8 FG, 2-5 3Pt, 3-4 FT), three rebounds, two steals and one block over 31 minutes during the Celtics' 87-86 loss to the Hawks on Friday.
- News (25 Nov): White notched six points (2-10 FG, 2-6 3Pt), seven rebounds, five assists and one steal across 30 minutes during Tuesday's 131-116 victory over Washington.
- **Research:**
  - Rest: he is not on BOS's report for Sun 29 at SA ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)). BOS's report for Mon 30 at DAL was "not yet submitted". His only miss this season, on 21 Nov, was the left AC joint sprain, not rest ([NBC Sports, 22 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-22/derrick-white-shoulder-off-injury-report-vs-gsw)). No sit has been reported for 29–30 Nov.
  - Role: Jaylen Brown was not traded this week. He went to PHI in the offseason trade that brought Paul George to Boston ([NBC Boston, 23 Sep](https://www.nbcboston.com/news/local/ramp-to-camp-celtics-x-factor-paul-george-derrick-white/4019345/)), so White's role has had Brown gone all season. He started at PG Fri 27 vs ATL with Gonzalez, George, Tatum and Queta ([Hottakes citing Underdog NBA, 27 Nov](https://hottakes.com/articles/celtics-roll-out-chaotic-2k-style-starting-lineup-against-hawks-db4f416c-9fc8-4ecc-a548-26eb94012f9a)) and played 31 min. His dip comes from his shooting (28.6% from three in November), not from minutes.
  - **Verdict:** nothing new found. His rest risk for Mon 30 at DAL is low, and his role is unchanged.

### Andrew Nembhard (IND, PG/SG, Matt Wright's Foxies)

- Rate **26.6** · season 30.7 (16) · L7 24.2 (4) · L15 23.0 (6) · L30 29.8 (12) · projected 28.2
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 25–26 Oct back-to-back, playing the games either side; sat the second night of the 01–02 Nov back-to-back, playing the games either side
- News (27 Nov): Nembhard put up 14 points (5-10 FG, 2-6 3Pt, 2-2 FT), four rebounds, three assists and a steal in 25 minutes during Friday's 111-87 loss to the 76ers.
- News (23 Nov): Nembhard produced 16 points (5-13 FG, 2-3 3Pt, 4-7 FT), two rebounds and eight assists in 32 minutes during Sunday's 113-106 loss to the Knicks.
- **Research:**
  - Rest: unchanged since 26 Nov. He played both nights of Fri 27–Sat 28, 26 and 38 min, with no injury listing ([ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910048)). IND has no game Sun 29, and no sit has been announced for Tue 1 @CLE or Wed 2 @ATL. Both of his earlier second-night absences (26 Oct, 2 Nov) were filed as injuries.
  - Role: he still runs the point. Haliburton (left hamstring strain; no timetable reported, *ESPN est.* 13 Dec) was out Sat. Carlisle said "we're not there yet" ([Roundtable via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/pacers-rick-carlisle-gives-vague-011143066.html)). Nembhard had 9 ast in 38 min Sat but shot 3-15. That poor shooting explains his L7 of 24.2 (4), 6.5 under his season 30.7. McConnell (hamstring management) played 12 min Sat.
  - **Verdict:** nothing new found. No rest announced, and his role is intact until Haliburton returns.

### Jonathan Kuminga (MIN, SF/PF, Dr White Slong)

- Rate **24.7** · season 27.8 (19) · L7 23.5 (4) · L15 24.6 (7) · L30 25.2 (14) · projected 26.3
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 16–17 Nov back-to-back, playing the games either side
- News (28 Nov): Kuminga racked up 19 points (8-14 FG, 1-4 3Pt, 2-4 FT), six rebounds, one assist and one steal over 40 minutes during Friday's 114-109 loss to the Grizzlies.
- News (26 Nov): Kuminga amassed seven points (3-8 FG, 0-3 3Pt, 1-2 FT), five rebounds, one assist, one block and one steal over 32 minutes during Wednesday's 113-106 win over the Thunder.
- **Research:**
  - Rest: he is not on MIN's report for Sun 29 at SAC ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)). He led MIN with 40 min Fri 27 vs MEM (19 pts). Anthony Edwards (knee arthroscopy, still no timeline: [Yahoo Sports, 19 Nov](https://sports.yahoo.com/articles/anthony-edwards-details-knee-rehab-204000385.html)) and LaMelo Ball (left ankle sprain, day-to-day per Finch: [Yahoo Sports, 27 Nov](https://sports.yahoo.com/nba/articles/timberwolves-lamelo-ball-ruled-grizzlies-204228406.html)) are out. His only back-to-back miss, on 17 Nov, was a shoulder contusion, not rest. Nothing has been said about Tue 1 at POR or Wed 2 at LAC.
  - **Verdict:** nothing new found (unchanged since 26 Nov). His rest risk for 1–2 Dec is low, and his minutes stay high while Edwards and Ball are out.

### RJ Barrett (TOR, SG/SF, Dr White Slong)

- Rate **33.6** · season 36.4 (14) · L7 — · L15 31.5 (2) · L30 34.7 (10) · projected 32.6
- ESPN: out, ESPN est. 13 Dec (Right Hamstring Strain, updated 2026-11-19)
- **Gap:** listed out, and no news in 5 days (ESPN est. 13 Dec)
- News (19 Nov): Barrett has been diagnosed with a right hamstring strain and will be re-evaluated in two weeks, Brett Siegel of ClutchPoints.com reports.
- News (18 Nov): Barrett (hamstring) is out for Wednesday's game against the Wizards, Michael Grange of Sportsnet.ca reports.
- **Research:**
  - On 19 Nov the Raptors diagnosed a mild right hamstring strain and said he would be re-evaluated in two weeks, about Thu 3 Dec ([Yahoo Sports, 19 Nov](https://sports.yahoo.com/nba/article/raptors-rj-barrett-out-with-strained-right-hamstring-collin-murray-boyles-placed-in-concussion-protocol-213115733.html)). He did individual work, including shooting drills, at practice on Thu 26 Nov ([Canadian Press via TSN, 26 Nov](https://www.tsn.ca/nba/article/raptors-thankful-for-rare-three-day-break-and-a-chance-to-reset-after-slow-start/)). He is Out Sun 29 vs DEN, his fifth straight miss ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)).
  - TOR plays Tue 1 at HOU and Wed 2 at SA, both before the re-evaluation, and then not again until Mon 7 Dec vs CHA. He should miss all of next week (30 Nov–6 Dec). Mon 7 vs CHA is the first possible game if the re-evaluation goes well.
  - **Expected return:** re-evaluation about 3 Dec (Raptors, 19 Nov), so Mon 7 Dec vs CHA at the earliest. This is a floor, not a confirmed return. *ESPN est.* 13 Dec.
  - **Verdict:** ESPN corrected, slightly. 13 Dec may be late, since the re-evaluation makes 7 Dec possible. Either way he plays no game next week.
  - Override proposed: return 2026-12-04

## Other rosters: injury flags only

### Karl-Anthony Towns (NY, C, Melbourne poopoo)

- Rate **55.7** · season 52.3 (18) · L7 58.3 (3) · L15 58.4 (7) · L30 53.8 (13) · projected 44.1
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 27 Nov: "Towns is questionable for Friday's game against the Heat due to a right abdominal contusion."
- News (27 Nov): Towns produced 19 points (7-12 FG, 1-4 3Pt, 4-6 FT), 10 rebounds, four assists and one block in 34 minutes during Friday's 108-105 loss to the Heat.
- News (27 Nov): Towns (abdomen) is available for Friday's game against the Heat, Ira Winderman of the South Florida Sun Sentinel reports.
- **Research:**
  - The right abdominal contusion that made him questionable Fri 27 vs MIA cleared pregame checks, and he came off the report ([FantasyPros citing Ira Winderman, 27 Nov](https://www.fantasypros.com/nba/news/623032/karl-anthony-towns-abdomen-off-injury-report-friday.php)). He played 34 min (19 pts, 10 reb, 40 FP). He is not on NY's report for Sun 29 vs ATL ([NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf)). No restriction has been reported.
  - **Expected return:** not missing games (played 27 Nov, not listed for 29 Nov). He is not in ESPN's injury feed, so there is no *ESPN est.*
  - **Verdict:** ESPN confirmed. He is healthy enough to play and is not in ESPN's feed.

**Summary**
- Embiid has sat one night of all four PHI back-to-backs. Expect him to miss Tue 1 vs MEM or Wed 2 vs DEN, though nothing has been announced, so there is no sit row (*ESPN est.* 1 Dec, day-to-day).
- RJ Barrett is re-evaluated about 3 Dec and misses all of next week. His first possible game is Mon 7 Dec vs CHA. The return row (2026-12-04) replaces *ESPN est.* 13 Dec.
- Derrick White, Kuminga and Towns are not on Sunday's reports. Brown went to PHI in the offseason, not this week, so White's starting role is unchanged.

### Jaylen Brown (PHI, SG/SF, Snow Time Lakers)

- Rate **42.8** · season 38.5 (16) → 40.7 (15) · L7 22.5 (2) → 40.0 (1) · L15 36.5 (4) → 47.0 (3) · L30 38.8 (11) → 42.2 (10) · projected 38.6
- ESPN: day-to-day, ESPN est. 01 Dec (Left Hamstring, updated 2026-11-29)
- **Injury:** ESPN est. 01 Dec (Day-To-Day, Left Hamstring, updated 29 Nov), but the news said on 27 Nov: "Brown (hamstring) underwent an MRI that showed no signs of a new injury or re-aggravation, but he didn't travel with the 76ers on their current road trip and will therefore miss the next two games, Kris Rhim of ESPN reports."
- News (27 Nov): Brown (hamstring) underwent an MRI that showed no signs of a new injury or re-aggravation, but he didn't travel with the 76ers on their current road trip and will therefore miss the next two games, Kris Rhim of ESPN reports.
- News (26 Nov): Brown (hamstring) is out for Friday's game against the Pacers.
- **Research:**
  - Trade confirmed: Boston traded Brown to Philadelphia. Charania (ESPN) reported the deal on 1 Jul, and it became official on 6 Jul. PHI received Brown. BOS received Paul George, a 2028 first, PHI's 2031 first (unprotected), a 2028 second (best of GSW/OKC/MIL) and a 2030 second (best of WAS/POR/PHX) ([NBA.com, 6 Jul](https://www.nba.com/news/reports-sixers-to-acquire-jaylen-brown-from-celtics); [CBS Boston, 2 Jul](https://www.cbsnews.com/boston/news/jaylen-brown-traded-boston-celtics-philadelphia-76ers/)).
  - Injury: he re-aggravated the left hamstring Wed 25 vs MIA (17 min). The MRI showed no new injury or re-aggravation. He did not travel, so he missed Fri 27 @IND and Sat 28 @HOU. Nurse: "We'll just see when we get back" ([Inquirer, 27 Nov](https://www.inquirer.com/sixers/sixers-jaylen-brown-hamstring-injury-mri-20261127.html)). "The earliest Brown could return is Dec. 1, when the Sixers play the Memphis Grizzlies" ([Kris Rhim, ESPN via 6abc, 28 Nov](https://6abc.com/post/mri-76ers-star-jaylen-browns-left-hamstring-showed-no-new-injury/20092287/)). PHI's report for Tue is not out yet.
  - PHI plays a back-to-back Tue 1 vs MEM and Wed 2 vs DEN, then Fri 4 @ATL. No source has said whether he would play both nights. His L7 of 22.5 (2) → 40.0 (1) is a small sample: the dropped game is the 17-min injury exit.
  - **Expected return:** earliest Tue 1 Dec vs MEM; Nurse said no date is confirmed. *ESPN est.* 1 Dec.
  - **Verdict:** ESPN confirmed. Its 1 Dec estimate matches the earliest reported game, so no row is needed.

### Kyrie Irving (DAL, PG, Snow Time Lakers)

- Rate **38.9** · season 39.9 (15) · L7 33.7 (3) · L15 42.0 (5) · L30 41.0 (11) · projected 44.2
- ESPN: out, ESPN est. 30 Nov (Left Knee, updated 2026-11-28)
- **Injury:** ESPN est. 30 Nov (Out, Left Knee, updated 28 Nov), but the news said on 27 Nov: "The Mavericks will give Irving a breather to manage his surgically repaired left knee."
- News (27 Nov): Irving (knee) has been ruled out for Friday's game against the Suns, Noah Weber of TheSmokingCuban.com reports.
- News (27 Nov): Irving is listed as questionable for Friday's game against the Suns due to left knee injury management.
- **Research:**
  - He was listed questionable, then ruled out of Friday's 113-109 Cup win at PHX (27 Nov) with "left knee injury management". Dallas called it a breather for his surgically repaired knee, not a new injury. It was not a back-to-back: Dallas had been off since Tue 24 Nov. [RotoWire, 27 Nov](https://www.rotowire.com/basketball/headlines/kyrie-irving-injury-wont-play-friday-541197); [Dallas Sports Journal, 27 Nov](https://dallassportsjournal.com/kyrie-irving-out-mavericks-suns-nba-cup/); [NBA injury report, 27 Nov 8:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-27_08_00PM.pdf)
  - Dallas has no game Sat 28 or Sun 29. The next game is Mon 30 Nov vs BOS, and Dallas had not yet submitted its report for that game as of the 29 Nov 1:30 AM ET report. Week of 30 Nov: vs BOS Mon 30, vs ORL Wed 2 Dec, vs SA Fri 4 Dec, with no back-to-back. [NBA injury report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf); [ESPN schedule](https://www.espn.com/nba/team/schedule/_/name/dal)
  - Pattern: he also sat the second night of a back-to-back on 15 Nov (knee management) but played both nights of 21–22 Nov. No source says he will sit Monday or any game next week.
  - **Expected return:** no timetable reported. This was a planned maintenance absence, and Mon 30 Nov vs BOS is his first chance to play. *ESPN est.* 30 Nov
  - **Verdict:** ESPN confirmed. A one-game knee rest, and the estimate falls on Dallas's next game. Check Dallas's report for 30 Nov (due Sunday afternoon ET) before relying on him.

## Sources

- ESPN fantasy player news (`site.api.espn.com/apis/fantasy/v2/games/fba/news/players`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-11-29 06:38 UTC.
- **Research links:** [NBC Sports, 27 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-27/pistons-want-to-give-cunningham-time-to-recover) · [official report, 29 Nov 1:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf) · [CP24, 24 Nov](https://www.cp24.com/news/sports/2026/11/24/kawhi-leonard-out-at-least-another-week-as-he-recovers-from-knee-swelling/) · [NBA.com Cup FAQ, 28 Nov](https://www.nba.com/news/nba-cup-frequently-asked-questions) · [link](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-records-2216-double-double/) · [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-25_04_00AM.pdf) · [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-23_11_45PM.pdf) · [link](https://sports.yahoo.com/nba/articles/steve-kerr-addresses-warriors-look-221429191.html) · [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-24_05_30PM.pdf) · [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-25_03_30AM.pdf) · [link](https://www.nba.com/jazz/news/jusuf-nurkic-injury-update-3) · [link](https://www.blazersedge.com/trail-blazers-news/118895/portland-trail-blazers-ja-morant-nba-injury-news-return-micah-nori-spurs-grizzlies) · [link](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-24/daniss-jenkins-dishes-out-10-assists-vs-orlando) · [Yahoo/EssentiallySports, 27 Nov](https://sports.yahoo.com/nba/articles/latest-kawhi-leonard-footage-sparks-031329597.html) · [CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/bulls-jalen-smith-getting-start-saturday/) · [CBS box score, 28 Nov](https://www.cbssports.com/nba/gametracker/boxscore/NBA_20261128_IND@CHI/) · [CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/celtics-mitchell-robinson-questionable-for-sunday-541376/) · [Celtics.com, 27 Nov](https://www.nba.com/celtics/news/gamerecap-keys-20261127-atlbos) · [CBS/RotoWire, 28 Nov](https://cbssports.com/fantasy/basketball/news/raptors-scottie-barnes-explodes-for-34-points-friday) · [Yahoo/RaptorsHQ, 28 Nov](https://sports.yahoo.com/nba/articles/barrett-miss-fifth-consecutive-game-232842380.html) · [CP24, 18 Nov](https://www.cp24.com/news/sports/2026/11/18/raptors-forward-barnes-out-against-wizards-barrett-questionable/) · [Yahoo/Pelicans On SI, 27 Nov](https://sports.yahoo.com/nba/articles/two-orleans-pelicans-upgraded-injury-015115028.html) · [CBS/RotoWire, 23 Nov](https://www.cbssports.com/fantasy/basketball/news/pelicans-trey-murphy-returning-to-starting-five/) · [CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/celtics-paul-george-coughs-up-ball-six-times-friday/) · [HoopsHype, 2 Nov](https://www.hoopshype.com/story/sports/nba/rumors/2026/11/02/paul-george-rest-out/92568567007/) · [NBC Sports, 22 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-22/paul-george-rest-ruled-out-vs-golden-state) · [Kings On SI, 25 Nov](https://www.si.com/nba/kings/onsi/kings-maxime-raynaud-gets-promising-injury-update-after-17-game-absence) · [CBS/RotoWire, 25 Nov](https://www.cbssports.com/fantasy/basketball/news/kings-maxime-raynaud-recalled-to-nba-540983/) · [HoopsHype, 27 Nov](https://hoopshype.com/story/sports/nba/2026/11/27/nba-trade-machine-rankings-anthony-davis-tyler-herro-naz-reid/92981745007) · [Bleacher Report, 22 Nov](https://bleacherreport.com/articles/25536410-dejounte-murray-hasnt-been-pelicans-arena-trade-request-latest-nba-rumors-suns-talks) · [NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/chi-starts-jones-hield-okoro-buzelis-smith) · [NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/buddy-hield-hits-five-three-pointers-scores-19) · [CBS/RotoWire, 27 Nov](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-out-vs-indiana/) · [NBA injury report, 28 Nov 11:45 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-28_11_45PM.pdf) · [Bulls, 22 Nov](https://www.nba.com/bulls/news/norman-powell-medical-update) · [ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909327) · [ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910049) · [NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/ousmane-dieng-finishes-with-13-9-9-1-2-stat-line) · [Chicago Sun-Times, 28 Nov](https://chicago.suntimes.com/bulls/2026/11/28/tre-jones-josh-giddey-chicago-bulls-indiana-pacers-tiago-splitter-dailyn-swain-buddy-hield-matas-buzelis-jordan-hawkins) · [Particle, 28 Nov](https://particle.news/story/giddey-ruled-out-with-sore-ankle-as-bulls-turn-to-g-league-call-up-and-rally-to-beat-pacers) · [CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/bulls-josh-giddey-ruled-out-saturday/) · [NBC Sports, 27 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-27/isaiah-joe-scores-22-off-the-bench-in-win-vs-bucks) · [NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/cade-cunningham-knee-remains-out-sunday-vs-orl) · [Detroit Jock City, 24 Nov](https://detroitjockcity.com/pistons-injury-report-magic-latest-cunningham-duren-robinson-01m87k7thznw) · [CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/76ers-dominick-barlow-wont-play-saturday/) · [Inquirer, 27 Nov](https://www.inquirer.com/sixers/sixers-jaylen-brown-hamstring-injury-mri-20261127.html) · [Yahoo, 27 Nov](https://sports.yahoo.com/nba/articles/jaylen-brown-injury-return-timeline-060641026.html) · [NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/dominick-barlow-back-out-saturday-vs-rockets) · [NBC Sports Philadelphia, 28 Nov](https://www.nbcsportsphiladelphia.com/nba/philadelphia-76ers/sixers-vs-rockets-injury-report-lebron-james-joel-embiid-jaylen-brown/770282/) · [CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/raptors-jakob-poeltl-flirts-with-double-double-friday/) · [NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/collin-murray-boyles-knee-questionable-sunday) · [CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/hornets-coby-white-pours-in-season-high-37-points-in-loss/) · [Hoops Rumors, 20 Nov](https://www.hoopsrumors.com/2026/11/hornets-notes-white-james-allen-steinbach.html) · [Chicago Sun-Times, 28 Nov](https://chicago.suntimes.com/bulls/2026/11/28/josh-giddey-chicago-bulls-caleb-wilson-norman-powell-nba-cup-schedule) · [Bulls, 12 Nov](https://www.nba.com/bulls/news/caleb-wilson-medical-update) · [ESPN, 12 Nov](https://www.espn.com/nba/story/_/id/50464091/sources-bulls-wilson-surgery-hand-4-6-weeks) · [RotoWire, citing Lewenberg of TSN, 28 Nov](https://www.rotowire.com/basketball/headlines/collin-murray-boyles-injury-questionable-to-play-sunday-541389) · [Raptors Republic, 27 Nov](https://raptorsrepublic.com/2026/11/27/quick-reaction-nets-100-raptors-124/) · [CBS/RotoWire, 23 Nov](https://www.cbssports.com/fantasy/basketball/news/raptors-collin-murray-boyles-manning-bench-role-in-return/) · [NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/zach-edey-ankle-doubtful-sunday-vs-lakers) · [SI box score, 27 Nov](https://www.si.com/nba/scoreboard/grizzlies-vs-timberwolves-11-27-2026-1766) · [Hoops Rumors, 24 Nov](https://www.hoopsrumors.com/2026/11/grizzlies-notes-boozer-edey-lineups-jerome.html) · [RotoWire, 28 Nov](https://www.rotowire.com/basketball/headlines/zach-edey-injury-doubtful-to-play-sunday-541375) · [NBA injury report, 19 Nov 5:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-19_05_30PM.pdf) · [NBA injury report, 2 Nov 8:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-02_08_00PM.pdf) · [ESPN player news, 28 Nov](https://www.espn.com/nba/player/_/id/4066648/rui-hachimura) · [CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/timberwolves-rudy-gobert-iffy-for-sunday-541405/) · [NBA injury report, 31 Oct 6:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-10-31_06_00PM.pdf) · [RotoWire, 25 Nov](https://www.rotowire.com/basketball/headlines/julian-reese-injury-sidelined-due-to-injury-540924) · [Heavy, 27 Nov](https://heavy.com/sports/nba/san-antonio-spurs/spurs-great-news-showdown-lakers) · [Air Alamo, 28 Nov](https://airalamo.com/spurs-celtics-injury-report-keldon-johnson-s-knee-could-open-the-door-for-carter-bryant) · [Heavy, 22 Nov](https://sports.yahoo.com/articles/spurs-good-news-tobias-harris-233454425.html) · [ClutchPoints, 14 Nov](https://clutchpoints.com/nba/san-antonio-spurs/spurs-news-tobias-harris-gets-crucial-injury-update-after-warriors-game) · [Hoops Rumors, 18 Nov](https://www.hoopsrumors.com/2026/11/southwest-notes-harper-harris-johnson-sengun.html) · [Grizzlies medical update, 23 Nov](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49) · [Yardbarker, 8 Nov](https://www.yardbarker.com/nba/articles/hornets_announce_hamstring_injuries_for_kon_knueppel_dennis_schroder/s1_13132_44534366) · [NBA injury report, 28 Nov 5:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-28_05_30PM.pdf) · [Yahoo, 28 Nov](https://sports.yahoo.com/nba/articles/final-injury-report-magic-wizards-180000038.html) · [iHeart, 29 Nov](https://957wdae.iheart.com/content/2026-11-29-magic-vs-pistons-injury-report-nov-29/) · [RealGM, 19 Nov](https://basketball.realgm.com/wiretap/288198/Paolo-Banchero-Hopes-To-Return-Within-Next-Couple-Of-Weeks) · [Yahoo, 28 Nov](https://sports.yahoo.com/nba/articles/cavaliers-rule-evan-mobley-heat-220818325.html) · [Cavaliers, 16 Nov](https://www.nba.com/cavaliers/news/releases-evan-mobley-261116) · [Cavaliers Nation, 26 Nov](https://cavaliersnation.com/2026/11/26/kenny-atkinson-provides-optimistic-update-on-evan-mobley-return/) · [NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/joel-embiid-ruled-out-against-rockets-on-saturday) · [PhillyVoice, 28 Nov](https://phillyvoice.com/sixers-vs-rockets-injury-report-lebron-james-status-joel-embiid-jaylen-brown-hamstring-nba-76ers-news-analysis) · [HoopsHype via Yahoo, 28 Nov](https://sports.yahoo.com/nba/articles/joel-embiid-lebron-james-jaylen-085659977.html) · [World Today News, 28 Nov](https://www.world-today-news.com/76ers-star-joel-embiid-lebron-james-and-jaylen-brown-ruled-out-against-rockets/) · [ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910050) · [ClutchPoints, 16 Nov](https://clutchpoints.com/nba/houston-rockets/rockets-news-amen-thompson-out-heat-game-concerning-injury-update) · [Roundtable via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/pacers-rick-carlisle-gives-vague-011143066.html) · [ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909328) · [ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910048) · [NBC Sports, 22 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-22/derrick-white-shoulder-off-injury-report-vs-gsw) · [NBC Boston, 23 Sep](https://www.nbcboston.com/news/local/ramp-to-camp-celtics-x-factor-paul-george-derrick-white/4019345/) · [Hottakes citing Underdog NBA, 27 Nov](https://hottakes.com/articles/celtics-roll-out-chaotic-2k-style-starting-lineup-against-hawks-db4f416c-9fc8-4ecc-a548-26eb94012f9a) · [Yahoo Sports, 19 Nov](https://sports.yahoo.com/articles/anthony-edwards-details-knee-rehab-204000385.html) · [Yahoo Sports, 27 Nov](https://sports.yahoo.com/nba/articles/timberwolves-lamelo-ball-ruled-grizzlies-204228406.html) · [Yahoo Sports, 19 Nov](https://sports.yahoo.com/nba/article/raptors-rj-barrett-out-with-strained-right-hamstring-collin-murray-boyles-placed-in-concussion-protocol-213115733.html) · [Canadian Press via TSN, 26 Nov](https://www.tsn.ca/nba/article/raptors-thankful-for-rare-three-day-break-and-a-chance-to-reset-after-slow-start/) · [FantasyPros citing Ira Winderman, 27 Nov](https://www.fantasypros.com/nba/news/623032/karl-anthony-towns-abdomen-off-injury-report-friday.php) · [NBA.com, 6 Jul](https://www.nba.com/news/reports-sixers-to-acquire-jaylen-brown-from-celtics) · [CBS Boston, 2 Jul](https://www.cbsnews.com/boston/news/jaylen-brown-traded-boston-celtics-philadelphia-76ers/) · [Kris Rhim, ESPN via 6abc, 28 Nov](https://6abc.com/post/mri-76ers-star-jaylen-browns-left-hamstring-showed-no-new-injury/20092287/) · [RotoWire, 27 Nov](https://www.rotowire.com/basketball/headlines/kyrie-irving-injury-wont-play-friday-541197) · [Dallas Sports Journal, 27 Nov](https://dallassportsjournal.com/kyrie-irving-out-mavericks-suns-nba-cup/) · [NBA injury report, 27 Nov 8:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-27_08_00PM.pdf) · [ESPN schedule](https://www.espn.com/nba/team/schedule/_/name/dal)
