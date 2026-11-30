# News watch: 30 Nov 2026

- Generated 2026-11-30 05:27 UTC by `council/news_watch.py`. This is **data, not a verdict**: each flag is a question for the research step.
- **Scope:** 14 on our roster, 53 free agents and waiver players (the top 40 by rate, and injured ones worth 25+ FP/g last season or on projection), and 97 on other teams' rosters (injury flags only, except this week's and next week's opponents: Matt Wright's Foxies, Dr White Slong). News is ESPN's fantasy feed (RotoWire's notes); role, minutes and rest read the last 4 days.
- **Flags:** 38 players. *injury*: ESPN's label or date disagrees with the news; *role*: into or out of the starting lineup; *minutes*: last 3 games 5+ min off the season, or a minutes limit; *rest*: a back-to-back in the next 7 days with a rest signal; *gap*: out with no date, or no news in 5 days.
- **Rate** is the weighted, outlier-adjusted rate (`council/gamelog.py`). **Role rate** is FP per minute this season (outliers out) times his minutes in the new role. The plans use it only once the research confirms the role and records it in `council/news_overrides.csv`.

## What changed for us

- **Our players:**
  - **Anthony Black** came off the bench Sun at DET for the first time since 25 Oct (19 min, 17 FP; Bitadze kept the start) ([CBS/RotoWire, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/magics-anthony-black-not-starting-sunday-541544/)). Kevin Porter Jr. has not debuted yet; his next chance is Wed 2. Black's back soreness: no timetable reported; *ESPN est.* 29 Nov.
  - **Kawhi Leonard:** individual workouts only, no contact. The next update is about Tue 1 Dec. No timetable reported; *ESPN est.* 3 Dec. Toronto plays only Tue 1 and Wed 2, so his first possible game is Mon 7 Dec.
  - **Saddiq Bey's** Sunday start was a one-off, with Zion Williamson sitting.
  - **Jalen Smith** is still the starting center.
  - **Scottie Barnes:** nothing announced for Toronto's Tue 1–Wed 2 back-to-back. He sat a second night for groin management on 18 Nov.
  - **Myles Turner** (free agent; Kel'el Ware's role) is ruled out Mon only. No MRI result or timetable has been reported ([NBC Sports, 29 Nov](https://nbcsports.com/fantasy/basketball/player-news/2026-11-29/myles-turner-knee-out-monday-vs-san-antonio)); *ESPN est.* 2 Dec. Ware starts Mon and keeps the job until Turner returns.
- **Targets:**
  - **Ousmane Dieng's** 57-FP game was a one-off: Herro, Kuzma, Jaquez and Jakucionis are all off Monday's report.
  - **OG Anunoby** (on waivers) played 32 min Sun with no restriction (1 game, small sample).
  - **Buddy Hield** keeps starting while Norman Powell is out (no timetable reported; *ESPN est.* 1 Dec). Chicago plays Tue 1 and Thu 3.
  - **Isaiah Joe** comes off the bench (33 min Sun) while Cunningham, Duncan Robinson and Duren are out.
  - **Coby White** played 31 min Sat, his first game over 30. No source says his limit is lifted.
  - **Dominick Barlow** goes to the bench (14–18 min) once Jaylen Brown returns, as early as Tue 1.
  - **Charles Bassey** started Sun (23 min, 40 FP). His 24-min row stays.
  - **Rudy Gobert** played through his foot soreness Sun.
  - **Zach Edey** is not expected to play both nights of Tue 1–Wed 2.
  - **Caleb Wilson** "isn't close to returning".
- **This week's opponent (Dr White Slong):**
  - **Ja Morant** played Sun with no minutes limit: 24 pts and 10 ast in 28 min ([NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/ja-morant-scores-24-points-in-return-vs-pelicans)).
  - **Giannis Antetokounmpo** had a warm-up scare (Achilles discomfort) and then scored 63 FP off the bench. He says there's "no issue" ([ClutchPoints, 29 Nov](https://clutchpoints.com/nba/miami-heat/heat-news-what-giannis-antetokounmpo-told-erik-spoelstra-off-the-bench-vs-cavs)). Miami plays next on Tue 1.
  - **Joel Embiid** has sat one night of all 4 back-to-backs; expect him to miss Tue 1 or Wed 2 (*ESPN est.* 1 Dec).
  - **Paolo Banchero** is "right on schedule", but not sprinting yet. No timetable reported; *ESPN est.* 6 Dec. His 1 Dec floor row is removed.
  - **RJ Barrett** misses the week (row 4 Dec).
  - **Jonathan Kuminga** has low rest risk.
- **Others:** Stephen Curry is targeting Mon 7 Dec. Anthony Davis is back for Washington Mon. Tyler Herro, Moussa Diabate and Jaylen Brown (earliest Tue 1) are back or close.
- **Overrides:**
  - **Added:** Jaren Jackson Jr. (return floor 9 Dec).
  - **Re-sourced, same values:** Raynaud, Dejounte Murray, Bassey, Barrett, Mobley, Grant, Knueppel.
  - **Removed:** Banchero's 1 Dec floor. ESPN moved him to 6 Dec and he is not sprinting yet.
  - **Not added:** a sit row for Embiid (nothing announced) and a Pippen floor (it would be earlier than ESPN's date).
- **Re-run the matchup:** yes. Done: the plan uses these rows.

## Overrides (`council/news_overrides.csv`)

| Player | Kind | Value | Until | Source | State |
|---|---|---|---|---|---|
| Aday Mara | role | 27 | 2026-12-05 | [link](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-records-2216-double-double/) | in force |
| Charles Bassey | role | 24 | 2026-12-08 | [link](https://sports.yahoo.com/nba/articles/steve-kerr-addresses-warriors-look-221429191.html) | in force |
| Maxime Raynaud | return | 2026-12-02 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf) | in force |
| Dejounte Murray | return | 2026-12-06 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf) | in force |
| RJ Barrett | return | 2026-12-04 | — | [link](https://sports.yahoo.com/nba/article/raptors-rj-barrett-out-with-strained-right-hamstring-collin-murray-boyles-placed-in-concussion-protocol-213115733.html) | in force |
| Evan Mobley | return | 2026-12-06 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf) | in force |
| Jerami Grant | return | 2026-12-08 | — | [link](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49) | in force |
| Kon Knueppel | return | 2026-12-07 | — | [link](https://www.yardbarker.com/nba/articles/hornets_announce_hamstring_injuries_for_kon_knueppel_dennis_schroder/s1_13132_44534366) | in force |
| Paolo Banchero | return | 2026-12-01 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-24_05_30PM.pdf) | in force |

## Summary

| Player | NBA | League | Flags | Rate | Role rate | ESPN status |
|---|---|---|---|---:|---:|---|
| **Kawhi Leonard** | TOR | us | injury, gap | 43.3 † | — | out, ESPN est. 03 Dec |
| **Anthony Black** | ORL | us | injury | 26.3 | — | active |
| **Jalen Smith** | CHI | us | role | 39.1 | — | active |
| **Saddiq Bey** | NO | us | role | 28.0 | — | active |
| **Scottie Barnes** | TOR | us | rest | 58.7 | — | active |
| **OG Anunoby** | NY | waivers | injury | 37.5 | — | active |
| **Maxime Raynaud** | SAC | free agent | injury | 28.1 | — | out, ESPN est. 02 Dec |
| **Dejounte Murray** | NO | free agent | injury, minutes, gap | 26.7 | 24.0 | out, ESPN est. 07 Dec |
| **Ousmane Dieng** | MIL | free agent | role | 40.0 | 4.4 | active |
| **Buddy Hield** | CHI | free agent | role, minutes | 32.9 | 36.8 | active |
| **Isaiah Joe** | DET | free agent | role, minutes | 31.3 | 33.5 | active |
| **Tre Jones** | CHI | free agent | role, minutes | 30.6 | 45.4 | active |
| **Dominick Barlow** | PHI | free agent | role, rest | 29.4 | 34.5 | day-to-day, ESPN est. 01 Dec |
| **Coby White** | CHA | free agent | minutes | 34.6 | 31.5 | active |
| **Caleb Wilson** | CHI | free agent | minutes, gap | 33.2 | 26.1 | out, ESPN est. 13 Dec |
| **Rui Hachimura** | LAC | free agent | minutes, rest | 31.5 | 32.3 | active |
| **Charles Bassey** | GS | free agent | minutes | 28.5 | 32.4 | active |
| **Zach Edey** | MEM | free agent | minutes | 24.9 | 17.9 | out, ESPN est. 01 Dec |
| **Rudy Gobert** | MIN | free agent | rest | 30.2 | — | active |
| **Jaren Jackson Jr.** | UTAH | free agent | gap | 33.5 | — | out, ESPN est. 14 Dec |
| **Jerami Grant** | MEM | free agent | gap | 22.5 | — | out, ESPN est. 12 Dec |
| **Scotty Pippen Jr.** | MEM | free agent | gap | 18.5 | — | out, ESPN est. 12 Dec |
| **Kon Knueppel** | CHA | free agent | gap | 4.0 † | — | out, ESPN est. 12 Dec |
| **Giannis Antetokounmpo** | MIA | Dr White Slong | injury | 61.8 | — | active |
| **Paolo Banchero** | ORL | Dr White Slong | injury | 56.8 † | — | out, ESPN est. 06 Dec |
| **Evan Mobley** | CLE | Matt Wright's Foxies | injury, gap | 39.4 | — | out, ESPN est. 01 Dec |
| **Ja Morant** | POR | Dr White Slong | role, minutes | 43.2 | — | active |
| **Joel Embiid** | PHI | Dr White Slong | rest | 44.0 | — | day-to-day, ESPN est. 01 Dec |
| **Amen Thompson** | HOU | Matt Wright's Foxies | rest | 41.2 | — | active |
| **Pascal Siakam** | IND | Matt Wright's Foxies | rest | 32.2 | — | active |
| **Andrew Nembhard** | IND | Matt Wright's Foxies | rest | 27.2 | — | active |
| **Jonathan Kuminga** | MIN | Dr White Slong | rest | 25.3 | — | active |
| **RJ Barrett** | TOR | Dr White Slong | gap | 33.6 | — | out, ESPN est. 13 Dec |
| **Anthony Davis** | WSH | Melbourne poopoo | injury | 53.2 | — | active |
| **Stephen Curry** | GS | Lauri Birds | injury | 49.9 | — | out, ESPN est. 07 Dec |
| **Tyler Herro** | MIL | Snow Time Lakers | injury | 43.6 | — | active |
| **Jaylen Brown** | PHI | Snow Time Lakers | injury | 42.8 | — | day-to-day, ESPN est. 01 Dec |
| **Moussa Diabate** | CHA | Team Nic Kerr | injury | 41.8 | — | active |

† Small sample: the rate rests on 2 games or fewer this season (after any dropped outlier).

## Our roster

### Kawhi Leonard (TOR, SF/PF, us)

- Rate **43.3** (small sample) · season 40.0 (2) · L7 — · L15 — · L30 — · projected 45.8
- ESPN: out, ESPN est. 03 Dec (Left Knee Inflammation, updated 2026-11-24)
- **Injury:** ESPN est. 03 Dec (Out, Left Knee Inflammation, updated 24 Nov), but the news said on 24 Nov: "Leonard has begun individual on-court workouts following treatment to address swelling in his left knee, and he will be re-evaluated in one week, Marc J."
- **Gap:** listed out, and no news in 5 days (ESPN est. 03 Dec)
- News (24 Nov): Leonard has begun individual on-court workouts following treatment to address swelling in his left knee, and he will be re-evaluated in one week, Marc J. Spears of ESPN.com reports.
- News (20 Nov): Leonard (knee) could return in the next few weeks, per Shams Charania of ESPN.
- **Research:**
  - Unchanged since 29 Nov. He is limited to individual on-court workouts, is out "at least another week", and the Raptors' next update is due about Tue 1 Dec ([CP24, 24 Nov](https://www.cp24.com/news/sports/2026/11/24/kawhi-leonard-out-at-least-another-week-as-he-recovers-from-knee-swelling/)). He is not cleared for contact or team practice ([Lindy's Sports via Yahoo, 26 Nov](https://sports.yahoo.com/nba/articles/raptors-share-kawhi-leonard-amid-150300807.html)). He was Out Sun 29 vs DEN ([NBA injury report, 29 Nov 11:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_30PM.pdf)), and Rajakovic gave no new word after that game ([Yardbarker, 29 Nov](https://yardbarker.com/nba/articles/raptors_hc_darko_rajakovic_drops_unicorn_praise_on_scottie_barnes_after_41_point_explosion/s1_13132_44638958)). Toronto had not filed its report for Tue 1 @HOU by 30 Nov 12:30 AM ET ([NBA injury report](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)).
  - TOR plays Tue 1 @HOU and Wed 2 @SA, then nothing until Mon 7 Dec vs CHA. Form: season 40.0 (2), small sample; no L7, L15 or L30 games; rate 43.3, small sample.
  - **Expected return:** no game timetable reported; next update about 1 Dec. *ESPN est.* 3 Dec, so his first possible Toronto game is Mon 7 Dec vs CHA.
  - **Verdict:** ESPN confirmed. Nothing new since 24 Nov. No row: Wed 2 @SA would need clearance at the ~1 Dec update with no contact work done.

### Anthony Black (ORL, PG/SG, us)

- Rate **26.3** · season 33.9 (15) · L7 16.3 (3) · L15 27.3 (6) · L30 34.9 (13) · projected 28.2
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 29 Nov: "Black (back soreness) is questionable to play in Sunday's game against the Pistons."
- News (29 Nov): Black won't start Sunday's game against Detroit.
- News (29 Nov): Black (back) is available for Sunday's game at Detroit, Jason Beede of the Orlando Sentinel reports.
- **Research:**
  - He played Sun 29 at DET. He was listed Available with back soreness ([NBA injury report, 29 Nov 11:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_30PM.pdf)), but he came off the bench for the first time since 25 Oct. Bitadze stayed in the starting five with Suggs, Bane, Wagner and Carter ([CBS/RotoWire, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/magics-anthony-black-not-starting-sunday-541544/)). He had 7 pts (3-4 FG), 2 reb and 5 ast in 19 min (17 FP) in the 108-101 win ([ESPN game log](https://www.espn.com/nba/player/_/id/4712849/anthony-black)). No source says whether the 19 minutes were back management or a new rotation, so there is no role row.
  - Kevin Porter Jr. has not debuted. He was Out Sun again for "return to competition reconditioning", and his next chance is Wed 2 vs DAL ([CBS/RotoWire, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/magics-kevin-porter-remains-out-sunday/)). ORL plays only Wed 2 and Sun 6 this week.
  - Form: season 33.9 (15), L7 16.3 (3), 17.6 under the season, from a 3-FP game on 24 Nov (2-8 FG in 28 min) and the 19-min bench game back from his back. L15 27.3 (6), L30 34.9 (13), rate 26.3.
  - **Verdict:** ESPN confirmed: active and playing. The new risks are his bench role and Porter's debut Wed 2.

### Jalen Smith (CHI, PF/C, us)

- Rate **39.1** · season 36.6 (16) → 38.3 (15) · L7 38.7 (3) · L15 42.4 (5) · L30 37.7 (11) → 40.5 (10) · projected 22.4
- ESPN: active
- **Role:** news on 28 Nov: "Smith is in the starting lineup for Saturday's game against the Pacers."
- News (28 Nov): Smith is in the starting lineup for Saturday's game against the Pacers.
- News (28 Nov): Smith is available for Saturday's game against the Pacers.
- **Research:**
  - Unchanged since 29 Nov. This is not a role change. Smith has started all 15 of his appearances, and Claxton started only Wed 25, when Smith was ill. Smith started Sat 28 vs IND ([CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/bulls-jalen-smith-getting-start-saturday/)) and had 12 reb in 30 min (24 FP) ([CBS box score, 28 Nov](https://www.cbssports.com/nba/gametracker/boxscore/NBA_20261128_IND@CHI/)). CHI did not play Sun 29. Chicago had not filed its report for Tue 1 vs NY by 30 Nov 12:30 AM ET ([NBA injury report](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)).
  - Next: Tue 1 vs NY and Thu 3 vs CLE, no back-to-back. Form: season 36.6 (16) → 38.3 (15), L7 38.7 (3), L15 42.4 (5), L30 37.7 (11) → 40.5 (10), rate 39.1.
  - **Verdict:** ESPN confirmed: active starting center. The flag is his usual start resuming after one illness game.

### Saddiq Bey (NO, SF/PF, us)

- Rate **28.0** · season 28.3 (21) → 29.7 (20) · L7 22.0 (3) · L15 26.6 (8) → 30.4 (7) · L30 30.2 (16) → 32.2 (15) · projected 25.9
- ESPN: active
- **Role:** news on 29 Nov: "Bey is listed in the starting lineup for Sunday's game at Portland."
- News (29 Nov): Bey is listed in the starting lineup for Sunday's game at Portland.
- News (23 Nov): Bey is not listed in the starting lineup for Monday's game against the Suns.
- **Research:**
  - A one-off start. Bey started Sun 29 at POR only because Zion Williamson sat ([CBS/RotoWire, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/pelicans-saddiq-bey-starting-sans-williamson/)). He went 1-11 FG for 2 pts in 31 min (17 FP) in the 112-109 loss ([Crescent City Sports, 29 Nov](https://crescentcitysports.com/blazers-rally-past-pelicans-in-fourth-quarter/)). He came off the bench Mon 23 and Fri 27 once Trey Murphy returned.
  - Zion was Out for "left thigh contusion; injury management" ([NBA injury report, 29 Nov 11:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_30PM.pdf)). He also sat one night of the previous back-to-back. His trainer said "He's fine. This coaching staff made this decision." His status for Mon 30 @SAC has not been announced ([Roundtable via Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/pelicans-zion-williamson-scratch-trainer-003638795.html)). If Zion plays, Bey goes back to the bench.
  - Form: season 28.3 (21) → 29.7 (20), L7 22.0 (3), 6.3 under the season, from shooting (1-11 Sun) and 25 bench minutes Fri 27 (14 FP). L15 26.6 (8) → 30.4 (7), L30 30.2 (16) → 32.2 (15), rate 28.0.
  - **Verdict:** ESPN confirmed: active. The start depends on Zion sitting, so it is not an ongoing role and there is no row.

### Scottie Barnes (TOR, SG/SF, us)

- Rate **58.7** · season 51.0 (14) → 54.0 (13) · L7 66.3 (3) · L15 57.8 (6) · L30 54.2 (10) · projected 43.7
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 17–18 Nov back-to-back, playing the games either side
- News (29 Nov): Barnes totaled 41 points (16-29 FG, 2-5 3Pt, 7-8 FT), 10 rebounds, four assists and a block in 37 minutes during Sunday's 118-105 win over the Nuggets.
- News (28 Nov): Barnes produced 34 points (11-20 FG, 2-4 3Pt, 10-10 FT), one rebound, five assists and three blocks in 36 minutes during Friday's 124-100 victory over the Nets.
- **Research:**
  - Healthy. He had 41 pts (16-29 FG), 10 reb, 4 ast and 1 blk in 37:39 (70 FP) in Sun 29's 118-105 win over DEN. Rajakovic called him a "unicorn" and said nothing about workload or his groin ([Yardbarker, 29 Nov](https://yardbarker.com/nba/articles/raptors_hc_darko_rajakovic_drops_unicorn_praise_on_scottie_barnes_after_41_point_explosion/s1_13132_44638958)).
  - Rest: TOR plays Tue 1 @HOU and Wed 2 @SA, its only games this week. He played both nights of 1–2 Nov. He sat 18 Nov, the second night of 17–18 Nov, for "groin injury management" just after a four-game groin absence ([CP24, 18 Nov](https://www.cp24.com/news/sports/2026/11/18/raptors-forward-barnes-out-against-wizards-barrett-questionable/)). He has played 36–38 min in all five games since. Nothing has been announced for Wed 2, and Toronto had not filed its Tue 1 report by 30 Nov 12:30 AM ET ([NBA injury report](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)).
  - Form: season 51.0 (14) → 54.0 (13), L7 66.3 (3), 15.3 over the season, from three straight 30-point games with Leonard and Barrett out. L15 57.8 (6), L30 54.2 (10), rate 58.7.
  - **Verdict:** ESPN confirmed: plays Tue 1. Wed 2 @SA carries some groin-management risk, but nothing is announced, so there is no sit row.

## Free agents and waivers

### OG Anunoby (NY, SF/PF, waivers)

- Rate **37.5** · season 30.9 (16) · L7 44.0 (1) · L15 38.5 (4) · L30 30.9 (11) · projected 33.1
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 29 Nov: "Anunoby (calf) is listed as questionable for Sunday's game against the Hawks."
- News (29 Nov): Anunoby (calf) is available for Sunday's game against the Hawks.
- News (29 Nov): Anunoby (calf) is listed as questionable for Sunday's game against the Hawks.
- **Research:**
  - Injury: he returned Sun 29 vs ATL after missing four games with a left calf strain. The official report listed him Available ([NBA injury report, 29 Nov 11:45 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_45PM.pdf)), and Mike Brown said "No minutes restrictions" ([NY Daily News via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/knicks-og-anunoby-returns-four-225900241.html)). He played 32 min for 10 pts, 5 reb, 5 stl and 2 blk, 44 FP ([NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/og-anunoby-calf-plays-32-minutes-in-return)).
  - Rest: NY plays a back-to-back, Tue 1 @CHI and Wed 2 @MIL, then Sun 6 vs WSH. Rotoworld says it is unclear whether he plays both nights (same NBC item). The team has said nothing, so there is no sit row. Josh Hart (left calf tightness) sat Sun 29 with Shamet starting for him: no timetable reported, *ESPN est.* 1 Dec.
  - Form: L7 44.0 (1) is a single game, so a small sample and noise. It is 13.1 over his 30.9 season average, driven by 5 steals and 2 blocks in unrestricted minutes. L15 38.5 (4), L30 30.9 (11), rate 37.5.
  - **Expected return:** already back. He played 29 Nov with no restriction, and ESPN lists him active (no *ESPN est.* needed).
  - **Verdict:** ESPN confirmed. He is active with no restriction. The "questionable" news line was superseded the same day.

### Maxime Raynaud (SAC, C, free agent)

- Rate **28.1** · season — · L7 — · L15 — · L30 —
- ESPN: out, ESPN est. 02 Dec (Right Knee Dislocated, updated 2026-11-25)
- **Injury:** ESPN est. 02 Dec (Out, Right Knee Dislocated, updated 25 Nov), but the news said on 25 Nov: "He's recovering from a right patellar subluxation and remains without a timetable to return, and while it's encouraging that he's getting reps with Stockton, the big man can be considered week-to-week until the Kings offer another update on his status."
- News (25 Nov): Raynaud (knee) was recalled from the G League's Stockton Kings on Wednesday, Marc J. Spears of ESPN.com reports.
- News (25 Nov): Raynaud (knee) was assigned to the G League's Stockton Kings on Wednesday, James Ham of ESPN 1320 Sacramento reports.
- **Research:**
  - Still out: Sacramento listed him Out for Sun 29 vs MIN with a right patella subluxation ([NBA injury report, 29 Nov 11:45 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_45PM.pdf)). The Kings have given no update since his full practice with Stockton on 25 Nov, 5v5 included ([Kings On SI, 25 Nov](https://www.si.com/nba/kings/onsi/kings-maxime-raynaud-gets-promising-injury-update-after-17-game-absence)). RotoWire still calls him week-to-week ([CBS/RotoWire, 25 Nov](https://www.cbssports.com/fantasy/basketball/news/kings-maxime-raynaud-recalled-to-nba-540983/)). SAC's report for Mon 30 vs NO was still not submitted at 12:30 AM ET ([NBA injury report, 30 Nov 12:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)). Otherwise unchanged since 29 Nov.
  - **Expected return:** no timetable reported. The floor is Wed 2 @PHX, 7 days after the 25 Nov week-to-week note, and it has not passed yet. SAC then plays Sun 6 @DEN. *ESPN est.* 2 Dec.
  - **Verdict:** ESPN confirmed as a floor. He is out with no timetable, so the 2 Dec row stays.
  - Override proposed: return 2026-12-02

### Dejounte Murray (NO, PG/SG, free agent)

- Rate **26.7** · role rate 24.0 · season 30.6 (9) · L7 — · L15 — · L30 20.8 (5) · projected 39.0
- ESPN: out, ESPN est. 07 Dec (Ankle, updated 2026-11-13)
- **Injury:** ESPN est. 07 Dec (Out, Ankle, updated 13 Nov), but the news said on 13 Nov: "Shams Charania of ESPN noted Friday that the star guard won't be available for New Orleans for the time being, so Murray can be considered out indefinitely while the team tries to find him another home."
- **Minutes:** 24.7 min over his last 3 games against 31.4 for the season (−6.8)
- **Gap:** listed out, and no news in 5 days (ESPN est. 07 Dec)
- News (13 Nov): Murray (ankle) is out for Friday's game against Memphis.
- News (13 Nov): Murray (ankle) requested a trade from the Pelicans on Friday, per Shams Charania of ESPN.
- **Research:**
  - Injury and gap: New Orleans listed him Out for Sun 29 @POR with a left ankle sprain ([NBA injury report, 29 Nov 11:45 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_45PM.pdf)). There has been no trade and no new reporting since 27 Nov. He is sitting until he is traded, and the Pelicans "aren't going to be in a hurry" (Rod Walker via [Bleacher Report, 22 Nov](https://bleacherreport.com/articles/25536410-dejounte-murray-hasnt-been-pelicans-arena-trade-request-latest-nba-rumors-suns-talks)). His market is "lukewarm at best," and the Suns are the only known suitor ([Hoops Rumors, 17 Nov](https://www.hoopsrumors.com/2026/11/pelicans-rumors-murray-zion-murphy-pierre.html)). NO's report for Mon 30 was not submitted at 12:30 AM ET.
  - Minutes: the flag comes from his 8–11 Nov games and doesn't matter while he sits. Form: L30 20.8 (5), no games in L7 or L15, season 30.6 (9), rate 26.7 (role rate 24.0).
  - **Expected return:** no timetable reported; he is out until traded. NO plays only Mon 30 @SAC and Wed 2 vs LAL this week, so the 6 Dec floor keeps him out all week. *ESPN est.* 7 Dec.
  - **Verdict:** nothing new found. He is still out pending a trade. The 6 Dec floor has not passed and is in line with ESPN's 7 Dec, so the row stays.
  - Override proposed: return 2026-12-06

### Ousmane Dieng (MIL, SF, free agent)

- Rate **40.0** · role rate 4.4 · season 12.2 (11) · L7 57.0 (1) · L15 57.0 (1) · L30 15.6 (7)
- ESPN: active
- **Role:** started 1 of his last 2 games after 0 of 9 before; 5.0 min in his starts, against 13.7 for the season
- News (29 Nov): Dieng had 13 points (5-7 FG, 3-5 3Pt), nine rebounds, nine assists, two blocks and one steal in 28 minutes during Saturday's 119-111 victory over the Thunder.
- News (23 Nov): Dieng (finger) is available for Monday's game against the Raptors.
- **Research:**
  - Role: his 28-min, 57-FP night on Sat 28 vs OKC came off the bench. Herro, Kuzma, Jaquez and Jakucionis were all out, and Turner left in the 3rd quarter after 15 min with a right knee sprain ([NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/ousmane-dieng-finishes-with-13-9-9-1-2-stat-line); [Behind the Buck Pass, 29 Nov](https://behindthebuckpass.com/win-thunder-bucks-plenty-trade-season-nears)). All four are off Milwaukee's report for Mon 30 vs SA, which lists only Turner as out ([NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/herro-jaquez-kuzma-removed-from-injury-report); [NBA injury report, 30 Nov 12:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)). The flagged start (13 Nov, 5 min) was a one-off, and he did not play (coach's decision) in the three full-roster games on 23, 25 and 27 Nov.
  - Turner out: Kel'el Ware (30 pts, 13 reb Sat) "should move into the starting lineup" ([NBC Sports, 29 Nov](https://nbcsports.com/fantasy/basketball/player-news/2026-11-29/myles-turner-knee-out-monday-vs-san-antonio)). No source gives Dieng more minutes, and Rotoworld says "there's no need to add Dieng" (NBC, 28 Nov above). Myles Turner (right knee sprain): no timetable reported, severity still being assessed, *ESPN est.* 2 Dec.
  - Form: L7 and L15 are both 57.0 (1), a single game, so a small sample. That is 44.8 over his 12.2 season average, explained by the absences above. L30 15.6 (7). His 40.0 rate leans on that one game, and the 4.4 role rate comes from the 5-min start.
  - **Verdict:** ESPN confirmed (active). The 28 Nov role ends when the four return Mon 30, and Turner's minutes go to Ware rather than Dieng. No row.

### Buddy Hield (CHI, SG/SF, free agent)

- Rate **32.9** · role rate 36.8 · season 23.1 (17) · L7 43.5 (4) · L15 32.6 (8) · L30 28.2 (12) · projected 16.9
- ESPN: active
- **Role:** started 2 of his last 2 games after 2 of 15 before; 31.5 min in his starts, against 19.8 for the season
- **Minutes:** 28.7 min over his last 3 games against 19.8 for the season (+8.9)
- News (29 Nov): Hield ended Saturday's 108-107 victory over the Pacers with 19 points (7-15 FG, 5-11 3Pt), six rebounds, eight assists, one block and one steal across 32 minutes.
- News (26 Nov): Hield posted nine points (3-7 FG, 3-6 3Pt), four rebounds, four assists and one steal over 27 minutes during Wednesday's 107-105 win over the Hornets.
- **Research:**
  - Role: he has started the last four games in place of Norman Powell ([Chicago Sun-Times, 29 Nov](https://chicago.suntimes.com/bulls/2026/11/29/buddy-hield-bryson-graham-chicago-bulls-tiago-splitter-normal-powell-josh-giddey)). Rotoworld calls him worth rostering "until Powell returns" ([NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/buddy-hield-hits-five-three-pointers-scores-19)). Chicago did not play Sun 29.
  - Powell: nothing since the Bulls said on 22 Nov he would be re-evaluated "later this week" ([Bulls, 22 Nov](https://www.nba.com/bulls/news/norman-powell-medical-update)), and he missed a fourth straight game Sat 28. Norman Powell (right hamstring strain): no timetable reported, *ESPN est.* 1 Dec. Chicago's report for Tue 1 vs NY was not submitted at 12:30 AM ET ([NBA injury report, 30 Nov 12:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)). Josh Giddey (right ankle soreness): day-to-day, no timetable reported, *ESPN est.* 1 Dec.
  - Minutes: 27, 27 and 32 in his last three games, all starts, and that holds while Powell sits. Chicago plays only Tue 1 vs NY and Thu 3 vs CLE. Form: L7 43.5 (4) is 20.4 over his 23.1 season average because he is starting. L15 32.6 (8), L30 28.2 (12), rate 32.9, role rate 36.8.
  - **Verdict:** ESPN confirmed (active). The starting role continues while Powell is out. No row until Chicago's Tue 1 report (due Mon 30 afternoon ET) settles Powell; if it lists him out, add `Buddy Hield,role,30,2026-12-01`.

### Isaiah Joe (DET, SG, free agent)

- Rate **31.3** · role rate 33.5 · season 23.4 (9) → 26.1 (8) · L7 37.8 (4) · L15 29.7 (6) · L30 29.7 (6) · projected 20.1
- ESPN: active
- **Role:** news on 27 Nov: "Joe is not in the starting lineup for Friday's game against the Bucks."
- **Minutes:** 30.0 min over his last 3 games against 23.4 for the season (+6.6)
- News (29 Nov): Joe logged 23 points (7-12 FG, 4-7 3Pt, 5-6 FT), four assists, two rebounds and a steal in 33 minutes during Sunday's 108-101 loss to the Magic.
- News (27 Nov): Joe put up 22 points (7-14 FG, 5-12 3Pt, 3-3 FT), one rebound, three assists and a steal across 27 minutes during Friday's 113-98 win over the Bucks.
- **Research:**
  - Role: he came off the bench again on Sun 29 vs ORL. Javonte Green made his second straight start (the starters were Green, Jenkins, Thompson, Huerter and Collins). Joe led Detroit with 23 pts in 33 min (42 FP), his third straight 20-point game ([Detroit Free Press via Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/bench-cant-save-pistons-rough-014518754.html)). His 24 Nov start was a one-off, and the bench role is ongoing.
  - Minutes: he played 26, 30, 27 and 33 in his last four games, all without Cade Cunningham (right knee tendinopathy; no timetable reported; *ESPN est.* 30 Nov), Duncan Robinson (left quad strain; no timetable reported; *ESPN est.* 30 Nov) and Jalen Duren (right hamstring strain; no timetable reported; *ESPN est.* 30 Nov) ([same](https://sports.yahoo.com/nba/articles/bench-cant-save-pistons-rough-014518754.html)). Cunningham's status for Mon 30 vs DEN, the second night of a back-to-back, is still to be decided ([RotoWire, 28 Nov](https://www.rotowire.com/basketball/headlines/cade-cunningham-injury-missing-third-consecutive-game-sunday-541386)). DET had not filed its Monday report ([NBA injury report, 30 Nov 12:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_15AM.pdf)). Robinson and Duren did rehab work with the Motor City Cruise on Sat 28 ([Heavy, 28 Nov](https://heavy.com/sports/nba/detroit-pistons/jalen-duren-injury-update-pistons-cruise/)).
  - Expect about 26–33 min while those three are out, and about 18–22 once Cunningham and Robinson are back. DET plays Mon 30 vs DEN, Wed 2 vs MEM and Sat 5 vs BOS.
  - **Verdict:** ESPN confirmed. The bench role is ongoing. The extra minutes depend on three absences that could end at any game, so no row.

### Tre Jones (CHI, PG, free agent)

- Rate **30.6** · role rate 45.4 · season 25.5 (19) · L7 32.8 (4) · L15 32.4 (8) · L30 27.2 (14) · projected 25.8
- ESPN: active
- **Role:** started 1 of his last 2 games after 0 of 17 before; 36.0 min in his starts, against 20.3 for the season
- **Role:** news on 28 Nov: "Jones is in the starting lineup ahead of Saturday's game against the Pacers."
- **Minutes:** 27.7 min over his last 3 games against 20.3 for the season (+7.4)
- News (28 Nov): Jones is in the starting lineup ahead of Saturday's game against the Pacers.
- News (23 Nov): Jones finished with 16 points (4-12 G, 1-5 3Pt, 7-8 FT), four rebounds, nine assists, two steals and one block in 27 minutes during Monday's 122-108 victory over Cleveland.
- **Research:**
  - Role: unchanged since 29 Nov. He started Sat 28 vs IND for Josh Giddey (right ankle soreness; no timetable reported; *ESPN est.* 1 Dec) and posted a career-high 19 pts with 8 ast in 36 min (45 FP) ([NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/tre-jones-records-19-points-eight-assists-vs-ind)). Splitter said Giddey sat for "precautionary reasons", an accumulation of soreness in the ankle that had surgery in May ([CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/bulls-josh-giddey-ruled-out-saturday/)). The Sun-Times said the length of his absence is uncertain ([Chicago Sun-Times, 28 Nov](https://chicago.suntimes.com/bulls/2026/11/28/tre-jones-josh-giddey-chicago-bulls-indiana-pacers-tiago-splitter-dailyn-swain-buddy-hield-matas-buzelis-jordan-hawkins)).
  - No Giddey update since then. ESPN's feed moved him from out to day-to-day, due back 1 Dec ([Hoops Nightly, 28 Nov](https://hoopsnightly.com/injuries/2860-josh-giddey-day-to-day)). CHI had not filed its report for Tue 1 ([NBA injury report, 30 Nov 12:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_15AM.pdf)).
  - Minutes: about 30–36 as a starter if Giddey sits Tue 1 vs NY, or about 20–25 off the bench if he plays. CHI also plays Thu 3 vs CLE.
  - **Verdict:** nothing new found. The start fills in for Giddey, and no source calls it ongoing. No row.

### Dominick Barlow (PHI, PF/C, free agent)

- Rate **29.4** · role rate 34.5 · season 29.2 (4) · L7 31.0 (3) · L15 29.2 (4) · L30 29.2 (4)
- ESPN: day-to-day, ESPN est. 01 Dec (Back, updated 2026-11-29)
- **Role:** started 1 of his last 2 games after 0 of 2 before; 18.0 min in his starts, against 15.2 for the season
- **Role:** news on 27 Nov: "Barlow is in the starting lineup for Friday's game against Indiana, Austin Krell of Vertical 76 reports."
- **Rest:** back-to-back Tue 01–Wed 02 Dec; news on 28 Nov: "Barlow is out for Saturday's game against the Rockets due to lower-back injury management."
- News (28 Nov): Barlow is out for Saturday's game against the Rockets due to lower-back injury management.
- News (28 Nov): Barlow finished with 12 points (6-7 FG), eight rebounds, one assist, two blocks and two steals in 18 minutes during Friday's 111-87 victory over the Pacers.
- **Research:**
  - Role: unchanged since 29 Nov. He started Fri 27 at IND at power forward for Jaylen Brown (left hamstring; earliest return Tue 1 vs MEM; *ESPN est.* 1 Dec) and posted 12 pts, 8 reb, 2 stl and 2 blk in 18 min ([CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/76ers-dominick-barlow-wont-play-saturday/)). Brown's MRI showed no new damage, and Tue 1 vs MEM is the earliest he could return ([ESPN, 27 Nov](https://www.espn.com/nba/story/_/id/50616033/mri-76ers-star-brown-hamstring-showed-no-new-injury)). Nothing newer on Brown: PHI was off Sun 29 and had not filed its report for Tue 1 ([NBA injury report, 30 Nov 12:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_15AM.pdf)).
  - Rest: he was held out Sat 28 at HOU, the second night of a back-to-back, for "lower-back injury management" ([NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/dominick-barlow-back-out-saturday-vs-rockets)). PHI has said nothing about the Tue 1 vs MEM and Wed 2 vs DEN back-to-back. PHI also plays Fri 4 at ATL.
  - **Expected return:** no timetable reported (day-to-day, injury management). His next game is Tue 1 vs MEM. *ESPN est.* 1 Dec.
  - Minutes: about 14–18 off the bench once Brown is back. He may sit one night of the Tue–Wed back-to-back, as he did on the only other one.
  - **Verdict:** ESPN confirmed. Nothing new since 29 Nov. No row, because PHI has not announced a sit.

### Coby White (CHA, PG/SG, free agent)

- Rate **34.6** · role rate 31.5 · season 25.0 (11) · L7 44.3 (3) · L15 36.5 (6) · L30 25.0 (11) · projected 32.9
- ESPN: active
- **Minutes:** 28.0 min over his last 3 games against 22.4 for the season (+5.6)
- News (28 Nov): White posted 37 points (12-18 FG, 5-9 3Pt, 8-9 FT), three rebounds, four assists, three steals and one block across 31 minutes during Saturday's 118-116 loss to the Nets.
- News (26 Nov): White finished with 11 points (3-13 FG, 0-5 3Pt, 5-5 FT), five rebounds, six assists, one block and one steal in 25 minutes during Wednesday's 107-105 loss to the Bulls.
- **Research:**
  - Minutes: he is not on CHA's report for Mon 30 vs WSH. The report lists only Kon Knueppel and Dennis Schroder (both left hamstring strains) and two-way players as out ([NBA injury report, 30 Nov 12:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_15AM.pdf)). For Knueppel, the Hornets set a re-evaluation for about 6 Dec, the override gives 7 Dec, and *ESPN est.* is 12 Dec. Schroder has no timetable reported (*ESPN est.* 12 Dec).
  - He played 31 min Sat 28 vs BKN, his first game over 30 this season, with 37 pts (72 FP) ([NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/coby-white-scores-season-high-37-points-vs-nets)). Recaps from 29 Nov mention no limit, and Lee said nothing about his workload ([Roundtable via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/hornets-fall-nets-118-116-065513953.html)). No source reports the limit lifted. White said on 20 Nov that he is going "day-by-day" ([Hoops Rumors, 20 Nov](https://www.hoopsrumors.com/2026/11/hornets-notes-white-james-allen-steinbach.html)). His minutes have ramped up steadily: 20, then 25–28, then 31.
  - Expect about 26–31 min. CHA plays Mon 30 vs WSH and Wed 2 at BOS (2 games).
  - **Verdict:** ESPN confirmed: active, with no listing. Nothing new since 29 Nov, and no source gives a minutes figure, so no row.

### Caleb Wilson (CHI, SF, free agent)

- Rate **33.2** · role rate 26.1 · season 34.9 (10) · L7 — · L15 — · L30 31.4 (5) · projected 34.9
- ESPN: out, ESPN est. 13 Dec (Right Hand, updated 2026-11-12)
- **Minutes:** 23.0 min over his last 3 games against 30.7 for the season (−7.7)
- **Gap:** listed out, and no news in 5 days (ESPN est. 13 Dec)
- News (12 Nov): Wilson is undergoing surgery for a fractured right hand and will miss at least four to six weeks, Shams Charania of ESPN reports.
- News (11 Nov): Wilson won't return to Wednesday's game against the Spurs due to a right hand injury. He'll finish with 15 points (5-7 FG, 2-2 3Pt, 3-3 FT), five rebounds and one steal in 15 minutes.
- **Research:**
  - Gap: still out, unchanged since 29 Nov. The Sun-Times says he "isn't close to returning" but has resumed dribbling and light form shooting ([Chicago Sun-Times, 28 Nov](https://chicago.suntimes.com/bulls/2026/11/28/josh-giddey-chicago-bulls-caleb-wilson-norman-powell-nba-cup-schedule)). The Bulls set a re-evaluation for three weeks after his 12 Nov surgery, so about 3 Dec ([Bulls, 12 Nov](https://www.nba.com/bulls/news/caleb-wilson-medical-update)). No newer update was found, and CHI had not filed its report for Tue 1.
  - Minutes: the low last-3 figure comes from his 15-min injury exit on 11 Nov, so it does not matter while he is out.
  - **Expected return:** four to six weeks from 12 Nov, so 10 to 24 Dec ([ESPN, 12 Nov](https://www.espn.com/nba/story/_/id/50464091/sources-bulls-wilson-surgery-hand-4-6-weeks)). The re-evaluation about 3 Dec is a checkpoint, not a return. He will not play Tue 1 vs NY or Thu 3 vs CLE. *ESPN est.* 13 Dec.
  - **Verdict:** ESPN confirmed. 13 Dec falls inside the reported range. No return row: a 4 Dec date would contradict "not close to returning".

Summary:
- No availability changes and no override rows for this batch. Joe stays on the bench (Green started again Sun 29) but plays 26–33 min while Cunningham, Robinson and Duren are out; Cunningham's status for Mon 30 vs DEN, the back-to-back's second night, is still to be decided.
- Jones' start and Barlow's start both depend on one teammate: Giddey and Brown are each day-to-day with *ESPN est.* 1 Dec, and neither team has filed its Tue 1 report. Barlow may also sit one night of PHI's Tue–Wed back-to-back.
- Coby White is off Monday's injury report and played 31 min Sat, but no source says his limit is lifted. Wilson's ~3 Dec re-evaluation is a checkpoint only, and he is out this week (*ESPN est.* 13 Dec).

### Rui Hachimura (LAC, SF/PF, free agent)

- Rate **31.5** · role rate 32.3 · season 27.2 (17) · L7 36.5 (4) · L15 31.0 (8) · L30 30.0 (14) · projected 24.0
- ESPN: active
- **Minutes:** 36.0 min over his last 3 games against 30.3 for the season (+5.7)
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 01–02 Nov back-to-back, playing the games either side
- News (28 Nov): Hachimura had 14 points (5-12 FG, 4-8 3Pt), seven rebounds, four assists and one block across 38 minutes during Friday's 105-104 loss to the Pelicans.
- News (26 Nov): Hachimura posted 14 points (5-13 FG, 1-5 3Pt, 3-5 FT), 12 rebounds and five assists in 37 minutes during Wednesday's 115-97 loss to the Grizzlies.
- **Research:**
  - Minutes: he played 37, 38 and 33 min in his last three starts. Two of them were one-possession games: 105-104 vs NOP on 27 Nov and 105-103 @GS on 29 Nov. In the second he led LAC with 19 pts (8-15 FG, 3-6 3Pt), 7 reb and 2 stl for 40 FP. The starting five (Garland, Jones, Hachimura, Ingram, Lopez) has not changed since Ingram returned on 23 Nov, and Beal (right knee injury management) has been out the whole stretch ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910059); [ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909335); [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/rui-hachimura-has-19-points-three-threes-in-loss)). No coach comment on his minutes was found. Expect about 30–38 min as a starter. L7 36.5 (4) sits 9.3 over his season 27.2 (17), driven by the extra minutes and efficient shooting.
  - Rest: LAC plays Tue 1 @PHX and Wed 2 vs MIN. No sit has been announced, and the teams have not yet filed for Tue 1 ([NBA injury report, 30 Nov 12:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_00AM.pdf)). The night he missed in his only earlier back-to-back, 2 Nov, was for left quad soreness, not rest ([NBA injury report, 2 Nov 8:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-02_08_00PM.pdf)). He was not on the 29 Nov report ([NBA injury report, 29 Nov 8:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_08_30PM.pdf)).
  - **Verdict:** nothing new found. He is a healthy starter with no rest pattern. The rest is unchanged since 29 Nov.

### Charles Bassey (GS, C, free agent)

- Rate **28.5** · role rate 32.4 · season 24.0 (18) · L7 32.5 (4) · L15 29.7 (7) · L30 26.9 (15) · projected 14.5
- ESPN: active
- **Minutes:** 22.7 min over his last 3 games against 16.8 for the season (+5.9)
- News (28 Nov): Bassey registered 12 points (6-9 FG), five rebounds and two assists across 23 minutes during Friday's 116-94 loss to Portland.
- News (27 Nov): Bassey chipped in 10 points (4-9 FG, 0-1 3Pt, 2-2 FT), seven rebounds, one assist and two blocks in 22 minutes during Wednesday's 129-110 win over the Kings.
- **Research:**
  - Minutes and role: he started again on Sun 29 vs LAC (Melton, Podziemski, Lendeborg, Green, Bassey) and played 23 min: 17 pts (8-12 FG), 12 reb, 1 stl, 1 blk, 40 FP. Horford came off the bench for 16 min ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910059); [Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/warriors-walk-off-clippers-behind-051315897.html)). His last five starts ran 25, 26, 22, 23 and 23 min. The rise comes from the starting role Kerr gave him ("hopefully for the season") ([Yahoo, 24 Nov](https://sports.yahoo.com/nba/articles/steve-kerr-addresses-warriors-look-221429191.html)), not from blowouts. Porzingis is still out, listed "Not With Team" ([NBA injury report, 29 Nov 8:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_08_30PM.pdf); no timetable reported; *ESPN est.* 2 Jan). L7 32.5 (4) is 8.5 over his season 24.0 (18) because of the starts.
  - **Verdict:** ESPN confirmed (active). He is still starting at about 23 min. The role row (24 min, until 8 Dec) holds, with a refreshed note.
  - Override proposed: role 24

### Zach Edey (MEM, C, free agent)

- Rate **24.9** · role rate 17.9 · season 24.2 (16) · L7 22.0 (3) · L15 26.5 (6) · L30 23.3 (12) · projected 33.2
- ESPN: out, ESPN est. 01 Dec (Left Ankle Soreness, updated 2026-11-29)
- **Minutes:** 14.7 min over his last 3 games against 19.8 for the season (−5.1)
- News (29 Nov): Edey (ankle) has been ruled out for Sunday's game against the Lakers.
- News (28 Nov): Edey is doubtful for Sunday's game against the Lakers due to left ankle soreness.
- **Research:**
  - Injury: he was out on Sun 29 vs LAL with left ankle soreness ([NBA injury report, 29 Nov 8:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_08_30PM.pdf)), and Lawson Lovering (10-day hardship deal) started in his place ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910051)). Memphis will "continue to monitor" the ankle, and he is "not expected to play both legs" of the Tue 1 @PHI / Wed 2 @DET back-to-back ([Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/grizzlies-reveal-zach-edey-isaiah-201410881.html)). No source names the night he will sit. Memphis has not yet filed its report for Tue 1.
  - Minutes: the drop is the injury exit (9 min on 25 Nov) and the foul-out (12 min on 27 Nov), not a new limit. His standing cap of 25 min or fewer is unchanged ([Hoops Rumors, 24 Nov](https://www.hoopsrumors.com/2026/11/grizzlies-notes-boozer-edey-lineups-jerome.html)).
  - **Expected return:** no timetable reported. His first chance is Tue 1 Dec @PHI, and he will play at most one of 1–2 Dec. *ESPN est.* 1 Dec.
  - **Verdict:** ESPN confirmed: out, next chance 1 Dec. Plan for one game of the back-to-back at 25 min or fewer. No sit row, because the night is not named.

### Rudy Gobert (MIN, C, free agent)

- Rate **30.2** · season 27.4 (20) · L7 32.0 (4) · L15 27.7 (9) · L30 29.7 (15) · projected 34.3
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 30–31 Oct back-to-back, playing the games either side
- News (29 Nov): Gobert (foot) is available for Sunday's game against the Kings.
- News (28 Nov): Gobert (foot) is questionable for Sunday's game against the Kings.
- **Research:**
  - Foot: he was upgraded to available for Sun 29 @SAC despite right foot inflammation and soreness ([NBA injury report, 29 Nov 8:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_08_30PM.pdf)). He started and played 26 min: 15 pts (6-9 FG, 3-8 FT), 11 reb, 2 blk, 40 FP. The low minutes came from 5 fouls and a 116-98 blowout in which MIN led by 24 ([ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910060); [Field Level Media, 30 Nov](https://fieldlevelmedia.com/nba/ayo-dosunmu-erupts-for-34-points-as-timberwolves-roll-over-kings/)). No further foot news was found.
  - Rest: MIN plays Tue 1 @POR and Wed 2 @LAC, and no sit has been announced. MIN has not yet filed its report for Tue 1 ([NBA injury report, 30 Nov 12:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_00AM.pdf)). He played both nights of 25–26 Oct and 16–17 Nov. His 31 Oct absence was low back spasms, not rest ([NBA injury report, 31 Oct 6:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-10-31_06_00PM.pdf)). The foot adds some risk, but nothing has been reported.
  - **Verdict:** ESPN confirmed (active). He played through the foot and has no rest pattern, so I added no sit row.

### Jaren Jackson Jr. (UTAH, PF/C, free agent)

- Rate **33.5** · season 27.0 (4) → 32.3 (3) · L7 — · L15 — · L30 — · projected 38.1
- ESPN: out, ESPN est. 14 Dec (Right Knee, updated 2026-10-27)
- **Gap:** listed out, and no news in 5 days (ESPN est. 14 Dec)
- News (27 Oct): Jackson has been diagnosed with a torn MCL in his right knee and will be sidelined for 6-to-8 weeks, per Shams Charania of ESPN.
- News (26 Oct): Jackson has been ruled out for the rest of Monday's game against the Grizzlies due to a right knee injury.
- **Research:**
  - Gap: he is with UTAH (traded from Memphis in February 2026) and was still listed out with a right MCL tear for Sun 29 vs PHX ([NBA injury report, 29 Nov 8:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_08_30PM.pdf)). On 29 Nov the Jazz said he is "rehabbing" ([Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/utah-jazz-add-1-absence-212347367.html)). No report of progress or on-court work was found.
  - Timeline: on 27 Oct the Jazz said he would "be re-evaluated in six weeks", about 8 Dec, and no surgery is needed ([KSL Sports, 27 Oct](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523)). ESPN reported 6 to 8 weeks, which is about 8 to 22 Dec ([ESPN, 27 Oct](https://www.espn.com/nba/story/_/id/50300264/jazz-jaren-jackson-jr-knee-6-8-weeks-sources-say)).
  - **Expected return:** re-evaluation about 8 Dec, with a return in 6 to 8 weeks (8–22 Dec). He will not play this week. *ESPN est.* 14 Dec.
  - **Verdict:** ESPN corrected: the team's six-week re-evaluation puts the floor at 9 Dec. That is a floor, not a clearance, and 22 Dec is the outer end.
  - Override proposed: return 2026-12-09

### Jerami Grant (MEM, PF, free agent)

- Rate **22.5** · season 20.3 (15) → 21.6 (14) · L7 — · L15 14.3 (3) → 20.5 (2) · L30 21.4 (10) → 23.6 (9) · projected 27.0
- ESPN: out, ESPN est. 12 Dec (Left Calf, updated 2026-11-23)
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (22 Nov): Grant was diagnosed with a grade 1 left calf strain and will be re-evaluated in two weeks.
- News (22 Nov): Grant (calf) has been ruled out for Monday's game against the Hornets.
- **Research:**
  - Gap: still out, unchanged since 29 Nov. The team release says "grade 1 left calf strain ... will be reevaluated in two weeks" ([Grizzlies medical update, 23 Nov](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49)). He was Out for Sun 29 vs LAL ([NBA injury report, 29 Nov 5:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_05_30PM.pdf)), and is "set for re-evaluation next week" ([Heavy, 29 Nov](https://heavy.com/sports/nba/memphis-grizzlies/injury-report-vs-lakers-november-29/)). MEM's report for Tue 1 @PHI was not yet submitted at 30 Nov 12:30 AM ET.
  - **Expected return:** re-evaluation about 7 Dec, so 8 Dec at the earliest (a floor, not a clearance). He is out all of this week. *ESPN est.* 12 Dec.
  - **Verdict:** ESPN corrected. The two-week re-evaluation (day after: 8 Dec) comes before ESPN's 12 Dec. The existing row stands.
  - Override proposed: return 2026-12-08

### Scotty Pippen Jr. (MEM, PG/SG, free agent)

- Rate **18.5** · season 14.2 (5) · L7 — · L15 — · L30 — · projected 30.6
- ESPN: out, ESPN est. 12 Dec (Back Soreness, updated 2026-11-24)
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (24 Nov): Pippen (back) is out for Wednesday's game against the Clippers.
- News (16 Nov): Pippen (back) is progressing in his recovery but is still considered week-to-week.
- **Research:**
  - Gap: still out with a lumbar disc herniation, and still "week-to-week" ([Heavy, 29 Nov](https://heavy.com/sports/nba/memphis-grizzlies/injury-report-vs-lakers-november-29/)). He was Out for Sun 29 vs LAL ([NBA injury report, 29 Nov 5:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_05_30PM.pdf)). He has not played since 29 Oct, and no rehab or practice news was found. The 24 Nov note that he could miss time into mid-December is the basis for ESPN's estimate, and nothing contradicts it.
  - **Expected return:** no timetable reported (week-to-week). *ESPN est.* 12 Dec. The week-to-week floor (7 days after the 29 Nov out listing) would be 6 Dec, earlier than ESPN's date. The 26 Nov run dropped this kind of floor for that reason, so no row.
  - **Verdict:** ESPN confirmed. He is out all of this week, and no source gives a date earlier than ESPN's.

### Kon Knueppel (CHA, SG/SF, free agent)

- Rate **4.0** (small sample) · season -2.0 (1) · L7 — · L15 — · L30 -2.0 (1) · projected 35.2
- ESPN: out, ESPN est. 12 Dec (Left Hamstring Strain, updated 2026-11-08)
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (08 Nov): Knueppel (hamstring) was diagnosed with a left hamstring strain Sunday and will be re-evaluated in four weeks.
- News (05 Nov): Knueppel (hamstring) is out for Friday's game against the Celtics.
- **Research:**
  - Gap: still out, unchanged since 29 Nov. The Hornets said on 8 Nov he "will be reevaluated in four weeks" ([Yardbarker, 8 Nov](https://www.yardbarker.com/nba/articles/hornets_announce_hamstring_injuries_for_kon_knueppel_dennis_schroder/s1_13132_44534366)), so about 6 Dec. He is Out (left hamstring strain) for Mon 30 vs WAS ([NBA injury report, 30 Nov 12:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)). No update since 9 Nov was found. The G League practice items are from 29–30 Oct, before the setback.
  - **Expected return:** re-evaluation about 6 Dec, so 7 Dec at the earliest (a floor, not a clearance, since this is a re-aggravation). CHA's first game after that is Mon 7 Dec @TOR. *ESPN est.* 12 Dec.
  - **Verdict:** ESPN corrected. The four-week re-evaluation (day after: 7 Dec) comes before ESPN's 12 Dec. The existing row stands.
  - Override proposed: return 2026-12-07

## Opponents: this week and next

### Giannis Antetokounmpo (MIA, PF/C, Dr White Slong)

- Rate **61.8** · season 60.8 (18) → 63.1 (17) · L7 58.3 (3) · L15 66.5 (6) · L30 63.2 (13) · projected 57.6
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 29 Nov: "Antetokounmpo is questionable to play in Sunday's game against the Cavaliers due to a left Achilles issue, Tim Reynolds of Associated Press reports."
- News (29 Nov): Antetokounmpo (Achilles) racked up 36 points (13-23 FG, 10-11 FT), nine rebounds, four assists, two steals and one block across 32 minutes during Sunday's 124-119 win over Cleveland.
- News (29 Nov): Antetokounmpo (Achilles) entered Sunday's game against the Cavaliers with 8:47 remaining in the first quarter, Zachary Weinberger of ClutchPoints.com reports.
- **Research:**
  - Injury: the official report listed him Available (right groin tendinitis) for Sun 29 @CLE ([NBA injury report, 29 Nov 5:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_05_30PM.pdf)). The Heat pulled him from the starting five before tip with "left Achilles discomfort" and listed him questionable. He came off the bench at 8:47 of the 1st and scored 36 points in 32 minutes (63 FP). After the game Giannis said "There's no issue — I just needed more time to warm up," and that he hadn't slept enough. Spoelstra said Giannis "promised me" he was fine ([ClutchPoints, 29 Nov](https://clutchpoints.com/nba/miami-heat/heat-news-what-giannis-antetokounmpo-told-erik-spoelstra-off-the-bench-vs-cavs)). No imaging or further update was reported.
  - This week: MIA's next game is Tue 1 Dec vs ATL. Its report was not yet submitted as of 30 Nov 12:30 AM ET ([NBA injury report, 30 Nov 12:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)). Nothing points to a missed game, but check his Tue 1 report status.
  - **Verdict:** ESPN confirmed (active). It was a pregame warm-up scare, and he played 32 minutes.

### Paolo Banchero (ORL, SF/PF, Dr White Slong)

- Rate **56.8** (small sample) · season 47.0 (2) → 65.0 (1) · L7 — · L15 — · L30 — · projected 39.0
- ESPN: out, ESPN est. 06 Dec (Right Ankle Sprain, updated 2026-11-29)
- **Injury:** ESPN est. 06 Dec (Out, Right Ankle Sprain, updated 29 Nov), but the news said on 29 Nov: "He was initially expected to miss between four and six weeks, and, barring any setbacks, it appears likely he'll return within that window."
- News (29 Nov): Banchero (ankle) has been participating in on-court work and remains "right on schedule," Jason Beede of the Orlando Sentinel reports.
- News (29 Nov): Banchero (ankle) has been ruled out for Sunday's game against Detroit.
- **Research:**
  - Injury: he was Out for Sun 29 @DET, his 17th straight miss ([NBA injury report, 29 Nov 5:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_05_30PM.pdf)). On 28 Nov he told Beede he is "right on schedule": "I'm on the court, moving, shooting." The next step is "getting my explosiveness back," to sprint and cut. The Magic have never set a timeline ([Orlando Sentinel via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/magic-star-paolo-banchero-schedule-182500068.html)). The original 4–6 weeks from 24 Oct (Shams Charania, 24 Oct, in [ESPN player news](https://www.espn.com/nba/player/_/id/4432573/paolo-banchero)) runs out about 4 Dec. No practice or contact work has been reported yet.
  - **Expected return:** no timetable reported. The 1 Dec floor has not passed, so Wed 2 Dec @DAL stays his first possible game. That date looks doubtful, since he is not yet sprinting. Sun 6 @CLE fits the end of the 4–6-week window. *ESPN est.* 6 Dec. If ORL lists him Out for Wed 2 with still no timetable, the rule moves the floor to 9 Dec, which would take Sun 6 off Dr White Slong's projection.
  - **Verdict:** ESPN corrected (unchanged since 26 Nov). The existing floor row stands, and the news is positive but gives no date.

Summary:
1. Giannis (Dr White Slong) is not injured in any way that costs games. A left Achilles warm-up scare moved him to the bench Sun 29, he played 32 minutes for 63 FP, and he called it "no issue". MIA plays next Tue 1 vs ATL, so check that report.
2. Banchero: "right on schedule" (on court, shooting, not yet sprinting), with no date. The 1 Dec floor row stays, so Wed 2 @DAL looks doubtful and Sun 6 @CLE is plausible (*ESPN est.* 6 Dec). An Out listing for Wed 2 would move the floor to 9 Dec.
3. Grant (row 8 Dec), Knueppel (row 7 Dec) and Pippen (no timetable, *ESPN est.* 12 Dec, no row) are all out for the whole 30 Nov–6 Dec week. Nothing has changed since 29 Nov.
  - Override proposed: return 2026-12-01

### Evan Mobley (CLE, PF/C, Matt Wright's Foxies)

- Rate **39.4** · season 39.9 (12) · L7 — · L15 — · L30 37.3 (7) · projected 43.3
- ESPN: out, ESPN est. 01 Dec (Left Toe Sprain, updated 2026-11-16)
- **Injury:** ESPN est. 01 Dec (Out, Left Toe Sprain, updated 16 Nov), but the news said on 16 Nov: "Mobley will receive treatment and participate in rehab after the team confirmed a diagnosis of a left great toe sprain, and he'll be re-evaluated in the next 7-to-10 days."
- **Gap:** listed out, and no news in 5 days (ESPN est. 01 Dec)
- News (16 Nov): Mobley will receive treatment and participate in rehab after the team confirmed a diagnosis of a left great toe sprain, and he'll be re-evaluated in the next 7-to-10 days.
- News (15 Nov): Mobley (toe) has been ruled out for Monday's game against the Bulls.
- **Research:**
  - He was Out Sun 29 vs MIA (left great toe sprain), his eighth straight miss ([NBA injury report, 29 Nov 11:45 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_45PM.pdf)). On 29 Nov Atkinson said he is progressing "rapidly" and had a "good on-court workout" on 28 Nov, but there is "still no contact." He gave no return date ([Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/cavs-injury-evan-mobley-210049149.html)). CLE's report for Tue 1 vs IND is not yet submitted.
  - With no contact work as of 28 Nov, Tue 1 vs IND looks too soon. Thu 3 @CHI is possible, and Sun 6 vs ORL is the floor.
  - **Expected return:** no timetable reported. The floor rule (7 days after the latest out listing, Sun 29) gives Sun 6 Dec vs ORL, and he could be back sooner. *ESPN est.* 1 Dec.
  - **Verdict:** ESPN corrected. 1 Dec is too early while he is still not in contact work. The 6 Dec row holds, with its source moved to the 29 Nov report.

**Summary:**
1. Morant played Sun 29 (started, 28 min, 45 FP) with no announced limit. Lillard (calf) and Avdija (quad contusion) are hurt, so his usage stays high.
2. Embiid: no announced sit for Tue 1 vs MEM or Wed 2 vs DEN, but he has sat one night of all 4 back-to-backs (3 of them the second night). Kuminga played 32 min Sun 29 with no rest signal.
3. Barrett (floor 4 Dec, no game until Mon 7) and Mobley (floor 6 Dec, Atkinson 29 Nov: "still no contact") keep their rows. Neither is likely to play before the weekend.
  - Override proposed: return 2026-12-06

### Ja Morant (POR, PG, Dr White Slong)

- Rate **43.2** · season 36.0 (5) · L7 45.0 (1) · L15 45.0 (1) · L30 45.0 (1) · projected 37.5
- ESPN: active
- **Role:** news on 29 Nov: "Morant will start Sunday's game against the Pelicans."
- **Minutes:** news on 29 Nov: "However, it wouldn't be shocking to see the 27-year-old point guard operate under a minutes restriction in his return to action."
- News (29 Nov): Morant recorded 24 points (9-17 FG, 2-6 3Pt, 4-4 FT), 10 assists, three rebounds, one steal and a block in 28 minutes during Sunday's 112-109 win over the Pelicans.
- News (29 Nov): Morant will start Sunday's game against the Pelicans.
- **Research:**
  - He played Sun 29 vs NO. He was questionable, then listed Available ([NBA injury report, 29 Nov 11:45 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_45PM.pdf)). He started and had 24 pts and 10 ast in 28 min (45 FP) after missing 15 games with a left hamstring strain ([NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/ja-morant-scores-24-points-in-return-vs-pelicans)). Portland never announced a minutes limit. Rotoworld's restriction talk before the game was speculation. 28 min is close to his pre-injury 25.8 min/g.
  - Role: he is back as the starting PG, and that is ongoing. Lillard (calf tightness) missed his second straight game ([Yahoo/AP, 29 Nov](https://sports.yahoo.com/nba/articles/morant-returns-24-points-portlands-020536575.html)). Avdija left with a right quad contusion and will be re-evaluated ([ESPN, 29 Nov](https://www.espn.com/nba/story/_/id/50640065/avdija-departs-blazers-game-pelicans-injury)). If either keeps missing games, Morant's usage stays high. POR plays Tue 1 vs MIN, Thu 3 and Sat 5, with no back-to-back.
  - **Verdict:** ESPN confirmed (active). He played without a stated limit, and his rate of 43.2 needs no row.

### Joel Embiid (PHI, C, Dr White Slong)

- Rate **44.0** · season 39.5 (15) · L7 41.0 (1) · L15 54.0 (4) · L30 37.7 (11) · projected 45.4
- ESPN: day-to-day, ESPN est. 01 Dec (Right Foot Plantar Fasciitis, updated 2026-11-29)
- **Rest:** back-to-back Tue 01–Wed 02 Dec; news on 28 Nov: "Embiid missed two games due to an illness before returning to the floor Friday to face the Pacers, but he is now in line for yet another absence to close out this back-to-back set."; sat the second night of the 24–25 Oct back-to-back, playing the games either side; sat the second night of the 30–31 Oct back-to-back, playing the games either side; sat the first night of the 15–16 Nov back-to-back, playing the games either side
- News (28 Nov): Embiid (foot) chipped in 14 points (5-14 FG, 1-3 3Pt, 3-4 FT), 11 rebounds, three assists and three steals in 28 minutes during Friday's 111-87 victory over the Pacers.
- News (28 Nov): Embiid has been ruled out for Saturday's game against the Rockets due to right foot plantar fasciitis management, Kris Rhim of ESPN.com reports.
- **Research:**
  - Unchanged since 29 Nov. He sat Sat 28 @HOU for plantar fascia management on the second night of that back-to-back. He has now sat one night of all 4 PHI back-to-backs: 3 second nights and 1 first night ([PhillyVoice, 28 Nov](https://phillyvoice.com/sixers-vs-rockets-injury-report-lebron-james-status-joel-embiid-jaylen-brown-hamstring-nba-76ers-news-analysis)). New on 29 Nov: Embiid said of playing back-to-backs, "It's gonna happen at some point… I'm feeling really good" (USA Today via [Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/going-happen-joel-embiid-says-124500658.html)). Nurse says it depends on the medical staff's approval. PHI's report for Tue 1 vs MEM is not yet submitted ([NBA injury report, 30 Nov 12:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)).
  - Rest: nobody has announced a sit for Tue 1 vs MEM or Wed 2 vs DEN. Expect him to miss one of the two, more likely Wed 2 (the second night, 3 of 4 times), but that is unconfirmed. PHI's third game this week is Fri 4.
  - **Expected return:** day-to-day (plantar fascia management), no timetable reported. He is expected to play Tue 1 vs MEM. *ESPN est.* 1 Dec.
  - **Verdict:** ESPN confirmed. With no team statement, there is no sit row.

### Amen Thompson (HOU, SG/SF, Matt Wright's Foxies)

- Rate **41.2** · season 37.7 (19) · L7 43.7 (3) · L15 42.8 (6) · L30 36.4 (14) · projected 40.0
- ESPN: active
- **Rest:** back-to-back Mon 30–Tue 01 Dec; sat the second night of the 15–16 Nov back-to-back, playing the games either side
- News (28 Nov): Thompson finished with 20 points (8-11 FG, 0-1 3Pt, 4-5 FT), five rebounds, five assists and one steal across 26 minutes in Saturday's 131-93 victory over Philadelphia.
- News (26 Nov): Thompson posted 18 points (7-14 FG, 4-9 FT), 10 rebounds, four assists and two blocks across 36 minutes during Wednesday's 116-104 win over Phoenix.
- **Research:**
  - Rest: he is not on HOU's official report for Mon 30 vs LAL. Only Adams (right knee), Copeland and Phillips are listed ([NBA injury report, 30 Nov 12:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)). HOU's Tue 1 vs TOR report is not yet submitted. The Rockets' rest note for the back-to-back names VanVleet, "expected to miss" Tue vs TOR, not Thompson. That could add to Thompson's ball-handling on Tue ([Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/november-30th-injury-report-houston-000031416.html)).
  - Unchanged since 29 Nov: his only second-night absence (16 Nov) was for left knee soreness, not rest ([ClutchPoints, 16 Nov](https://clutchpoints.com/nba/houston-rockets/rockets-news-amen-thompson-out-heat-game-concerning-injury-update)). He has no rest pattern, and no sit has been announced.
  - **Verdict:** ESPN confirmed. He is healthy, and no rest has been reported for 30 Nov–1 Dec.

### Pascal Siakam (IND, PF, Matt Wright's Foxies)

- Rate **32.2** · season 36.5 (19) · L7 26.5 (4) · L15 32.7 (7) · L30 35.2 (14) · projected 41.1
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 01–02 Nov back-to-back, playing the games either side
- News (28 Nov): Siakam contributed 11 points (3-14 FG, 0-4 3Pt, 5-6 FT), two rebounds, two assists and one steal over 25 minutes during Friday's 111-87 loss to Philadelphia.
- News (23 Nov): Siakam (hip) will play in Monday's game against the Thunder, Justin Martinez of The Oklahoman reports.
- **Research:**
  - Unchanged since 29 Nov. IND played no game Sun 29 or Mon 30. The back-to-back is Tue 1 @CLE and Wed 2 @ATL (the ATL game was moved up from 3 Dec) ([Roundtable via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/pacers-rick-carlisle-gives-vague-011143066.html)). IND's Tue 1 report is not yet submitted ([NBA injury report, 30 Nov 12:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)). No sit has been announced.
  - His only second-night absence was 2 Nov. He played both nights of 22–23 Nov through hip soreness and both nights of 27–28 Nov. His L7 of 26.5 (4) is 10.0 under his season 36.5, from poor shooting (3-14, then 6-14), not minutes.
  - **Verdict:** nothing new found. Active, and no rest has been reported for 1–2 Dec.

### Andrew Nembhard (IND, PG/SG, Matt Wright's Foxies)

- Rate **27.2** · season 30.7 (16) · L7 24.2 (4) · L15 25.2 (5) · L30 29.8 (12) · projected 28.2
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 25–26 Oct back-to-back, playing the games either side; sat the second night of the 01–02 Nov back-to-back, playing the games either side
- News (27 Nov): Nembhard put up 14 points (5-10 FG, 2-6 3Pt, 2-2 FT), four rebounds, three assists and a steal in 25 minutes during Friday's 111-87 loss to the 76ers.
- News (23 Nov): Nembhard produced 16 points (5-13 FG, 2-3 3Pt, 4-7 FT), two rebounds and eight assists in 32 minutes during Sunday's 113-106 loss to the Knicks.
- **Research:**
  - Unchanged since 29 Nov. No sit has been announced for Tue 1 @CLE or Wed 2 @ATL, and IND's report is not yet submitted ([NBA injury report, 30 Nov 12:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)). Both of his earlier second-night absences (26 Oct, 2 Nov) were filed as injuries, not rest. He played both nights of 27–28 Nov (26 and 38 min) ([ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910048)).
  - He still runs the point while Haliburton is out. Haliburton has a left hamstring strain, with no timetable reported (*ESPN est.* 13 Dec). Carlisle said "we're not there yet" ([Roundtable via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/pacers-rick-carlisle-gives-vague-011143066.html)).
  - **Verdict:** nothing new found. No rest has been reported, and his role holds until Haliburton returns.

### Jonathan Kuminga (MIN, SF/PF, Dr White Slong)

- Rate **25.3** · season 27.9 (20) · L7 24.5 (4) · L15 25.2 (8) · L30 25.5 (15) · projected 26.3
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 16–17 Nov back-to-back, playing the games either side
- News (28 Nov): Kuminga racked up 19 points (8-14 FG, 1-4 3Pt, 2-4 FT), six rebounds, one assist and one steal over 40 minutes during Friday's 114-109 loss to the Grizzlies.
- News (26 Nov): Kuminga amassed seven points (3-8 FG, 0-3 3Pt, 1-2 FT), five rebounds, one assist, one block and one steal over 32 minutes during Wednesday's 113-106 win over the Thunder.
- **Research:**
  - He played Sun 29 @SAC (MIN won 116-98) for 32 min and 30 FP, and he was not on MIN's report ([NBA injury report, 29 Nov 11:45 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_45PM.pdf); [VAVEL, 29 Nov](https://www.vavel.com/en-us/nba/2026/11/29/1281389-timberwolves-vs-kings-live-score-updates-stats-and-play-by-play-in-nba-regular-season.html)). Edwards, Ball, DiVincenzo and Clark remain out, so his 32–40 min load holds.
  - Rest: nothing has been said about Tue 1 @POR or Wed 2 @LAC. His only back-to-back miss (17 Nov) was a shoulder contusion, not rest. MIN's report for 1 Dec is not yet submitted.
  - **Verdict:** nothing new found. His rest risk for 1–2 Dec is low.

### RJ Barrett (TOR, SG/SF, Dr White Slong)

- Rate **33.6** · season 36.4 (14) · L7 — · L15 31.5 (2) · L30 34.7 (10) · projected 32.6
- ESPN: out, ESPN est. 13 Dec (Right Hamstring Strain, updated 2026-11-19)
- **Gap:** listed out, and no news in 5 days (ESPN est. 13 Dec)
- News (19 Nov): Barrett has been diagnosed with a right hamstring strain and will be re-evaluated in two weeks, Brett Siegel of ClutchPoints.com reports.
- News (18 Nov): Barrett (hamstring) is out for Wednesday's game against the Wizards, Michael Grange of Sportsnet.ca reports.
- **Research:**
  - Unchanged since 29 Nov. He was Out Sun 29 vs DEN, his fifth straight miss ([NBA injury report, 29 Nov 11:45 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_45PM.pdf)). Nothing new has been reported since the 19 Nov diagnosis (mild right hamstring strain, update in two weeks, about Thu 3 Dec: [Yahoo Sports, 19 Nov](https://sports.yahoo.com/nba/article/raptors-rj-barrett-out-with-strained-right-hamstring-collin-murray-boyles-placed-in-concussion-protocol-213115733.html)) and the individual shooting work on 26 Nov ([CP via TSN, 26 Nov](https://www.tsn.ca/nba/article/raptors-thankful-for-rare-three-day-break-and-a-chance-to-reset-after-slow-start/)).
  - TOR plays Tue 1 @HOU and Wed 2 @SA, both before the re-evaluation, and then not again until Mon 7 Dec vs CHA. He plays no game this week.
  - **Expected return:** re-evaluation about 3 Dec, so Mon 7 Dec vs CHA at the earliest. That is a floor, not a confirmed return. *ESPN est.* 13 Dec.
  - **Verdict:** ESPN corrected, slightly. The 4 Dec row (floor) still holds.
  - Override proposed: return 2026-12-04

## Other rosters: injury flags only

### Anthony Davis (WSH, PF/C, Melbourne poopoo)

- Rate **53.2** · season 50.4 (17) → 52.6 (16) · L7 55.5 (2) · L15 50.7 (6) · L30 54.8 (12) · projected 49.6
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 28 Nov: "Davis (illness) has been ruled out for Saturday's game against Orlando."
- News (29 Nov): Davis (illness) is not listed on the injury report for Monday's game against the Hornets.
- News (28 Nov): Davis (illness) has been ruled out for Saturday's game against Orlando.
- **Research:**
  - He is on WSH ("Wizards' Anthony Davis") and missed Sat 28 vs ORL with an illness. He is not listed for Mon 30 @CHA ([CBS Sports, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/wizards-anthony-davis-off-injury-report/)). The official report agrees: WSH lists only Beekman, Champagnie, Okpara, Vukcevic and Watkins ([NBA injury report, 30 Nov 12:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)). FanDuel's "out 30 Nov" page conflicts with both and looks stale.
  - **Expected return:** Mon 30 Nov @CHA (off the report); *ESPN est.* none (listed active).
  - **Verdict:** ESPN confirmed. He is back from a one-game illness. His L7 of 55.5 (2) is a small sample.

### Stephen Curry (GS, PG, Lauri Birds)

- Rate **49.9** · season 44.4 (10) → 49.2 (9) · L7 — · L15 — · L30 43.8 (6) → 52.4 (5) · projected 43.0
- ESPN: out, ESPN est. 07 Dec (Right Abdomen, updated 2026-11-30)
- **Injury:** ESPN est. 07 Dec (Out, Right Abdomen, updated 30 Nov), but the news said on 29 Nov: "Curry hasn't suffered any setbacks in his recovery from an oblique abdominal tear sustained Nov. 11 and is expected to ramp up his activity in the coming days."
- News (29 Nov): Curry (abdomen) told reporters he expects to return to play next week, Brett Siegel of ClutchPoints.com reports.
- News (27 Nov): Curry (abdomen/oblique) has been ruled out for each of the Warriors' next three games, Anthony Slater of ESPN.com reports
- **Research:**
  - The 27 Nov re-evaluation found "good progress" with individual on-court work. He is out through at least Tue 1 Dec vs UTA and will be re-evaluated again Wed 2 Dec ([NBC Sports Bay Area, 27 Nov](https://www.nbcsportsbayarea.com/nba/golden-state-warriors/steph-curry-injury-update-steve-kerr-3/1983466/); [Bleacher Report, 29 Nov](https://bleacherreport.com/articles/25532560-stephen-curry-injury-update-latest-warriors-stars-return-timeline-star-makes-good-progress)).
  - On Sun 29, Curry named Mon 7 Dec @NO as his target, with Thu 10 Dec vs DEN as the fallback. He is "pretty much full go" except physical contact on defense, and he wants to feel "bulletproof" first ([HEAVY via Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/stephen-curry-reveals-2-potential-043707495.html); [ESPN, 29 Nov](https://www.espn.com/nba/story/_/id/50640635/warriors-stephen-curry-targeting-december-7-return-oblique-injury-vs-pelicans)). GS has five off days after Tue 1, so he plays no more games this week (30 Nov–6 Dec).
  - **Expected return:** targeting 7 Dec @NO (fallback 10 Dec vs DEN), re-evaluated 2 Dec; *ESPN est.* 7 Dec.
  - **Verdict:** ESPN confirmed. ESPN's 7 Dec matches his own target, so no row is needed.

Summary:
- Davis (WSH) is off the injury report and plays Mon 30 @CHA after a one-game illness. Curry is out all of this week, targeting 7 Dec @NO (fallback 10 Dec), with a re-evaluation Wed 2 Dec. That matches ESPN's estimate.
- No rest has been announced for Thompson (HOU 30 Nov–1 Dec) or for Siakam or Nembhard (IND 1–2 Dec). None of the three has a pattern of resting on back-to-backs; each earlier second-night absence was an injury.
- HOU expects VanVleet to sit Tue 1 vs TOR, which could add to Thompson's usage that night. No override rows.

### Tyler Herro (MIL, PG/SG, Snow Time Lakers)

- Rate **43.6** · season 37.9 (19) → 39.8 (18) · L7 46.3 (3) · L15 40.7 (7) → 47.0 (6) · L30 36.9 (14) → 39.5 (13) · projected 38.8
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 28 Nov: "Herro (foot) has been ruled out for Saturday's game against the Thunder."
- News (29 Nov): Herro (foot) is not listed on the injury report ahead of Monday's game against the Spurs.
- News (28 Nov): Herro (foot) has been ruled out for Saturday's game against the Thunder.
- **Research:**
  - Injury: he sat Sat 28 vs OKC, the second night of a back-to-back, with right foot soreness/inflammation ([RotoWire, 28 Nov](https://www.rotowire.com/basketball/headlines/tyler-herro-injury-wont-play-against-okc-541353)). He is off the report for Mon 30 vs SA and "will return to action Monday" ([CBS/RotoWire, 29 Nov 5:46 PM ET](https://www.cbssports.com/fantasy/basketball/news/bucks-tyler-herro-available-for-monday/)). The official report for SAS@MIL lists only Myles Turner for Milwaukee ([NBA injury report, 30 Nov 12:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)).
  - **Expected return:** cleared for Mon 30 Nov vs SA. *ESPN est.* none (listed active).
  - **Verdict:** ESPN confirmed. The foot issue cost him one game; he is active for Monday.

### Jaylen Brown (PHI, SG/SF, Snow Time Lakers)

- Rate **42.8** · season 38.5 (16) → 40.7 (15) · L7 22.5 (2) → 40.0 (1) · L15 36.5 (4) → 47.0 (3) · L30 38.8 (11) → 42.2 (10) · projected 38.6
- ESPN: day-to-day, ESPN est. 01 Dec (Left Hamstring, updated 2026-11-29)
- **Injury:** ESPN est. 01 Dec (Day-To-Day, Left Hamstring, updated 29 Nov), but the news said on 27 Nov: "Brown (hamstring) underwent an MRI that showed no signs of a new injury or re-aggravation, but he didn't travel with the 76ers on their current road trip and will therefore miss the next two games, Kris Rhim of ESPN reports."
- News (27 Nov): Brown (hamstring) underwent an MRI that showed no signs of a new injury or re-aggravation, but he didn't travel with the 76ers on their current road trip and will therefore miss the next two games, Kris Rhim of ESPN reports.
- News (26 Nov): Brown (hamstring) is out for Friday's game against the Pacers.
- **Research:**
  - Unchanged since 29 Nov. The MRI showed no new injury. He did not travel and missed Fri 27 @IND and Sat 28 @HOU. "The earliest Brown could return is Dec. 1" vs MEM ([Kris Rhim, ESPN, 28 Nov](https://www.espn.com/nba/story/_/id/50616033/mri-76ers-star-brown-hamstring-showed-no-new-injury)). Nurse: "We'll just see when we get back" ([Inquirer, 27 Nov](https://www.inquirer.com/sixers/sixers-jaylen-brown-hamstring-injury-mri-20261127.html)).
  - PHI moved him from Out to day-to-day with expected return 1 Dec on the 29 Nov 12:07 AM ET update ([Hoops Nightly, 29 Nov](https://hoopsnightly.com/injuries/2870-jaylen-brown-day-to-day)). PHI has not yet submitted its report for Tue 1 vs MEM ([NBA injury report, 30 Nov 12:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)). Tue 1 vs MEM and Wed 2 vs DEN are a back-to-back; no source says whether he plays both.
  - **Expected return:** earliest Tue 1 Dec vs MEM; not confirmed. *ESPN est.* 1 Dec.
  - **Verdict:** ESPN confirmed. The 1 Dec estimate matches the earliest reported game.

### Moussa Diabate (CHA, PF/C, Team Nic Kerr)

- Rate **41.8** · season 37.4 (15) · L7 46.5 (2) · L15 43.8 (5) · L30 37.9 (10) · projected 24.0
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 28 Nov: "Diabate (illness) is questionable to play Saturday's game against the Nets."
- News (29 Nov): Diabate is not listed on the injury report for Monday's game against the Wizards.
- News (28 Nov): Diabate (illness) did not play in Saturday's 118-116 loss to Brooklyn.
- **Research:**
  - Illness: he was the submitted starter Sat 28 vs BKN. Charlotte made him questionable about 10 minutes before tip, Ryan Kalkbrenner started instead, and Diabate played 0 minutes ([Underdog NBA on X, 28 Nov](https://x.com/UnderdogNBA/status/2126857887846989890)). He is off the report for Mon 30 vs WAS, and Kalkbrenner returns to the bench ([NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/diabate-illness-removed-from-injury-report)). The official WAS@CHA report lists only Knueppel, Schroder and two-way players for Charlotte ([NBA injury report, 30 Nov 12:30 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf)).
  - **Expected return:** cleared for Mon 30 Nov vs WAS, expected to start at center. *ESPN est.* none (listed active).
  - **Verdict:** ESPN confirmed. The illness was a one-game scratch; he is active Monday.

## Sources

- ESPN fantasy player news (`site.api.espn.com/apis/fantasy/v2/games/fba/news/players`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-11-30 05:27 UTC.
- **Research links:** [CBS/RotoWire, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/magics-anthony-black-not-starting-sunday-541544/) · [NBC Sports, 29 Nov](https://nbcsports.com/fantasy/basketball/player-news/2026-11-29/myles-turner-knee-out-monday-vs-san-antonio) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/ja-morant-scores-24-points-in-return-vs-pelicans) · [ClutchPoints, 29 Nov](https://clutchpoints.com/nba/miami-heat/heat-news-what-giannis-antetokounmpo-told-erik-spoelstra-off-the-bench-vs-cavs) · [link](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-records-2216-double-double/) · [link](https://sports.yahoo.com/nba/articles/steve-kerr-addresses-warriors-look-221429191.html) · [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_01_30AM.pdf) · [link](https://sports.yahoo.com/nba/article/raptors-rj-barrett-out-with-strained-right-hamstring-collin-murray-boyles-placed-in-concussion-protocol-213115733.html) · [link](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49) · [link](https://www.yardbarker.com/nba/articles/hornets_announce_hamstring_injuries_for_kon_knueppel_dennis_schroder/s1_13132_44534366) · [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-24_05_30PM.pdf) · [CP24, 24 Nov](https://www.cp24.com/news/sports/2026/11/24/kawhi-leonard-out-at-least-another-week-as-he-recovers-from-knee-swelling/) · [Lindy's Sports via Yahoo, 26 Nov](https://sports.yahoo.com/nba/articles/raptors-share-kawhi-leonard-amid-150300807.html) · [NBA injury report, 29 Nov 11:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_30PM.pdf) · [Yardbarker, 29 Nov](https://yardbarker.com/nba/articles/raptors_hc_darko_rajakovic_drops_unicorn_praise_on_scottie_barnes_after_41_point_explosion/s1_13132_44638958) · [NBA injury report](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_30AM.pdf) · [ESPN game log](https://www.espn.com/nba/player/_/id/4712849/anthony-black) · [CBS/RotoWire, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/magics-kevin-porter-remains-out-sunday/) · [CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/bulls-jalen-smith-getting-start-saturday/) · [CBS box score, 28 Nov](https://www.cbssports.com/nba/gametracker/boxscore/NBA_20261128_IND@CHI/) · [CBS/RotoWire, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/pelicans-saddiq-bey-starting-sans-williamson/) · [Crescent City Sports, 29 Nov](https://crescentcitysports.com/blazers-rally-past-pelicans-in-fourth-quarter/) · [Roundtable via Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/pelicans-zion-williamson-scratch-trainer-003638795.html) · [CP24, 18 Nov](https://www.cp24.com/news/sports/2026/11/18/raptors-forward-barnes-out-against-wizards-barrett-questionable/) · [NBA injury report, 29 Nov 11:45 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_45PM.pdf) · [NY Daily News via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/knicks-og-anunoby-returns-four-225900241.html) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/og-anunoby-calf-plays-32-minutes-in-return) · [Kings On SI, 25 Nov](https://www.si.com/nba/kings/onsi/kings-maxime-raynaud-gets-promising-injury-update-after-17-game-absence) · [CBS/RotoWire, 25 Nov](https://www.cbssports.com/fantasy/basketball/news/kings-maxime-raynaud-recalled-to-nba-540983/) · [Bleacher Report, 22 Nov](https://bleacherreport.com/articles/25536410-dejounte-murray-hasnt-been-pelicans-arena-trade-request-latest-nba-rumors-suns-talks) · [Hoops Rumors, 17 Nov](https://www.hoopsrumors.com/2026/11/pelicans-rumors-murray-zion-murphy-pierre.html) · [NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/ousmane-dieng-finishes-with-13-9-9-1-2-stat-line) · [Behind the Buck Pass, 29 Nov](https://behindthebuckpass.com/win-thunder-bucks-plenty-trade-season-nears) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/herro-jaquez-kuzma-removed-from-injury-report) · [Chicago Sun-Times, 29 Nov](https://chicago.suntimes.com/bulls/2026/11/29/buddy-hield-bryson-graham-chicago-bulls-tiago-splitter-normal-powell-josh-giddey) · [NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/buddy-hield-hits-five-three-pointers-scores-19) · [Bulls, 22 Nov](https://www.nba.com/bulls/news/norman-powell-medical-update) · [Detroit Free Press via Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/bench-cant-save-pistons-rough-014518754.html) · [RotoWire, 28 Nov](https://www.rotowire.com/basketball/headlines/cade-cunningham-injury-missing-third-consecutive-game-sunday-541386) · [NBA injury report, 30 Nov 12:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_15AM.pdf) · [Heavy, 28 Nov](https://heavy.com/sports/nba/detroit-pistons/jalen-duren-injury-update-pistons-cruise/) · [NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/tre-jones-records-19-points-eight-assists-vs-ind) · [CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/bulls-josh-giddey-ruled-out-saturday/) · [Chicago Sun-Times, 28 Nov](https://chicago.suntimes.com/bulls/2026/11/28/tre-jones-josh-giddey-chicago-bulls-indiana-pacers-tiago-splitter-dailyn-swain-buddy-hield-matas-buzelis-jordan-hawkins) · [Hoops Nightly, 28 Nov](https://hoopsnightly.com/injuries/2860-josh-giddey-day-to-day) · [CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/76ers-dominick-barlow-wont-play-saturday/) · [ESPN, 27 Nov](https://www.espn.com/nba/story/_/id/50616033/mri-76ers-star-brown-hamstring-showed-no-new-injury) · [NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/dominick-barlow-back-out-saturday-vs-rockets) · [NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/coby-white-scores-season-high-37-points-vs-nets) · [Roundtable via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/hornets-fall-nets-118-116-065513953.html) · [Hoops Rumors, 20 Nov](https://www.hoopsrumors.com/2026/11/hornets-notes-white-james-allen-steinbach.html) · [Chicago Sun-Times, 28 Nov](https://chicago.suntimes.com/bulls/2026/11/28/josh-giddey-chicago-bulls-caleb-wilson-norman-powell-nba-cup-schedule) · [Bulls, 12 Nov](https://www.nba.com/bulls/news/caleb-wilson-medical-update) · [ESPN, 12 Nov](https://www.espn.com/nba/story/_/id/50464091/sources-bulls-wilson-surgery-hand-4-6-weeks) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910059) · [ESPN box, 27 Nov](https://www.espn.com/nba/boxscore/_/gameId/401909335) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/rui-hachimura-has-19-points-three-threes-in-loss) · [NBA injury report, 30 Nov 12:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_12_00AM.pdf) · [NBA injury report, 2 Nov 8:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-02_08_00PM.pdf) · [NBA injury report, 29 Nov 8:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_08_30PM.pdf) · [Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/warriors-walk-off-clippers-behind-051315897.html) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910051) · [Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/grizzlies-reveal-zach-edey-isaiah-201410881.html) · [Hoops Rumors, 24 Nov](https://www.hoopsrumors.com/2026/11/grizzlies-notes-boozer-edey-lineups-jerome.html) · [ESPN box, 29 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910060) · [Field Level Media, 30 Nov](https://fieldlevelmedia.com/nba/ayo-dosunmu-erupts-for-34-points-as-timberwolves-roll-over-kings/) · [NBA injury report, 31 Oct 6:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-10-31_06_00PM.pdf) · [Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/utah-jazz-add-1-absence-212347367.html) · [KSL Sports, 27 Oct](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523) · [ESPN, 27 Oct](https://www.espn.com/nba/story/_/id/50300264/jazz-jaren-jackson-jr-knee-6-8-weeks-sources-say) · [NBA injury report, 29 Nov 5:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_05_30PM.pdf) · [Heavy, 29 Nov](https://heavy.com/sports/nba/memphis-grizzlies/injury-report-vs-lakers-november-29/) · [Orlando Sentinel via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/magic-star-paolo-banchero-schedule-182500068.html) · [ESPN player news](https://www.espn.com/nba/player/_/id/4432573/paolo-banchero) · [Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/cavs-injury-evan-mobley-210049149.html) · [Yahoo/AP, 29 Nov](https://sports.yahoo.com/nba/articles/morant-returns-24-points-portlands-020536575.html) · [ESPN, 29 Nov](https://www.espn.com/nba/story/_/id/50640065/avdija-departs-blazers-game-pelicans-injury) · [PhillyVoice, 28 Nov](https://phillyvoice.com/sixers-vs-rockets-injury-report-lebron-james-status-joel-embiid-jaylen-brown-hamstring-nba-76ers-news-analysis) · [Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/going-happen-joel-embiid-says-124500658.html) · [Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/november-30th-injury-report-houston-000031416.html) · [ClutchPoints, 16 Nov](https://clutchpoints.com/nba/houston-rockets/rockets-news-amen-thompson-out-heat-game-concerning-injury-update) · [Roundtable via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/pacers-rick-carlisle-gives-vague-011143066.html) · [ESPN box, 28 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910048) · [VAVEL, 29 Nov](https://www.vavel.com/en-us/nba/2026/11/29/1281389-timberwolves-vs-kings-live-score-updates-stats-and-play-by-play-in-nba-regular-season.html) · [CP via TSN, 26 Nov](https://www.tsn.ca/nba/article/raptors-thankful-for-rare-three-day-break-and-a-chance-to-reset-after-slow-start/) · [CBS Sports, 29 Nov](https://www.cbssports.com/fantasy/basketball/news/wizards-anthony-davis-off-injury-report/) · [NBC Sports Bay Area, 27 Nov](https://www.nbcsportsbayarea.com/nba/golden-state-warriors/steph-curry-injury-update-steve-kerr-3/1983466/) · [Bleacher Report, 29 Nov](https://bleacherreport.com/articles/25532560-stephen-curry-injury-update-latest-warriors-stars-return-timeline-star-makes-good-progress) · [HEAVY via Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/stephen-curry-reveals-2-potential-043707495.html) · [ESPN, 29 Nov](https://www.espn.com/nba/story/_/id/50640635/warriors-stephen-curry-targeting-december-7-return-oblique-injury-vs-pelicans) · [RotoWire, 28 Nov](https://www.rotowire.com/basketball/headlines/tyler-herro-injury-wont-play-against-okc-541353) · [CBS/RotoWire, 29 Nov 5:46 PM ET](https://www.cbssports.com/fantasy/basketball/news/bucks-tyler-herro-available-for-monday/) · [Inquirer, 27 Nov](https://www.inquirer.com/sixers/sixers-jaylen-brown-hamstring-injury-mri-20261127.html) · [Hoops Nightly, 29 Nov](https://hoopsnightly.com/injuries/2870-jaylen-brown-day-to-day) · [Underdog NBA on X, 28 Nov](https://x.com/UnderdogNBA/status/2126857887846989890) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/diabate-illness-removed-from-injury-report)
