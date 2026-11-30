# News watch: 30 Nov 2026

- Generated 2026-11-30 21:55 UTC by `council/news_watch.py`. This is **data, not a verdict**: each flag is a question for the research step.
- **Scope:** 14 on our roster, 57 free agents and waiver players (the top 40 by rate, and injured ones worth 25+ FP/g last season or on projection), and 96 on other teams' rosters (injury flags only, except this week's and next week's opponents: Dr White Slong, Cream Abdul-Yammar). News is ESPN's fantasy feed (RotoWire's notes); role, minutes and rest read the last 4 days.
- **Flags:** 36 players. *injury*: ESPN's label or date disagrees with the news; *role*: into or out of the starting lineup; *minutes*: last 3 games 5+ min off the season, or a minutes limit; *rest*: a back-to-back in the next 7 days with a rest signal; *gap*: out with no date, or no news in 5 days.
- **Rate** is the weighted, outlier-adjusted rate (`council/gamelog.py`). **Role rate** is FP per minute this season (outliers out) times his minutes in the new role. The plans use it only once the research confirms the role and records it in `council/news_overrides.csv`.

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
- **Research:** _pending_

### Jalen Smith (CHI, PF/C, us)

- Rate **35.8** · season 36.6 (16) → 38.3 (15) · L7 27.5 (2) · L15 42.4 (5) · L30 39.1 (10) → 42.3 (9) · projected 22.4
- ESPN: active
- **Role:** news on 28 Nov: "Smith is in the starting lineup for Saturday's game against the Pacers."
- News (28 Nov): Smith is in the starting lineup for Saturday's game against the Pacers.
- News (28 Nov): Smith is available for Saturday's game against the Pacers.
- **Research:** _pending_

### Saddiq Bey (NO, SF/PF, us)

- Rate **28.0** · season 28.3 (21) → 29.7 (20) · L7 22.0 (3) · L15 26.1 (7) → 30.5 (6) · L30 30.2 (16) → 32.2 (15) · projected 25.9
- ESPN: active
- **Role:** news on 29 Nov: "Bey is listed in the starting lineup for Sunday's game at Portland."
- News (30 Nov): Bey recorded six points (1-11 FG, 0-4 3Pt, 4-6 FT), seven rebounds, five assists and one steal across 30 minutes during Sunday's 112-109 loss to Portland.
- News (29 Nov): Bey is listed in the starting lineup for Sunday's game at Portland.
- **Research:** _pending_

### Scottie Barnes (TOR, SG/SF, us)

- Rate **58.6** · season 51.0 (14) → 54.0 (13) · L7 66.3 (3) · L15 57.8 (6) · L30 53.3 (9) · projected 43.7
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 17–18 Nov back-to-back, playing the games either side
- News (29 Nov): Barnes totaled 41 points (16-29 FG, 2-5 3Pt, 7-8 FT), 10 rebounds, four assists and a block in 37 minutes during Sunday's 118-105 win over the Nuggets.
- News (28 Nov): Barnes produced 34 points (11-20 FG, 2-4 3Pt, 10-10 FT), one rebound, five assists and three blocks in 36 minutes during Friday's 124-100 victory over the Nets.
- **Research:** _pending_

## Free agents and waivers

### Dejounte Murray (NO, PG/SG, free agent)

- Rate **26.7** · role rate 24.0 · season 30.6 (9) · L7 — · L15 — · L30 20.8 (5) · projected 39.0
- ESPN: out, ESPN est. 07 Dec (Ankle, updated 2026-11-13)
- **Injury:** ESPN est. 07 Dec (Out, Ankle, updated 13 Nov), but the news said on 13 Nov: "Shams Charania of ESPN noted Friday that the star guard won't be available for New Orleans for the time being, so Murray can be considered out indefinitely while the team tries to find him another home."
- **Minutes:** 24.7 min over his last 3 games against 31.4 for the season (−6.8)
- **Gap:** listed out, and no news in 5 days (ESPN est. 07 Dec)
- News (13 Nov): Murray (ankle) is out for Friday's game against Memphis.
- News (13 Nov): Murray (ankle) requested a trade from the Pelicans on Friday, per Shams Charania of ESPN.
- **Research:** _pending_

### Ousmane Dieng (MIL, SF, free agent)

- Rate **40.0** · role rate 4.4 · season 12.2 (11) · L7 57.0 (1) · L15 57.0 (1) · L30 15.6 (7)
- ESPN: active
- **Role:** started 1 of his last 2 games after 0 of 9 before; 5.0 min in his starts, against 13.7 for the season
- News (29 Nov): Dieng had 13 points (5-7 FG, 3-5 3Pt), nine rebounds, nine assists, two blocks and one steal in 28 minutes during Saturday's 119-111 victory over the Thunder.
- News (23 Nov): Dieng (finger) is available for Monday's game against the Raptors.
- **Research:** _pending_

### Tre Jones (CHI, PG, free agent)

- Rate **31.9** · role rate 45.4 · season 25.5 (19) · L7 37.3 (3) · L15 32.4 (7) · L30 26.2 (13) · projected 25.8
- ESPN: active
- **Role:** started 1 of his last 2 games after 0 of 17 before; 36.0 min in his starts, against 20.3 for the season
- **Role:** news on 28 Nov: "Jones is in the starting lineup ahead of Saturday's game against the Pacers."
- **Minutes:** 27.7 min over his last 3 games against 20.3 for the season (+7.4)
- News (28 Nov): Jones is in the starting lineup ahead of Saturday's game against the Pacers.
- News (23 Nov): Jones finished with 16 points (4-12 G, 1-5 3Pt, 7-8 FT), four rebounds, nine assists, two steals and one block in 27 minutes during Monday's 122-108 victory over Cleveland.
- **Research:** _pending_

### Isaiah Joe (DET, SG, free agent)

- Rate **30.9** · role rate 33.5 · season 23.4 (9) → 26.1 (8) · L7 36.7 (3) · L15 29.7 (6) · L30 29.7 (6) · projected 20.1
- ESPN: active
- **Role:** news on 27 Nov: "Joe is not in the starting lineup for Friday's game against the Bucks."
- **Minutes:** 30.0 min over his last 3 games against 23.4 for the season (+6.6)
- News (29 Nov): Joe logged 23 points (7-12 FG, 4-7 3Pt, 5-6 FT), four assists, two rebounds and a steal in 33 minutes during Sunday's 108-101 loss to the Magic.
- News (27 Nov): Joe put up 22 points (7-14 FG, 5-12 3Pt, 3-3 FT), one rebound, three assists and a steal across 27 minutes during Friday's 113-98 win over the Bucks.
- **Research:** _pending_

### Buddy Hield (CHI, SG/SF, free agent)

- Rate **30.9** · role rate 36.8 · season 23.1 (17) · L7 36.3 (3) · L15 33.0 (7) · L30 29.4 (11) · projected 16.9
- ESPN: active
- **Role:** started 2 of his last 2 games after 2 of 15 before; 31.5 min in his starts, against 19.8 for the season
- **Minutes:** 28.7 min over his last 3 games against 19.8 for the season (+8.9)
- News (29 Nov): Hield ended Saturday's 108-107 victory over the Pacers with 19 points (7-15 FG, 5-11 3Pt), six rebounds, eight assists, one block and one steal across 32 minutes.
- News (26 Nov): Hield posted nine points (3-7 FG, 3-6 3Pt), four rebounds, four assists and one steal over 27 minutes during Wednesday's 107-105 win over the Hornets.
- **Research:** _pending_

### Dominick Barlow (PHI, PF/C, free agent)

- Rate **29.4** · role rate 34.5 · season 29.2 (4) · L7 31.0 (3) · L15 29.2 (4) · L30 29.2 (4)
- ESPN: day-to-day, ESPN est. 01 Dec (Back, updated 2026-11-29)
- **Role:** started 1 of his last 2 games after 0 of 2 before; 18.0 min in his starts, against 15.2 for the season
- **Role:** news on 27 Nov: "Barlow is in the starting lineup for Friday's game against Indiana, Austin Krell of Vertical 76 reports."
- **Rest:** back-to-back Tue 01–Wed 02 Dec; news on 28 Nov: "Barlow is out for Saturday's game against the Rockets due to lower-back injury management."
- News (28 Nov): Barlow is out for Saturday's game against the Rockets due to lower-back injury management.
- News (28 Nov): Barlow finished with 12 points (6-7 FG), eight rebounds, one assist, two blocks and two steals in 18 minutes during Friday's 111-87 victory over the Pacers.
- **Research:** _pending_

### Coby White (CHA, PG/SG, free agent)

- Rate **34.6** · role rate 31.5 · season 25.0 (11) · L7 44.3 (3) · L15 36.5 (6) · L30 25.0 (11) · projected 32.9
- ESPN: active
- **Minutes:** 28.0 min over his last 3 games against 22.4 for the season (+5.6)
- News (28 Nov): White posted 37 points (12-18 FG, 5-9 3Pt, 8-9 FT), three rebounds, four assists, three steals and one block across 31 minutes during Saturday's 118-116 loss to the Nets.
- News (26 Nov): White finished with 11 points (3-13 FG, 0-5 3Pt, 5-5 FT), five rebounds, six assists, one block and one steal in 25 minutes during Wednesday's 107-105 loss to the Bulls.
- **Research:** _pending_

### Jakob Poeltl (TOR, C, free agent)

- Rate **34.5** · role rate 34.4 · season 28.7 (17) · L7 39.3 (3) · L15 33.1 (7) · L30 33.7 (12) · projected 31.7
- ESPN: active
- **Minutes:** 30.0 min over his last 3 games against 25.0 for the season (+5.0)
- News (28 Nov): Poeltl ended with 17 points (7-12 FG, 3-4 FT), nine rebounds, two assists and three steals over 35 minutes during Friday's 124-100 win over the Nets.
- News (24 Nov): Poeltl recorded 15 points (5-10 FG, 5-6 FT), 10 rebounds, three assists, one block and one steal in 28 minutes before fouling out of Monday's 116-111 loss to the Bucks.
- **Research:** _pending_

### De'Andre Hunter (SAC, SF/PF, waivers)

- Rate **32.8** · role rate 30.1 · season 24.2 (17) → 26.1 (16) · L7 23.0 (3) → 38.0 (2) · L15 28.8 (6) → 36.0 (5) · L30 25.2 (12) → 28.1 (11) · projected 23.9
- ESPN: active
- **Minutes:** 39.3 min over his last 3 games against 34.2 for the season (+5.1)
- News (27 Nov): Hunter closed with 15 points (5-10 FG, 3-6 3Pt, 2-4 FT), seven rebounds, three assists and one steal across 39 minutes during Wednesday's 129-110 loss to the Warriors.
- News (24 Nov): Hunter ended Monday's 123-107 loss to the Spurs with 15 points (7-12 FG, 1-3 3Pt, 0-1 FT), seven rebounds, eight assists and one steal across 38 minutes.
- **Research:** _pending_

### Rui Hachimura (LAC, SF/PF, free agent)

- Rate **31.6** · role rate 32.3 · season 27.2 (17) · L7 36.5 (4) · L15 31.0 (8) · L30 30.8 (13) · projected 24.0
- ESPN: active
- **Minutes:** 36.0 min over his last 3 games against 30.3 for the season (+5.7)
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 01–02 Nov back-to-back, playing the games either side
- News (30 Nov): Hachimura logged 19 points (8-15 FG, 3-6 3Pt), seven rebounds, two assists and two steals in 33 minutes during Sunday's 105-103 loss to the Warriors.
- News (28 Nov): Hachimura had 14 points (5-12 FG, 4-8 3Pt), seven rebounds, four assists and one block across 38 minutes during Friday's 105-104 loss to the Pelicans.
- **Research:** _pending_

### Caleb Wilson (CHI, SF, free agent)

- Rate **31.1** · role rate 26.1 · season 34.9 (10) · L7 — · L15 — · L30 27.2 (4) · projected 34.9
- ESPN: out, ESPN est. 13 Dec (Right Hand, updated 2026-11-12)
- **Minutes:** 23.0 min over his last 3 games against 30.7 for the season (−7.7)
- **Gap:** listed out, and no news in 5 days (ESPN est. 13 Dec)
- News (12 Nov): Wilson is undergoing surgery for a fractured right hand and will miss at least four to six weeks, Shams Charania of ESPN reports.
- News (11 Nov): Wilson won't return to Wednesday's game against the Spurs due to a right hand injury. He'll finish with 15 points (5-7 FG, 2-2 3Pt, 3-3 FT), five rebounds and one steal in 15 minutes.
- **Research:** _pending_

### Zach Edey (MEM, C, free agent)

- Rate **24.9** · role rate 17.9 · season 24.2 (16) · L7 22.0 (3) · L15 26.5 (6) · L30 23.3 (12) · projected 33.2
- ESPN: day-to-day, ESPN est. 01 Dec (Left Ankle Soreness, updated 2026-11-30)
- **Minutes:** 14.7 min over his last 3 games against 19.8 for the season (−5.1)
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the first night of the 25–26 Oct back-to-back, playing the games either side; sat the second night of the 18–19 Nov back-to-back, playing the games either side
- News (29 Nov): Edey (ankle) has been ruled out for Sunday's game against the Lakers.
- News (28 Nov): Edey is doubtful for Sunday's game against the Lakers due to left ankle soreness.
- **Research:** _pending_

### Rudy Gobert (MIN, C, free agent)

- Rate **30.4** · season 27.4 (20) · L7 32.0 (4) · L15 29.0 (8) · L30 29.0 (14) · projected 34.3
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 30–31 Oct back-to-back, playing the games either side
- News (30 Nov): Gobert closed with 15 points (6-9 FG, 3-8 FT), 11 rebounds, two assists and one block across 26 minutes during Sunday's 116-98 win over Sacramento.
- News (29 Nov): Gobert (foot) is available for Sunday's game against the Kings.
- **Research:** _pending_

### Jaren Jackson Jr. (UTAH, PF/C, free agent)

- Rate **33.5** · season 27.0 (4) → 32.3 (3) · L7 — · L15 — · L30 — · projected 38.1
- ESPN: out, ESPN est. 14 Dec (Right Knee, updated 2026-10-27)
- **Gap:** listed out, and no news in 5 days (ESPN est. 14 Dec)
- News (27 Oct): Jackson has been diagnosed with a torn MCL in his right knee and will be sidelined for 6-to-8 weeks, per Shams Charania of ESPN.
- News (26 Oct): Jackson has been ruled out for the rest of Monday's game against the Grizzlies due to a right knee injury.
- **Research:** _pending_

### Jerami Grant (MEM, PF, free agent)

- Rate **22.5** · season 20.3 (15) → 21.6 (14) · L7 — · L15 14.3 (3) → 20.5 (2) · L30 21.4 (10) → 23.6 (9) · projected 27.0
- ESPN: out, ESPN est. 12 Dec (Left Calf, updated 2026-11-23)
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (22 Nov): Grant was diagnosed with a grade 1 left calf strain and will be re-evaluated in two weeks.
- News (22 Nov): Grant (calf) has been ruled out for Monday's game against the Hornets.
- **Research:** _pending_

### Scotty Pippen Jr. (MEM, PG/SG, free agent)

- Rate **18.5** · season 14.2 (5) · L7 — · L15 — · L30 — · projected 30.6
- ESPN: out, ESPN est. 12 Dec (Back Soreness, updated 2026-11-24)
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (24 Nov): Pippen (back) is out for Wednesday's game against the Clippers.
- News (16 Nov): Pippen (back) is progressing in his recovery but is still considered week-to-week.
- **Research:** _pending_

### Kon Knueppel (CHA, SG/SF, free agent)

- Rate **4.0** (small sample) · season -2.0 (1) · L7 — · L15 — · L30 -2.0 (1) · projected 35.2
- ESPN: out, ESPN est. 12 Dec (Left Hamstring Strain, updated 2026-11-08)
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (08 Nov): Knueppel (hamstring) was diagnosed with a left hamstring strain Sunday and will be re-evaluated in four weeks.
- News (05 Nov): Knueppel (hamstring) is out for Friday's game against the Celtics.
- **Research:** _pending_

## Opponents: this week and next

### Giannis Antetokounmpo (MIA, PF/C, Dr White Slong)

- Rate **60.2** · season 60.8 (18) → 63.1 (17) · L7 58.3 (3) · L15 62.2 (5) · L30 60.8 (12) · projected 57.6
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 29 Nov: "Antetokounmpo is questionable to play in Sunday's game against the Cavaliers due to a left Achilles issue, Tim Reynolds of the Associated Press reports."
- News (29 Nov): Antetokounmpo racked up 36 points (13-23 FG, 10-11 FT), nine rebounds, four assists, two steals and one block across 32 minutes during Sunday's 124-119 win over Cleveland.
- News (29 Nov): Antetokounmpo (Achilles) entered Sunday's game against the Cavaliers with 8:47 remaining in the first quarter, Zachary Weinberger of ClutchPoints.com reports.
- **Research:** _pending_

### Paolo Banchero (ORL, SF/PF, Dr White Slong)

- Rate **56.8** (small sample) · season 47.0 (2) → 65.0 (1) · L7 — · L15 — · L30 — · projected 39.0
- ESPN: out, ESPN est. 06 Dec (Right Ankle Sprain, updated 2026-11-29)
- **Injury:** ESPN est. 06 Dec (Out, Right Ankle Sprain, updated 29 Nov), but the news said on 29 Nov: "He was initially expected to miss between four and six weeks, and, barring any setbacks, it appears likely he'll return within that window."
- News (29 Nov): Banchero (ankle) has been participating in on-court work and remains "right on schedule," Jason Beede of the Orlando Sentinel reports.
- News (29 Nov): Banchero (ankle) has been ruled out for Sunday's game against Detroit.
- **Research:** _pending_

### Ja Morant (POR, PG, Dr White Slong)

- Rate **43.2** · season 36.0 (5) · L7 45.0 (1) · L15 45.0 (1) · L30 45.0 (1) · projected 37.5
- ESPN: active
- **Role:** news on 29 Nov: "Morant will start Sunday's game against the Pelicans."
- **Minutes:** news on 29 Nov: "However, it wouldn't be shocking to see the 27-year-old point guard operate under a minutes restriction in his return to action."
- News (29 Nov): Morant recorded 24 points (9-17 FG, 2-6 3Pt, 4-4 FT), 10 assists, three rebounds, one steal and a block in 28 minutes during Sunday's 112-109 win over the Pelicans.
- News (29 Nov): Morant will start Sunday's game against the Pelicans.
- **Research:** _pending_

### Austin Reaves (LAL, PG/SG, Cream Abdul-Yammar)

- Rate **35.8** · season 38.5 (14) → 40.8 (13) · L7 33.5 (2) · L15 33.5 (2) · L30 37.9 (8) · projected 43.3
- ESPN: active
- **Minutes:** news on 27 Nov: "After entering the day as questionable, Reaves is set to return from a multi-game absence caused by the heel issue and could be facing a minutes restriction."
- News (30 Nov): Reaves registered 27 points (5-13 FG, 3-6 3Pt, 14-16 FT), eight rebounds, six assists and one steal in 37 minutes during Sunday's 103-95 victory over the Grizzlies.
- News (28 Nov): Reaves finished with 21 points (8-15 FG, 5-9 3Pt), eight rebounds and one assist across 36 minutes during Friday's 99-96 loss to the Spurs.
- **Research:** _pending_

### LeBron James (PHI, SF/PF, Cream Abdul-Yammar)

- Rate **47.9** · season 42.0 (16) · L7 53.0 (3) · L15 50.0 (6) · L30 41.5 (11) · projected 42.5
- ESPN: day-to-day, ESPN est. 01 Dec (Back, updated 2026-11-30)
- **Rest:** back-to-back Tue 01–Wed 02 Dec; news on 30 Nov: "James sat out Saturday's loss to Houston, the second leg of a back-to-back set, though he's trending toward playing Tuesday."; sat the first night of the 24–25 Oct back-to-back, playing the games either side; sat the second night of the 30–31 Oct back-to-back, playing the games either side; sat the second night of the 15–16 Nov back-to-back, playing the games either side
- News (30 Nov): James (back) participated in Monday's practice, and head coach Nick Nurse said he thinks the veteran forward will play in Tuesday's game against the Grizzlies, Noah Levick of NBC Sports Philadelphia reports.
- News (28 Nov): James (back injury management) won't be available for Saturday's game against the Rockets, according to Kris Rhim of ESPN.
- **Research:** _pending_

### Joel Embiid (PHI, C, Dr White Slong)

- Rate **44.2** · season 39.5 (15) · L7 41.0 (1) · L15 54.0 (4) · L30 39.0 (10) · projected 45.4
- ESPN: day-to-day, ESPN est. 01 Dec (Right Foot Plantar Fasciitis, updated 2026-11-30)
- **Rest:** back-to-back Tue 01–Wed 02 Dec; news on 30 Nov: "Embiid sat out Saturday's loss to the Rockets, the second leg of a back-to-back set, though the veteran center appears to be trending in the right direction ahead of Tuesday's contest."; sat the second night of the 24–25 Oct back-to-back, playing the games either side; sat the second night of the 30–31 Oct back-to-back, playing the games either side; sat the first night of the 15–16 Nov back-to-back, playing the games either side
- News (30 Nov): Embiid (foot) participated in Monday's practice, and head coach Nick Nurse said he thinks the big man will play in Tuesday's game against Memphis, Noah Levick of NBC Sports Philadelphia reports.
- News (28 Nov): Embiid (foot) chipped in 14 points (5-14 FG, 1-3 3Pt, 3-4 FT), 11 rebounds, three assists and three steals in 28 minutes during Friday's 111-87 victory over the Pacers.
- **Research:** _pending_

### Jonathan Kuminga (MIN, SF/PF, Dr White Slong)

- Rate **25.8** · season 27.9 (20) · L7 24.5 (4) · L15 26.4 (7) · L30 26.9 (14) · projected 26.3
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 16–17 Nov back-to-back, playing the games either side
- News (30 Nov): Kuminga had 14 points (5-14 FG, 2-6 3Pt, 2-2 FT), four rebounds, three assists, one block and one steal over 32 minutes during Sunday's 116-98 win over Sacramento.
- News (28 Nov): Kuminga racked up 19 points (8-14 FG, 1-4 3Pt, 2-4 FT), six rebounds, one assist and one steal over 40 minutes during Friday's 114-109 loss to the Grizzlies.
- **Research:** _pending_

### RJ Barrett (TOR, SG/SF, Dr White Slong)

- Rate **34.3** · season 36.4 (14) · L7 — · L15 31.5 (2) · L30 37.1 (9) · projected 32.6
- ESPN: out, ESPN est. 13 Dec (Right Hamstring Strain, updated 2026-11-19)
- **Gap:** listed out, and no news in 5 days (ESPN est. 13 Dec)
- News (19 Nov): Barrett has been diagnosed with a right hamstring strain and will be re-evaluated in two weeks, Brett Siegel of ClutchPoints.com reports.
- News (18 Nov): Barrett (hamstring) is out for Wednesday's game against the Wizards, Michael Grange of Sportsnet.ca reports.
- **Research:** _pending_

## Other rosters: injury flags only

### Anthony Davis (WSH, PF/C, Melbourne poopoo)

- Rate **56.8** · season 50.4 (17) → 52.6 (16) · L7 66.0 (1) · L15 50.7 (6) · L30 55.2 (11) · projected 49.6
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 28 Nov: "Davis (illness) has been ruled out for Saturday's game against Orlando."
- News (29 Nov): Davis (illness) is not listed on the injury report for Monday's game against the Hornets.
- News (28 Nov): Davis (illness) has been ruled out for Saturday's game against Orlando.
- **Research:** _pending_

### Stephen Curry (GS, PG, Lauri Birds)

- Rate **49.2** · season 44.4 (10) → 49.2 (9) · L7 — · L15 — · L30 41.0 (5) → 51.0 (4) · projected 43.0
- ESPN: out, ESPN est. 07 Dec (Right Abdomen, updated 2026-11-30)
- **Injury:** ESPN est. 07 Dec (Out, Right Abdomen, updated 30 Nov), but the news said on 30 Nov: "Curry hasn't played since Nov. 11 due to an oblique abdominal tear, though he's progressing in his recovery and may need to miss just one more game."
- News (30 Nov): Curry is expected to join the Warriors in full practices at the end of the week and could return as soon as next Monday against the Pelicans, Nick Friedell of The Athletic reports.
- News (29 Nov): Curry (abdomen) told reporters he expects to return to play next week, Brett Siegel of ClutchPoints.com reports.
- **Research:** _pending_

### Tyler Herro (MIL, PG/SG, Snow Time Lakers)

- Rate **43.6** · season 37.9 (19) → 39.8 (18) · L7 46.3 (3) · L15 40.7 (7) → 47.0 (6) · L30 36.9 (14) → 39.5 (13) · projected 38.8
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 28 Nov: "Herro (foot) has been ruled out for Saturday's game against the Thunder."
- News (29 Nov): Herro (foot) is not listed on the injury report ahead of Monday's game against the Spurs.
- News (28 Nov): Herro (foot) has been ruled out for Saturday's game against the Thunder.
- **Research:** _pending_

### Moussa Diabate (CHA, PF/C, Team Nic Kerr)

- Rate **41.8** · season 37.4 (15) · L7 46.5 (2) · L15 43.8 (5) · L30 37.8 (9) · projected 24.0
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 28 Nov: "Diabate (illness) is questionable to play Saturday's game against the Nets."
- News (29 Nov): Diabate is not listed on the injury report for Monday's game against the Wizards.
- News (28 Nov): Diabate (illness) did not play in Saturday's 118-116 loss to Brooklyn.
- **Research:** _pending_

### Zion Williamson (NO, PF/C, Melbourne poopoo)

- Rate **39.2** · season 41.3 (18) · L7 38.5 (2) · L15 38.6 (5) · L30 40.1 (13) · projected 40.0
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 29 Nov: "Williamson (thigh) is out for Sunday's game against the Trail Blazers."
- News (30 Nov): Williamson (thigh) isn't listed on the injury report for Monday's game against the Kings.
- News (29 Nov): Williamson (thigh) is out for Sunday's game against the Trail Blazers.
- **Research:** _pending_

### OG Anunoby (NY, SF/PF, Lauri Birds)

- Rate **37.8** · season 30.9 (16) · L7 44.0 (1) · L15 38.5 (4) · L30 32.0 (10) · projected 33.1
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 29 Nov: "Anunoby (calf) is listed as questionable for Sunday's game against the Hawks."
- News (30 Nov): Anunoby ended with 10 points (4-10 FG, 0-2 3Pt, 2-2 FT), five rebounds, one assist, two blocks and five steals across 32 minutes during Sunday's 132-108 loss to the Hawks.
- News (29 Nov): Anunoby (calf) is available for Sunday's game against the Hawks.
- **Research:** _pending_

### Damian Lillard (POR, PG, Matt Wright's Foxies)

- Rate **32.3** · season 31.4 (18) · L7 40.0 (2) · L15 31.3 (6) · L30 32.3 (14) · projected 38.6
- ESPN: day-to-day, ESPN est. 01 Dec (Right Calf Soreness, updated 2026-11-30)
- **Injury:** ESPN est. 01 Dec (Day-To-Day, Right Calf Soreness, updated 30 Nov), but the news said on 26 Nov: "Over that stretch, the veteran guard is averaging 22.6 points, 4.3 assists, 3.6 treys and 3.1 boards, showing that he still has plenty left in the tank after missing the entire 2025-26 campaign while recovering from an Achilles tear."
- News (28 Nov): Lillard (calf) is out for Sunday's game against the Pelicans.
- News (27 Nov): Lillard (calf) has been ruled out for Friday's game against the Warriors. The veteran guard is dealing with right calf tightness and soreness.
- **Research:** _pending_

## Sources

- ESPN fantasy player news (`site.api.espn.com/apis/fantasy/v2/games/fba/news/players`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-11-30 21:55 UTC.
