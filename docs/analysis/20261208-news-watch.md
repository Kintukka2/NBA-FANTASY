# News watch: 08 Dec 2026

- Generated 2026-12-08 05:46 UTC by `council/news_watch.py`. This is **data, not a verdict**: each flag is a question for the research step.
- **Scope:** 14 on our roster, 46 free agents and waiver players (the top 40 by rate, and injured ones worth 25+ FP/g last season or on projection), and 97 on other teams' rosters (injury flags only, except this week's and next week's opponents: Cream Abdul-Yammar, Team Nic Kerr). News is ESPN's fantasy feed (RotoWire's notes); role, minutes and rest read the last 4 days.
- **Flags:** 30 players. *injury*: ESPN's label or date disagrees with the news; *role*: into or out of the starting lineup; *minutes*: last 3 games 5+ min off the season, or a minutes limit; *rest*: a back-to-back in the next 7 days with a rest signal; *gap*: out with no date, or no news in 5 days.
- **Rate** is the v2 rate (`council/gamelog.py`). **Role rate** is FP per minute this season (games cut short left out) times his minutes in the new role. The plans use it only once the research confirms the role and records it in `council/news_overrides.csv`.

## Overrides (`council/news_overrides.csv`)

| Player | Kind | Value | Until | Source | State |
|---|---|---|---|---|---|
| Charles Bassey (34.7 ‡ (24.8)) | role | 24 | 2026-12-13 | [link](https://sports.yahoo.com/nba/articles/steve-kerr-addresses-warriors-look-221429191.html) | in force |
| Jaren Jackson Jr. (33.3) | return | 2026-12-09 | — | [link](https://sports.ksl.com/nba/utah-jazz/utah-jazz-bucks-young-win/579444) | in force |
| Kon Knueppel (33.5 †) | return | 2026-12-14 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf) | in force |
| Kel'el Ware (42.0 ‡ (35.0)) | role | 29 | 2026-12-19 | [link](https://sports.yahoo.com/nba/articles/bucks-brutal-myles-turner-injury-170900146.html) | in force |
| Scotty Pippen Jr. (18.7) | return | 2026-12-12 | — | [link](https://550thezone.iheart.com/content/2026-12-05-grizzlies-vs-trail-blazers-injury-report-dec-5/) | in force |
| CJ McCollum (30.4) | return | 2026-12-16 | — | [link](https://www.nbcsports.com/nba/news/rough-hawks-injury-news-cj-mccollum-out-4-weeks-calf-strain-asa-newell-likely-out-for-season-toe) | in force |
| Kawhi Leonard (45.0 †) | return | 2026-12-14 | — | [link](https://www.tsn.ca/nba/article/raptors-leonard-expected-to-be-cleared-for-live-contact-this-week/) | in force |
| Buddy Hield (31.9 ‡ (22.9)) | role | 28 | 2026-12-09 | [link](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-practicing-but-wont-play-monday/) | in force |
| Dejounte Murray (31.2) | return | 2026-12-10 | — | [link](https://arizonasports.com/nba/phoenix-suns/dejounte-murray-out-rockets) | in force |
| Caleb Wilson (34.3) | return | 2026-12-16 | — | [link](https://heavy.com/sports/nba/chicago-bulls/caleb-wilson-injury-news-return-nears/) | in force |
| Joan Beringer (20.3 ‡ (22.5)) | role | 16 | 2026-12-13 | [link](https://www.espn.com/nba/boxscore/_/gameId/401937100) | in force |
| Evan Mobley (39.0) | return | 2026-12-07 | — | [link](https://www.nba.com/cavaliers/news/releases-mobley-tomlin-status-update-261130) | expired: remove it |
| Jock Landale (20.6) | return | 2026-12-07 | — | [link](https://www.rotowire.com/basketball/headlines/jock-landale-injury-listed-out-for-tuesday-541749) | expired: remove it |
| Jerami Grant (23.5) | return | 2026-12-08 | — | [link](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49) | expired: remove it |
| RJ Barrett (34.8) | return | 2026-12-07 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf) | expired: remove it |
| Norman Powell (30.4) | return | 2026-12-08 | — | [link](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-practicing-but-wont-play-monday/) | expired: remove it |
| Julian Reese (15.2) | sit | 2026-12-07 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf) | expired: remove it |

## Summary

| Player | NBA | League | Flags | Rate | Role rate | ESPN status |
|---|---|---|---|---:|---:|---|
| **Kawhi Leonard** | TOR | us | injury | 45.0 † | — | out, ESPN est. 13 Dec |
| **Kel'el Ware** | MIL | us | role, minutes | 35.0 | 40.6 | active |
| **Coby White** | CHA | us | minutes | 28.5 | 33.8 | active |
| **Scottie Barnes** | TOR | us | rest | 54.5 | — | active |
| **Trey Murphy III** | NO | us | rest | 36.1 | — | active |
| **Paul George** | BOS | us | rest | 34.4 | — | active |
| **Jalen Smith** | CHI | us | rest | 31.7 | — | active |
| **Jalen Duren** | DET | us | gap | 43.4 † | — | out, ESPN est. 10 Dec |
| **Caleb Wilson** | CHI | free agent | injury, gap | 34.3 | — | out, ESPN est. 13 Dec |
| **Kon Knueppel** | CHA | free agent | injury, gap | 33.5 † | — | out, ESPN est. 12 Dec |
| **Jaren Jackson Jr.** | UTAH | free agent | injury, gap | 33.3 | — | out, ESPN est. 14 Dec |
| **Anthony Black** | ORL | free agent | role | 30.2 | 32.5 | active |
| **Isaiah Joe** | DET | free agent | role, minutes | 29.7 | 39.0 | active |
| **Tre Jones** | CHI | free agent | role | 28.4 | 38.2 | active |
| **Dominick Barlow** | PHI | free agent | role, minutes | 27.9 | 39.9 | active |
| **Peyton Watson** | CLE | free agent | rest | 28.2 | — | active |
| **Neemias Queta** | BOS | free agent | rest | 28.0 | — | active |
| **Collin Murray-Boyles** | TOR | waivers | rest | 27.2 | — | active |
| **Julian Reese** | NO | free agent | rest | 15.2 | — | day-to-day, ESPN est. 11 Dec |
| **Zach LaVine** | SAC | free agent | gap | 30.5 | — | out, ESPN est. 16 Dec |
| **CJ McCollum** | ATL | free agent | gap | 30.4 | — | out, ESPN est. 19 Dec |
| **Luka Doncic** | LAL | Team Nic Kerr | injury | 58.8 | — | active |
| **Bones Hyland** | MIN | Team Nic Kerr | minutes | 25.3 | 35.9 | active |
| **Victor Wembanyama** | SA | Cream Abdul-Yammar | rest | 70.5 | — | active |
| **Immanuel Quickley** | TOR | Cream Abdul-Yammar | rest | 37.0 | — | active |
| **James Harden** | CLE | Team Nic Kerr | rest | 36.9 | — | active |
| **Paolo Banchero** | ORL | Dr White Slong | injury | 41.8 † | — | out, ESPN est. 14 Dec |
| **Evan Mobley** | CLE | Matt Wright's Foxies | injury, gap | 39.0 | — | out, ESPN est. 10 Dec |
| **Anthony Edwards** | MIN | Melbourne poopoo | gap | 48.6 | — | out, ESPN est. 21 Dec |
| **Cameron Boozer** | MEM | Lauri Birds | gap | 38.3 | — | out, ESPN est. 21 Dec |

† Small sample: the rate rests on 2 games or fewer this season (after any game cut short is left out).

## Our roster

### Kawhi Leonard (45.0 †) (TOR, SF/PF, us)

- Rate **45.0** (small sample) · season 40.0 (2) · L7 — · L15 — · L30 — · projected 45.8
- ESPN: out, ESPN est. 13 Dec (Left Knee Inflammation, updated 2026-12-04)
- **Injury:** ESPN est. 13 Dec (Out, Left Knee Inflammation, updated 04 Dec), but the news said on 04 Dec: "Leonard (knee) is expected to return in the coming weeks, per Shams Charania of ESPN."
- News (04 Dec): Leonard (knee) is expected to return in the coming weeks, per Shams Charania of ESPN.
- News (01 Dec): Leonard (knee) is anticipated to be cleared for live contact this week, Blake Murphy of Sportsnet.ca reports.
- **Research:** _pending_

### Kel'el Ware (42.0 ‡ (35.0)) (MIL, C, us)

- Rate **35.0** · role rate 40.6 · season 30.2 (24) → 31.4 (23) · L7 53.0 (3) · L15 46.6 (7) · L30 34.3 (15) → 36.6 (14) · projected 33.8
- ESPN: active
- **Role:** started 2 of his last 2 games after 3 of 22 before; 28.0 min in his starts, against 21.1 for the season
- **Minutes:** 30.3 min over his last 3 games against 21.7 for the season (+8.7)
- News (07 Dec): Ware ended with eight points (4-10 FG, 0-5 3Pt), nine rebounds, one assist and two steals over 32 minutes during Sunday's 136-109 loss to the Jazz.
- News (03 Dec): Ware produced 18 points (7-9 FG, 0-1 3Pt, 4-4 FT), 13 rebounds, two assists, two blocks and three steals over 30 minutes during Wednesday's 114-103 win over the Knicks.
- **Research:** _pending_

### Coby White (28.5) (CHA, PG/SG, us)

- Rate **28.5** · role rate 33.8 · season 26.4 (14) · L7 31.7 (3) · L15 38.0 (6) · L30 32.5 (11) · projected 32.9
- ESPN: active
- **Minutes:** 30.7 min over his last 3 games against 24.1 for the season (+6.5)
- News (07 Dec): White (back) is available for Monday's game against the Raptors.
- News (06 Dec): White (back) is listed as questionable for Monday's game in Toronto.
- **Research:** _pending_

### Scottie Barnes (54.5) (TOR, SG/SF, us)

- Rate **54.5** · season 54.2 (16) · L7 76.5 (2) · L15 70.4 (5) · L30 62.5 (8) · projected 43.7
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 17–18 Nov back-to-back, playing the games either side; sat the second night of the 01–02 Dec back-to-back, playing the games either side
- News (07 Dec): Barnes collected 54 points (23-38 FG, 1-3 3Pt, 7-10 FT), seven rebounds, seven assists and one block in 39 minutes during Monday's 117-111 win over Charlotte.
- News (05 Dec): Barnes (knee/elbow) will play in Monday's game against the Hornets, Vivek Jacob of the Raptors' official site reports.
- **Research:** _pending_

### Trey Murphy III (36.1) (NO, SG/SF, us)

- Rate **36.1** · season 33.7 (15) · L7 28.0 (2) · L15 37.6 (5) · L30 38.6 (7) · projected 36.8
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 20–21 Nov back-to-back, playing the games either side; sat the second night of the 29–30 Nov back-to-back, playing the games either side
- News (02 Dec): Murphy logged 21 points (6-17 FG, 3-10 3Pt, 6-8 FT), six rebounds, three assists and one steal over 35 minutes during the Pelicans' 129-123 win over the Lakers on Wednesday.
- News (02 Dec): Murphy (knees) is available for Wednesday's game against the Lakers.
- **Research:** _pending_

### Paul George (34.4) (BOS, SF/PF, us)

- Rate **34.4** · season 37.6 (19) · L7 30.0 (2) · L15 29.2 (5) · L30 35.3 (11) · projected 38.5
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 01–02 Nov back-to-back, playing the games either side; sat the second night of the 10–11 Nov back-to-back, playing the games either side; sat the second night of the 21–22 Nov back-to-back, playing the games either side; sat the second night of the 29–30 Nov back-to-back, playing the games either side
- News (05 Dec): George posted 16 points (5-12 FG, 0-5 3Pt, 6-7 FT), 10 rebounds and three assists across 34 minutes during Saturday's 117-103 win over Detroit.
- News (02 Dec): George notched 21 points (8-18 FG, 3-8 3Pt, 2-2 FT), one rebound, five assists and one steal in 33 minutes during Wednesday's 105-99 win over Charlotte.
- **Research:** _pending_

### Jalen Smith (31.7) (CHI, PF/C, us)

- Rate **31.7** · season 35.1 (19) · L7 27.3 (3) · L15 33.0 (6) · L30 39.3 (11) · projected 22.4
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (04 Dec): Smith totaled 13 points (5-9 FG, 2-5 3Pt, 1-2 FT), 10 rebounds, four assists, one block and one steal over 26 minutes during Thursday's 116-104 loss to the Cavaliers.
- News (02 Dec): Smith ended with 26 points (10-15 FG, 6-10 3Pt), one rebound and four assists over 31 minutes during Tuesday's 123-117 victory over New York.
- **Research:** _pending_

### Jalen Duren (43.4 †) (DET, C, us)

- Rate **43.4** (small sample) · season 33.5 (2) → 44.0 (1) · L7 — · L15 — · L30 — · projected 42.2
- ESPN: out, ESPN est. 10 Dec (Left Ankle Sprain, updated 2026-12-02)
- **Gap:** listed out, and no news in 5 days (ESPN est. 10 Dec)
- News (02 Dec): Duren is expected to remain sidelined for at least one more week after suffering a left ankle sprain during his rehab for a right hamstring strain, Brett Siegel of ClutchPoints.com reports.
- News (01 Dec): Duren (hamstring) has been ruled out for Wednesday's game against the Grizzlies.
- **Research:** _pending_

## Free agents and waivers

### Caleb Wilson (34.3) (CHI, SF, free agent)

- Rate **34.3** · season 34.9 (10) → 35.9 (9) · L7 — · L15 — · L30 25.0 (2) → 24.0 (1) · projected 34.9
- ESPN: out, ESPN est. 13 Dec (Right Hand, updated 2026-11-12)
- **Injury:** ESPN est. 13 Dec (Out, Right Hand, updated 12 Nov), but the news said on 12 Nov: "Wilson is undergoing surgery for a fractured right hand and will miss at least four to six weeks, Shams Charania of ESPN reports."
- **Gap:** listed out, and no news in 5 days (ESPN est. 13 Dec)
- News (12 Nov): Wilson is undergoing surgery for a fractured right hand and will miss at least four to six weeks, Shams Charania of ESPN reports.
- News (11 Nov): Wilson won't return to Wednesday's game against the Spurs due to a right hand injury. He'll finish with 15 points (5-7 FG, 2-2 3Pt, 3-3 FT), five rebounds and one steal in 15 minutes.
- **Research:** _pending_

### Kon Knueppel (33.5 †) (CHA, SG/SF, free agent)

- Rate **33.5** (small sample) · season -2.0 (1) → — · L7 — · L15 — · L30 — · projected 35.2
- ESPN: out, ESPN est. 12 Dec (Left Hamstring Strain, updated 2026-11-08)
- **Injury:** ESPN est. 12 Dec (Out, Left Hamstring Strain, updated 08 Nov), but the news said on 08 Nov: "Knueppel (hamstring) was diagnosed with a left hamstring strain Sunday and will be re-evaluated in four weeks."
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (08 Nov): Knueppel (hamstring) was diagnosed with a left hamstring strain Sunday and will be re-evaluated in four weeks.
- News (05 Nov): Knueppel (hamstring) is out for Friday's game against the Celtics.
- **Research:** _pending_

### Jaren Jackson Jr. (33.3) (UTAH, PF/C, free agent)

- Rate **33.3** · season 27.0 (4) → 32.3 (3) · L7 — · L15 — · L30 — · projected 38.1
- ESPN: out, ESPN est. 14 Dec (Right Knee, updated 2026-10-27)
- **Injury:** ESPN est. 14 Dec (Out, Right Knee, updated 27 Oct), but the news said on 27 Oct: "Jackson has been diagnosed with a torn MCL in his right knee and will be sidelined for 6-to-8 weeks, per Shams Charania of ESPN."
- **Gap:** listed out, and no news in 5 days (ESPN est. 14 Dec)
- News (27 Oct): Jackson has been diagnosed with a torn MCL in his right knee and will be sidelined for 6-to-8 weeks, per Shams Charania of ESPN.
- News (26 Oct): Jackson has been ruled out for the rest of Monday's game against the Grizzlies due to a right knee injury.
- **Research:** _pending_

### Anthony Black (30.2) (ORL, PG/SG, free agent)

- Rate **30.2** · role rate 32.5 · season 33.4 (17) · L7 29.5 (2) · L15 21.6 (5) · L30 33.2 (12) · projected 28.2
- ESPN: active
- **Role:** came off the bench in his last 2 games after starting 13 of 15; 31.0 min in those 2, against 31.8 for the season
- News (03 Dec): Black produced 11 points (3-12 FG, 0-3 3Pt, 5-6 FT), eight rebounds and eight assists over 32 minutes during Wednesday's 104-96 win over the Mavericks.
- News (29 Nov): Black won't start Sunday's game against Detroit.
- **Research:** _pending_

### Isaiah Joe (29.7) (DET, SG, free agent)

- Rate **29.7** · role rate 39.0 · season 29.0 (12) → 31.5 (11) · L7 45.7 (3) · L15 41.1 (7) · L30 35.0 (9) · projected 20.1
- ESPN: active
- **Role:** started 2 of his last 2 games after 2 of 10 before; 32.2 min in his starts, against 24.2 for the season
- **Minutes:** 33.0 min over his last 3 games against 26.0 for the season (+7.0)
- News (05 Dec): Joe delivered 21 points (8-16 FG, 5-9 3Pt), a rebound and three steals across 32 minutes during Saturday's 117-103 loss to the Celtics.
- News (02 Dec): Joe finished Wednesday's 97-89 victory over the Grizzlies with 15 points (4-11 FG, 4-10 3Pt, 3-3 FT), one assist and four steals in 36 minutes.
- **Research:** _pending_

### Tre Jones (28.4) (CHI, PG, free agent)

- Rate **28.4** · role rate 38.2 · season 25.9 (22) · L7 28.3 (3) · L15 30.9 (7) · L30 27.1 (14) · projected 25.8
- ESPN: active
- **Role:** started 1 of his last 2 games after 1 of 20 before; 30.0 min in his starts, against 20.4 for the season
- **Role:** news on 07 Dec: "Jones will start Monday's game against Brooklyn."
- News (07 Dec): Jones will start Monday's game against Brooklyn.
- News (04 Dec): Jones totaled 13 points (5-11 FG, 0-4 3Pt, 3-4 FT), four rebounds, one assist and one steal in 19 minutes during Thursday's 116-104 loss to the Cavaliers.
- **Research:** _pending_

### Dominick Barlow (27.9) (PHI, PF/C, free agent)

- Rate **27.9** · role rate 39.9 · season 31.7 (6) · L7 36.5 (2) · L15 33.2 (5) · L30 31.7 (6)
- ESPN: active
- **Role:** started 2 of his last 2 games after 1 of 4 before; 24.3 min in his starts, against 19.3 for the season
- **Role:** news on 04 Dec: "Barlow is in the starting lineup for Friday's game against the Hawks, Ky Carlin of USA Today reports."
- **Minutes:** 24.3 min over his last 3 games against 19.3 for the season (+5.0)
- News (04 Dec): Barlow is in the starting lineup for Friday's game against the Hawks, Ky Carlin of USA Today reports.
- News (03 Dec): Barlow (back) is off the injury report for Friday's game against the Hawks, Adam Aaronson of PhillyVoice.com reports.
- **Research:** _pending_

### Peyton Watson (28.2) (CLE, SF/PF, free agent)

- Rate **28.2** · season 27.3 (19) · L7 34.0 (3) · L15 32.3 (6) · L30 27.5 (12) · projected 29.3
- ESPN: active
- **Rest:** back-to-back Tue 15–Wed 16 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (06 Dec): Watson posted 18 points (7-13 FG, 4-7 3Pt, 0-2 FT), four rebounds and four steals in 31 minutes during Sunday's 118-105 loss to the Magic.
- News (04 Dec): Watson posted 18 points (7-15 FG, 1-6 3Pt, 3-3 FT), four rebounds, two assists, two blocks and one steal in 28 minutes during Thursday's 116-104 victory over Chicago.
- **Research:** _pending_

### Neemias Queta (28.0) (BOS, C, free agent)

- Rate **28.0** · season 27.3 (22) · L7 17.7 (3) · L15 27.0 (7) · L30 29.5 (13) · projected 27.2
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 15–16 Nov back-to-back, playing the games either side
- News (07 Dec): Queta supplied 10 points (4-7 FG, 1-1 3Pt, 1-1 FT), six rebounds, two assists and one steal in 19 minutes before fouling out of Saturday's 117-103 victory over the Pistons.
- News (01 Dec): Queta provided 12 points (5-8 FG, 2-3 FT), four rebounds and two assists in 21 minutes during Monday's 125-101 victory over the Mavericks.
- **Research:** _pending_

### Collin Murray-Boyles (27.2) (TOR, PF, waivers)

- Rate **27.2** · season 25.6 (19) → 26.9 (18) · L7 26.5 (2) · L15 30.0 (5) · L30 26.6 (10) → 29.3 (9) · projected 24.8
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 01–02 Dec back-to-back, playing the games either side
- News (05 Dec): Murray-Boyles is now fully healthy after getting kicked in the shin during Tuesday's loss to the Rockets, Vivek Jacob of the Raptors' official site reports.
- News (02 Dec): Murray-Boyles (shin) is out for Wednesday's game against the Spurs, Josh Lewenberg of TSN.ca reports.
- **Research:** _pending_

### Julian Reese (15.2) (NO, PF, free agent)

- Rate **15.2** · season 4.3 (6) · L7 — · L15 — · L30 4.6 (5)
- ESPN: day-to-day, ESPN est. 11 Dec (Right Knee, updated 2026-11-25)
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (16 Nov): The Pelicans transferred Reese from the G League's Laketown Squadron, and he will be available for New Orleans' game against the Warriors on Monday.
- News (24 Sep): Reese agreed to a two-way contract with the Pelicans on Thursday, Keith Smith of Spotrac.com reports.
- **Research:** _pending_

### Zach LaVine (30.5) (SAC, SG/SF, free agent)

- Rate **30.5** · season 32.6 (16) · L7 — · L15 32.0 (1) · L30 33.0 (7) · projected 32.0
- ESPN: out, ESPN est. 16 Dec (Right Knee Soreness, updated 2026-12-02)
- **Gap:** listed out, and no news in 5 days (ESPN est. 16 Dec)
- News (02 Dec): LaVine (knee) remains sidelined for at least two more weeks after an MRI revealed patellofemoral pain, James Ham of ESPN 1320 Sacramento reports.
- News (01 Dec): LaVine (knee) is listed as out for Wednesday's game versus Phoenix.
- **Research:** _pending_

### CJ McCollum (30.4) (ATL, PG/SG, free agent)

- Rate **30.4** · season 28.9 (14) · L7 — · L15 — · L30 36.2 (4) · projected 32.4
- ESPN: out, ESPN est. 19 Dec (Left Calf Strain, updated 2026-11-17)
- **Gap:** listed out, and no news in 5 days (ESPN est. 19 Dec)
- News (17 Nov): McCollum (calf) will miss at least four weeks, per Brad Rowland of the Locked On Podcast Network.
- News (16 Nov): McCollum closed Sunday's 113-106 victory over the Bucks with 20 points (5-10 FG, 1-3 3Pt, 9-9 FT), four rebounds, two assists and four steals across 30 minutes.
- **Research:** _pending_

## Opponents: this week and next

### Luka Doncic (58.8) (LAL, PG, Team Nic Kerr)

- Rate **58.8** · season 60.9 (21) · L7 62.0 (3) · L15 58.0 (6) · L30 55.3 (12) · projected 60.6
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 06 Dec: "Doncic (undisclosed) exited Sunday's game against the Thunder, Law Murray of The Athletic reports."
- News (06 Dec): Doncic finished with 27 points (8-22 FG, 3-10 3Pt, 8-10 FT), 10 rebounds, eight assists and one steal across 37 minutes in Sunday's 117-113 win over the Thunder.
- News (06 Dec): Doncic (leg) returned to Sunday's game versus Oklahoma City, Benjamin Royer of The Orange County Register reports.
- **Research:** _pending_

### Bones Hyland (25.3) (MIN, PG, Team Nic Kerr)

- Rate **25.3** · role rate 35.9 · season 24.0 (24) · L7 43.7 (3) · L15 34.6 (7) · L30 28.2 (14) · projected 17.1
- ESPN: active
- **Minutes:** 25.0 min over his last 3 games against 16.7 for the season (+8.3)
- News (07 Dec): Hyland closed with 17 points (6-12 FG, 3-7 3Pt, 2-2 FT), five rebounds, four assists, one block and two steals over 28 minutes during Sunday's 105-104 victory over the Clippers.
- News (02 Dec): Hyland contributed 16 points (5-13 FG, 3-6 3Pt, 3-6 FT), five rebounds, eight assists and two steals across 22 minutes during Tuesday's 113-104 victory over the Trail Blazers.
- **Research:** _pending_

### Victor Wembanyama (70.5) (SA, C, Cream Abdul-Yammar)

- Rate **70.5** · season 73.2 (22) · L7 70.0 (2) · L15 76.8 (5) · L30 75.5 (13) · projected 60.5
- ESPN: active
- **Rest:** back-to-back Tue 15–Wed 16 Dec; sat the second night of the 29–30 Nov back-to-back, playing the games either side
- News (05 Dec): Wembanyama erupted for 40 points (13-21 FG, 3-7 3Pt, 11-13 FT), six rebounds, two assists, one steal and two blocks over 36 minutes in Friday's 129-122 win over the Mavs.
- News (02 Dec): Wembanyama ended with 34 points (11-19 FG, 3-5 3Pt, 9-10 FT), 11 rebounds, five assists, two steals and two blocks over 35 minutes in Wednesday's 120-109 win over Toronto.
- **Research:** _pending_

### Immanuel Quickley (37.0) (TOR, PG/SG, Cream Abdul-Yammar)

- Rate **37.0** · season 37.2 (19) · L7 30.0 (2) · L15 42.0 (5) · L30 38.6 (11) · projected 34.9
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; news on 05 Dec: "Quickley is set to return to action after sitting out Wednesday's loss to the Spurs in the second leg of a back-to-back set."; sat the second night of the 01–02 Dec back-to-back, playing the games either side
- News (05 Dec): Quickley (foot) is good to go for Monday's game against the Hornets, Vivek Jacob of the Raptors' official site reports.
- News (02 Dec): Quickley has been ruled out for Wednesday's game against San Antonio due to right plantar fasciitis injury management, Esfandiar Baraheni of The Athletic reports.
- **Research:** _pending_

### James Harden (36.9) (CLE, PG/SG, Team Nic Kerr)

- Rate **36.9** · season 34.6 (21) · L7 30.0 (2) · L15 29.8 (5) · L30 36.8 (12) · projected 42.1
- ESPN: active
- **Rest:** back-to-back Tue 15–Wed 16 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (06 Dec): Harden ended with 12 points (4-17 FG, 4-11 3Pt), five rebounds and five assists in 35 minutes during Sunday's 118-105 loss to Orlando.
- News (04 Dec): Harden accumulated 19 points (5-10 FG, 4-7 3Pt, 5-7 FT), five rebounds, nine assists and one steal over 32 minutes during Thursday's 116-104 victory over the Bulls.
- **Research:** _pending_

## Other rosters: injury flags only

### Paolo Banchero (41.8 †) (ORL, SF/PF, Dr White Slong)

- Rate **41.8** (small sample) · season 47.0 (2) · L7 — · L15 — · L30 — · projected 39.0
- ESPN: out, ESPN est. 14 Dec (Right Ankle Sprain, updated 2026-12-04)
- **Injury:** ESPN est. 14 Dec (Out, Right Ankle Sprain, updated 04 Dec), but the news said on 04 Dec: "Banchero (ankle) is "progressing well" in his recovery and has done some on-court work, though head coach Sean Sweeney said Friday that he's still without a timetable to return, Jason Beede of the Orlando Sentinel reports."
- News (04 Dec): Banchero (ankle) is "progressing well" in his recovery and has done some on-court work, though head coach Sean Sweeney said Friday that he's still without a timetable to return, Jason Beede of the Orlando Sentinel reports.
- News (29 Nov): Banchero (ankle) has been participating in on-court work and remains "right on schedule," Jason Beede of the Orlando Sentinel reports.
- **Research:** _pending_

### Evan Mobley (39.0) (CLE, PF/C, Matt Wright's Foxies)

- Rate **39.0** · season 39.9 (12) · L7 — · L15 — · L30 25.3 (3) · projected 43.3
- ESPN: out, ESPN est. 10 Dec (Left Toe Sprain, updated 2026-11-30)
- **Injury:** ESPN est. 10 Dec (Out, Left Toe Sprain, updated 30 Nov), but the news said on 30 Nov: "Mobley (toe) has been cleared for full basketball activities and is expected to progress toward a return to play over the next 1-2 weeks."
- **Gap:** listed out, and no news in 5 days (ESPN est. 10 Dec)
- News (30 Nov): Mobley (toe) has been cleared for full basketball activities and is expected to progress toward a return to play over the next 1-2 weeks.
- News (16 Nov): Mobley will receive treatment and participate in rehab after the team confirmed a diagnosis of a left great toe sprain, and he'll be re-evaluated in the next 7-to-10 days.
- **Research:** _pending_

### Anthony Edwards (48.6) (MIN, SG/SF, Melbourne poopoo)

- Rate **48.6** · season 52.5 (4) · L7 — · L15 — · L30 — · projected 47.2
- ESPN: out, ESPN est. 21 Dec (Right Knee Surgery, updated 2026-10-29)
- **Gap:** listed out, and no news in 5 days (ESPN est. 21 Dec)
- News (29 Oct): Edwards underwent a successful arthroscopic procedure on his right knee Thursday, the Timberwolves announced.
- News (27 Oct): Edwards will undergo arthroscopic right knee surgery and is expected to miss up to two months, Shams Charania of ESPN reports.
- **Research:** _pending_

### Cameron Boozer (38.3) (MEM, PF, Lauri Birds)

- Rate **38.3** · season 38.9 (16) · L7 — · L15 — · L30 44.9 (7) · projected 34.3
- ESPN: out, ESPN est. 21 Dec (Right Ankle Sprain, updated 2026-11-23)
- **Gap:** listed out, and no news in 5 days (ESPN est. 21 Dec)
- News (23 Nov): Boozer (ankle) will be re-evaluated in four weeks, Brett Siegel of ClutchPoints.com reports.
- News (22 Nov): Boozer (ankle) won't play in Monday's game against the Hornets.
- **Research:** _pending_

## Sources

- ESPN fantasy player news (`site.api.espn.com/apis/fantasy/v2/games/fba/news/players`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-12-08 05:46 UTC.
