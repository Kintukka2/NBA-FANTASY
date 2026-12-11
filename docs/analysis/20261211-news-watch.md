# News watch: 11 Dec 2026

- Generated 2026-12-11 07:46 UTC by `council/news_watch.py`. This is **data, not a verdict**: each flag is a question for the research step.
- **Scope:** 14 on our roster, 46 free agents and waiver players (the top 40 by rate, and injured ones worth 25+ FP/g last season or on projection), and 97 on other teams' rosters (injury flags only, except this week's and next week's opponents: Cream Abdul-Yammar, Team Nic Kerr). News is ESPN's fantasy feed (RotoWire's notes); role, minutes and rest read the last 4 days.
- **Flags:** 30 players. *injury*: ESPN's label or date disagrees with the news; *role*: into or out of the starting lineup; *minutes*: last 3 games 5+ min off the season, or a minutes limit; *rest*: a back-to-back in the next 7 days with a rest signal; *gap*: out with no date, or no news in 5 days.
- **Rate** is the v2 rate (`council/gamelog.py`). **Role rate** is FP per minute this season (games cut short left out) times his minutes in the new role. The plans use it only once the research confirms the role and records it in `council/news_overrides.csv`.

## Overrides (`council/news_overrides.csv`)

| Player | Kind | Value | Until | Source | State |
|---|---|---|---|---|---|
| Kon Knueppel (33.5 †) | return | 2026-12-14 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf) | in force |
| Kel'el Ware (42.7 ‡ (34.3)) | role | 30 | 2026-12-22 | [link](https://hoopsrumors.com/2026/12/fischers-latest-green-mathurin-turner-lopez-love-warriors.html) | in force |
| CJ McCollum (30.4) | return | 2026-12-16 | — | [link](https://www.nbcsports.com/nba/news/rough-hawks-injury-news-cj-mccollum-out-4-weeks-calf-strain-asa-newell-likely-out-for-season-toe) | in force |
| Kawhi Leonard (45.0 †) | return | 2026-12-14 | — | [link](https://www.tsn.ca/nba/article/raptors-leonard-expected-to-be-cleared-for-live-contact-this-week/) | in force |
| Caleb Wilson (34.3) | return | 2026-12-16 | — | [link](https://heavy.com/sports/nba/chicago-bulls/caleb-wilson-injury-news-return-nears/) | in force |
| Joan Beringer (20.3 ‡ (22.5)) | role | 16 | 2026-12-13 | [link](https://www.espn.com/nba/boxscore/_/gameId/401937100) | in force |
| Cameron Boozer (38.3) | return | 2026-12-22 | — | [link](https://www.nba.com/news/memphis-cameron-boozer-to-miss-at-least-a-month-with-sprained-right-ankle) | in force |
| Anthony Black (31.3 ‡ (29.5)) | role | 30 | 2026-12-22 | [link](https://www.cbssports.com/fantasy/basketball/news/magics-anthony-black-flirts-with-triple-double-off-bench/) | in force |
| Zach LaVine (30.5) | return | 2026-12-17 | — | [link](https://www.hoopsrumors.com/2026/12/zach-lavine-to-be-reevaluated-in-two-weeks-for-pain-in-right-knee.html) | in force |
| Dejounte Murray (30.6) | return | 2026-12-10 | — | [link](https://arizonasports.com/nba/phoenix-suns/dejounte-murray-out-rockets) | expired: remove it |
| Norman Powell (29.1) | return | 2026-12-10 | — | [link](https://clutchpoints.com/nba/chicago-bulls/bulls-news-tiago-splitter-target-date-norman-powell-return) | expired: remove it |

## Summary

| Player | NBA | League | Flags | Rate | Role rate | ESPN status |
|---|---|---|---|---:|---:|---|
| **Jalen Duren** | DET | us | injury | 43.4 † | — | out, ESPN est. 16 Dec |
| **Kel'el Ware** | MIL | us | role, minutes | 34.3 | 39.8 | active |
| **Dejounte Murray** | PHX | us | role, minutes | 30.6 | 24.7 | active |
| **Coby White** | CHA | us | minutes | 30.0 | 35.4 | active |
| **Dominick Barlow** | PHI | us | minutes | 28.1 | 41.5 | active |
| **Scottie Barnes** | TOR | us | rest | 55.7 | — | active |
| **Trey Murphy III** | NO | us | rest | 36.3 | — | active |
| **Paul George** | BOS | us | rest | 33.3 | — | active |
| **Jalen Smith** | CHI | us | rest | 31.2 | — | active |
| **Kon Knueppel** | CHA | free agent | injury | 33.5 † | — | out, ESPN est. 18 Dec |
| **Zach LaVine** | SAC | free agent | injury, gap | 30.5 | — | out, ESPN est. 16 Dec |
| **Anthony Black** | ORL | free agent | role, rest | 29.5 | 28.7 | active |
| **Norman Powell** | CHI | free agent | role, minutes | 29.1 | — | active |
| **Tre Jones** | CHI | free agent | role | 28.2 | 38.2 | active |
| **Daniel Gafford** | DAL | free agent | minutes | 32.9 | 43.4 | active |
| **Isaiah Joe** | DET | free agent | minutes | 30.3 | 40.1 | active |
| **P.J. Washington** | DAL | free agent | minutes | 28.5 | 34.1 | active |
| **Neemias Queta** | BOS | free agent | rest | 27.8 | — | active |
| **Julian Reese** | NO | free agent | rest | 15.2 | — | day-to-day, ESPN est. 11 Dec |
| **CJ McCollum** | ATL | free agent | gap | 30.4 | — | out, ESPN est. 19 Dec |
| **Bones Hyland** | MIN | Team Nic Kerr | minutes | 25.1 | 36.7 | active |
| **Victor Wembanyama** | SA | Cream Abdul-Yammar | rest | 69.6 | — | day-to-day, ESPN est. 11 Dec |
| **Luka Doncic** | LAL | Team Nic Kerr | rest | 58.8 | — | day-to-day, ESPN est. 14 Dec |
| **Austin Reaves** | LAL | Cream Abdul-Yammar | rest | 38.7 | — | active |
| **Immanuel Quickley** | TOR | Cream Abdul-Yammar | rest | 37.9 | — | active |
| **James Harden** | CLE | Team Nic Kerr | rest | 37.0 | — | active |
| **Paolo Banchero** | ORL | Dr White Slong | injury, gap | 41.8 † | — | out, ESPN est. 14 Dec |
| **AJ Dybantsa** | WSH | Dr White Slong | injury | 33.8 | — | active |
| **Anthony Edwards** | MIN | Melbourne poopoo | gap | 48.6 | — | out, ESPN est. 21 Dec |
| **Cameron Boozer** | MEM | Lauri Birds | gap | 38.3 | — | out, ESPN est. 21 Dec |

† Small sample: the rate rests on 2 games or fewer this season (after any game cut short is left out).

## Our roster

### Jalen Duren (43.4 †) (DET, C, us)

- Rate **43.4** (small sample) · season 33.5 (2) → 44.0 (1) · L7 — · L15 — · L30 — · projected 42.2
- ESPN: out, ESPN est. 16 Dec (Left Ankle Sprain, updated 2026-12-09)
- **Injury:** ESPN est. 16 Dec (Out, Left Ankle Sprain, updated 09 Dec), but the news said on 09 Dec: "Until the Pistons offer up another update on Duren's rehab, he can be deemed week-to-week."
- News (09 Dec): Duren (ankle, hamstring) is out for Thursday's matchup against the 76ers, Eric Vincent of ClutchPoints.com reports.
- News (02 Dec): Duren is expected to remain sidelined for at least one more week after suffering a left ankle sprain during his rehab for a right hamstring strain, Brett Siegel of ClutchPoints.com reports.
- **Research:** _pending_

### Kel'el Ware (42.7 ‡ (34.3)) (MIL, C, us)

- Rate **34.3** · role rate 39.8 · season 30.0 (25) → 31.2 (24) · L7 25.5 (2) · L15 46.3 (7) · L30 35.9 (15) · projected 33.8
- ESPN: active
- **Role:** started 2 of his last 2 games after 4 of 23 before; 28.0 min in his starts, against 21.4 for the season
- **Minutes:** 30.0 min over his last 3 games against 21.9 for the season (+8.1)
- News (07 Dec): Ware ended with eight points (4-10 FG, 0-5 3Pt), nine rebounds, one assist and two steals over 32 minutes during Sunday's 136-109 loss to the Jazz.
- News (03 Dec): Ware produced 18 points (7-9 FG, 0-1 3Pt, 4-4 FT), 13 rebounds, two assists, two blocks and three steals over 30 minutes during Wednesday's 114-103 win over the Knicks.
- **Research:** _pending_

### Dejounte Murray (30.6) (PHX, PG/SG, us)

- Rate **30.6** · role rate 24.7 · season 30.0 (10) → 31.4 (9) · L7 25.0 (1) · L15 25.0 (1) · L30 19.0 (2) · projected 39.0
- ESPN: active
- **Role:** news on 10 Dec: "Murray is not listed in the starting lineup for Thursday's game against the Thunder."
- **Minutes:** 24.7 min over his last 3 games against 31.4 for the season (−6.8)
- **Minutes:** news on 09 Dec: "Murray missed Phoenix's last game while ramping up, but this update confirms the star guard is set to make his first appearance for the Suns."
- News (11 Dec): Murray registered 12 points (4-8 FG, 1-2 3Pt, 3-3 FT), two rebounds, two assists and two steals across 18 minutes during Thursday's 123-104 loss to Oklahoma City.
- News (10 Dec): Murray is not listed in the starting lineup for Thursday's game against the Thunder.
- **Research:** _pending_

### Coby White (30.0) (CHA, PG/SG, us)

- Rate **30.0** · role rate 35.4 · season 27.8 (15) · L7 32.0 (2) · L15 41.0 (6) · L30 35.1 (11) · projected 32.9
- ESPN: active
- **Minutes:** 31.3 min over his last 3 games against 24.7 for the season (+6.6)
- News (10 Dec): White totaled 21 points (6-14 FG, 4-8 3Pt, 5-5 FT), five rebounds, nine assists and one steal in 33 minutes during Thursday's 114-103 loss to the Knicks.
- News (08 Dec): White logged 20 points (8-22 FG, 4-9 3Pt), two rebounds and three assists over 31 minutes during Monday's 117-111 loss to the Raptors.
- **Research:** _pending_

### Dominick Barlow (28.1) (PHI, PF/C, us)

- Rate **28.1** · role rate 41.5 · season 31.7 (7) · L7 29.0 (2) · L15 35.2 (5) · L30 31.7 (7)
- ESPN: active
- **Minutes:** 26.0 min over his last 3 games against 19.9 for the season (+6.1)
- News (04 Dec): Barlow is in the starting lineup for Friday's game against the Hawks, Ky Carlin of USA Today reports.
- News (03 Dec): Barlow (back) is off the injury report for Friday's game against the Hawks, Adam Aaronson of PhillyVoice.com reports.
- **Research:** _pending_

### Scottie Barnes (55.7) (TOR, SG/SF, us)

- Rate **55.7** · season 55.3 (17) · L7 77.0 (2) · L15 70.4 (5) · L30 63.7 (9) · projected 43.7
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 17–18 Nov back-to-back, playing the games either side; sat the second night of the 01–02 Dec back-to-back, playing the games either side
- News (10 Dec): Barnes amassed 27 points (12-25 FG, 0-2 3Pt, 3-5 FT), six rebounds, 11 assists, two steals and three blocks across 38 minutes during Thursday's 130-119 win over Milwaukee.
- News (07 Dec): Barnes collected 54 points (23-38 FG, 1-3 3Pt, 7-10 FT), seven rebounds, seven assists and one block in 39 minutes during Monday's 117-111 win over Charlotte.
- **Research:** _pending_

### Trey Murphy III (36.3) (NO, SG/SF, us)

- Rate **36.3** · season 33.9 (16) · L7 35.0 (2) · L15 40.2 (5) · L30 37.7 (7) · projected 36.8
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 20–21 Nov back-to-back, playing the games either side; sat the second night of the 29–30 Nov back-to-back, playing the games either side
- News (11 Dec): Murphy has been traded to Brooklyn along with Jordan Poole in exchange for Michael Porter, Terance Mann, two first-round picks and two second-round picks, Shams Charania of ESPN reports.
- News (08 Dec): Murphy racked up 12 points (3-9 FG, 1-5 3Pt, 5-5 FT), two rebounds, two assists, one block and four steals across 30 minutes during Monday's 120-119 loss to the Warriors.
- **Research:** _pending_

### Paul George (33.3) (BOS, SF/PF, us)

- Rate **33.3** · season 36.7 (20) · L7 23.5 (2) · L15 21.2 (5) · L30 32.9 (11) · projected 38.5
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 01–02 Nov back-to-back, playing the games either side; sat the second night of the 10–11 Nov back-to-back, playing the games either side; sat the second night of the 21–22 Nov back-to-back, playing the games either side; sat the second night of the 29–30 Nov back-to-back, playing the games either side
- News (09 Dec): George supplied nine points (3-15 FG, 1-8 3Pt, 2-2 FT), five rebounds, three assists and three steals in 34 minutes during Tuesday's 111-97 victory over the Hawks.
- News (05 Dec): George posted 16 points (5-12 FG, 0-5 3Pt, 6-7 FT), 10 rebounds and three assists across 34 minutes during Saturday's 117-103 win over Detroit.
- **Research:** _pending_

### Jalen Smith (31.2) (CHI, PF/C, us)

- Rate **31.2** · season 34.7 (20) · L7 23.0 (3) · L15 26.6 (5) · L30 37.3 (11) · projected 22.4
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec, Fri 18–Sat 19 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (04 Dec): Smith totaled 13 points (5-9 FG, 2-5 3Pt, 1-2 FT), 10 rebounds, four assists, one block and one steal over 26 minutes during Thursday's 116-104 loss to the Cavaliers.
- News (02 Dec): Smith ended with 26 points (10-15 FG, 6-10 3Pt), one rebound and four assists over 31 minutes during Tuesday's 123-117 victory over New York.
- **Research:** _pending_

## Free agents and waivers

### Kon Knueppel (33.5 †) (CHA, SG/SF, free agent)

- Rate **33.5** (small sample) · season -2.0 (1) → — · L7 — · L15 — · L30 — · projected 35.2
- ESPN: out, ESPN est. 18 Dec (Left Hamstring Strain, updated 2026-12-10)
- **Injury:** ESPN est. 18 Dec (Out, Left Hamstring Strain, updated 10 Dec), but the news said on 10 Dec: "Knueppel (hamstring) remains without a timetable for a return, Owen O'Connor of SI.com reports."
- News (10 Dec): Knueppel (hamstring) remains without a timetable for a return, Owen O'Connor of SI.com reports.
- News (08 Dec): Knueppel (hamstring) has progressed to individual basketball activity, Brett Siegel of ClutchPoints.com reports.
- **Research:** _pending_

### Zach LaVine (30.5) (SAC, SG/SF, free agent)

- Rate **30.5** · season 32.6 (16) · L7 — · L15 — · L30 34.8 (6) · projected 32.0
- ESPN: out, ESPN est. 16 Dec (Right Knee Soreness, updated 2026-12-02)
- **Injury:** ESPN est. 16 Dec (Out, Right Knee Soreness, updated 02 Dec), but the news said on 02 Dec: "LaVine (knee) remains sidelined for at least two more weeks after an MRI revealed patellofemoral pain, James Ham of ESPN 1320 Sacramento reports."
- **Gap:** listed out, and no news in 5 days (ESPN est. 16 Dec)
- News (02 Dec): LaVine (knee) remains sidelined for at least two more weeks after an MRI revealed patellofemoral pain, James Ham of ESPN 1320 Sacramento reports.
- News (01 Dec): LaVine (knee) is listed as out for Wednesday's game versus Phoenix.
- **Research:** _pending_

### Anthony Black (31.3 ‡ (29.5)) (ORL, PG/SG, free agent)

- Rate **29.5** · role rate 28.7 · season 32.8 (18) · L7 28.5 (2) · L15 24.5 (4) · L30 29.9 (12) · projected 28.2
- ESPN: active
- **Role:** came off the bench in his last 2 games after starting 13 of 16; 27.5 min in those 2, against 31.4 for the season
- **Rest:** back-to-back Fri 18–Sat 19 Dec; sat the second night of the 01–02 Nov back-to-back, playing the games either side; sat the first night of the 28–29 Nov back-to-back, playing the games either side
- News (09 Dec): Black amassed eight points (1-4 FG, 0-1 3Pt, 6-6 FT), eight rebounds, three assists, one block and three steals over 30 minutes during Sunday's 118-105 win over the Cavaliers.
- News (03 Dec): Black produced 11 points (3-12 FG, 0-3 3Pt, 5-6 FT), eight rebounds and eight assists over 32 minutes during Wednesday's 104-96 win over the Mavericks.
- **Research:** _pending_

### Norman Powell (29.1) (CHI, SG/SF, free agent)

- Rate **29.1** · season 29.0 (14) · L7 15.0 (1) · L15 15.0 (1) · L30 32.7 (6) · projected 36.0
- ESPN: active
- **Role:** news on 10 Dec: "Powell (hamstring) will start and play 22-to-26 minutes during Thursday's game against Orlando, K.C."
- **Minutes:** news on 09 Dec: "Powell has missed Chicago's last seven games, but he's been ramping up in practices."
- News (10 Dec): Powell (hamstring) will start and play 22-to-26 minutes during Thursday's game against Orlando, K.C. Johnson of Chicago Sports Network reports.
- News (09 Dec): Powell (hamstring) is off the injury report for Thursday's game against Orlando.
- **Research:** _pending_

### Tre Jones (28.2) (CHI, PG, free agent)

- Rate **28.2** · role rate 38.2 · season 25.9 (23) · L7 27.7 (3) · L15 31.0 (6) · L30 28.3 (14) · projected 25.8
- ESPN: active
- **Role:** started 1 of his last 2 games after 1 of 21 before; 30.0 min in his starts, against 20.3 for the season
- **Role:** news on 07 Dec: "Jones will start Monday's game against Brooklyn."
- News (10 Dec): Jones is coming off the bench in Thursday's game against the Magic.
- News (08 Dec): Jones had 10 points (4-12 FG, 0-2 3Pt, 2-2 FT), five rebounds, six assists and three steals across 24 minutes during Monday's 118-91 loss to Brooklyn.
- **Research:** _pending_

### Daniel Gafford (32.9) (DAL, C, free agent)

- Rate **32.9** · role rate 43.4 · season 31.6 (23) · L7 78.0 (2) · L15 41.4 (5) · L30 32.6 (12) · projected 29.3
- ESPN: active
- **Minutes:** 32.3 min over his last 3 games against 23.5 for the season (+8.8)
- News (05 Dec): Gafford racked up 32 points (12-17 FG, 3-3 3Pt, 5-8 FT), 11 rebounds, five assists, one block and three steals over 33 minutes during Friday's 129-122 loss to San Antonio.
- News (30 Nov): Gafford (shoulder) is available for Monday's matchup with the Celtics.
- **Research:** _pending_

### Isaiah Joe (30.3) (DET, SG, free agent)

- Rate **30.3** · role rate 40.1 · season 29.8 (13) → 32.1 (12) · L7 38.0 (2) · L15 42.5 (6) · L30 35.4 (10) · projected 20.1
- ESPN: active
- **Minutes:** 33.0 min over his last 3 games against 26.4 for the season (+6.6)
- News (05 Dec): Joe delivered 21 points (8-16 FG, 5-9 3Pt), a rebound and three steals across 32 minutes during Saturday's 117-103 loss to the Celtics.
- News (02 Dec): Joe finished Wednesday's 97-89 victory over the Grizzlies with 15 points (4-11 FG, 4-10 3Pt, 3-3 FT), one assist and four steals in 36 minutes.
- **Research:** _pending_

### P.J. Washington (28.5) (DAL, SF/PF, free agent)

- Rate **28.5** · role rate 34.1 · season 28.1 (21) · L7 31.5 (2) · L15 26.8 (5) · L30 26.7 (10) · projected 26.9
- ESPN: active
- **Minutes:** 37.0 min over his last 3 games against 30.8 for the season (+6.2)
- News (10 Dec): Washington (illness) is available for Thursday's game against the Trail Blazers.
- News (09 Dec): Washington (illness) is questionable for Thursday's game against Portland.
- **Research:** _pending_

### Neemias Queta (27.8) (BOS, C, free agent)

- Rate **27.8** · season 27.1 (23) · L7 22.5 (2) · L15 23.3 (6) · L30 28.8 (13) · projected 27.2
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 15–16 Nov back-to-back, playing the games either side
- News (09 Dec): Queta notched eight points (3-3 FG, 1-1 3Pt, 1-2 FT), six rebounds, three assists and one block over 27 minutes during Tuesday's 111-97 win over the Hawks.
- News (07 Dec): Queta supplied 10 points (4-7 FG, 1-1 3Pt, 1-1 FT), six rebounds, two assists and one steal in 19 minutes before fouling out of Saturday's 117-103 victory over the Pistons.
- **Research:** _pending_

### Julian Reese (15.2) (NO, PF, free agent)

- Rate **15.2** · season 4.3 (6) · L7 — · L15 — · L30 6.0 (3)
- ESPN: day-to-day, ESPN est. 11 Dec (Right Knee, updated 2026-11-25)
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (16 Nov): The Pelicans transferred Reese from the G League's Laketown Squadron, and he will be available for New Orleans' game against the Warriors on Monday.
- News (24 Sep): Reese agreed to a two-way contract with the Pelicans on Thursday, Keith Smith of Spotrac.com reports.
- **Research:** _pending_

### CJ McCollum (30.4) (ATL, PG/SG, free agent)

- Rate **30.4** · season 28.9 (14) · L7 — · L15 — · L30 44.5 (2) · projected 32.4
- ESPN: out, ESPN est. 19 Dec (Left Calf Strain, updated 2026-11-17)
- **Gap:** listed out, and no news in 5 days (ESPN est. 19 Dec)
- News (17 Nov): McCollum (calf) will miss at least four weeks, per Brad Rowland of the Locked On Podcast Network.
- News (16 Nov): McCollum closed Sunday's 113-106 victory over the Bucks with 20 points (5-10 FG, 1-3 3Pt, 9-9 FT), four rebounds, two assists and four steals across 30 minutes.
- **Research:** _pending_

## Opponents: this week and next

### Bones Hyland (25.1) (MIN, PG, Team Nic Kerr)

- Rate **25.1** · role rate 36.7 · season 24.0 (25) · L7 31.5 (2) · L15 33.0 (7) · L30 28.2 (14) · projected 17.1
- ESPN: active
- **Minutes:** 26.0 min over his last 3 games against 17.0 for the season (+9.0)
- News (07 Dec): Hyland closed with 17 points (6-12 FG, 3-7 3Pt, 2-2 FT), five rebounds, four assists, one block and two steals over 28 minutes during Sunday's 105-104 victory over the Clippers.
- News (02 Dec): Hyland contributed 16 points (5-13 FG, 3-6 3Pt, 3-6 FT), five rebounds, eight assists and two steals across 22 minutes during Tuesday's 113-104 victory over the Trail Blazers.
- **Research:** _pending_

### Victor Wembanyama (69.6) (SA, C, Cream Abdul-Yammar)

- Rate **69.6** · season 72.7 (23) · L7 63.0 (2) · L15 74.3 (6) · L30 73.8 (12) · projected 60.5
- ESPN: day-to-day, ESPN est. 11 Dec (Left Knee, updated 2026-12-10)
- **Rest:** back-to-back Tue 15–Wed 16 Dec; sat the second night of the 29–30 Nov back-to-back, playing the games either side
- News (10 Dec): Wembanyama is questionable for Friday's NBA Cup championship game against Boston due to a left knee contusion.
- News (09 Dec): Wembanyama finished Tuesday's 109-91 win over the Grizzlies with 35 points (11-24 FG, 4-9 3Pt, 9-11 FT), 14 rebounds, three blocks and one assist in 35 minutes.
- **Research:** _pending_

### Luka Doncic (58.8) (LAL, PG, Team Nic Kerr)

- Rate **58.8** · season 60.9 (21) · L7 50.0 (1) · L15 62.0 (5) · L30 52.9 (11) · projected 60.6
- ESPN: day-to-day, ESPN est. 14 Dec (Right Calf Bruise, updated 2026-12-11)
- **Rest:** back-to-back Fri 18–Sat 19 Dec; sat the second night of the 27–28 Oct back-to-back, playing the games either side; sat the first night of the 08–09 Nov back-to-back, playing the games either side
- News (09 Dec): Doncic (calf) has been ruled out for Thursday's game against the Jazz.
- News (08 Dec): Doncic (calf) did not practice Tuesday, Dan Woike of The Athletic reports.
- **Research:** _pending_

### Austin Reaves (38.7) (LAL, PG/SG, Cream Abdul-Yammar)

- Rate **38.7** · season 38.5 (18) · L7 54.5 (2) · L15 36.8 (6) · L30 38.0 (7) · projected 43.3
- ESPN: active
- **Rest:** back-to-back Fri 18–Sat 19 Dec; sat the second night of the 08–09 Nov back-to-back, playing the games either side
- News (11 Dec): Reaves totaled 34 points (14-26 FG, 0-5 3Pt, 6-8 FT), three rebounds, seven assists and four steals in 35 minutes during Thursday's 120-119 loss to Utah.
- News (09 Dec): Reaves (heel) is not listed on the injury report for Thursday's game against the Jazz.
- **Research:** _pending_

### Immanuel Quickley (37.9) (TOR, PG/SG, Cream Abdul-Yammar)

- Rate **37.9** · season 37.8 (20) · L7 36.0 (2) · L15 48.6 (5) · L30 39.5 (12) · projected 34.9
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 01–02 Dec back-to-back, playing the games either side
- News (08 Dec): Quickley registered eight points (3-13 FG, 1-7 3Pt, 1-1 FT), four rebounds and 10 assists across 32 minutes during Monday's 117-111 victory over Charlotte.
- News (05 Dec): Quickley (foot) is good to go for Monday's game against the Hornets, Vivek Jacob of the Raptors' official site reports.
- **Research:** _pending_

### James Harden (37.0) (CLE, PG/SG, Team Nic Kerr)

- Rate **37.0** · season 34.7 (22) · L7 32.7 (3) · L15 32.8 (5) · L30 40.1 (11) · projected 42.1
- ESPN: active
- **Rest:** back-to-back Tue 15–Wed 16 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (10 Dec): Harden produced 20 points (8-14 FG, 2-3 3Pt, 2-2 FT), five rebounds, four assists and two steals in 26 minutes during Thursday's 139-89 loss to Miami.
- News (06 Dec): Harden ended with 12 points (4-17 FG, 4-11 3Pt), five rebounds and five assists in 35 minutes during Sunday's 118-105 loss to Orlando.
- **Research:** _pending_

## Other rosters: injury flags only

### Paolo Banchero (41.8 †) (ORL, SF/PF, Dr White Slong)

- Rate **41.8** (small sample) · season 47.0 (2) · L7 — · L15 — · L30 — · projected 39.0
- ESPN: out, ESPN est. 14 Dec (Right Ankle Sprain, updated 2026-12-04)
- **Injury:** ESPN est. 14 Dec (Out, Right Ankle Sprain, updated 04 Dec), but the news said on 04 Dec: "Banchero (ankle) is "progressing well" in his recovery and has done some on-court work, though head coach Sean Sweeney said Friday that he's still without a timetable to return, Jason Beede of the Orlando Sentinel reports."
- **Gap:** listed out, and no news in 5 days (ESPN est. 14 Dec)
- News (04 Dec): Banchero (ankle) is "progressing well" in his recovery and has done some on-court work, though head coach Sean Sweeney said Friday that he's still without a timetable to return, Jason Beede of the Orlando Sentinel reports.
- News (29 Nov): Banchero (ankle) has been participating in on-court work and remains "right on schedule," Jason Beede of the Orlando Sentinel reports.
- **Research:** _pending_

### AJ Dybantsa (33.8) (WSH, SF, Dr White Slong)

- Rate **33.8** · season 32.6 (20) · L7 42.3 (3) · L15 37.2 (5) · L30 35.1 (13) · projected 32.9
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 10 Dec: "Dybantsa (illness) has been downgraded to questionable for Thursday's game against Indiana."
- News (10 Dec): Dybantsa notched 16 points (6-15 FG, 0-2 3Pt, 4-4 FT), 10 rebounds, two assists and one block across 35 minutes during Thursday's 106-105 win over the Pacers.
- News (10 Dec): Dybantsa (illness) will play Thursday against the Pacers, Josh Robbins of The Athletic reports.
- **Research:** _pending_

### Anthony Edwards (48.6) (MIN, SG/SF, Melbourne poopoo)

- Rate **48.6** · season 52.5 (4) · L7 — · L15 — · L30 — · projected 47.2
- ESPN: out, ESPN est. 21 Dec (Right Knee Surgery, updated 2026-10-29)
- **Gap:** listed out, and no news in 5 days (ESPN est. 21 Dec)
- News (29 Oct): Edwards underwent a successful arthroscopic procedure on his right knee Thursday, the Timberwolves announced.
- News (27 Oct): Edwards will undergo arthroscopic right knee surgery and is expected to miss up to two months, Shams Charania of ESPN reports.
- **Research:** _pending_

### Cameron Boozer (38.3) (MEM, PF, Lauri Birds)

- Rate **38.3** · season 38.9 (16) · L7 — · L15 — · L30 45.5 (6) · projected 34.3
- ESPN: out, ESPN est. 21 Dec (Right Ankle Sprain, updated 2026-11-23)
- **Gap:** listed out, and no news in 5 days (ESPN est. 21 Dec)
- News (23 Nov): Boozer (ankle) will be re-evaluated in four weeks, Brett Siegel of ClutchPoints.com reports.
- News (22 Nov): Boozer (ankle) won't play in Monday's game against the Hornets.
- **Research:** _pending_

## Sources

- ESPN fantasy player news (`site.api.espn.com/apis/fantasy/v2/games/fba/news/players`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-12-11 07:46 UTC.
