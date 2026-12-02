# News watch: 02 Dec 2026

- Generated 2026-12-02 07:16 UTC by `council/news_watch.py`. This is **data, not a verdict**: each flag is a question for the research step.
- **Scope:** 14 on our roster, 50 free agents and waiver players (the top 40 by rate, and injured ones worth 25+ FP/g last season or on projection), and 98 on other teams' rosters (injury flags only, except this week's and next week's opponents: Dr White Slong, Cream Abdul-Yammar). News is ESPN's fantasy feed (RotoWire's notes); role, minutes and rest read the last 4 days.
- **Flags:** 28 players. *injury*: ESPN's label or date disagrees with the news; *role*: into or out of the starting lineup; *minutes*: last 3 games 5+ min off the season, or a minutes limit; *rest*: a back-to-back in the next 7 days with a rest signal; *gap*: out with no date, or no news in 5 days.
- **Rate** is the weighted, outlier-adjusted rate (`council/gamelog.py`). **Role rate** is FP per minute this season (outliers out) times his minutes in the new role. The plans use it only once the research confirms the role and records it in `council/news_overrides.csv`.

## Overrides (`council/news_overrides.csv`)

| Player | Kind | Value | Until | Source | State |
|---|---|---|---|---|---|
| Aday Mara | role | 27 | 2026-12-05 | [link](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-records-2216-double-double/) | in force |
| Charles Bassey | role | 24 | 2026-12-08 | [link](https://sports.yahoo.com/nba/articles/steve-kerr-addresses-warriors-look-221429191.html) | in force |
| Kon Knueppel | return | 2026-12-07 | — | [link](https://www.yardbarker.com/nba/articles/hornets_announce_hamstring_injuries_for_kon_knueppel_dennis_schroder/s1_13132_44534366) | in force |
| Dejounte Murray | return | 2026-12-06 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_45PM.pdf) | in force |
| Jaren Jackson Jr. | return | 2026-12-09 | — | [link](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523) | in force |
| Jerami Grant | return | 2026-12-08 | — | [link](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49) | in force |
| Kel'el Ware | role | 29 | 2026-12-15 | [link](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/mil-starts-rollins-herro-ament-kuzma-ware) | in force |
| Jock Landale | return | 2026-12-07 | — | [link](https://www.rotowire.com/basketball/headlines/jock-landale-injury-listed-out-for-tuesday-541749) | in force |
| RJ Barrett | return | 2026-12-04 | — | [link](https://sports.yahoo.com/nba/article/raptors-rj-barrett-out-with-strained-right-hamstring-collin-murray-boyles-placed-in-concussion-protocol-213115733.html) | in force |
| Evan Mobley | return | 2026-12-07 | — | [link](https://yardbarker.com/nba/articles/struggling_pacers_to_get_tyrese_haliburton_back_for_visit_to_skidding_cavs/s1_17045_44643788) | in force |
| Maxime Raynaud | return | 2026-12-02 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_45PM.pdf) | expired: remove it |
| Buddy Hield | role | 30 | 2026-12-01 | [link](https://www.rotowire.com/basketball/headlines/norman-powell-injury-ruled-out-for-tuesday-541730) | expired: remove it |
| Zach Edey | sit | 2026-12-01 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf) | expired: remove it |

## Notes

Findings recorded in `council/notes.csv` (`python council/notes.py add`). A note is *triggered* when the teammate it names is out (ESPN's injury feed, any status, or a news override).

**Triggered now:**

- **Ousmane Dieng** (MIL, free agent), when Jaime Jaquez Jr. is out (now: **day-to-day, ESPN est. 02 Dec**): 57 FP in 28 min (Sat 28 Nov) and 43 FP in 31 min (Mon 30 Nov), the two games Jaquez missed with his right ankle. In his 10 games before that he averaged 7.7 FP in about 12 min. Myles Turner (right MCL) was also out in both, so part of the gain is his absence. *(Recorded 02 Dec; ESPN box scores, 28 and 30 Nov (council/gamelog.py).)*

## Summary

| Player | NBA | League | Flags | Rate | Role rate | ESPN status |
|---|---|---|---|---:|---:|---|
| **Jamal Murray** | DEN | us | injury | 44.5 | — | active |
| **Paul George** | BOS | us | injury | 33.3 | — | active |
| **Kel'el Ware** | MIL | us | role, minutes | 39.4 | 37.0 | active |
| **Jalen Smith** | CHI | us | role | 37.1 | — | active |
| **Dominick Barlow** | PHI | us | role | 33.3 | 42.2 | active |
| **Coby White** | CHA | us | minutes | 37.1 | 33.2 | active |
| **Dejounte Murray** | NO | free agent | injury, minutes, gap | 26.7 | 24.0 | out, ESPN est. 07 Dec |
| **Jock Landale** | ATL | free agent | injury | 19.6 | — | out, ESPN est. 04 Dec |
| **Isaiah Joe** | DET | free agent | role, minutes | 37.4 | 39.3 | active |
| **Tre Jones** | CHI | free agent | role, minutes | 30.8 | 45.6 | active |
| **Buddy Hield** | CHI | free agent | role, minutes | 27.1 | 32.5 | active |
| **Aday Mara** | OKC | free agent | minutes | 40.6 | — | active |
| **Ousmane Dieng** | MIL | free agent | minutes | 37.3 | 20.7 | active |
| **Caleb Wilson** | CHI | free agent | minutes, gap | 31.1 | 26.1 | out, ESPN est. 13 Dec |
| **Mikal Bridges** | NY | free agent | minutes | 30.2 | 27.2 | active |
| **Zach Edey** | MEM | free agent | minutes | 24.3 | 17.9 | out, ESPN est. 02 Dec |
| **Jaren Jackson Jr.** | UTAH | free agent | gap | 33.5 | — | out, ESPN est. 14 Dec |
| **Jerami Grant** | MEM | free agent | gap | 22.6 | — | out, ESPN est. 12 Dec |
| **Scotty Pippen Jr.** | MEM | free agent | gap | 18.5 | — | out, ESPN est. 12 Dec |
| **Kon Knueppel** | CHA | free agent | gap | 4.0 † | — | out, ESPN est. 12 Dec |
| **Victor Wembanyama** | SA | Cream Abdul-Yammar | injury | 77.7 | — | active |
| **Paolo Banchero** | ORL | Dr White Slong | injury | 56.8 † | — | out, ESPN est. 06 Dec |
| **Nickeil Alexander-Walker** | ATL | Dr White Slong | injury | 29.8 | — | active |
| **Ja Morant** | POR | Dr White Slong | role, minutes | 32.0 | — | active |
| **Keyonte George** | UTAH | Cream Abdul-Yammar | minutes | 41.2 | 42.1 | active |
| **Ryan Rollins** | MIL | Cream Abdul-Yammar | minutes | 32.0 | 35.1 | active |
| **Stephen Curry** | GS | Lauri Birds | injury | 49.2 | — | out, ESPN est. 07 Dec |
| **Dylan Harper** | SA | Melbourne poopoo | injury | 33.0 | — | active |

† Small sample: the rate rests on 2 games or fewer this season (after any dropped outlier).

## Our roster

### Jamal Murray (DEN, PG, us)

- Rate **44.5** · season 48.3 (18) → 50.7 (17) · L7 38.0 (3) · L15 45.9 (7) · L30 48.5 (13) · projected 43.9
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 30 Nov: "Murray (knee) is out for Monday's game against Detroit, Bennett Durando of The Denver Post reports."
- News (01 Dec): Murray (knee) is available for Wednesday's game against the 76ers.
- News (30 Nov): Murray (knee) is out for Monday's game against Detroit, Bennett Durando of The Denver Post reports.
- **Research:** _pending_

### Paul George (BOS, SF/PF, us)

- Rate **33.3** · season 38.5 (17) · L7 28.7 (3) · L15 33.3 (6) · L30 36.5 (12) · projected 38.5
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 30 Nov: "George (rest) has been ruled out for Monday's game against the Mavericks, Justin Turpin of WEEI.com reports."
- News (01 Dec): George (rest) is available for Wednesday's game against the Hornets.
- News (30 Nov): George (rest) has been ruled out for Monday's game against the Mavericks, Justin Turpin of WEEI.com reports.
- **Research:** _pending_

### Kel'el Ware (MIL, C, us)

- Rate **39.4** · role rate 37.0 · season 28.8 (22) · L7 52.0 (4) · L15 38.9 (8) · L30 28.6 (16) · projected 33.8
- ESPN: active
- **Role:** started 1 of his last 2 games after 2 of 20 before; 26.0 min in his starts, against 20.2 for the season
- **Minutes:** 26.7 min over his last 3 games against 20.2 for the season (+6.4)
- News (30 Nov): Ware tallied 20 points (7-13 FG, 2-3 3Pt, 4-4 FT), 11 rebounds, five assists, two steals and two blocks over 29 minutes in Monday's 132-125 win over the Spurs.
- News (30 Nov): Ware is starting Monday's game against the Spurs.
- **Research:** _pending_

### Jalen Smith (CHI, PF/C, us)

- Rate **37.1** · season 36.8 (17) → 38.4 (16) · L7 32.0 (2) · L15 42.0 (6) · L30 39.2 (11) → 42.1 (10) · projected 22.4
- ESPN: active
- **Role:** news on 28 Nov: "Smith is in the starting lineup for Saturday's game against the Pacers."
- News (28 Nov): Smith is in the starting lineup for Saturday's game against the Pacers.
- News (28 Nov): Smith is available for Saturday's game against the Pacers.
- **Research:** _pending_

### Dominick Barlow (PHI, PF/C, us)

- Rate **33.3** · role rate 42.2 · season 32.0 (5) · L7 38.0 (3) · L15 32.0 (5) · L30 32.0 (5)
- ESPN: active
- **Role:** started 2 of his last 2 games after 0 of 3 before; 24.0 min in his starts, against 18.2 for the season
- News (01 Dec): Barlow (back) is available and starting in Tuesday's game against the Grizzlies.
- News (30 Nov): Barlow (back) is listed as probable for Tuesday's game against Memphis.
- **Research:** _pending_

### Coby White (CHA, PG/SG, us)

- Rate **37.1** · role rate 33.2 · season 26.2 (12) · L7 48.0 (3) · L15 39.5 (6) · L30 26.2 (12) · projected 32.9
- ESPN: active
- **Minutes:** 29.0 min over his last 3 games against 23.1 for the season (+5.9)
- News (30 Nov): White totaled 32 points (11-20 FG, 7-12 3Pt, 3-4 FT), two rebounds and two assists in 31 minutes during Monday's 115-103 win over Washington.
- News (28 Nov): White posted 37 points (12-18 FG, 5-9 3Pt, 8-9 FT), three rebounds, four assists, three steals and one block across 31 minutes during Saturday's 118-116 loss to the Nets.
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

### Jock Landale (ATL, C, free agent)

- Rate **19.6** · season 16.8 (9) → 18.9 (8) · L7 — · L15 — · L30 18.0 (2)
- ESPN: out, ESPN est. 04 Dec (Right Toe Sprain, updated 2026-11-30)
- **Injury:** ESPN est. 04 Dec (Out, Right Toe Sprain, updated 30 Nov), but the news said on 30 Nov: "The team has yet to provide a timeline for his return, so he can be considered week-to-week until further notice."
- News (30 Nov): Landale (toe) is out for Tuesday's game against Miami.
- News (28 Nov): Landale (toe) has been ruled out for Sunday's game against the Knicks.
- **Research:** _pending_

### Isaiah Joe (DET, SG, free agent)

- Rate **37.4** · role rate 39.3 · season 28.3 (10) → 31.2 (9) · L7 45.5 (4) · L15 35.7 (7) · L30 35.7 (7) · projected 20.1
- ESPN: active
- **Role:** started 1 of his last 2 games after 1 of 8 before; 30.5 min in his starts, against 22.2 for the season
- **Role:** news on 30 Nov: "Joe is listed in the starting lineup for Monday's game against the Nuggets."
- **Minutes:** 30.3 min over his last 3 games against 24.2 for the season (+6.1)
- News (30 Nov): Joe ended with 18 points (6-13 FG, 4-10 3Pt, 2-2 FT), eight rebounds, 10 assists, two blocks and three steals over 31 minutes during Monday's 112-99 win over the Nuggets.
- News (30 Nov): Joe is listed in the starting lineup for Monday's game against the Nuggets.
- **Research:** _pending_

### Tre Jones (CHI, PG, free agent)

- Rate **30.8** · role rate 45.6 · season 25.6 (20) · L7 34.3 (3) · L15 31.9 (8) · L30 26.4 (14) · projected 25.8
- ESPN: active
- **Role:** started 1 of his last 2 games after 0 of 18 before; 36.0 min in his starts, against 20.2 for the season
- **Role:** news on 28 Nov: "Jones is in the starting lineup ahead of Saturday's game against the Pacers."
- **Minutes:** 25.3 min over his last 3 games against 20.2 for the season (+5.1)
- News (28 Nov): Jones is in the starting lineup ahead of Saturday's game against the Pacers.
- News (23 Nov): Jones finished with 16 points (4-12 G, 1-5 3Pt, 7-8 FT), four rebounds, nine assists, two steals and one block in 27 minutes during Monday's 122-108 victory over Cleveland.
- **Research:** _pending_

### Buddy Hield (CHI, SG/SF, free agent)

- Rate **27.1** · role rate 32.5 · season 22.3 (18) · L7 28.7 (3) · L15 30.0 (8) · L30 27.7 (12) · projected 16.9
- ESPN: active
- **Role:** started 2 of his last 2 games after 3 of 16 before; 28.6 min in his starts, against 19.6 for the season
- **Minutes:** 25.3 min over his last 3 games against 19.6 for the season (+5.7)
- News (29 Nov): Hield ended Saturday's 108-107 victory over the Pacers with 19 points (7-15 FG, 5-11 3Pt), six rebounds, eight assists, one block and one steal across 32 minutes.
- News (26 Nov): Hield posted nine points (3-7 FG, 3-6 3Pt), four rebounds, four assists and one steal over 27 minutes during Wednesday's 107-105 win over the Hornets.
- **Research:** _pending_

### Aday Mara (OKC, C, free agent)

- Rate **40.6** · season 29.5 (16) · L7 — · L15 50.0 (2) · L30 35.5 (10)
- ESPN: active
- **Minutes:** news on 01 Dec: "The rookie big man figures to resume a starting role and force Micah Peavy to the bench, but Mara could face a minutes restriction in his return to the floor."
- News (01 Dec): Mara (shin) is available for Wednesday's game against Brooklyn, Justin Martinez of The Oklahoman reports.
- News (29 Nov): Mara (shin) has been ruled out for Monday's game against the Nets.
- **Research:** _pending_

### Ousmane Dieng (MIL, SF, free agent)

- Rate **37.3** · role rate 20.7 · season 14.8 (12) · L7 50.0 (2) · L15 50.0 (2) · L30 21.0 (7)
- ESPN: active
- **Minutes:** 21.3 min over his last 3 games against 15.2 for the season (+6.2)
- **Note:** when Jaime Jaquez Jr. is out (now: **day-to-day, ESPN est. 02 Dec**): 57 FP in 28 min (Sat 28 Nov) and 43 FP in 31 min (Mon 30 Nov), the two games Jaquez missed with his right ankle. In his 10 games before that he averaged 7.7 FP in about 12 min. Myles Turner (right MCL) was also out in both, so part of the gain is his absence. *(Recorded 02 Dec; ESPN box scores, 28 and 30 Nov (council/gamelog.py).)*
- News (01 Dec): Dieng closed with 17 points (6-10 FG, 3-6 3Pt, 2-4 FT), seven rebounds, seven assists and one steal in 31 minutes during Monday's 132-125 win over the Spurs.
- News (29 Nov): Dieng had 13 points (5-7 FG, 3-5 3Pt), nine rebounds, nine assists, two blocks and one steal in 28 minutes during Saturday's 119-111 victory over the Thunder.
- **Research:** _pending_

### Caleb Wilson (CHI, SF, free agent)

- Rate **31.1** · role rate 26.1 · season 34.9 (10) · L7 — · L15 — · L30 27.2 (4) · projected 34.9
- ESPN: out, ESPN est. 13 Dec (Right Hand, updated 2026-11-12)
- **Minutes:** 23.0 min over his last 3 games against 30.7 for the season (−7.7)
- **Gap:** listed out, and no news in 5 days (ESPN est. 13 Dec)
- News (12 Nov): Wilson is undergoing surgery for a fractured right hand and will miss at least four to six weeks, Shams Charania of ESPN reports.
- News (11 Nov): Wilson won't return to Wednesday's game against the Spurs due to a right hand injury. He'll finish with 15 points (5-7 FG, 2-2 3Pt, 3-3 FT), five rebounds and one steal in 15 minutes.
- **Research:** _pending_

### Mikal Bridges (NY, SG/SF, free agent)

- Rate **30.2** · role rate 27.2 · season 22.7 (21) · L7 36.5 (4) · L15 28.6 (8) · L30 25.5 (15) · projected 32.8
- ESPN: active
- **Minutes:** 33.3 min over his last 3 games against 27.9 for the season (+5.4)
- News (25 Nov): Bridges posted 19 points (9-15 FG, 1-4 3Pt), eight rebounds, two assists and one block over 37 minutes during Wednesday's 121-102 victory over Cleveland.
- News (21 Nov): Bridges contributed 12 points (5-8 FG, 2-3 3Pt), two rebounds, three assists and one steal across 28 minutes during Saturday's 97-96 victory over the Trail Blazers.
- **Research:** _pending_

### Zach Edey (MEM, C, free agent)

- Rate **24.3** · role rate 17.9 · season 24.2 (16) · L7 19.5 (2) · L15 26.5 (6) · L30 24.6 (11) · projected 33.2
- ESPN: out, ESPN est. 02 Dec (Left Ankle Soreness, updated 2026-11-30)
- **Minutes:** 14.7 min over his last 3 games against 19.8 for the season (−5.1)
- News (30 Nov): Edey (ankle) has been ruled out for Tuesday's game against the 76ers.
- News (29 Nov): Edey (ankle) has been ruled out for Sunday's game against the Lakers.
- **Research:** _pending_

### Jaren Jackson Jr. (UTAH, PF/C, free agent)

- Rate **33.5** · season 27.0 (4) → 32.3 (3) · L7 — · L15 — · L30 — · projected 38.1
- ESPN: out, ESPN est. 14 Dec (Right Knee, updated 2026-10-27)
- **Gap:** listed out, and no news in 5 days (ESPN est. 14 Dec)
- News (27 Oct): Jackson has been diagnosed with a torn MCL in his right knee and will be sidelined for 6-to-8 weeks, per Shams Charania of ESPN.
- News (26 Oct): Jackson has been ruled out for the rest of Monday's game against the Grizzlies due to a right knee injury.
- **Research:** _pending_

### Jerami Grant (MEM, PF, free agent)

- Rate **22.6** · season 20.3 (15) → 21.6 (14) · L7 — · L15 14.3 (3) → 20.5 (2) · L30 21.6 (9) → 24.0 (8) · projected 27.0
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

### Victor Wembanyama (SA, C, Cream Abdul-Yammar)

- Rate **77.7** · season 73.5 (20) · L7 81.3 (3) · L15 80.8 (6) · L30 76.3 (14) · projected 60.5
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 30 Nov: "Wembanyama (back) has been ruled out for Monday's game against Milwaukee."
- News (01 Dec): Wembanyama (back) is not listed on the injury report for Wednesday's game against Toronto.
- News (30 Nov): Wembanyama (back) has been ruled out for Monday's game against Milwaukee.
- **Research:** _pending_

### Paolo Banchero (ORL, SF/PF, Dr White Slong)

- Rate **56.8** (small sample) · season 47.0 (2) → 65.0 (1) · L7 — · L15 — · L30 — · projected 39.0
- ESPN: out, ESPN est. 06 Dec (Right Ankle Sprain, updated 2026-11-29)
- **Injury:** ESPN est. 06 Dec (Out, Right Ankle Sprain, updated 29 Nov), but the news said on 29 Nov: "He was initially expected to miss between four and six weeks, and, barring any setbacks, it appears likely he'll return within that window."
- News (29 Nov): Banchero (ankle) has been participating in on-court work and remains "right on schedule," Jason Beede of the Orlando Sentinel reports.
- News (29 Nov): Banchero (ankle) has been ruled out for Sunday's game against Detroit.
- **Research:** _pending_

### Nickeil Alexander-Walker (ATL, PG/SG, Dr White Slong)

- Rate **29.8** · season 33.2 (20) · L7 25.3 (3) · L15 28.5 (6) · L30 34.1 (13) · projected 34.1
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 01 Dec: "Alexander-Walker is questionable for Tuesday's game against Miami due to an illness."
- News (01 Dec): Alexander-Walker (illness) is listed as available for Tuesday's game in Miami.
- News (01 Dec): Alexander-Walker is questionable for Tuesday's game against Miami due to an illness.
- **Research:** _pending_

### Ja Morant (POR, PG, Dr White Slong)

- Rate **32.0** · season 33.0 (6) · L7 31.5 (2) · L15 31.5 (2) · L30 31.5 (2) · projected 37.5
- ESPN: active
- **Role:** news on 29 Nov: "Morant will start Sunday's game against the Pelicans."
- **Minutes:** news on 29 Nov: "However, it wouldn't be shocking to see the 27-year-old point guard operate under a minutes restriction in his return to action."
- News (29 Nov): Morant recorded 24 points (9-17 FG, 2-6 3Pt, 4-4 FT), 10 assists, three rebounds, one steal and a block in 28 minutes during Sunday's 112-109 win over the Pelicans.
- News (29 Nov): Morant will start Sunday's game against the Pelicans.
- **Research:** _pending_

### Keyonte George (UTAH, PG/SG, Cream Abdul-Yammar)

- Rate **41.2** · role rate 42.1 · season 36.6 (21) · L7 45.7 (3) · L15 41.0 (8) · L30 37.6 (15) · projected 36.8
- ESPN: active
- **Minutes:** 39.0 min over his last 3 games against 33.9 for the season (+5.1)
- News (30 Nov): George racked up 32 points (12-21 FG, 7-12 3Pt, 1-2 FT), three rebounds, five assists, one block and two steals in 39 minutes during Sunday's 112-105 victory over the Suns.
- News (28 Nov): George notched 25 points (9-14 FG, 5-9 3Pt, 2-3 FT), four rebounds, four assists and a steal across 38 minutes in Friday's 120-107 loss to the Nuggets.
- **Research:** _pending_

### Ryan Rollins (MIL, PG/SG, Cream Abdul-Yammar)

- Rate **32.0** · role rate 35.1 · season 25.9 (20) · L7 37.5 (4) · L15 30.9 (7) · L30 26.8 (14) · projected 31.9
- ESPN: active
- **Minutes:** 34.0 min over his last 3 games against 25.1 for the season (+8.9)
- News (01 Dec): Rollins had 21 points (8-18 FG, 5-8 3Pt), seven rebounds, eight assists and one steal in 33 minutes during Monday's 132-125 win over the Spurs.
- News (29 Nov): Rollins amassed 28 points (9-17 FG, 7-12 3Pt, 3-4 FT), four rebounds, six assists and one steal over 38 minutes during Saturday's 119-111 win over the Thunder.
- **Research:** _pending_

## Other rosters: injury flags only

### Stephen Curry (GS, PG, Lauri Birds)

- Rate **49.2** · season 44.4 (10) → 49.2 (9) · L7 — · L15 — · L30 41.0 (5) → 51.0 (4) · projected 43.0
- ESPN: out, ESPN est. 07 Dec (Right Abdomen, updated 2026-11-30)
- **Injury:** ESPN est. 07 Dec (Out, Right Abdomen, updated 30 Nov), but the news said on 30 Nov: "Curry hasn't played since Nov. 11 due to an oblique abdominal tear, though he's progressing in his recovery and may need to miss just one more game."
- News (30 Nov): Curry is expected to join the Warriors in full practices at the end of the week and could return as soon as next Monday against the Pelicans, Nick Friedell of The Athletic reports.
- News (29 Nov): Curry (abdomen) told reporters he expects to return to play next week, Brett Siegel of ClutchPoints.com reports.
- **Research:** _pending_

### Dylan Harper (SA, PG/SG, Melbourne poopoo)

- Rate **33.0** · season 36.0 (17) · L7 33.0 (2) · L15 31.0 (3) · L30 36.2 (11) · projected 32.3
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 30 Nov: "Harper has been ruled out for Monday's game against Milwaukee due to left hip external rotator management."
- News (01 Dec): Harper (hip) has been removed from the injury report ahead of Wednesday's game against the Raptors.
- News (30 Nov): Harper has been ruled out for Monday's game against Milwaukee due to left hip external rotator management.
- **Research:** _pending_

## Sources

- ESPN fantasy player news (`site.api.espn.com/apis/fantasy/v2/games/fba/news/players`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-12-02 07:16 UTC.
