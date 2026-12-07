# News watch: 06 Dec 2026

- Generated 2026-12-07 04:22 UTC by `council/news_watch.py`. This is **data, not a verdict**: each flag is a question for the research step.
- **Scope:** 14 on our roster, 48 free agents and waiver players (the top 40 by rate, and injured ones worth 25+ FP/g last season or on projection), and 97 on other teams' rosters (injury flags only, except this week's and next week's opponents: Dr White Slong, Cream Abdul-Yammar). News is ESPN's fantasy feed (RotoWire's notes); role, minutes and rest read the last 4 days.
- **Flags:** 31 players. *injury*: ESPN's label or date disagrees with the news; *role*: into or out of the starting lineup; *minutes*: last 3 games 5+ min off the season, or a minutes limit; *rest*: a back-to-back in the next 7 days with a rest signal; *gap*: out with no date, or no news in 5 days.
- **Rate** is the weighted, outlier-adjusted rate (`council/gamelog.py`). **Role rate** is FP per minute this season (outliers out) times his minutes in the new role. The plans use it only once the research confirms the role and records it in `council/news_overrides.csv`.

## Overrides (`council/news_overrides.csv`)

| Player | Kind | Value | Until | Source | State |
|---|---|---|---|---|---|
| Charles Bassey | role | 24 | 2026-12-13 | [link](https://sports.yahoo.com/nba/articles/steve-kerr-addresses-warriors-look-221429191.html) | in force |
| Evan Mobley | return | 2026-12-07 | — | [link](https://sports.yahoo.com/nba/articles/orlando-takes-road-win-streak-070347648.html) | in force |
| Jock Landale | return | 2026-12-07 | — | [link](https://www.rotowire.com/basketball/headlines/jock-landale-injury-listed-out-for-tuesday-541749) | in force |
| Jaren Jackson Jr. | return | 2026-12-09 | — | [link](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523) | in force |
| Jerami Grant | return | 2026-12-08 | — | [link](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49) | in force |
| Kon Knueppel | return | 2026-12-07 | — | [link](https://www.yardbarker.com/nba/articles/hornets_announce_hamstring_injuries_for_kon_knueppel_dennis_schroder/s1_13132_44534366) | in force |
| Kel'el Ware | role | 29 | 2026-12-19 | [link](https://sports.yahoo.com/nba/articles/bucks-brutal-myles-turner-injury-170900146.html) | in force |
| Scotty Pippen Jr. | return | 2026-12-12 | — | [link](https://550thezone.iheart.com/content/2026-12-05-grizzlies-vs-trail-blazers-injury-report-dec-5/) | in force |
| CJ McCollum | return | 2026-12-16 | — | [link](https://www.nbcsports.com/nba/news/rough-hawks-injury-news-cj-mccollum-out-4-weeks-calf-strain-asa-newell-likely-out-for-season-toe) | in force |
| Kawhi Leonard | return | 2026-12-14 | — | [link](https://www.tsn.ca/nba/article/raptors-leonard-expected-to-be-cleared-for-live-contact-this-week/) | in force |
| RJ Barrett | return | 2026-12-07 | — | [link](https://www.hoopsrumors.com/2026/12/raptors-notes-barrett-barnes-jackson-davis.html) | in force |
| Buddy Hield | role | 28 | 2026-12-09 | [link](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-practicing-but-wont-play-monday/) | in force |
| Norman Powell | return | 2026-12-08 | — | [link](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-practicing-but-wont-play-monday/) | in force |
| Dejounte Murray | return | 2026-12-10 | — | [link](https://arizonasports.com/nba/phoenix-suns/dejounte-murray-suns-debut-hold) | in force |
| Caleb Wilson | return | 2026-12-16 | — | [link](https://heavy.com/sports/nba/chicago-bulls/caleb-wilson-injury-news-return-nears/) | in force |
| Aday Mara | role | 27 | 2026-12-05 | [link](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-records-2216-double-double/) | expired: remove it |

## Notes

Findings recorded in `council/notes.csv` (`python council/notes.py add`). A note is *triggered* when the teammate it names is out (ESPN's injury feed, any status, or a news override).

**About players in this report:**

- **Joan Beringer** (MIN, free agent), when Rudy Gobert is out (Rudy Gobert is playing now, so this is not in force): 64 FP in 40 min (Wed 2 Dec, started; Gobert sat with right foot soreness on the second night of a back-to-back) and 30 FP in 34 min (Sat 31 Oct), the two games Gobert missed. In his other 21 games he averaged 20.3 FP in 16.2 min, never above 39 FP or 26 min. Confounds: Anthony Edwards (knee) and Donte DiVincenzo (Achilles) were out in both games, and LaMelo Ball (ankle) was also out on 2 Dec, so part of the 64 is the thin rotation. Two games is a small sample. *(Recorded 05 Dec; ESPN box scores, 31 Oct and 2 Dec (council/gamelog.py); https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-03/joan-beringer-posts-21-12-4-1-2-line-vs-clippers.)*

## Summary

| Player | NBA | League | Flags | Rate | Role rate | ESPN status |
|---|---|---|---|---:|---:|---|
| **Kawhi Leonard** | TOR | us | injury | 43.3 † | — | out, ESPN est. 13 Dec |
| **Kel'el Ware** | MIL | us | role, minutes | 42.3 | 40.0 | active |
| **Coby White** | CHA | us | minutes | 35.8 | 35.5 | day-to-day, ESPN est. 07 Dec |
| **Charles Bassey** | GS | us | minutes | 28.9 | 31.7 | active |
| **Scottie Barnes** | TOR | us | rest | 64.2 | — | active |
| **Jalen Smith** | CHI | us | rest | 39.5 | — | active |
| **Trey Murphy III** | NO | us | rest | 38.3 | — | active |
| **Paul George** | BOS | us | rest | 31.2 | — | active |
| **Caleb Wilson** | CHI | free agent | injury, minutes, gap | 30.0 | 26.1 | out, ESPN est. 13 Dec |
| **Jerami Grant** | MEM | free agent | injury, gap | 24.5 | — | out, ESPN est. 08 Dec |
| **Scotty Pippen Jr.** | MEM | free agent | injury, gap | 18.5 | — | out, ESPN est. 08 Dec |
| **Kon Knueppel** | CHA | free agent | injury, gap | 10.0 † | — | out, ESPN est. 12 Dec |
| **Isaiah Joe** | DET | waivers | role, minutes | 38.5 | 39.0 | active |
| **Dominick Barlow** | PHI | free agent | role, minutes | 32.6 | 39.0 | active |
| **Kelly Oubre Jr.** | IND | free agent | role, minutes | 32.1 | 27.9 | active |
| **Joan Beringer** | MIN | free agent | role, minutes | 29.1 | 47.0 | active |
| **Alex Caruso** | OKC | free agent | role, minutes | 28.2 | 35.2 | active |
| **Mikal Bridges** | NY | free agent | minutes | 31.4 | 28.8 | active |
| **Bones Hyland** | MIN | free agent | minutes | 31.1 | 35.9 | active |
| **Julian Reese** | NO | free agent | rest | 9.4 | — | day-to-day, ESPN est. 06 Dec |
| **Bennedict Mathurin** | NO | free agent | rest | 2.8 | — | day-to-day, ESPN est. 07 Dec |
| **CJ McCollum** | ATL | free agent | gap | 33.8 | — | out, ESPN est. 19 Dec |
| **Jaren Jackson Jr.** | UTAH | free agent | gap | 33.5 | — | out, ESPN est. 14 Dec |
| **RJ Barrett** | TOR | Dr White Slong | injury | 35.3 | — | out, ESPN est. 07 Dec |
| **Dejounte Murray** | PHX | Cream Abdul-Yammar | minutes | 23.5 | 24.0 | out, ESPN est. 10 Dec |
| **Immanuel Quickley** | TOR | Cream Abdul-Yammar | rest | 42.7 | — | active |
| **Derrick White** | BOS | Dr White Slong | rest | 34.1 | — | active |
| **Luka Doncic** | LAL | Team Nic Kerr | injury | 60.4 | — | active |
| **Stephen Curry** | GS | Lauri Birds | injury | 49.4 | — | out, ESPN est. 07 Dec |
| **Jaylen Brown** | PHI | Snow Time Lakers | injury | 40.7 | — | out, ESPN est. 10 Dec |
| **Evan Mobley** | CLE | Matt Wright's Foxies | injury, gap | 36.6 | — | out, ESPN est. 10 Dec |

† Small sample: the rate rests on 2 games or fewer this season (after any dropped outlier).

## Our roster

### Kawhi Leonard (TOR, SF/PF, us)

- Rate **43.3** (small sample) · season 40.0 (2) · L7 — · L15 — · L30 — · projected 45.8
- ESPN: out, ESPN est. 13 Dec (Left Knee Inflammation, updated 2026-12-04)
- **Injury:** ESPN est. 13 Dec (Out, Left Knee Inflammation, updated 04 Dec), but the news said on 04 Dec: "Leonard (knee) is expected to return in the coming weeks, per Shams Charania of ESPN."
- News (04 Dec): Leonard (knee) is expected to return in the coming weeks, per Shams Charania of ESPN.
- News (01 Dec): Leonard (knee) is anticipated to be cleared for live contact this week, Blake Murphy of Sportsnet.ca reports.
- **Research:** _pending_

### Kel'el Ware (MIL, C, us)

- Rate **42.3** · role rate 40.0 · season 30.2 (24) · L7 53.0 (3) · L15 44.6 (8) · L30 32.6 (16) · projected 33.8
- ESPN: active
- **Role:** started 2 of his last 2 games after 3 of 22 before; 28.0 min in his starts, against 21.1 for the season
- **Minutes:** 30.3 min over his last 3 games against 21.1 for the season (+9.2)
- News (03 Dec): Ware produced 18 points (7-9 FG, 0-1 3Pt, 4-4 FT), 13 rebounds, two assists, two blocks and three steals over 30 minutes during Wednesday's 114-103 win over the Knicks.
- News (30 Nov): Ware tallied 20 points (7-13 FG, 2-3 3Pt, 4-4 FT), 11 rebounds, five assists, two steals and two blocks over 29 minutes in Monday's 132-125 win over the Spurs.
- **Research:** _pending_

### Coby White (CHA, PG/SG, us)

- Rate **35.8** · role rate 35.5 · season 27.2 (13) · L7 39.0 (2) · L15 42.2 (5) · L30 30.9 (11) · projected 32.9
- ESPN: day-to-day, ESPN est. 07 Dec (Back Soreness, updated 2026-12-06)
- **Minutes:** 30.7 min over his last 3 games against 23.6 for the season (+7.1)
- News (06 Dec): White (back) is listed as questionable for Monday's game in Toronto.
- News (02 Dec): White closed with 25 points (8-18 FG, 4-10 3Pt, 5-5 FT), three rebounds, four assists and one steal across 30 minutes during Wednesday's 105-99 loss to Boston.
- **Research:** _pending_

### Charles Bassey (GS, C, us)

- Rate **28.9** · role rate 31.7 · season 24.1 (19) · L7 32.5 (2) · L15 31.0 (5) · L30 27.0 (12) · projected 14.5
- ESPN: active
- **Minutes:** 22.7 min over his last 3 games against 17.1 for the season (+5.6)
- News (30 Nov): Bassey amassed 17 points (8-12 FG, 1-2 FT), 12 rebounds, one block and one steal in 23 minutes during Sunday's 105-103 victory over the Clippers.
- News (28 Nov): Bassey registered 12 points (6-9 FG), five rebounds and two assists across 23 minutes during Friday's 116-94 loss to Portland.
- **Research:** _pending_

### Scottie Barnes (TOR, SG/SF, us)

- Rate **64.2** · season 52.4 (15) → 55.3 (14) · L7 71.0 (2) · L15 67.8 (4) · L30 59.9 (7) · projected 43.7
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; news on 02 Dec: "After racking up 39 points, nine assists, four rebounds, three steals and a block across 38 minutes in Tuesday's loss to the Rockets, Barnes is in danger of missing the second leg of this back-to-back due to right knee soreness."; sat the second night of the 17–18 Nov back-to-back, playing the games either side
- News (05 Dec): Barnes (knee/elbow) will play in Monday's game against the Hornets, Vivek Jacob of the Raptors' official site reports.
- News (02 Dec): Barnes (knee) is listed as out for Wednesday's game against the Spurs, Josh Lewenberg of TSN.ca reports.
- **Research:** _pending_

### Jalen Smith (CHI, PF/C, us)

- Rate **39.5** · season 37.0 (18) → 38.6 (17) · L7 40.5 (2) · L15 39.4 (5) · L30 43.1 (10) · projected 22.4
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (04 Dec): Smith totaled 13 points (5-9 FG, 2-5 3Pt, 1-2 FT), 10 rebounds, four assists, one block and one steal over 26 minutes during Thursday's 116-104 loss to the Cavaliers.
- News (02 Dec): Smith ended with 26 points (10-15 FG, 6-10 3Pt), one rebound and four assists over 31 minutes during Tuesday's 123-117 victory over New York.
- **Research:** _pending_

### Trey Murphy III (NO, SG/SF, us)

- Rate **38.3** · season 33.8 (14) · L7 38.5 (2) · L15 39.0 (4) · L30 38.7 (7) · projected 36.8
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; news on 02 Dec: "He'll have some additional time to rest ahead of New Orleans' next contest Monday against Golden State."; sat the second night of the 20–21 Nov back-to-back, playing the games either side; sat the second night of the 29–30 Nov back-to-back, playing the games either side
- News (02 Dec): Murphy logged 21 points (6-17 FG, 3-10 3Pt, 6-8 FT), six rebounds, three assists and one steal over 35 minutes during the Pelicans' 129-123 win over the Lakers on Wednesday.
- News (02 Dec): Murphy (knees) is available for Wednesday's game against the Lakers.
- **Research:** _pending_

### Paul George (BOS, SF/PF, us)

- Rate **31.2** · season 37.6 (19) · L7 25.7 (3) · L15 31.8 (6) · L30 33.8 (12) · projected 38.5
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 01–02 Nov back-to-back, playing the games either side; sat the second night of the 10–11 Nov back-to-back, playing the games either side; sat the second night of the 21–22 Nov back-to-back, playing the games either side; sat the second night of the 29–30 Nov back-to-back, playing the games either side
- News (05 Dec): George posted 16 points (5-12 FG, 0-5 3Pt, 6-7 FT), 10 rebounds and three assists across 34 minutes during Saturday's 117-103 win over Detroit.
- News (02 Dec): George notched 21 points (8-18 FG, 3-8 3Pt, 2-2 FT), one rebound, five assists and one steal in 33 minutes during Wednesday's 105-99 win over Charlotte.
- **Research:** _pending_

## Free agents and waivers

### Caleb Wilson (CHI, SF, free agent)

- Rate **30.0** · role rate 26.1 · season 34.9 (10) · L7 — · L15 — · L30 25.0 (2) · projected 34.9
- ESPN: out, ESPN est. 13 Dec (Right Hand, updated 2026-11-12)
- **Injury:** ESPN est. 13 Dec (Out, Right Hand, updated 12 Nov), but the news said on 12 Nov: "Wilson is undergoing surgery for a fractured right hand and will miss at least four to six weeks, Shams Charania of ESPN reports."
- **Minutes:** 23.0 min over his last 3 games against 30.7 for the season (−7.7)
- **Gap:** listed out, and no news in 5 days (ESPN est. 13 Dec)
- News (12 Nov): Wilson is undergoing surgery for a fractured right hand and will miss at least four to six weeks, Shams Charania of ESPN reports.
- News (11 Nov): Wilson won't return to Wednesday's game against the Spurs due to a right hand injury. He'll finish with 15 points (5-7 FG, 2-2 3Pt, 3-3 FT), five rebounds and one steal in 15 minutes.
- **Research:** _pending_

### Jerami Grant (MEM, PF, free agent)

- Rate **24.5** · season 20.3 (15) → 21.6 (14) · L7 — · L15 — · L30 21.7 (7) → 25.0 (6) · projected 27.0
- ESPN: out, ESPN est. 08 Dec (Left Calf, updated 2026-11-23)
- **Injury:** ESPN est. 08 Dec (Out, Left Calf, updated 23 Nov), but the news said on 22 Nov: "Grant was diagnosed with a grade 1 left calf strain and will be re-evaluated in two weeks."
- **Gap:** listed out, and no news in 5 days (ESPN est. 08 Dec)
- News (22 Nov): Grant was diagnosed with a grade 1 left calf strain and will be re-evaluated in two weeks.
- News (22 Nov): Grant (calf) has been ruled out for Monday's game against the Hornets.
- **Research:** _pending_

### Scotty Pippen Jr. (MEM, PG/SG, free agent)

- Rate **18.5** · season 14.2 (5) · L7 — · L15 — · L30 — · projected 30.6
- ESPN: out, ESPN est. 08 Dec (Back Soreness, updated 2026-11-24)
- **Injury:** ESPN est. 08 Dec (Out, Back Soreness, updated 24 Nov), but the news said on 24 Nov: "He can be deemed week-to-week going forward, though his absence could extend into mid-December if the Grizzlies don't advance in the NBA Cup."
- **Gap:** listed out, and no news in 5 days (ESPN est. 08 Dec)
- News (24 Nov): Pippen (back) is out for Wednesday's game against the Clippers.
- News (16 Nov): Pippen (back) is progressing in his recovery but is still considered week-to-week.
- **Research:** _pending_

### Kon Knueppel (CHA, SG/SF, free agent)

- Rate **10.0** (small sample) · season -2.0 (1) · L7 — · L15 — · L30 — · projected 35.2
- ESPN: out, ESPN est. 12 Dec (Left Hamstring Strain, updated 2026-11-08)
- **Injury:** ESPN est. 12 Dec (Out, Left Hamstring Strain, updated 08 Nov), but the news said on 08 Nov: "Knueppel (hamstring) was diagnosed with a left hamstring strain Sunday and will be re-evaluated in four weeks."
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (08 Nov): Knueppel (hamstring) was diagnosed with a left hamstring strain Sunday and will be re-evaluated in four weeks.
- News (05 Nov): Knueppel (hamstring) is out for Friday's game against the Celtics.
- **Research:** _pending_

### Isaiah Joe (DET, SG, waivers)

- Rate **38.5** · role rate 39.0 · season 29.0 (12) → 31.5 (11) · L7 44.8 (4) · L15 41.1 (7) · L30 35.0 (9) · projected 20.1
- ESPN: active
- **Role:** started 2 of his last 2 games after 2 of 10 before; 32.2 min in his starts, against 24.2 for the season
- **Minutes:** 33.0 min over his last 3 games against 26.0 for the season (+7.0)
- News (05 Dec): Joe delivered 21 points (8-16 FG, 5-9 3Pt), a rebound and three steals across 32 minutes during Saturday's 117-103 loss to the Celtics.
- News (02 Dec): Joe finished Wednesday's 97-89 victory over the Grizzlies with 15 points (4-11 FG, 4-10 3Pt, 3-3 FT), one assist and four steals in 36 minutes.
- **Research:** _pending_

### Dominick Barlow (PHI, PF/C, free agent)

- Rate **32.6** · role rate 39.0 · season 31.7 (6) · L7 36.5 (2) · L15 31.7 (6) · L30 31.7 (6)
- ESPN: active
- **Role:** started 2 of his last 2 games after 1 of 4 before; 24.3 min in his starts, against 19.3 for the season
- **Role:** news on 04 Dec: "Barlow is in the starting lineup for Friday's game against the Hawks, Ky Carlin of USA Today reports."
- **Minutes:** 24.3 min over his last 3 games against 19.3 for the season (+5.0)
- News (04 Dec): Barlow is in the starting lineup for Friday's game against the Hawks, Ky Carlin of USA Today reports.
- News (03 Dec): Barlow (back) is off the injury report for Friday's game against the Hawks, Adam Aaronson of PhillyVoice.com reports.
- **Research:** _pending_

### Kelly Oubre Jr. (IND, SG/SF, free agent)

- Rate **32.1** · role rate 27.9 · season 25.6 (20) · L7 36.5 (2) · L15 32.5 (6) · L30 29.8 (13) · projected 23.2
- ESPN: active
- **Role:** came off the bench in his last 2 games after starting 14 of 18; 27.5 min in those 2, against 25.2 for the season
- **Minutes:** 30.7 min over his last 3 games against 25.2 for the season (+5.4)
- News (02 Dec): Oubre totaled 17 points (6-10 FG, 3-7 3Pt, 2-2 FT), four rebounds, two assists, one block and one steal over 31 minutes during Tuesday's 124-107 win over the Cavaliers.
- News (01 Dec): Oubre is not starting Tuesday's game against Cleveland, per Tony East of Forbes.com.
- **Research:** _pending_

### Joan Beringer (MIN, C, free agent)

- Rate **29.1** · role rate 47.0 · season 22.8 (24) · L7 38.0 (4) · L15 29.9 (8) · L30 23.6 (15)
- ESPN: active
- **Role:** started 1 of his last 2 games after 1 of 22 before; 37.0 min in his starts, against 18.0 for the season
- **Role:** news on 02 Dec: "Beringer will start in Wednesday's game against the Clippers."
- **Minutes:** 24.7 min over his last 3 games against 18.0 for the season (+6.7)
- **Minutes:** news on 02 Dec: "Beringer continues to rack up blocked shots despite playing limited minutes off the bench."
- **Note:** when Rudy Gobert is out (Rudy Gobert is playing now, so this is not in force): 64 FP in 40 min (Wed 2 Dec, started; Gobert sat with right foot soreness on the second night of a back-to-back) and 30 FP in 34 min (Sat 31 Oct), the two games Gobert missed. In his other 21 games he averaged 20.3 FP in 16.2 min, never above 39 FP or 26 min. Confounds: Anthony Edwards (knee) and Donte DiVincenzo (Achilles) were out in both games, and LaMelo Ball (ankle) was also out on 2 Dec, so part of the 64 is the thin rotation. Two games is a small sample. *(Recorded 05 Dec; ESPN box scores, 31 Oct and 2 Dec (council/gamelog.py); https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-03/joan-beringer-posts-21-12-4-1-2-line-vs-clippers.)*
- News (03 Dec): Beringer notched 21 points (7-10 FG, 7-7 FT), 12 rebounds, four assists, two blocks and one steal in 40 minutes during Wednesday's 124-122 win over the Clippers.
- News (02 Dec): Beringer will start in Wednesday's game against the Clippers.
- **Research:** _pending_

### Alex Caruso (OKC, PG/SG, free agent)

- Rate **28.2** · role rate 35.2 · season 25.5 (17) · L7 30.0 (3) · L15 32.8 (5) · L30 24.5 (12) · projected 24.0
- ESPN: active
- **Role:** started 1 of his last 2 games after 1 of 15 before; 29.5 min in his starts, against 21.4 for the season
- **Role:** news on 06 Dec: "Caruso is listed in the starting lineup for Sunday's game against the Lakers, Clemente Almanza of USA Today reports."
- **Minutes:** 27.3 min over his last 3 games against 21.4 for the season (+6.0)
- News (06 Dec): Caruso is listed in the starting lineup for Sunday's game against the Lakers, Clemente Almanza of USA Today reports.
- News (03 Dec): Caruso notched 19 points (7-9 FG, 2-4 3Pt, 3-4 FT), four rebounds and four assists across 27 minutes during Wednesday's 119-111 loss to the Nets.
- **Research:** _pending_

### Mikal Bridges (NY, SG/SF, free agent)

- Rate **31.4** · role rate 28.8 · season 23.7 (23) · L7 36.8 (4) · L15 30.6 (8) · L30 27.9 (15) · projected 32.8
- ESPN: active
- **Minutes:** 34.3 min over his last 3 games against 28.3 for the season (+6.0)
- News (03 Dec): Bridges posted 16 points (6-22 FG, 4-16 3Pt), three rebounds, two assists, two blocks and two steals across 35 minutes during Wednesday's 114-103 loss to the Bucks.
- News (02 Dec): Bridges amassed 22 points (10-14 FG, 2-5 3Pt), four rebounds and seven assists in 37 minutes during Tuesday's 123-117 loss to the Bulls.
- **Research:** _pending_

### Bones Hyland (MIN, PG, free agent)

- Rate **31.1** · role rate 35.9 · season 24.0 (24) · L7 38.8 (4) · L15 32.0 (8) · L30 26.3 (15) · projected 17.1
- ESPN: active
- **Minutes:** 25.0 min over his last 3 games against 16.7 for the season (+8.3)
- News (02 Dec): Hyland contributed 16 points (5-13 FG, 3-6 3Pt, 3-6 FT), five rebounds, eight assists and two steals across 22 minutes during Tuesday's 113-104 victory over the Trail Blazers.
- News (30 Nov): Hyland supplied 15 points (5-12 FG, 3-8 3Pt, 2-2 FT), four rebounds and four assists across 24 minutes off the bench during Sunday's 116-98 win over the Kings.
- **Research:** _pending_

### Julian Reese (NO, PF, free agent)

- Rate **9.4** · season 4.3 (6) · L7 — · L15 — · L30 4.6 (5)
- ESPN: day-to-day, ESPN est. 06 Dec (Right Knee, updated 2026-11-25)
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (16 Nov): The Pelicans transferred Reese from the G League's Laketown Squadron, and he will be available for New Orleans' game against the Warriors on Monday.
- News (24 Sep): Reese agreed to a two-way contract with the Pelicans on Thursday, Keith Smith of Spotrac.com reports.
- **Research:** _pending_

### Bennedict Mathurin (NO, SG/SF, free agent)

- Rate **2.8** · season 8.0 (13) · L7 -1.0 (1) · L15 -1.0 (1) · L30 2.4 (5) · projected 25.1
- ESPN: day-to-day, ESPN est. 07 Dec (Foot, updated 2026-12-06)
- **Rest:** back-to-back Sun 13–Mon 14 Dec; news on 02 Dec: "Given that Wednesday is neither the front nor back end of a back-to-back for the Pelicans, it's unclear if Mathurin's absence with plantar fasciitis is for maintenance purposes or due to a re-aggravation of the issue."
- News (06 Dec): Mathurin (foot) is questionable to play in Monday's game against the Warriors.
- News (02 Dec): Mathurin (foot) is out for Wednesday's game against the Lakers.
- **Research:** _pending_

### CJ McCollum (ATL, PG/SG, free agent)

- Rate **33.8** · season 28.9 (14) → 30.8 (13) · L7 — · L15 — · L30 30.0 (5) → 36.2 (4) · projected 32.4
- ESPN: out, ESPN est. 19 Dec (Left Calf Strain, updated 2026-11-17)
- **Gap:** listed out, and no news in 5 days (ESPN est. 19 Dec)
- News (17 Nov): McCollum (calf) will miss at least four weeks, per Brad Rowland of the Locked On Podcast Network.
- News (16 Nov): McCollum closed Sunday's 113-106 victory over the Bucks with 20 points (5-10 FG, 1-3 3Pt, 9-9 FT), four rebounds, two assists and four steals across 30 minutes.
- **Research:** _pending_

### Jaren Jackson Jr. (UTAH, PF/C, free agent)

- Rate **33.5** · season 27.0 (4) → 32.3 (3) · L7 — · L15 — · L30 — · projected 38.1
- ESPN: out, ESPN est. 14 Dec (Right Knee, updated 2026-10-27)
- **Gap:** listed out, and no news in 5 days (ESPN est. 14 Dec)
- News (27 Oct): Jackson has been diagnosed with a torn MCL in his right knee and will be sidelined for 6-to-8 weeks, per Shams Charania of ESPN.
- News (26 Oct): Jackson has been ruled out for the rest of Monday's game against the Grizzlies due to a right knee injury.
- **Research:** _pending_

## Opponents: this week and next

### RJ Barrett (TOR, SG/SF, Dr White Slong)

- Rate **35.3** · season 36.4 (14) · L7 — · L15 — · L30 35.3 (6) · projected 32.6
- ESPN: out, ESPN est. 07 Dec (Right Hamstring Strain, updated 2026-12-06)
- **Injury:** ESPN est. 07 Dec (Out, Right Hamstring Strain, updated 06 Dec), but the news said on 05 Dec: "The veteran swingman still has to go through live action in practice and can be considered week-to-week until the Raptors provide another update on his progress."
- News (06 Dec): Barrett (hamstring) is listed as questionable for Monday's game against the Hornets, Blake Murphy of Sportsnet.ca reports.
- News (05 Dec): Head coach Darko Rajakovic said Saturday that Barrett (hamstring) is progressing well in his recovery but still has a few more steps to complete before being cleared to play, Michael Grange of Sportsnet.ca reports.
- **Research:** _pending_

### Dejounte Murray (PHX, PG/SG, Cream Abdul-Yammar)

- Rate **23.5** · role rate 24.0 · season 30.6 (9) · L7 — · L15 — · L30 14.5 (4) · projected 39.0
- ESPN: out, ESPN est. 10 Dec (Not Injury Related, updated 2026-12-06)
- **Minutes:** 24.7 min over his last 3 games against 31.4 for the season (−6.8)
- News (06 Dec): Murray (reconditioning) won't play in Sunday's game against the Rockets, Duane Rankin of The Arizona Republic reports.
- News (05 Dec): Murray is questionable for Sunday's game against the Rockets due to return to competition reconditioning.
- **Research:** _pending_

### Immanuel Quickley (TOR, PG/SG, Cream Abdul-Yammar)

- Rate **42.7** · season 37.9 (18) · L7 44.0 (2) · L15 46.8 (4) · L30 40.2 (10) · projected 34.9
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; news on 05 Dec: "Quickley is set to return to action after sitting out Wednesday's loss to the Spurs in the second leg of a back-to-back set."
- News (05 Dec): Quickley (foot) is good to go for Monday's game against the Hornets, Vivek Jacob of the Raptors' official site reports.
- News (02 Dec): Quickley has been ruled out for Wednesday's game against San Antonio due to right plantar fasciitis injury management, Esfandiar Baraheni of The Athletic reports.
- **Research:** _pending_

### Derrick White (BOS, PG/SG, Dr White Slong)

- Rate **34.1** · season 30.8 (22) · L7 37.8 (4) · L15 31.7 (7) · L30 31.9 (14) · projected 37.0
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the first night of the 21–22 Nov back-to-back, playing the games either side
- News (05 Dec): White registered 12 points (4-6 FG, 2-2 3Pt, 2-2 FT), six rebounds, eight assists, a steal and a block across 34 minutes during Saturday's 117-103 win over the Pistons.
- News (03 Dec): White posted 18 points (6-14 FG, 4-8 3Pt, 2-2 FT), two rebounds, four assists, one block and one steal over 28 minutes during Wednesday's 105-99 win over Charlotte.
- **Research:** _pending_

## Other rosters: injury flags only

### Luka Doncic (LAL, PG, Team Nic Kerr)

- Rate **60.4** · season 60.9 (21) → 63.0 (20) · L7 63.5 (4) · L15 58.0 (6) · L30 56.4 (13) · projected 60.6
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 06 Dec: "Doncic (undisclosed) exited Sunday's game against the Thunder, Law Murray of The Athletic reports."
- News (06 Dec): Doncic finished with 27 points (8-22 FG, 3-10 3Pt, 8-10 FT), 10 rebounds, eight assists and one steal across 37 minutes in Sunday's 117-113 win over the Thunder.
- News (06 Dec): Doncic (leg) returned to Sunday's game versus Oklahoma City, Benjamin Royer of The Orange County Register reports.
- **Research:** _pending_

### Stephen Curry (GS, PG, Lauri Birds)

- Rate **49.4** · season 44.4 (10) → 49.2 (9) · L7 — · L15 — · L30 34.7 (3) → 51.5 (2) · projected 43.0
- ESPN: out, ESPN est. 07 Dec (Right Abdomen, updated 2026-12-05)
- **Injury:** ESPN est. 07 Dec (Out, Right Abdomen, updated 05 Dec), but the news said on 05 Dec: "Curry has missed the last nine games with an oblique abdominal tear but is nearing a return to action."
- News (05 Dec): Head coach Steve Kerr said Saturday that Curry (abdomen) will be listed as questionable for Monday's game against the Pelicans, Luca Evans of the San Francisco Chronicle reports.
- News (30 Nov): Curry is expected to join the Warriors in full practices at the end of the week and could return as soon as next Monday against the Pelicans, Nick Friedell of The Athletic reports.
- **Research:** _pending_

### Jaylen Brown (PHI, SG/SF, Snow Time Lakers)

- Rate **40.7** · season 38.5 (16) → 40.7 (15) · L7 — · L15 22.5 (2) → 40.0 (1) · L30 35.8 (8) → 40.1 (7) · projected 38.6
- ESPN: out, ESPN est. 10 Dec (Left Hamstring, updated 2026-12-03)
- **Injury:** ESPN est. 10 Dec (Out, Left Hamstring, updated 03 Dec), but the news said on 03 Dec: "He's been participating in individual drills, though the Sixers have yet to provide a firm timeline for his return after he underwent an MRI on Friday to rule out a new injury or re-aggravation."
- News (03 Dec): Brown (hamstring) is outfor Friday's game against Atlanta.
- News (02 Dec): Brown (hamstring) has been ruled out for Wednesday's game against Denver.
- **Research:** _pending_

### Evan Mobley (CLE, PF/C, Matt Wright's Foxies)

- Rate **36.6** · season 39.9 (12) · L7 — · L15 — · L30 31.8 (4) · projected 43.3
- ESPN: out, ESPN est. 10 Dec (Left Toe Sprain, updated 2026-11-30)
- **Injury:** ESPN est. 10 Dec (Out, Left Toe Sprain, updated 30 Nov), but the news said on 30 Nov: "Mobley (toe) has been cleared for full basketball activities and is expected to progress toward a return to play over the next 1-2 weeks."
- **Gap:** listed out, and no news in 5 days (ESPN est. 10 Dec)
- News (30 Nov): Mobley (toe) has been cleared for full basketball activities and is expected to progress toward a return to play over the next 1-2 weeks.
- News (16 Nov): Mobley will receive treatment and participate in rehab after the team confirmed a diagnosis of a left great toe sprain, and he'll be re-evaluated in the next 7-to-10 days.
- **Research:** _pending_

## Sources

- ESPN fantasy player news (`site.api.espn.com/apis/fantasy/v2/games/fba/news/players`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-12-07 04:22 UTC.
