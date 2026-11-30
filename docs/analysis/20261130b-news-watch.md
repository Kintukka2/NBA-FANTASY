# News watch: 30 Nov 2026

- Generated 2026-11-30 21:55 UTC by `council/news_watch.py`. This is **data, not a verdict**: each flag is a question for the research step.
- **Scope:** 14 on our roster, 57 free agents and waiver players (the top 40 by rate, and injured ones worth 25+ FP/g last season or on projection), and 96 on other teams' rosters (injury flags only, except this week's and next week's opponents: Dr White Slong, Cream Abdul-Yammar). News is ESPN's fantasy feed (RotoWire's notes); role, minutes and rest read the last 4 days.
- **Flags:** 36 players. *injury*: ESPN's label or date disagrees with the news; *role*: into or out of the starting lineup; *minutes*: last 3 games 5+ min off the season, or a minutes limit; *rest*: a back-to-back in the next 7 days with a rest signal; *gap*: out with no date, or no news in 5 days.
- **Rate** is the weighted, outlier-adjusted rate (`council/gamelog.py`). **Role rate** is FP per minute this season (outliers out) times his minutes in the new role. The plans use it only once the research confirms the role and records it in `council/news_overrides.csv`.

## What changed for us

Since this morning's run (30 Nov ~06:00 UTC). Tonight's official report: [NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf).

- **Roster move recorded (ESPN sync):** Anthony Black dropped, Kel'el Ware added.
- **Our players:**
  - **Out Monday:**
    - **Paul George:** rest on the second night of a back-to-back; RotoWire expects him back Wed.
    - **Trey Murphy III:** bilateral patellar tendinopathy, second night of a back-to-back; expected Wed (*ESPN est.* 2 Dec).
    - **Cade Cunningham:** no timetable reported; *ESPN est.* 2 Dec.
    - **Jalen Duren:** no timetable reported; *ESPN est.* 2 Dec.
  - **Jamal Murray** is questionable Mon (left knee injury management) and could rest. He should play Wed and Sun.
  - **Kel'el Ware** starts for Milwaukee all week. **Myles Turner** has a right MCL sprain and will be re-evaluated in six weeks (*ESPN est.* 12 Jan).
  - **Kawhi Leonard** is out Tue at HOU. The ~1 Dec re-evaluation is still pending (*ESPN est.* 7 Dec), so his first possible game is Mon 7 Dec.
  - **Saddiq Bey** returns to the bench Mon with Zion back. He keeps extra minutes with Murphy, Herbert Jones and Dejounte Murray out.
  - **Jalen Smith** and **Scottie Barnes** are not on Tuesday's report.
- **Targets:**
  - **Buddy Hield** starts Tue: Norman Powell is out (no timetable reported; *ESPN est.* 3 Dec). New row: role 30, Tue only.
  - **Tre Jones** goes back to the bench: Josh Giddey is probable.
  - **Zach Edey** sits Tue (ankle management). New sit row.
  - **Isaiah Joe** keeps big minutes Mon, with Cunningham, Duren, Duncan Robinson (questionable) and Kevin Huerter (questionable) out.
  - **Coby White** may no longer have a minutes limit (one analyst's reading; nothing from the team).
  - **Dominick Barlow** is probable Tue. Jaylen Brown is out again.
  - **Ousmane Dieng:** no minutes figure from any source. His 57-FP game rests on one game (small sample).
  - **De'Andre Hunter** had −7 FP in a blowout (dropped as an outlier).
- **This week's opponent (Dr White Slong):**
  - **Giannis Antetokounmpo** is questionable Tue with left posterior tibialis tightness, the same leg as Sunday's warm-up scare ([NBA injury report, 30 Nov 5:15 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_15PM.pdf)).
  - **Joel Embiid** practised and plays Tue. A Wed sit is likely but not announced.
  - **Ja Morant** has no minutes limit.
  - **Paolo Banchero:** no timetable reported; *ESPN est.* 6 Dec.
  - **RJ Barrett** is out Tue (row floor 4 Dec).
- **Others:** Davis, Herro, Diabate and Zion are cleared for Mon. Curry could return Mon 7 Dec on a restriction. Lillard is day-to-day.
- **Overrides:**
  - **Added:** Hield (role 30, Tue only) and Edey (sit Tue).
  - **Re-sourced, same values:** Dejounte Murray, Barrett, Grant, Jackson Jr.
- **Re-run the matchup:** yes. Done: the plan uses these rows.

## Overrides (`council/news_overrides.csv`)

| Player | Kind | Value | Until | Source | State |
|---|---|---|---|---|---|
| Aday Mara | role | 27 | 2026-12-05 | [link](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-records-2216-double-double/) | in force |
| Maxime Raynaud | return | 2026-12-02 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_45PM.pdf) | in force |
| Dejounte Murray | return | 2026-12-06 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_45PM.pdf) | in force |
| Charles Bassey | role | 24 | 2026-12-08 | [link](https://sports.yahoo.com/nba/articles/steve-kerr-addresses-warriors-look-221429191.html) | in force |
| Jaren Jackson Jr. | return | 2026-12-09 | — | [link](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523) | in force |
| RJ Barrett | return | 2026-12-04 | — | [link](https://sports.yahoo.com/nba/article/raptors-rj-barrett-out-with-strained-right-hamstring-collin-murray-boyles-placed-in-concussion-protocol-213115733.html) | in force |
| Evan Mobley | return | 2026-12-06 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_45PM.pdf) | in force |
| Jerami Grant | return | 2026-12-08 | — | [link](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49) | in force |
| Kon Knueppel | return | 2026-12-07 | — | [link](https://www.yardbarker.com/nba/articles/hornets_announce_hamstring_injuries_for_kon_knueppel_dennis_schroder/s1_13132_44534366) | in force |

## Summary

| Player | NBA | League | Flags | Rate | Role rate | ESPN status |
|---|---|---|---|---:|---:|---|
| **Kawhi Leonard** | TOR | us | injury, gap | 43.3 † | — | out, ESPN est. 07 Dec |
| **Jalen Smith** | CHI | us | role | 35.8 | — | active |
| **Saddiq Bey** | NO | us | role | 28.0 | — | active |
| **Scottie Barnes** | TOR | us | rest | 58.6 | — | active |
| **Dejounte Murray** | NO | free agent | injury, minutes, gap | 26.7 | 24.0 | out, ESPN est. 07 Dec |
| **Ousmane Dieng** | MIL | free agent | role | 40.0 | 4.4 | active |
| **Tre Jones** | CHI | free agent | role, minutes | 31.9 | 45.4 | active |
| **Isaiah Joe** | DET | free agent | role, minutes | 30.9 | 33.5 | active |
| **Buddy Hield** | CHI | free agent | role, minutes | 30.9 | 36.8 | active |
| **Dominick Barlow** | PHI | free agent | role, rest | 29.4 | 34.5 | day-to-day, ESPN est. 01 Dec |
| **Coby White** | CHA | free agent | minutes | 34.6 | 31.5 | active |
| **Jakob Poeltl** | TOR | free agent | minutes | 34.5 | 34.4 | active |
| **De'Andre Hunter** | SAC | waivers | minutes | 32.8 | 30.1 | active |
| **Rui Hachimura** | LAC | free agent | minutes, rest | 31.6 | 32.3 | active |
| **Caleb Wilson** | CHI | free agent | minutes, gap | 31.1 | 26.1 | out, ESPN est. 13 Dec |
| **Zach Edey** | MEM | free agent | minutes, rest | 24.9 | 17.9 | day-to-day, ESPN est. 01 Dec |
| **Rudy Gobert** | MIN | free agent | rest | 30.4 | — | active |
| **Jaren Jackson Jr.** | UTAH | free agent | gap | 33.5 | — | out, ESPN est. 14 Dec |
| **Jerami Grant** | MEM | free agent | gap | 22.5 | — | out, ESPN est. 12 Dec |
| **Scotty Pippen Jr.** | MEM | free agent | gap | 18.5 | — | out, ESPN est. 12 Dec |
| **Kon Knueppel** | CHA | free agent | gap | 4.0 † | — | out, ESPN est. 12 Dec |
| **Giannis Antetokounmpo** | MIA | Dr White Slong | injury | 60.2 | — | active |
| **Paolo Banchero** | ORL | Dr White Slong | injury | 56.8 † | — | out, ESPN est. 06 Dec |
| **Ja Morant** | POR | Dr White Slong | role, minutes | 43.2 | — | active |
| **Austin Reaves** | LAL | Cream Abdul-Yammar | minutes | 35.8 | — | active |
| **LeBron James** | PHI | Cream Abdul-Yammar | rest | 47.9 | — | day-to-day, ESPN est. 01 Dec |
| **Joel Embiid** | PHI | Dr White Slong | rest | 44.2 | — | day-to-day, ESPN est. 01 Dec |
| **Jonathan Kuminga** | MIN | Dr White Slong | rest | 25.8 | — | active |
| **RJ Barrett** | TOR | Dr White Slong | gap | 34.3 | — | out, ESPN est. 13 Dec |
| **Anthony Davis** | WSH | Melbourne poopoo | injury | 56.8 | — | active |
| **Stephen Curry** | GS | Lauri Birds | injury | 49.2 | — | out, ESPN est. 07 Dec |
| **Tyler Herro** | MIL | Snow Time Lakers | injury | 43.6 | — | active |
| **Moussa Diabate** | CHA | Team Nic Kerr | injury | 41.8 | — | active |
| **Zion Williamson** | NO | Melbourne poopoo | injury | 39.2 | — | active |
| **OG Anunoby** | NY | Lauri Birds | injury | 37.8 | — | active |
| **Damian Lillard** | POR | Matt Wright's Foxies | injury | 32.3 | — | day-to-day, ESPN est. 01 Dec |

† Small sample: the rate rests on 2 games or fewer this season (after any dropped outlier).

## Our roster

### Kawhi Leonard (TOR, SF/PF, us)

- Rate **43.3** (small sample) · season 40.0 (2) · L7 — · L15 — · L30 — · projected 45.8
- ESPN: out, ESPN est. 07 Dec (Left Knee Inflammation, updated 2026-11-24)
- **Injury:** ESPN est. 07 Dec (Out, Left Knee Inflammation, updated 24 Nov), but the news said on 24 Nov: "Leonard has begun individual on-court workouts following treatment to address swelling in his left knee, and he will be re-evaluated in one week, Marc J."
- **Gap:** listed out, and no news in 5 days (ESPN est. 07 Dec)
- News (24 Nov): Leonard has begun individual on-court workouts following treatment to address swelling in his left knee, and he will be re-evaluated in one week, Marc J. Spears of ESPN.com reports.
- News (20 Nov): Leonard (knee) could return in the next few weeks, per Shams Charania of ESPN.
- **Research:**
  - No new team update since 24 Nov, when he was limited to individual on-court workouts, out "at least another week", with the next update due about 1 Dec ([CP24, 24 Nov](https://www.cp24.com/news/sports/2026/11/24/kawhi-leonard-out-at-least-another-week-as-he-recovers-from-knee-swelling/)). He is not cleared for contact or team practice ([Lindy's Sports via Yahoo, 26 Nov](https://sports.yahoo.com/nba/articles/raptors-share-kawhi-leonard-amid-150300807.html)).
  - New: Toronto has filed him Out for Tue 1 @HOU, now labelled "left knee injury management" ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). TOR plays Wed 2 @SA and then not until Mon 7 vs CHA. Form: season 40.0 (2), small sample; no L7, L15 or L30 games; rate 43.3, small sample.
  - **Expected return:** no game timetable reported; the 1 Dec re-evaluation is still pending. *ESPN est.* 7 Dec, so his first possible game is Mon 7 vs CHA.
  - **Verdict:** ESPN confirmed. He is out Tue 1, and Wed 2 would need contact clearance he has not had.

### Jalen Smith (CHI, PF/C, us)

- Rate **35.8** · season 36.6 (16) → 38.3 (15) · L7 27.5 (2) · L15 42.4 (5) · L30 39.1 (10) → 42.3 (9) · projected 22.4
- ESPN: active
- **Role:** news on 28 Nov: "Smith is in the starting lineup for Saturday's game against the Pacers."
- News (28 Nov): Smith is in the starting lineup for Saturday's game against the Pacers.
- News (28 Nov): Smith is available for Saturday's game against the Pacers.
- **Research:**
  - Unchanged since this morning. This is not a role change. Smith has started all 15 of his appearances, and Nic Claxton started only Wed 25, when Smith was ill. He started Sat 28 vs IND ([CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/bulls-jalen-smith-getting-start-saturday/)).
  - New: he is not on Chicago's report for Tue 1 vs NY, which lists only Awaka, Giddey (probable), Leonard Miller, Powell, Sellers and Caleb Wilson ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). Form: season 36.6 (16) → 38.3 (15), L7 27.5 (2), small sample (noise), L15 42.4 (5), L30 39.1 (10) → 42.3 (9), rate 35.8.
  - **Verdict:** ESPN confirmed: active starting center for Tue 1 and Thu 3.

### Saddiq Bey (NO, SF/PF, us)

- Rate **28.0** · season 28.3 (21) → 29.7 (20) · L7 22.0 (3) · L15 26.1 (7) → 30.5 (6) · L30 30.2 (16) → 32.2 (15) · projected 25.9
- ESPN: active
- **Role:** news on 29 Nov: "Bey is listed in the starting lineup for Sunday's game at Portland."
- News (30 Nov): Bey recorded six points (1-11 FG, 0-4 3Pt, 4-6 FT), seven rebounds, five assists and one steal across 30 minutes during Sunday's 112-109 loss to Portland.
- News (29 Nov): Bey is listed in the starting lineup for Sunday's game at Portland.
- **Research:**
  - A one-off start. Bey started Sun 29 at POR only because Zion Williamson sat ([CBS/RotoWire, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/pelicans-saddiq-bey-starting-sans-williamson/)), went 1-11 FG, and is "expected to return to his bench role once Williamson is cleared" (ESPN news, 30 Nov).
  - New: Zion is not on New Orleans' report for Mon 30 @SAC, so he is expected to play. Trey Murphy, Herbert Jones (right knee tendinitis), Yves Missi and Dejounte Murray are all Out ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). Those absences leave more minutes for Bey, Jordan Poole and Bryce McGowens ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/trey-murphy-knee-out-monday-vs-kings)).
  - Form: season 28.3 (21) → 29.7 (20), L7 22.0 (3), 6.3 under the season from poor shooting (1-11 Sun) and 25 bench minutes Fri 27. L15 26.1 (7) → 30.5 (6), L30 30.2 (16) → 32.2 (15), rate 28.0.
  - **Verdict:** ESPN confirmed: active. The start depended on Zion sitting. He likely comes off the bench Mon 30 but gets wing minutes with Murphy and Jones out. No row.

### Scottie Barnes (TOR, SG/SF, us)

- Rate **58.6** · season 51.0 (14) → 54.0 (13) · L7 66.3 (3) · L15 57.8 (6) · L30 53.3 (9) · projected 43.7
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 17–18 Nov back-to-back, playing the games either side
- News (29 Nov): Barnes totaled 41 points (16-29 FG, 2-5 3Pt, 7-8 FT), 10 rebounds, four assists and a block in 37 minutes during Sunday's 118-105 win over the Nuggets.
- News (28 Nov): Barnes produced 34 points (11-20 FG, 2-4 3Pt, 10-10 FT), one rebound, five assists and three blocks in 36 minutes during Friday's 124-100 victory over the Nets.
- **Research:**
  - Healthy: 41 pts and 10 reb in 37:39 (70 FP) Sun 29 vs DEN. Rajakovic said nothing about workload ([Yardbarker, 29 Nov](https://yardbarker.com/nba/articles/raptors_hc_darko_rajakovic_drops_unicorn_praise_on_scottie_barnes_after_41_point_explosion/s1_13132_44638958)).
  - New: he is not on Toronto's report for Tue 1 @HOU, which lists only Barrett, Allen Graves (questionable) and Leonard ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). Nothing has been said about Wed 2 @SA. He sat 18 Nov, the second night of 17–18 Nov, for groin injury management right after a four-game groin absence ([CP24, 18 Nov](https://www.cp24.com/news/sports/2026/11/18/raptors-forward-barnes-out-against-wizards-barrett-questionable/)). He played both nights of 1–2 Nov.
  - Form: season 51.0 (14) → 54.0 (13), L7 66.3 (3), 15.3 over the season, from three straight 30-point games with Leonard and Barrett out. L15 57.8 (6), L30 53.3 (9), rate 58.6.
  - **Verdict:** ESPN confirmed: plays Tue 1. Wed 2 carries some groin-management risk, but nothing is announced, so there is no sit row.

## Free agents and waivers

### Dejounte Murray (NO, PG/SG, free agent)

- Rate **26.7** · role rate 24.0 · season 30.6 (9) · L7 — · L15 — · L30 20.8 (5) · projected 39.0
- ESPN: out, ESPN est. 07 Dec (Ankle, updated 2026-11-13)
- **Injury:** ESPN est. 07 Dec (Out, Ankle, updated 13 Nov), but the news said on 13 Nov: "Shams Charania of ESPN noted Friday that the star guard won't be available for New Orleans for the time being, so Murray can be considered out indefinitely while the team tries to find him another home."
- **Minutes:** 24.7 min over his last 3 games against 31.4 for the season (−6.8)
- **Gap:** listed out, and no news in 5 days (ESPN est. 07 Dec)
- News (13 Nov): Murray (ankle) is out for Friday's game against Memphis.
- News (13 Nov): Murray (ankle) requested a trade from the Pelicans on Friday, per Shams Charania of ESPN.
- **Research:**
  - Injury and gap: unchanged since this morning. New Orleans lists him Out (left ankle sprain) for Mon 30 @SAC ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). No trade and no new reporting today. He is sitting until traded, and the Pelicans "aren't going to be in a hurry" (Rod Walker via [Bleacher Report, 22 Nov](https://bleacherreport.com/articles/25536410-dejounte-murray-hasnt-been-pelicans-arena-trade-request-latest-nba-rumors-suns-talks)).
  - Minutes: the flag comes from his 8–11 Nov games and doesn't matter while he sits. Form: no games in L7 or L15, L30 20.8 (5), season 30.6 (9), rate 26.7.
  - **Expected return:** no timetable reported; out until traded. NO plays only Mon 30 @SAC and Wed 2 vs LAL this week. *ESPN est.* 7 Dec.
  - **Verdict:** nothing new found. Still out pending a trade; the 6 Dec floor has not passed, so the row stays.
  - Override proposed: return 2026-12-06

### Ousmane Dieng (MIL, SF, free agent)

- Rate **40.0** · role rate 4.4 · season 12.2 (11) · L7 57.0 (1) · L15 57.0 (1) · L30 15.6 (7)
- ESPN: active
- **Role:** started 1 of his last 2 games after 0 of 9 before; 5.0 min in his starts, against 13.7 for the season
- News (29 Nov): Dieng had 13 points (5-7 FG, 3-5 3Pt), nine rebounds, nine assists, two blocks and one steal in 28 minutes during Saturday's 119-111 victory over the Thunder.
- News (23 Nov): Dieng (finger) is available for Monday's game against the Raptors.
- **Research:**
  - Role: new today. Myles Turner (right MCL sprain) will be re-evaluated in six weeks ([ESPN, 30 Nov](https://www.espn.com/nba/story/_/id/50647144/bucks-myles-turner-6-weeks-sprained-mcl-right-knee); *ESPN est.* 12 Jan). Kel'el Ware is expected to start, and Rotoworld names Dieng the top backup big and "worth a look" ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/myles-turner-knee-out-at-least-six-weeks)). No source gives him minutes.
  - Herro and Kuzma are off Milwaukee's report for Mon 30 vs SA. Jaime Jaquez Jr. (right ankle impingement) is questionable (*ESPN est.* 30 Nov), and Kasparas Jakucionis is out ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). Dieng didn't play (coach's decision) in the three full-roster games on 23, 25 and 27 Nov.
  - Form: L7 and L15 are 57.0 (1), a single game and a small sample. L30 15.6 (7), season 12.2 (11). His rate of 40.0 leans on that one game.
  - **Verdict:** ESPN confirmed (active). Turner's six-week absence may open backup minutes, but nothing confirms them yet. Watch his minutes on Mon 30. No row.

### Tre Jones (CHI, PG, free agent)

- Rate **31.9** · role rate 45.4 · season 25.5 (19) · L7 37.3 (3) · L15 32.4 (7) · L30 26.2 (13) · projected 25.8
- ESPN: active
- **Role:** started 1 of his last 2 games after 0 of 17 before; 36.0 min in his starts, against 20.3 for the season
- **Role:** news on 28 Nov: "Jones is in the starting lineup ahead of Saturday's game against the Pacers."
- **Minutes:** 27.7 min over his last 3 games against 20.3 for the season (+7.4)
- News (28 Nov): Jones is in the starting lineup ahead of Saturday's game against the Pacers.
- News (23 Nov): Jones finished with 16 points (4-12 G, 1-5 3Pt, 7-8 FT), four rebounds, nine assists, two steals and one block in 27 minutes during Monday's 122-108 victory over Cleveland.
- **Research:**
  - Role: new today. Josh Giddey (right ankle soreness) practised Monday and is listed probable for Tue 1 vs NY ([RotoWire, 30 Nov](https://www.rotowire.com/basketball/headlines/josh-giddey-injury-practices-monday-541694); [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/josh-giddey-ankle-probable-tuesday-vs-nyk); [NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). Jones would "likely shift back to his usual bench role" (RotoWire, same). Giddey: probable for Tue 1; *ESPN est.* 1 Dec.
  - Minutes: expect about 20–25 off the bench. The 36-min start on 28 Nov was a one-off for Giddey. Form: L7 37.3 (3), L15 32.4 (7), L30 26.2 (13), season 25.5 (19), rate 31.9. L7 runs 11.8 over his season average because of the start and extra minutes.
  - **Verdict:** ESPN confirmed (active). The start ends when Giddey returns Tue 1. No row.

### Isaiah Joe (DET, SG, free agent)

- Rate **30.9** · role rate 33.5 · season 23.4 (9) → 26.1 (8) · L7 36.7 (3) · L15 29.7 (6) · L30 29.7 (6) · projected 20.1
- ESPN: active
- **Role:** news on 27 Nov: "Joe is not in the starting lineup for Friday's game against the Bucks."
- **Minutes:** 30.0 min over his last 3 games against 23.4 for the season (+6.6)
- News (29 Nov): Joe logged 23 points (7-12 FG, 4-7 3Pt, 5-6 FT), four assists, two rebounds and a steal in 33 minutes during Sunday's 108-101 loss to the Magic.
- News (27 Nov): Joe put up 22 points (7-14 FG, 5-12 3Pt, 3-3 FT), one rebound, three assists and a steal across 27 minutes during Friday's 113-98 win over the Bucks.
- **Research:**
  - Role and minutes: the bench role is unchanged. Detroit is still short for Mon 30 vs DEN. Cade Cunningham (right knee tendinopathy) is ruled out for a fourth straight game, and Bickerstaff says they will be patient (no timetable reported; *ESPN est.* 2 Dec) ([Heavy, 30 Nov](https://heavy.com/sports/nba/detroit-pistons/cade-cunninghams-lingering-injury-reveals-pistons-impressive-guard-depth/)). Jalen Duren (right hamstring strain) is out (no timetable reported; *ESPN est.* 2 Dec). Duncan Robinson (left quad strain; no timetable reported; *ESPN est.* 30 Nov) and Kevin Huerter (left calf contusion, new; *ESPN est.* 30 Nov) are questionable ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)).
  - Heavy says Joe has "carried a heavier workload" without Cunningham (same link). Expect about 26–33 min on Mon 30, and about 18–22 once Cunningham and Robinson return. Form: L7 36.7 (3), L15 29.7 (6), L30 29.7 (6), season 23.4 (9) → 26.1 (8), rate 30.9. L7 runs 10.6 over the outlier-adjusted season average because of the extra minutes.
  - **Verdict:** ESPN confirmed (active). The extra minutes continue Mon 30. The absences are game to game, so no row.

### Buddy Hield (CHI, SG/SF, free agent)

- Rate **30.9** · role rate 36.8 · season 23.1 (17) · L7 36.3 (3) · L15 33.0 (7) · L30 29.4 (11) · projected 16.9
- ESPN: active
- **Role:** started 2 of his last 2 games after 2 of 15 before; 31.5 min in his starts, against 19.8 for the season
- **Minutes:** 28.7 min over his last 3 games against 19.8 for the season (+8.9)
- News (29 Nov): Hield ended Saturday's 108-107 victory over the Pacers with 19 points (7-15 FG, 5-11 3Pt), six rebounds, eight assists, one block and one steal across 32 minutes.
- News (26 Nov): Hield posted nine points (3-7 FG, 3-6 3Pt), four rebounds, four assists and one steal over 27 minutes during Wednesday's 107-105 win over the Hornets.
- **Research:**
  - Role: new today. Norman Powell (mild right hamstring strain) is ruled out for Tue 1 vs NY, his fifth straight missed game, and Hield is named for more minutes while Powell sits ([RotoWire, 30 Nov](https://www.rotowire.com/basketball/headlines/norman-powell-injury-ruled-out-for-tuesday-541730); [NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). Powell: next chance Thu 3 vs CLE, no timetable reported, *ESPN est.* 3 Dec.
  - Minutes: 27, 27 and 32 in his last three starts. Giddey's return (probable Tue 1) pushes Tre Jones to the bench, not Hield, who started alongside Giddey on 22, 23 and 25 Nov. Form: L7 36.3 (3), L15 33.0 (7), L30 29.4 (11), season 23.1 (17), rate 30.9, role rate 36.8. L7 runs 13.2 over his season average because he is starting.
  - **Verdict:** ESPN confirmed (active). He starts Tue 1 in Powell's place. The role row runs through Tue 1 only, because Powell may return Thu 3.
  - Override proposed: role 30

### Dominick Barlow (PHI, PF/C, free agent)

- Rate **29.4** · role rate 34.5 · season 29.2 (4) · L7 31.0 (3) · L15 29.2 (4) · L30 29.2 (4)
- ESPN: day-to-day, ESPN est. 01 Dec (Back, updated 2026-11-29)
- **Role:** started 1 of his last 2 games after 0 of 2 before; 18.0 min in his starts, against 15.2 for the season
- **Role:** news on 27 Nov: "Barlow is in the starting lineup for Friday's game against Indiana, Austin Krell of Vertical 76 reports."
- **Rest:** back-to-back Tue 01–Wed 02 Dec; news on 28 Nov: "Barlow is out for Saturday's game against the Rockets due to lower-back injury management."
- News (28 Nov): Barlow is out for Saturday's game against the Rockets due to lower-back injury management.
- News (28 Nov): Barlow finished with 12 points (6-7 FG), eight rebounds, one assist, two blocks and two steals in 18 minutes during Friday's 111-87 victory over the Pacers.
- **Research:**
  - Rest/injury: the official report lists him **probable** for Tue 1 vs MEM ("low back injury management") ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf); [PhillyVoice, 30 Nov](https://www.phillyvoice.com/sixers-vs-grizzlies-injury-report-lebron-james-status-joel-embiid-jaylen-brown-nuggets-jokic-nick-nurse-nba-rumors/)). PHI has said nothing about Wed 2 vs DEN, the second night of the back-to-back. On the only earlier back-to-back he sat the second night, Sat 28 at HOU, for injury management ([NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/dominick-barlow-back-out-saturday-vs-rockets)).
  - Role: new today. Jaylen Brown is **out** Tue 1 (left hamstring injury management; no timetable reported; *ESPN est.* 1 Dec, already too early). He missed Monday's practice ([CBS/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/76ers-jaylen-brown-doesnt-practice-monday/)). Dean Wade (hamstring; no timetable reported; *ESPN est.* 1 Dec) is also out Tue. That is the same setup as his 27 Nov start (18 min, 46 FP), but no source has confirmed a start for Tuesday. Expect about 15–20 min.
  - **Expected return:** probable for Tue 1 vs MEM; day-to-day, with no timetable reported. *ESPN est.* 1 Dec.
  - **Verdict:** ESPN confirmed: probable Tue, as ESPN expects. No sit row, because PHI has not announced one for Wed 2, and no role row, because no start is confirmed.

### Coby White (CHA, PG/SG, free agent)

- Rate **34.6** · role rate 31.5 · season 25.0 (11) · L7 44.3 (3) · L15 36.5 (6) · L30 25.0 (11) · projected 32.9
- ESPN: active
- **Minutes:** 28.0 min over his last 3 games against 22.4 for the season (+5.6)
- News (28 Nov): White posted 37 points (12-18 FG, 5-9 3Pt, 8-9 FT), three rebounds, four assists, three steals and one block across 31 minutes during Saturday's 118-116 loss to the Nets.
- News (26 Nov): White finished with 11 points (3-13 FG, 0-5 3Pt, 5-5 FT), five rebounds, six assists, one block and one steal in 25 minutes during Wednesday's 107-105 loss to the Bulls.
- **Research:**
  - Minutes: he is not on the report for Mon 30 vs WSH. Only Knueppel (override 7 Dec; *ESPN est.* 12 Dec) and Schroder (no timetable reported; *ESPN est.* 12 Dec) are out, plus two-way players ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). Monday previews list him as a projected starter ([Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/hornets-host-wizards-adam-caporns-182824528.html)).
  - New today: a DraftKings analyst writes that he "appears to be no longer under any restrictions" and projects him for 30+ min ([DK Network, 30 Nov](https://dknetwork.draftkings.com/2026/11/30/fantasy-basketball-value-picks-top-draftkings-nba-dfs-bargain-plays-for-monday-11-30-26/)). That is the writer's own reading, not a statement from the team, and no Hornets source has said the limit is lifted. L7 44.3 (3) against 25.0 for the season comes from minutes rising from 20 to 31 and his 72-FP game on 28 Nov.
  - **Verdict:** ESPN confirmed: active. The rest is unchanged since this morning. No row, because no team source gives a minutes figure.

### Jakob Poeltl (TOR, C, free agent)

- Rate **34.5** · role rate 34.4 · season 28.7 (17) · L7 39.3 (3) · L15 33.1 (7) · L30 33.7 (12) · projected 31.7
- ESPN: active
- **Minutes:** 30.0 min over his last 3 games against 25.0 for the season (+5.0)
- News (28 Nov): Poeltl ended with 17 points (7-12 FG, 3-4 FT), nine rebounds, two assists and three steals over 35 minutes during Friday's 124-100 win over the Nets.
- News (24 Nov): Poeltl recorded 15 points (5-10 FG, 5-6 FT), 10 rebounds, three assists, one block and one steal in 28 minutes before fouling out of Monday's 116-111 loss to the Bucks.
- **Research:**
  - Minutes: he started Sun 29 vs DEN (118-105 win) and played 27 min with 4 fouls: 6 pts and 7 reb (29 FP). Collin Murray-Boyles came off the bench for 27 min and 18 pts ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910057)). The +5 min comes from his starts (32, 28, 35, 27), not from blowouts. L7 39.3 (3) against 28.7 for the season reflects the same starter's minutes.
  - New today: rookie Allen Graves, who has started TOR's last four games, is **questionable** Tue 1 at HOU (left hip pointer; *ESPN est.* 1 Dec). Rotoworld says his absence "may open the door for Collin Murray-Boyles to return to the starting lineup" ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/allen-graves-hip-questionable-tuesday-vs-hou)). Murray-Boyles would most likely take Graves's forward spot, which is a lesser threat to Poeltl than the 15–17 Nov setup, when Murray-Boyles started at center. Poeltl is not on the report, and RJ Barrett (override 4 Dec; *ESPN est.* 13 Dec) and Kawhi Leonard (no new timetable; *ESPN est.* 7 Dec) stay out ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf); [TSN, 30 Nov](https://www.tsn.ca/nba/article/raptors-rookie-graves-hip-questionable-tuesday-vs-rockets/)).
  - TOR plays a back-to-back, Tue 1 at HOU and Wed 2 at SA. He has no rest signal. Expect about 25–32 min.
  - **Verdict:** ESPN confirmed: active. The minutes rest on his starting role, and no source says how long it will last. No row.

### De'Andre Hunter (SAC, SF/PF, waivers)

- Rate **32.8** · role rate 30.1 · season 24.2 (17) → 26.1 (16) · L7 23.0 (3) → 38.0 (2) · L15 28.8 (6) → 36.0 (5) · L30 25.2 (12) → 28.1 (11) · projected 23.9
- ESPN: active
- **Minutes:** 39.3 min over his last 3 games against 34.2 for the season (+5.1)
- News (27 Nov): Hunter closed with 15 points (5-10 FG, 3-6 3Pt, 2-4 FT), seven rebounds, three assists and one steal across 39 minutes during Wednesday's 129-110 loss to the Warriors.
- News (24 Nov): Hunter ended Monday's 123-107 loss to the Spurs with 15 points (7-12 FG, 1-3 3Pt, 0-1 FT), seven rebounds, eight assists and one steal across 38 minutes.
- **Research:**
  - Minutes: Sun 29 vs MIN he started and played 30 min, shooting 1-14 for 4 pts (−7 FP) in a 116-98 loss. MIN led by 17 after three quarters ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910060); [Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/kings-lacked-offensive-production-trio-201236681.html)). No source ties the game to his hip: the drop to 30 min came from the blowout. Before it he had four straight games of 37 min or more. The scripts drop that game as an outlier, so L7 is 38.0 (2, small sample).
  - He is not on the report for Mon 30 vs NOP. Zach LaVine (right knee, third straight absence; no timetable reported, and his next chance is Wed 2 at PHX; *ESPN est.* 2 Dec) and Maxime Raynaud (override 2 Dec; *ESPN est.* 2 Dec) are out ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf); [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/zach-lavine-knee-remains-out-monday-vs-pelicans)). Yahoo calls him "one of the more popular trade candidates." Expect about 34–39 min.
  - **Verdict:** ESPN confirmed: active. The low game was a blowout and a cold shooting night, not an injury. No row.

### Rui Hachimura (LAC, SF/PF, free agent)

- Rate **31.6** · role rate 32.3 · season 27.2 (17) · L7 36.5 (4) · L15 31.0 (8) · L30 30.8 (13) · projected 24.0
- ESPN: active
- **Minutes:** 36.0 min over his last 3 games against 30.3 for the season (+5.7)
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 01–02 Nov back-to-back, playing the games either side
- News (30 Nov): Hachimura logged 19 points (8-15 FG, 3-6 3Pt), seven rebounds, two assists and two steals in 33 minutes during Sunday's 105-103 loss to the Warriors.
- News (28 Nov): Hachimura had 14 points (5-12 FG, 4-8 3Pt), seven rebounds, four assists and one block across 38 minutes during Friday's 105-104 loss to the Pelicans.
- **Research:**
  - Minutes and rest: unchanged since this morning. LAC was off Mon. Its report for Tue 1 at PHX was "NOT YET SUBMITTED" at 5:00 PM ET ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). No practice news or rest plan for the Tue 1–Wed 2 back-to-back was found. His one earlier absence on a back-to-back, 2 Nov, was for left quad soreness, not rest ([NBA injury report, 2 Nov 8:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-02_08_00PM.pdf)). Bradley Beal is still out (no timetable reported; *ESPN est.* 6 Dec).
  - L7 36.5 (4) against 27.2 for the season comes from 33–38 min as a starter in close games and efficient shooting ([NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/rui-hachimura-has-19-points-three-threes-in-loss)).
  - **Verdict:** nothing new found. He is a healthy starter with no rest pattern. No row.

### Caleb Wilson (CHI, SF, free agent)

- Rate **31.1** · role rate 26.1 · season 34.9 (10) · L7 — · L15 — · L30 27.2 (4) · projected 34.9
- ESPN: out, ESPN est. 13 Dec (Right Hand, updated 2026-11-12)
- **Minutes:** 23.0 min over his last 3 games against 30.7 for the season (−7.7)
- **Gap:** listed out, and no news in 5 days (ESPN est. 13 Dec)
- News (12 Nov): Wilson is undergoing surgery for a fractured right hand and will miss at least four to six weeks, Shams Charania of ESPN reports.
- News (11 Nov): Wilson won't return to Wednesday's game against the Spurs due to a right hand injury. He'll finish with 15 points (5-7 FG, 2-2 3Pt, 3-3 FT), five rebounds and one steal in 15 minutes.
- **Research:**
  - Gap: still out, and the Bulls have ruled him out for Tue 1 Dec vs NY with a "right metacarpal fracture" ([NBA injury report, 30 Nov 4:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_04_30PM.pdf)). Nothing else is new since this morning. The Sun-Times says he "isn't close to returning" but has started dribbling and light form shooting ([Chicago Sun-Times, 28 Nov](https://chicago.suntimes.com/bulls/2026/11/28/josh-giddey-chicago-bulls-caleb-wilson-norman-powell-nba-cup-schedule)). The Bulls set a re-evaluation three weeks after his 12 Nov surgery, which is about 3 Dec ([Bulls, 12 Nov](https://www.nba.com/bulls/news/caleb-wilson-medical-update)).
  - Minutes: the drop comes from his 15-minute injury exit on 11 Nov. It does not matter while he is out.
  - **Expected return:** 4 to 6 weeks from 12 Nov, which is 10 to 24 Dec ([ESPN, 12 Nov](https://www.espn.com/nba/story/_/id/50464091/sources-bulls-wilson-surgery-hand-4-6-weeks)). The ~3 Dec re-evaluation is only a checkpoint. He will not play this week. *ESPN est.* 13 Dec.
  - **Verdict:** ESPN confirmed. 13 Dec falls inside the reported range. Nothing new apart from the Tue 1 out listing.

### Zach Edey (MEM, C, free agent)

- Rate **24.9** · role rate 17.9 · season 24.2 (16) · L7 22.0 (3) · L15 26.5 (6) · L30 23.3 (12) · projected 33.2
- ESPN: day-to-day, ESPN est. 01 Dec (Left Ankle Soreness, updated 2026-11-30)
- **Minutes:** 14.7 min over his last 3 games against 19.8 for the season (−5.1)
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the first night of the 25–26 Oct back-to-back, playing the games either side; sat the second night of the 18–19 Nov back-to-back, playing the games either side
- News (29 Nov): Edey (ankle) has been ruled out for Sunday's game against the Lakers.
- News (28 Nov): Edey is doubtful for Sunday's game against the Lakers due to left ankle soreness.
- **Research:**
  - Injury (new): Memphis ruled him out for Tue 1 Dec @PHI with "Left Ankle Injury Management" ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). The 4:45 PM report did not yet include MEM. On Monday morning ESPN had moved him to day-to-day with *ESPN est.* 1 Dec, but the official report replaces that. On 29 Nov Memphis said he is "not expected to play both legs" of the Tue 1 @PHI / Wed 2 @DET back-to-back ([Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/grizzlies-reveal-zach-edey-isaiah-201410881.html)). That makes Wed 2 @DET his likely return, but no source has confirmed it.
  - Minutes: unchanged since this morning. The drop came from an injury exit (9 min on 25 Nov) and a foul-out (12 min on 27 Nov). His standing cap of about 25 min or fewer still applies ([Hoops Rumors, 24 Nov](https://www.hoopsrumors.com/2026/11/grizzlies-notes-boozer-edey-lineups-jerome.html)).
  - **Expected return:** no timetable reported. Out Tue 1, so his first chance is Wed 2 Dec @DET (not confirmed). *ESPN est.* 1 Dec.
  - **Verdict:** ESPN corrected. He is out Tue 1, which the 1 Dec estimate does not reflect. Plan for Wed 2 at most, at 25 min or fewer.
  - Override proposed: sit 2026-12-01

### Rudy Gobert (MIN, C, free agent)

- Rate **30.4** · season 27.4 (20) · L7 32.0 (4) · L15 29.0 (8) · L30 29.0 (14) · projected 34.3
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 30–31 Oct back-to-back, playing the games either side
- News (30 Nov): Gobert closed with 15 points (6-9 FG, 3-8 FT), 11 rebounds, two assists and one block across 26 minutes during Sunday's 116-98 win over Sacramento.
- News (29 Nov): Gobert (foot) is available for Sunday's game against the Kings.
- **Research:**
  - Rest/foot: unchanged since this morning. He played through right foot soreness on Sun 29 @SAC: 26 min and 40 FP, with the minutes cut by 5 fouls and a 116-98 blowout ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910060)). MIN had still not filed its report for Tue 1 @POR at 5:00 PM ET ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)), and no rest has been announced for 1–2 Dec. His 31 Oct absence was low back spasms, not rest ([NBA injury report, 31 Oct 6:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-10-31_06_00PM.pdf)). He played both nights of the 25–26 Oct and 16–17 Nov back-to-backs.
  - **Verdict:** ESPN confirmed (active). He has no rest pattern and no reported sit, so no row. Check the foot on MIN's first report for Tue 1.

### Jaren Jackson Jr. (UTAH, PF/C, free agent)

- Rate **33.5** · season 27.0 (4) → 32.3 (3) · L7 — · L15 — · L30 — · projected 38.1
- ESPN: out, ESPN est. 14 Dec (Right Knee, updated 2026-10-27)
- **Gap:** listed out, and no news in 5 days (ESPN est. 14 Dec)
- News (27 Oct): Jackson has been diagnosed with a torn MCL in his right knee and will be sidelined for 6-to-8 weeks, per Shams Charania of ESPN.
- News (26 Oct): Jackson has been ruled out for the rest of Monday's game against the Grizzlies due to a right knee injury.
- **Research:**
  - Gap: unchanged since this morning. He was still out with a right MCL tear on Sun 29 vs PHX ([NBA injury report, 29 Nov 8:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_08_30PM.pdf)), and the Jazz say he is "rehabbing" ([Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/utah-jazz-add-1-absence-212347367.html)). UTA had not filed its report for Tue 1 @GSW at 5:00 PM ET. On 27 Oct the Jazz said he would be re-evaluated in six weeks, about 8 Dec ([KSL Sports, 27 Oct](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523)). ESPN reported 6 to 8 weeks ([ESPN, 27 Oct](https://www.espn.com/nba/story/_/id/50300264/jazz-jaren-jackson-jr-knee-6-8-weeks-sources-say)).
  - **Expected return:** re-evaluation about 8 Dec, with a return between 8 and 22 Dec. He will not play this week. *ESPN est.* 14 Dec.
  - **Verdict:** ESPN corrected, unchanged since this morning. The existing row stands: 9 Dec is a floor, not a clearance.
  - Override proposed: return 2026-12-09

### Jerami Grant (MEM, PF, free agent)

- Rate **22.5** · season 20.3 (15) → 21.6 (14) · L7 — · L15 14.3 (3) → 20.5 (2) · L30 21.4 (10) → 23.6 (9) · projected 27.0
- ESPN: out, ESPN est. 12 Dec (Left Calf, updated 2026-11-23)
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (22 Nov): Grant was diagnosed with a grade 1 left calf strain and will be re-evaluated in two weeks.
- News (22 Nov): Grant (calf) has been ruled out for Monday's game against the Hornets.
- **Research:**
  - Gap: still out. MEM has ruled him out for Tue 1 Dec @PHI with a left calf strain ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). Otherwise nothing is new since this morning. The team says "grade 1 left calf strain ... will be reevaluated in two weeks" ([Grizzlies medical update, 23 Nov](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49)), and that re-evaluation is due "next week" ([Heavy, 29 Nov](https://heavy.com/sports/nba/memphis-grizzlies/injury-report-vs-lakers-november-29/)).
  - **Expected return:** re-evaluation about 7 Dec, so 8 Dec at the earliest (a floor, not a clearance). He is out all this week. *ESPN est.* 12 Dec.
  - **Verdict:** ESPN corrected, unchanged since this morning. The existing row stands.

Summary:
- New: Zach Edey is out Tue 1 Dec @PHI ("left ankle injury management", NBA report 30 Nov 5:00 PM ET), replacing ESPN's day-to-day / 1 Dec. Wed 2 @DET is his likely return but unconfirmed. Sit row added.
- Wilson (*ESPN est.* 13 Dec) and Grant (row: 8 Dec) are officially out for Tue 1. JJJ's 9 Dec row stands, and UTA has not filed for Tue 1.
- Gobert is still active. MIN has not filed its Tue 1 @POR report, and no rest has been announced for 1–2 Dec.
  - Override proposed: return 2026-12-08

### Scotty Pippen Jr. (MEM, PG/SG, free agent)

- Rate **18.5** · season 14.2 (5) · L7 — · L15 — · L30 — · projected 30.6
- ESPN: out, ESPN est. 12 Dec (Back Soreness, updated 2026-11-24)
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (24 Nov): Pippen (back) is out for Wednesday's game against the Clippers.
- News (16 Nov): Pippen (back) is progressing in his recovery but is still considered week-to-week.
- **Research:**
  - Gap: unchanged since this morning. He is listed Out (lumbar disc herniation) for Tue 1 Dec @PHI ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). He is still "week-to-week" ([Heavy, 29 Nov](https://heavy.com/sports/nba/memphis-grizzlies/injury-report-vs-lakers-november-29/)). He has not played since 29 Oct, and no practice or rehab news was found.
  - **Expected return:** no timetable reported (week-to-week). *ESPN est.* 12 Dec. The week-to-week floor would be 8 Dec, earlier than ESPN's date and unsupported by any source, so no row.
  - **Verdict:** ESPN confirmed. He is out all of this week, and no source gives a date.

### Kon Knueppel (CHA, SG/SF, free agent)

- Rate **4.0** (small sample) · season -2.0 (1) · L7 — · L15 — · L30 -2.0 (1) · projected 35.2
- ESPN: out, ESPN est. 12 Dec (Left Hamstring Strain, updated 2026-11-08)
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (08 Nov): Knueppel (hamstring) was diagnosed with a left hamstring strain Sunday and will be re-evaluated in four weeks.
- News (05 Nov): Knueppel (hamstring) is out for Friday's game against the Celtics.
- **Research:**
  - Gap: unchanged since this morning. He is Out (left hamstring strain) for Mon 30 vs WAS ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). The Hornets said on 8 Nov he "will be reevaluated in four weeks" ([Yardbarker, 8 Nov](https://www.yardbarker.com/nba/articles/hornets_announce_hamstring_injuries_for_kon_knueppel_dennis_schroder/s1_13132_44534366)). No newer update was found.
  - **Expected return:** re-evaluation about 6 Dec, so 7 Dec at the earliest (a floor, not a clearance). CHA's first game after that is Mon 7 Dec @TOR. *ESPN est.* 12 Dec.
  - **Verdict:** ESPN corrected (unchanged). The existing 7 Dec row stands.

## Opponents: this week and next

### Giannis Antetokounmpo (MIA, PF/C, Dr White Slong)

- Rate **60.2** · season 60.8 (18) → 63.1 (17) · L7 58.3 (3) · L15 62.2 (5) · L30 60.8 (12) · projected 57.6
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 29 Nov: "Antetokounmpo is questionable to play in Sunday's game against the Cavaliers due to a left Achilles issue, Tim Reynolds of the Associated Press reports."
- News (29 Nov): Antetokounmpo racked up 36 points (13-23 FG, 10-11 FT), nine rebounds, four assists, two steals and one block across 32 minutes during Sunday's 124-119 win over Cleveland.
- News (29 Nov): Antetokounmpo (Achilles) entered Sunday's game against the Cavaliers with 8:47 remaining in the first quarter, Zachary Weinberger of ClutchPoints.com reports.
- **Research:**
  - **New:** Miami's first report for Tue 1 Dec vs ATL lists him **Questionable** with "left posterior tibialis tightness" ([NBA injury report, 30 Nov 5:15 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_15PM.pdf)). That is a new listing, in the same left lower leg as Sunday's "Achilles discomfort", and it replaces the groin entry. No team comment, practice news or imaging was found. The latest quotes are still his after Sunday's game: "There's no issue. I just needed more time to warm up" ([Basketnews, 30 Nov](https://basketnews.com/news-260443-giannis-breaks-silence-on-achilles-injury-scare-for-miami-heat.html); [ClutchPoints, 29 Nov](https://clutchpoints.com/nba/miami-heat/heat-news-what-giannis-antetokounmpo-told-erik-spoelstra-off-the-bench-vs-cavs)).
  - **Expected return:** no timetable reported. He is day-to-day and Questionable for Tue 1. *ESPN est.* none (ESPN lists him active).
  - **Verdict:** ESPN corrected. ESPN shows him active, but the official report has him Questionable for Tue 1. He played 32 min through the same leg issue on Sunday, and the team has not said he will sit, so no row. Watch his final status before tip (7:30 PM ET, which is 11:30 AM Wed 2 Dec in Melbourne).

### Paolo Banchero (ORL, SF/PF, Dr White Slong)

- Rate **56.8** (small sample) · season 47.0 (2) → 65.0 (1) · L7 — · L15 — · L30 — · projected 39.0
- ESPN: out, ESPN est. 06 Dec (Right Ankle Sprain, updated 2026-11-29)
- **Injury:** ESPN est. 06 Dec (Out, Right Ankle Sprain, updated 29 Nov), but the news said on 29 Nov: "He was initially expected to miss between four and six weeks, and, barring any setbacks, it appears likely he'll return within that window."
- News (29 Nov): Banchero (ankle) has been participating in on-court work and remains "right on schedule," Jason Beede of the Orlando Sentinel reports.
- News (29 Nov): Banchero (ankle) has been ruled out for Sunday's game against Detroit.
- **Research:**
  - Injury: unchanged since this morning. He was Out Sun 29 @DET. On 28 Nov he was "right on schedule": on court and shooting, not yet sprinting or cutting ([Orlando Sentinel via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/magic-star-paolo-banchero-schedule-182500068.html)). No practice, contact work or report for Wed 2 Dec @DAL was found. ORL is not on the Mon or Tue reports, since it next plays Wed 2.
  - **Expected return:** no timetable reported. The original 4–6 weeks from 24 Oct ends about 5 Dec, so Sun 6 Dec @CLE is the fit, and Wed 2 @DAL looks doubtful. *ESPN est.* 6 Dec. The old 1 Dec floor row was removed this morning, so ESPN's 6 Dec now applies.
  - **Verdict:** ESPN confirmed. Its 6 Dec date matches the end of the 4–6-week window, and no source gives an earlier or later date.

### Ja Morant (POR, PG, Dr White Slong)

- Rate **43.2** · season 36.0 (5) · L7 45.0 (1) · L15 45.0 (1) · L30 45.0 (1) · projected 37.5
- ESPN: active
- **Role:** news on 29 Nov: "Morant will start Sunday's game against the Pelicans."
- **Minutes:** news on 29 Nov: "However, it wouldn't be shocking to see the 27-year-old point guard operate under a minutes restriction in his return to action."
- News (29 Nov): Morant recorded 24 points (9-17 FG, 2-6 3Pt, 4-4 FT), 10 assists, three rebounds, one steal and a block in 28 minutes during Sunday's 112-109 win over the Pelicans.
- News (29 Nov): Morant will start Sunday's game against the Pelicans.
- **Research:**
  - Unchanged since this morning. He started Sun 29 vs NO and played 28 min (24 pts, 10 ast, 45 FP) after 15 missed games. Portland never announced a minutes limit ([NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/ja-morant-scores-24-points-in-return-vs-pelicans)). A 30 Nov preview of Tue 1 vs MIN states no restriction ([Beatline, 30 Nov](https://www.beatlinesports.com/2026/11/30/beatline-nba-min-at-por-2026-12-02/)).
  - Role: he is back as the starting PG, and that is ongoing. Lillard (calf) and Avdija (right quad contusion) are both day-to-day ([Beatline, 30 Nov](https://www.beatlinesports.com/2026/11/30/beatline-nba-min-at-por-2026-12-02/)). Avdija is to be re-evaluated ([NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/nori-deni-avdija-thigh-to-be-re-evaluated)). If either sits, Morant's usage stays high. POR's Tue 1 report was not yet submitted at 5:15 PM ET ([NBA injury report, 30 Nov 5:15 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_15PM.pdf)).
  - **Verdict:** ESPN confirmed (active). He has no stated limit, and the rate of 43.2 needs no row.

Summary:
1. Giannis (Dr White Slong) is **Questionable for Tue 1 vs ATL** with left posterior tibialis tightness (official report, 30 Nov 5:15 PM ET), the same leg as Sunday's Achilles scare. ESPN shows him active. There is no team comment and no sit row, so watch his final status before 7:30 PM ET tip.
2. Banchero: unchanged ("right on schedule", with no date). *ESPN est.* 6 Dec fits the 4–6-week window, so Wed 2 @DAL is doubtful and Sun 6 @CLE is plausible. Morant is unchanged: the starting PG with no stated limit, while Lillard and Avdija are day-to-day.
3. Knueppel (7 Dec row) and Pippen (no timetable, *ESPN est.* 12 Dec, Out Tue 1 @PHI) are out for the whole week. Nothing has changed.

### Austin Reaves (LAL, PG/SG, Cream Abdul-Yammar)

- Rate **35.8** · season 38.5 (14) → 40.8 (13) · L7 33.5 (2) · L15 33.5 (2) · L30 37.9 (8) · projected 43.3
- ESPN: active
- **Minutes:** news on 27 Nov: "After entering the day as questionable, Reaves is set to return from a multi-game absence caused by the heel issue and could be facing a minutes restriction."
- News (30 Nov): Reaves registered 27 points (5-13 FG, 3-6 3Pt, 14-16 FT), eight rebounds, six assists and one steal in 37 minutes during Sunday's 103-95 victory over the Grizzlies.
- News (28 Nov): Reaves finished with 21 points (8-15 FG, 5-9 3Pt), eight rebounds and one assist across 36 minutes during Friday's 99-96 loss to the Spurs.
- **Research:**
  - Minutes: the 27 Nov restriction warning is out of date. Redick said before the Fri 27 return vs SA that Reaves had no minutes restriction ([Basketnews, 28 Nov](https://basketnews.com/news-260357-.html); [Benjamin Royer on X, 27 Nov](https://x.com/thebenroyer/status/2126482792296886723)). He then played 36 and 37 min (27 and 29 Nov).
  - He is not on LAL's report for Mon 30 @HOU. Quentin Grimes (finger splint) is the only Laker listed as Available ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). Expect his normal 35+ min.
  - **Verdict:** ESPN confirmed (active). There is no restriction, so no row is needed.

### LeBron James (PHI, SF/PF, Cream Abdul-Yammar)

- Rate **47.9** · season 42.0 (16) · L7 53.0 (3) · L15 50.0 (6) · L30 41.5 (11) · projected 42.5
- ESPN: day-to-day, ESPN est. 01 Dec (Back, updated 2026-11-30)
- **Rest:** back-to-back Tue 01–Wed 02 Dec; news on 30 Nov: "James sat out Saturday's loss to Houston, the second leg of a back-to-back set, though he's trending toward playing Tuesday."; sat the first night of the 24–25 Oct back-to-back, playing the games either side; sat the second night of the 30–31 Oct back-to-back, playing the games either side; sat the second night of the 15–16 Nov back-to-back, playing the games either side
- News (30 Nov): James (back) participated in Monday's practice, and head coach Nick Nurse said he thinks the veteran forward will play in Tuesday's game against the Grizzlies, Noah Levick of NBC Sports Philadelphia reports.
- News (28 Nov): James (back injury management) won't be available for Saturday's game against the Rockets, according to Kris Rhim of ESPN.
- **Research:**
  - New today: he practised Mon 30 and is off PHI's report for Tue 1 vs MEM. Only Brown, Wade, Hukporti and Barlow (probable) are listed ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf); [PhillyVoice, 30 Nov](https://www.phillyvoice.com/sixers-vs-grizzlies-injury-report-lebron-james-status-joel-embiid-jaylen-brown-nuggets-jokic-nick-nurse-nba-rumors/)). Nurse said he "may" play Tue 1, the first night of the back-to-back ([ClutchPoints, citing Chris Hine of the Inquirer, 30 Nov](https://clutchpoints.com/nba/philadelphia-76ers/76ers-news-lebron-james-joel-embiid-jaylen-brown-injury-updates-back-to-back-vs-grizzlies-nuggets)).
  - Rest: Nurse did not rule him out for Wed 2 vs DEN, but he has not played on consecutive days this season. He sat one night of each of his four back-to-backs, three of them the second night ([PhillyVoice, 30 Nov](https://www.phillyvoice.com/sixers-vs-grizzlies-injury-report-lebron-james-status-joel-embiid-jaylen-brown-nuggets-jokic-nick-nurse-nba-rumors/); [RotoWire, 30 Nov](https://www.rotowire.com/basketball/headlines/lebron-james-injury-practices-monday-expected-to-play-tuesday-541669)). A Wed 2 sit is likely but not announced.
  - **Expected return:** back management, no timetable reported. He is expected to play Tue 1 vs MEM. *ESPN est.* 1 Dec.
  - **Verdict:** ESPN confirmed. No sit row, because nobody has announced a sit.

### Joel Embiid (PHI, C, Dr White Slong)

- Rate **44.2** · season 39.5 (15) · L7 41.0 (1) · L15 54.0 (4) · L30 39.0 (10) · projected 45.4
- ESPN: day-to-day, ESPN est. 01 Dec (Right Foot Plantar Fasciitis, updated 2026-11-30)
- **Rest:** back-to-back Tue 01–Wed 02 Dec; news on 30 Nov: "Embiid sat out Saturday's loss to the Rockets, the second leg of a back-to-back set, though the veteran center appears to be trending in the right direction ahead of Tuesday's contest."; sat the second night of the 24–25 Oct back-to-back, playing the games either side; sat the second night of the 30–31 Oct back-to-back, playing the games either side; sat the first night of the 15–16 Nov back-to-back, playing the games either side
- News (30 Nov): Embiid (foot) participated in Monday's practice, and head coach Nick Nurse said he thinks the big man will play in Tuesday's game against Memphis, Noah Levick of NBC Sports Philadelphia reports.
- News (28 Nov): Embiid (foot) chipped in 14 points (5-14 FG, 1-3 3Pt, 3-4 FT), 11 rebounds, three assists and three steals in 28 minutes during Friday's 111-87 victory over the Pacers.
- **Research:**
  - New today: he practised Mon 30, Nurse expects him to play Tue 1 vs MEM, and he is off PHI's 1 Dec report ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf); [PhillyVoice, 30 Nov](https://www.phillyvoice.com/sixers-vs-grizzlies-injury-report-lebron-james-status-joel-embiid-jaylen-brown-nuggets-jokic-nick-nurse-nba-rumors/); [ClutchPoints, 30 Nov](https://clutchpoints.com/nba/philadelphia-76ers/76ers-news-lebron-james-joel-embiid-jaylen-brown-injury-updates-back-to-back-vs-grizzlies-nuggets)).
  - Rest: Nurse did not rule him out for Wed 2 vs DEN. Still, Embiid has sat one night of all four PHI back-to-backs, three of them the second night. He said on 29 Nov that playing both nights is "gonna happen at some point" ([Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/going-happen-joel-embiid-says-124500658.html)). A Wed 2 sit is likely but not announced. PHI's third game this week is Fri 4.
  - **Expected return:** plantar fasciitis management, no timetable reported. He is expected to play Tue 1 vs MEM. *ESPN est.* 1 Dec.
  - **Verdict:** ESPN confirmed. No sit row, because nobody has announced a sit.

### Jonathan Kuminga (MIN, SF/PF, Dr White Slong)

- Rate **25.8** · season 27.9 (20) · L7 24.5 (4) · L15 26.4 (7) · L30 26.9 (14) · projected 26.3
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 16–17 Nov back-to-back, playing the games either side
- News (30 Nov): Kuminga had 14 points (5-14 FG, 2-6 3Pt, 2-2 FT), four rebounds, three assists, one block and one steal over 32 minutes during Sunday's 116-98 win over Sacramento.
- News (28 Nov): Kuminga racked up 19 points (8-14 FG, 1-4 3Pt, 2-4 FT), six rebounds, one assist and one steal over 40 minutes during Friday's 114-109 loss to the Grizzlies.
- **Research:**
  - Unchanged since this morning. MIN's report for Tue 1 @POR was still NOT YET SUBMITTED at 5:00 PM ET ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). There is no rest news for Tue 1 @POR or Wed 2 @LAC. His only back-to-back miss (17 Nov) was a shoulder contusion, not rest ([NBA injury report, 29 Nov 11:45 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_45PM.pdf)).
  - Edwards (knee, no timetable) is still out, so his load of 32–40 min holds. Ball (ankle, day-to-day) could return Tue, which would take a few shots but not his minutes.
  - **Verdict:** nothing new found. His rest risk for 1–2 Dec is low.

### RJ Barrett (TOR, SG/SF, Dr White Slong)

- Rate **34.3** · season 36.4 (14) · L7 — · L15 31.5 (2) · L30 37.1 (9) · projected 32.6
- ESPN: out, ESPN est. 13 Dec (Right Hamstring Strain, updated 2026-11-19)
- **Gap:** listed out, and no news in 5 days (ESPN est. 13 Dec)
- News (19 Nov): Barrett has been diagnosed with a right hamstring strain and will be re-evaluated in two weeks, Brett Siegel of ClutchPoints.com reports.
- News (18 Nov): Barrett (hamstring) is out for Wednesday's game against the Wizards, Michael Grange of Sportsnet.ca reports.
- **Research:**
  - New today: he is Out for Tue 1 @HOU with a right hamstring strain ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). Otherwise nothing has changed since the 19 Nov diagnosis (mild strain, re-evaluation in two weeks, about Thu 3 Dec: [Yahoo Sports, 19 Nov](https://sports.yahoo.com/nba/article/raptors-rj-barrett-out-with-strained-right-hamstring-collin-murray-boyles-placed-in-concussion-protocol-213115733.html)).
  - TOR plays Tue 1 @HOU and Wed 2 @SA, both before the re-evaluation, then nothing until Mon 7 vs CHA (ESPN schedule). He plays no game this week.
  - **Expected return:** re-evaluation about 3 Dec, so Mon 7 vs CHA at the earliest. That is a floor, not a clearance. *ESPN est.* 13 Dec.
  - **Verdict:** ESPN corrected, slightly. The existing 4 Dec row (a floor) still holds.

Summary:
1. Embiid (Dr White Slong) and LeBron (Cream) practised Mon 30 and are off PHI's Tue 1 vs MEM report (5:00 PM ET), so both should play Tue 1. Wed 2 vs DEN is likely a sit for both (neither has played consecutive days this season), but nobody has announced it, so there is no sit row.
2. Reaves has no minutes restriction (Redick, 27 Nov), is off LAL's Mon 30 @HOU report and is playing 36–37 min. Kuminga is unchanged, with low rest risk; MIN's 1 Dec report is not yet submitted.
3. Barrett is Out Tue 1 @HOU per the official report. The existing return 2026-12-04 row (a floor, first possible game Mon 7 vs CHA) stands, and he plays no game this week.
  - Override proposed: return 2026-12-04

## Other rosters: injury flags only

### Anthony Davis (WSH, PF/C, Melbourne poopoo)

- Rate **56.8** · season 50.4 (17) → 52.6 (16) · L7 66.0 (1) · L15 50.7 (6) · L30 55.2 (11) · projected 49.6
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 28 Nov: "Davis (illness) has been ruled out for Saturday's game against Orlando."
- News (29 Nov): Davis (illness) is not listed on the injury report for Monday's game against the Hornets.
- News (28 Nov): Davis (illness) has been ruled out for Saturday's game against Orlando.
- **Research:**
  - Unchanged since this morning: he missed Sat 28 vs ORL with an illness and was taken off the report for Mon 30 @CHA ([CBS Sports, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/wizards-anthony-davis-off-injury-report/)).
  - New: the latest official report still leaves him off. For WAS@CHA, Washington lists only Beekman, Champagnie, Okpara, Vukcevic and Watkins ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). Form: season 50.4 (17) → 52.6 (16), L7 66.0 (1), a single game (small sample, noise), L15 50.7 (6), L30 55.2 (11), rate 56.8.
  - **Expected return:** plays Mon 30 @CHA (off the report). *ESPN est.* none (listed active).
  - **Verdict:** ESPN confirmed. The illness cost him one game.

### Stephen Curry (GS, PG, Lauri Birds)

- Rate **49.2** · season 44.4 (10) → 49.2 (9) · L7 — · L15 — · L30 41.0 (5) → 51.0 (4) · projected 43.0
- ESPN: out, ESPN est. 07 Dec (Right Abdomen, updated 2026-11-30)
- **Injury:** ESPN est. 07 Dec (Out, Right Abdomen, updated 30 Nov), but the news said on 30 Nov: "Curry hasn't played since Nov. 11 due to an oblique abdominal tear, though he's progressing in his recovery and may need to miss just one more game."
- News (30 Nov): Curry is expected to join the Warriors in full practices at the end of the week and could return as soon as next Monday against the Pelicans, Nick Friedell of The Athletic reports.
- News (29 Nov): Curry (abdomen) told reporters he expects to return to play next week, Brett Siegel of ClutchPoints.com reports.
- **Research:**
  - Unchanged since this morning: he is targeting Mon 7 Dec @NO, with Thu 10 Dec vs DEN as the fallback, and the team re-evaluates him Wed 2 Dec ([ESPN, 29 Nov](https://www.espn.com/nba/story/_/id/50640635/warriors-stephen-curry-targeting-december-7-return-oblique-injury-vs-pelicans); [NBC Sports Bay Area, 27 Nov](https://www.nbcsportsbayarea.com/nba/golden-state-warriors/steph-curry-injury-update-steve-kerr-3/1983466/)).
  - New: Nick Friedell (The Athletic) reports he should join full practices at the end of the week and could return "as soon as next Monday" vs NO, probably on a restriction at first ([CBS/RotoWire, 30 Nov 3:31 PM ET](https://www.cbssports.com/fantasy/basketball/news/warriors-stephen-curry-inching-closer-to-return/)). GSW had not yet submitted its report for Tue 1 vs UTA ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). He has no game in our week (30 Nov–6 Dec). Form: season 44.4 (10) → 49.2 (9), no L7 or L15 games, L30 41.0 (5) → 51.0 (4), rate 49.2.
  - **Expected return:** Mon 7 Dec @NO at the earliest (fallback 10 Dec), pending the 2 Dec re-evaluation. *ESPN est.* 7 Dec.
  - **Verdict:** ESPN confirmed. The Athletic's report backs the 7 Dec estimate, so no row is needed.

### Tyler Herro (MIL, PG/SG, Snow Time Lakers)

- Rate **43.6** · season 37.9 (19) → 39.8 (18) · L7 46.3 (3) · L15 40.7 (7) → 47.0 (6) · L30 36.9 (14) → 39.5 (13) · projected 38.8
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 28 Nov: "Herro (foot) has been ruled out for Saturday's game against the Thunder."
- News (29 Nov): Herro (foot) is not listed on the injury report ahead of Monday's game against the Spurs.
- News (28 Nov): Herro (foot) has been ruled out for Saturday's game against the Thunder.
- **Research:**
  - Unchanged since this morning: right foot soreness kept him out Sat 28 vs OKC, and he is cleared for Mon 30 vs SA ([CBS/RotoWire, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/bucks-tyler-herro-available-for-monday/)). He returns to the starting lineup ([FantasyPros, 29 Nov](https://www.fantasypros.com/nba/news/623465/tyler-herro-foot-off-injury-report-monday.php)).
  - New: he is still off the report. For SAS@MIL, Milwaukee lists Jakucionis, Jaquez (questionable), Turner and its two-way and G League players ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). Form: season 37.9 (19) → 39.8 (18), L7 46.3 (3), 6.5 over the season on 35–37 minutes and a scoring run. L15 40.7 (7) → 47.0 (6), L30 36.9 (14) → 39.5 (13), rate 43.6.
  - **Expected return:** plays Mon 30 vs SA. *ESPN est.* none (listed active).
  - **Verdict:** ESPN confirmed. He missed one game.

### Moussa Diabate (CHA, PF/C, Team Nic Kerr)

- Rate **41.8** · season 37.4 (15) · L7 46.5 (2) · L15 43.8 (5) · L30 37.8 (9) · projected 24.0
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 28 Nov: "Diabate (illness) is questionable to play Saturday's game against the Nets."
- News (29 Nov): Diabate is not listed on the injury report for Monday's game against the Wizards.
- News (28 Nov): Diabate (illness) did not play in Saturday's 118-116 loss to Brooklyn.
- **Research:**
  - Unchanged since this morning: he was a late illness scratch Sat 28 vs BKN and was taken off the report for Mon 30 vs WAS ([NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/diabate-illness-removed-from-injury-report)).
  - New: he is still off the report. Charlotte lists only Knueppel, Schroder and three two-way players ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). Form: season 37.4 (15), L7 46.5 (2), small sample, 9.1 over the season on 35–38 starting minutes. L15 43.8 (5), L30 37.8 (9), rate 41.8.
  - **Expected return:** plays Mon 30 vs WAS, expected to start at center. *ESPN est.* none (listed active).
  - **Verdict:** ESPN confirmed. The illness cost him one game.

### Zion Williamson (NO, PF/C, Melbourne poopoo)

- Rate **39.2** · season 41.3 (18) · L7 38.5 (2) · L15 38.6 (5) · L30 40.1 (13) · projected 40.0
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 29 Nov: "Williamson (thigh) is out for Sunday's game against the Trail Blazers."
- News (30 Nov): Williamson (thigh) isn't listed on the injury report for Monday's game against the Kings.
- News (29 Nov): Williamson (thigh) is out for Sunday's game against the Trail Blazers.
- **Research:**
  - Not covered this morning. He sat Sun 29 @POR, the first night of the back-to-back, with a "left thigh contusion; injury management" ([NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/zion-williamson-thigh-downgraded-to-out-sunday)). His trainer called it the staff's decision ([Roundtable via Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/pelicans-zion-williamson-scratch-trainer-003638795.html)).
  - New: he is not on the report for Mon 30 @SAC and is expected to play ([CBS/RotoWire, 30 Nov 3:30 PM ET](https://www.cbssports.com/fantasy/basketball/news/pelicans-zion-williamson-not-listed-on-injury-report-541721/)). The official report agrees: NOP lists Dia, Jones, Missi, Murphy, Murray and Reese as out ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). With Murphy, Jones and Murray out, his usage should rise. Form: season 41.3 (18), L7 38.5 (2), small sample, L15 38.6 (5), L30 40.1 (13), rate 39.2.
  - **Expected return:** plays Mon 30 @SAC. *ESPN est.* none (listed active).
  - **Verdict:** ESPN confirmed. Sunday was a one-night rest on a back-to-back.

### OG Anunoby (NY, SF/PF, Lauri Birds)

- Rate **37.8** · season 30.9 (16) · L7 44.0 (1) · L15 38.5 (4) · L30 32.0 (10) · projected 33.1
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 29 Nov: "Anunoby (calf) is listed as questionable for Sunday's game against the Hawks."
- News (30 Nov): Anunoby ended with 10 points (4-10 FG, 0-2 3Pt, 2-2 FT), five rebounds, one assist, two blocks and five steals across 32 minutes during Sunday's 132-108 loss to the Hawks.
- News (29 Nov): Anunoby (calf) is available for Sunday's game against the Hawks.
- **Research:**
  - Unchanged since this morning: he returned Sun 29 vs ATL with no minutes restriction and scored 44 FP in 32 minutes ([NY Daily News via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/knicks-og-anunoby-returns-four-225900241.html); [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/og-anunoby-calf-plays-32-minutes-in-return)).
  - New: he is not on the report for Tue 1 @CHI. NYK lists only Drummond (out) and Josh Hart (questionable, left calf tightness; no timetable reported, *ESPN est.* 1 Dec) ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). Nothing has been said about Wed 2 @MIL, so there is no sit row. Form: season 30.9 (16), L7 44.0 (1), a single game (small sample, noise; 13.1 over the season on 5 steals and 2 blocks), L15 38.5 (4), L30 32.0 (10), rate 37.8.
  - **Expected return:** already back and active. *ESPN est.* none (listed active).
  - **Verdict:** ESPN confirmed. He plays Tue 1. Wed 2, the second night, is unannounced.

### Damian Lillard (POR, PG, Matt Wright's Foxies)

- Rate **32.3** · season 31.4 (18) · L7 40.0 (2) · L15 31.3 (6) · L30 32.3 (14) · projected 38.6
- ESPN: day-to-day, ESPN est. 01 Dec (Right Calf Soreness, updated 2026-11-30)
- **Injury:** ESPN est. 01 Dec (Day-To-Day, Right Calf Soreness, updated 30 Nov), but the news said on 26 Nov: "Over that stretch, the veteran guard is averaging 22.6 points, 4.3 assists, 3.6 treys and 3.1 boards, showing that he still has plenty left in the tank after missing the entire 2025-26 campaign while recovering from an Achilles tear."
- News (28 Nov): Lillard (calf) is out for Sunday's game against the Pelicans.
- News (27 Nov): Lillard (calf) has been ruled out for Friday's game against the Warriors. The veteran guard is dealing with right calf tightness and soreness.
- **Research:**
  - Not covered this morning. Right calf tightness and soreness kept him out Fri 27 vs GS and Sun 29 vs NO ([NBC Sports, 27 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-27/damian-lillard-calf-out-friday-vs-warriors); [Yahoo/AP, 29 Nov](https://sports.yahoo.com/nba/articles/morant-returns-24-points-portlands-020536575.html)). Micah Nori calls it day-to-day and not a long-term concern ([Blazers Edge, 27 Nov](https://www.blazersedge.com/trail-blazers-news/118955/damian-lillard-injury-update-portland-trail-blazers-golden-state-warriors-calf)).
  - New: on Monday his status moved from out to day-to-day for Tue 1 vs MIN, neither ruled in nor out ([Hoops Nightly, 30 Nov](https://hoopsnightly.com/injuries/2933-damian-lillard-day-to-day)). POR had not yet submitted its Tue 1 report ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). POR also plays Thu 3 and Sat 5. Form: season 31.4 (18), L7 40.0 (2), small sample, 8.6 over the season on a 49-FP game 25 Nov. L15 31.3 (6), L30 32.3 (14), rate 32.3.
  - **Expected return:** no timetable reported (day-to-day, status for Tue 1 vs MIN pending). *ESPN est.* 1 Dec.
  - **Verdict:** ESPN confirmed. Day-to-day with a 1 Dec estimate matches the reports. With no ruling for Tuesday yet, there is no row.

## Sources

- ESPN fantasy player news (`site.api.espn.com/apis/fantasy/v2/games/fba/news/players`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-11-30 21:55 UTC.
- **Research links:** [NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf) · [NBA injury report, 30 Nov 5:15 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_15PM.pdf) · [link](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-records-2216-double-double/) · [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_45PM.pdf) · [link](https://sports.yahoo.com/nba/articles/steve-kerr-addresses-warriors-look-221429191.html) · [link](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523) · [link](https://sports.yahoo.com/nba/article/raptors-rj-barrett-out-with-strained-right-hamstring-collin-murray-boyles-placed-in-concussion-protocol-213115733.html) · [link](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49) · [link](https://www.yardbarker.com/nba/articles/hornets_announce_hamstring_injuries_for_kon_knueppel_dennis_schroder/s1_13132_44534366) · [CP24, 24 Nov](https://www.cp24.com/news/sports/2026/11/24/kawhi-leonard-out-at-least-another-week-as-he-recovers-from-knee-swelling/) · [Lindy's Sports via Yahoo, 26 Nov](https://sports.yahoo.com/nba/articles/raptors-share-kawhi-leonard-amid-150300807.html) · [CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/bulls-jalen-smith-getting-start-saturday/) · [CBS/RotoWire, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/pelicans-saddiq-bey-starting-sans-williamson/) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/trey-murphy-knee-out-monday-vs-kings) · [Yardbarker, 29 Nov](https://yardbarker.com/nba/articles/raptors_hc_darko_rajakovic_drops_unicorn_praise_on_scottie_barnes_after_41_point_explosion/s1_13132_44638958) · [CP24, 18 Nov](https://www.cp24.com/news/sports/2026/11/18/raptors-forward-barnes-out-against-wizards-barrett-questionable/) · [Bleacher Report, 22 Nov](https://bleacherreport.com/articles/25536410-dejounte-murray-hasnt-been-pelicans-arena-trade-request-latest-nba-rumors-suns-talks) · [ESPN, 30 Nov](https://www.espn.com/nba/story/_/id/50647144/bucks-myles-turner-6-weeks-sprained-mcl-right-knee) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/myles-turner-knee-out-at-least-six-weeks) · [RotoWire, 30 Nov](https://www.rotowire.com/basketball/headlines/josh-giddey-injury-practices-monday-541694) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/josh-giddey-ankle-probable-tuesday-vs-nyk) · [Heavy, 30 Nov](https://heavy.com/sports/nba/detroit-pistons/cade-cunninghams-lingering-injury-reveals-pistons-impressive-guard-depth/) · [RotoWire, 30 Nov](https://www.rotowire.com/basketball/headlines/norman-powell-injury-ruled-out-for-tuesday-541730) · [PhillyVoice, 30 Nov](https://www.phillyvoice.com/sixers-vs-grizzlies-injury-report-lebron-james-status-joel-embiid-jaylen-brown-nuggets-jokic-nick-nurse-nba-rumors/) · [NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/dominick-barlow-back-out-saturday-vs-rockets) · [CBS/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/76ers-jaylen-brown-doesnt-practice-monday/) · [Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/hornets-host-wizards-adam-caporns-182824528.html) · [DK Network, 30 Nov](https://dknetwork.draftkings.com/2026/11/30/fantasy-basketball-value-picks-top-draftkings-nba-dfs-bargain-plays-for-monday-11-30-26/) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910057) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/allen-graves-hip-questionable-tuesday-vs-hou) · [TSN, 30 Nov](https://www.tsn.ca/nba/article/raptors-rookie-graves-hip-questionable-tuesday-vs-rockets/) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910060) · [Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/kings-lacked-offensive-production-trio-201236681.html) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/zach-lavine-knee-remains-out-monday-vs-pelicans) · [NBA injury report, 2 Nov 8:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-02_08_00PM.pdf) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/rui-hachimura-has-19-points-three-threes-in-loss) · [NBA injury report, 30 Nov 4:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_04_30PM.pdf) · [Chicago Sun-Times, 28 Nov](https://chicago.suntimes.com/bulls/2026/11/28/josh-giddey-chicago-bulls-caleb-wilson-norman-powell-nba-cup-schedule) · [Bulls, 12 Nov](https://www.nba.com/bulls/news/caleb-wilson-medical-update) · [ESPN, 12 Nov](https://www.espn.com/nba/story/_/id/50464091/sources-bulls-wilson-surgery-hand-4-6-weeks) · [Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/grizzlies-reveal-zach-edey-isaiah-201410881.html) · [Hoops Rumors, 24 Nov](https://www.hoopsrumors.com/2026/11/grizzlies-notes-boozer-edey-lineups-jerome.html) · [NBA injury report, 31 Oct 6:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-10-31_06_00PM.pdf) · [NBA injury report, 29 Nov 8:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_08_30PM.pdf) · [Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/utah-jazz-add-1-absence-212347367.html) · [ESPN, 27 Oct](https://www.espn.com/nba/story/_/id/50300264/jazz-jaren-jackson-jr-knee-6-8-weeks-sources-say) · [Heavy, 29 Nov](https://heavy.com/sports/nba/memphis-grizzlies/injury-report-vs-lakers-november-29/) · [Basketnews, 30 Nov](https://basketnews.com/news-260443-giannis-breaks-silence-on-achilles-injury-scare-for-miami-heat.html) · [ClutchPoints, 29 Nov](https://clutchpoints.com/nba/miami-heat/heat-news-what-giannis-antetokounmpo-told-erik-spoelstra-off-the-bench-vs-cavs) · [Orlando Sentinel via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/magic-star-paolo-banchero-schedule-182500068.html) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/ja-morant-scores-24-points-in-return-vs-pelicans) · [Beatline, 30 Nov](https://www.beatlinesports.com/2026/11/30/beatline-nba-min-at-por-2026-12-02/) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/nori-deni-avdija-thigh-to-be-re-evaluated) · [Basketnews, 28 Nov](https://basketnews.com/news-260357-.html) · [Benjamin Royer on X, 27 Nov](https://x.com/thebenroyer/status/2126482792296886723) · [ClutchPoints, citing Chris Hine of the Inquirer, 30 Nov](https://clutchpoints.com/nba/philadelphia-76ers/76ers-news-lebron-james-joel-embiid-jaylen-brown-injury-updates-back-to-back-vs-grizzlies-nuggets) · [RotoWire, 30 Nov](https://www.rotowire.com/basketball/headlines/lebron-james-injury-practices-monday-expected-to-play-tuesday-541669) · [Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/going-happen-joel-embiid-says-124500658.html) · [CBS Sports, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/wizards-anthony-davis-off-injury-report/) · [ESPN, 29 Nov](https://www.espn.com/nba/story/_/id/50640635/warriors-stephen-curry-targeting-december-7-return-oblique-injury-vs-pelicans) · [NBC Sports Bay Area, 27 Nov](https://www.nbcsportsbayarea.com/nba/golden-state-warriors/steph-curry-injury-update-steve-kerr-3/1983466/) · [CBS/RotoWire, 30 Nov 3:31 PM ET](https://www.cbssports.com/fantasy/basketball/news/warriors-stephen-curry-inching-closer-to-return/) · [CBS/RotoWire, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/bucks-tyler-herro-available-for-monday/) · [FantasyPros, 29 Nov](https://www.fantasypros.com/nba/news/623465/tyler-herro-foot-off-injury-report-monday.php) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/diabate-illness-removed-from-injury-report) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/zion-williamson-thigh-downgraded-to-out-sunday) · [Roundtable via Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/pelicans-zion-williamson-scratch-trainer-003638795.html) · [CBS/RotoWire, 30 Nov 3:30 PM ET](https://www.cbssports.com/fantasy/basketball/news/pelicans-zion-williamson-not-listed-on-injury-report-541721/) · [NY Daily News via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/knicks-og-anunoby-returns-four-225900241.html) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/og-anunoby-calf-plays-32-minutes-in-return) · [NBC Sports, 27 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-27/damian-lillard-calf-out-friday-vs-warriors) · [Yahoo/AP, 29 Nov](https://sports.yahoo.com/nba/articles/morant-returns-24-points-portlands-020536575.html) · [Blazers Edge, 27 Nov](https://www.blazersedge.com/trail-blazers-news/118955/damian-lillard-injury-update-portland-trail-blazers-golden-state-warriors-calf) · [Hoops Nightly, 30 Nov](https://hoopsnightly.com/injuries/2933-damian-lillard-day-to-day)
