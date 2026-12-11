# News watch: 11 Dec 2026

- Generated 2026-12-11 07:46 UTC by `council/news_watch.py`. This is **data, not a verdict**: each flag is a question for the research step.
- **Scope:** 14 on our roster, 46 free agents and waiver players (the top 40 by rate, and injured ones worth 25+ FP/g last season or on projection), and 97 on other teams' rosters (injury flags only, except this week's and next week's opponents: Cream Abdul-Yammar, Team Nic Kerr). News is ESPN's fantasy feed (RotoWire's notes); role, minutes and rest read the last 4 days.
- **Flags:** 30 players. *injury*: ESPN's label or date disagrees with the news; *role*: into or out of the starting lineup; *minutes*: last 3 games 5+ min off the season, or a minutes limit; *rest*: a back-to-back in the next 7 days with a rest signal; *gap*: out with no date, or no news in 5 days.
- **Rate** is the v2 rate (`council/gamelog.py`). **Role rate** is FP per minute this season (games cut short left out) times his minutes in the new role. The plans use it only once the research confirms the role and records it in `council/news_overrides.csv`.

## What changed for us

All 30 flags were checked on Fri 11 Dec, about 3 AM ET. The 8 Dec findings are over 24 hours old, so every flag was searched again (CLAUDE.md, *Research once*).

- **Our players:**
  - **Trey Murphy III** (36.3) was traded to Brooklyn with Jordan Poole (21.9), for Michael Porter Jr. (36.8), Terance Mann (8.5) and picks ([NBA.com](https://www.nba.com/news/nets-pelicans-michael-porter-jr-trey-murphy-trade)).
    - He takes Porter's starting spot. The Nets play the same days New Orleans would have, so his game count does not change.
    - If he keeps his tendinopathy plan, he likely sits Mon 14 @DET, the second night of a back-to-back. Nothing has been announced.
  - **Dejounte Murray** (30.6) debuted Thu 10 off the bench: 18 min on an undisclosed minutes target, 12 points ([Arizona Sports, 10 Dec](https://arizonasports.com/nba/phoenix-suns/how-did-dejounte-murray-perform-suns-debut)). He splits point guard with Collin Gillespie (25.6), and RotoWire expects him to start once he is in game shape.
  - **Kawhi Leonard** (45.0 †) was dropped on 11 Dec for Dominick Barlow (28.1). Leonard said he doesn't expect to return before 26 Dec ([SI, 9 Dec](https://www.si.com/nba/raptors/onsi/raptors-send-kawhi-leonard-to-g-league-return-still-weeks-away)); *ESPN est.* 22 Dec. He is on waivers.
  - **Cade Cunningham** (49.0) is out at least two more weeks and will be re-evaluated about 24 Dec ([NBC Sports, 10 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-10/shams-cade-cunningham-out-at-least-two-more-weeks)); *ESPN est.* 27 Dec.
  - **Jalen Duren** (43.4 †) is week-to-week, no timetable reported; *ESPN est.* 16 Dec.
  - **Coby White** (33.9 ‡ (30.0)) has 30–33 min a game now that his calf limit is gone; a `role 30` row is added.
  - **Dominick Barlow** (28.1) starts until Jaylen Brown (41.6) returns. Brown practised fully on Wed; no timetable reported, *ESPN est.* 12 Dec.
  - **Rest:** Paul George (33.3) likely rests Mon 14 vs WSH (next week). There is no rest signal for Scottie Barnes (55.7) or Jalen Smith (31.2).
- **Targets whose value moved:**
  - **Isaiah Joe** (37.6 ‡ (30.3)) keeps starting while Cade is out; `role 31` added.
  - **Daniel Gafford** (37.6 ‡ (32.9)) starts while Dereck Lively II (21.3) is out; `role 28` added.
  - **Norman Powell** (29.1) is back: 26 min, 15 FP Thu 10, under a 22–26 min cap.
  - **Tre Jones** (28.2) went back to the bench.
  - **Anthony Black** (28.1 ‡ (29.5)) is trimmed to 27 min off the bench.
- **Overrides:**
  - **Changed:** Kawhi Leonard (45.0 †) `return 2026-12-14` → `2026-12-26`. Anthony Black (28.1 ‡ (29.5)) `role 30` → `role 27`. Caleb Wilson (34.3) `return 2026-12-16` → `2026-12-18`, since he is not yet cleared for contact ([Chicago Tribune via Yahoo, 10 Dec](https://sports.yahoo.com/nba/articles/bulls-rookie-caleb-wilson-hits-223300030.html)); this came from the injury research after the script ran.
  - **Added:** Daniel Gafford (37.6 ‡ (32.9)) `role 28` to 21 Dec, Isaiah Joe (37.6 ‡ (30.3)) `role 31` to 24 Dec, Coby White (33.9 ‡ (30.0)) `role 30` to 20 Dec.
  - **Removed:** Dejounte Murray's (30.6) and Norman Powell's (29.1) expired return rows (both played Thu 10). Also Kon Knueppel's (33.5 †) `return 2026-12-14`, since no report supports it and ESPN's 18 Dec stands.
  - The table below shows the file as it stood when the script ran.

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
- **Research (verdict: nothing new found; ESPN's 16 Dec unconfirmed; no row):** Jalen Duren (43.4 †) has no team timetable reported. He sprained his left ankle on 30 Nov while rehabbing a right hamstring strain, and the Pistons said he would be re-evaluated in a week. He has been "week-to-week" since then ([CBS/RotoWire, 9 Dec](https://www.cbssports.com/fantasy/basketball/news/pistons-jalen-duren-not-ready-to-return-542926/)). He was ruled out of Thu 10 vs PHI a day early, still "expected back soon" ([Yahoo, 10 Dec](https://sports.yahoo.com/nba/articles/cade-cunningham-jalen-duren-playing-184755293.html)), with no return date given ([Heavy, 10 Dec](https://heavy.com/sports/nba/detroit-pistons/injury-report-vs-76ers-december-10/)). A beat blog calls the early ruling-out "not a great sign" and says he may not be back until later this month, but that is opinion ([Detroit Jock City, 9 Dec](https://detroitjockcity.com/pistons-injury-report-paints-bleak-picture-ahead-thursday-clash-sixers-01m9egp8jfxr)). Return: no timetable reported; *ESPN est.* 16 Dec. He has no L7 because he hasn't played since 23 Oct, and his rate rests on one game (small sample).

### Kel'el Ware (42.7 ‡ (34.3)) (MIL, C, us)

- Rate **34.3** · role rate 39.8 · season 30.0 (25) → 31.2 (24) · L7 25.5 (2) · L15 46.3 (7) · L30 35.9 (15) · projected 33.8
- ESPN: active
- **Role:** started 2 of his last 2 games after 4 of 23 before; 28.0 min in his starts, against 21.4 for the season
- **Minutes:** 30.0 min over his last 3 games against 21.9 for the season (+8.1)
- News (07 Dec): Ware ended with eight points (4-10 FG, 0-5 3Pt), nine rebounds, one assist and two steals over 32 minutes during Sunday's 136-109 loss to the Jazz.
- News (03 Dec): Ware produced 18 points (7-9 FG, 0-1 3Pt, 4-4 FT), 13 rebounds, two assists, two blocks and three steals over 30 minutes during Wednesday's 114-103 win over the Knicks.
- **Research (verdict: ESPN confirmed; keep `role 30` through 2026-12-22; no new row):** Kel'el Ware (42.7 ‡ (34.3)) started again Thu 10 vs TOR: 28 min, 9 pts, 10 reb, 3-12 FG ([StatMuse, 10 Dec](https://www.statmuse.com/nba/ask/kelel-ware-log-while-starting)). He has played 29, 30, 32 and 28 min since Myles Turner (29.0) went down (same log). Turner (right MCL sprain) "will be out until mid-January at least" ([RotoWire via Fox Sports, 3 Dec](https://www.foxsports.com/nba/kelel-ware-player)); *ESPN est.* 12 Jan. NBC's minutes report has Ware at 29+ min in four straight games and 30.2 over his last three ([Yahoo/NBC, 10 Dec](https://sports.yahoo.com/nba/articles/2026-27-nba-minutes-report-180135041.html)). His L7 of 25.5 (2 games, small sample) is 4.5 under his season 30.0, just inside the 5-point line. The cause is shooting (4-10 FG @UTA, 3-12 vs TOR; [StatMuse](https://www.statmuse.com/nba/ask/kelel-ware-log-while-starting)), not minutes.

### Dejounte Murray (30.6) (PHX, PG/SG, us)

- Rate **30.6** · role rate 24.7 · season 30.0 (10) → 31.4 (9) · L7 25.0 (1) · L15 25.0 (1) · L30 19.0 (2) · projected 39.0
- ESPN: active
- **Role:** news on 10 Dec: "Murray is not listed in the starting lineup for Thursday's game against the Thunder."
- **Minutes:** 24.7 min over his last 3 games against 31.4 for the season (−6.8)
- **Minutes:** news on 09 Dec: "Murray missed Phoenix's last game while ramping up, but this update confirms the star guard is set to make his first appearance for the Suns."
- News (11 Dec): Murray registered 12 points (4-8 FG, 1-2 3Pt, 3-3 FT), two rebounds, two assists and two steals across 18 minutes during Thursday's 123-104 loss to Oklahoma City.
- News (10 Dec): Murray is not listed in the starting lineup for Thursday's game against the Thunder.
- **Research (verdict: ESPN confirmed, active off the bench; expired `return 2026-12-10` removed, since he debuted that day; no role row, since the minutes target was not disclosed):** Dejounte Murray (30.6) debuted Thu 10 vs OKC off the bench. He played 18 min (11 in the first half): 12 pts on 4-8 FG, 2 stl, and +3, the team's best ([Arizona Sports, 10 Dec](https://arizonasports.com/nba/phoenix-suns/how-did-dejounte-murray-perform-suns-debut)). It was his first game since a left ankle sprain on 11 Nov ([Burn City Sports, 10 Dec](https://burncitysports.com/2026/12/10/dejounte-murray-suns-debut-vs-thunde)). Collin Gillespie (25.6) started beside Devin Booker (37.2). Ott set a minutes target but did not give the number: "We're kind of building him up." He said Murray and Gillespie will share the 48 PG minutes ([SI, 10 Dec](https://www.si.com/nba/suns/onsi/phoenix-suns-reveal-starting-lineup-oklahoma-city-thunder-dejounte-murray-debut)). RotoWire expects Murray to start "once he's up to speed and back in game shape" ([CBS, 10 Dec](https://www.cbssports.com/fantasy/basketball/news/suns-dejounte-murray-coming-off-bench-in-suns-debut/)). On playing beside Booker, Ott calls it a "pretty seamless fit", and Booker said "He has the ability to unlock that for me" ([Arizona Sports, 9 Dec](https://arizonasports.com/nba/phoenix-suns/bickley-dejounte-murrays-arrival-gives-devin-booker-a-pathway-to-return-to-mvp-conversations)). His L7 of 25.0 is one game (small sample) and 5.0 under his season 30.0; the cause is the 18-min limit. The slump flag's L30 of 19.0 (2) includes the 11 Nov game (13 FP, ESPN box via `gamelog.py`), after which the ankle sprain sidelined him. His next game is Sat 12 vs MIN.

### Coby White (30.0) (CHA, PG/SG, us)

- Rate **30.0** · role rate 35.4 · season 27.8 (15) · L7 32.0 (2) · L15 41.0 (6) · L30 35.1 (11) · projected 32.9
- ESPN: active
- **Minutes:** 31.3 min over his last 3 games against 24.7 for the season (+6.6)
- News (10 Dec): White totaled 21 points (6-14 FG, 4-8 3Pt, 5-5 FT), five rebounds, nine assists and one steal in 33 minutes during Thursday's 114-103 loss to the Knicks.
- News (08 Dec): White logged 20 points (8-22 FG, 4-9 3Pt), two rebounds and three assists over 31 minutes during Monday's 117-111 loss to the Raptors.
- **Research (verdict: role confirmed; added `role 30` through 2026-12-20):** Coby White's (30.0) season figure of 24.7 min reflects a minutes limit after his left calf strain, in place since he returned on 2 Nov ([Hoops Rumors, 20 Nov](https://www.hoopsrumors.com/2026/11/hornets-notes-white-james-allen-steinbach.html)). Since 28 Nov he has played 31, 31, 30, 31 and 33 min (ESPN boxes via `gamelog.py`), with 30.9 over his last three ([Yahoo/NBC minutes report, 10 Dec](https://sports.yahoo.com/nba/articles/2026-27-nba-minutes-report-180135041.html)). He was cleared from lower-back soreness on 7 Dec and "will keep his usual role as the Hornets' starting point guard" ([NBC Sports, 7 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-07/coby-white-back-upgraded-to-available-monday)). No report says the limit was formally lifted. The risk is Dennis Schroder (16.7): he returned from a hamstring strain on 7 Dec, played 16 min ([NBC Sports, 7 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-07/coby-white-back-upgraded-to-available-monday)), and "could eventually cut into" White's usage ([Yahoo/NBC, 10 Dec](https://sports.yahoo.com/nba/articles/2026-27-nba-minutes-report-180135041.html)). His L7 of 32.0 (2 games, small sample) is +4.2 over his season 27.8, under the 5-point line. I found no rest news.

### Dominick Barlow (28.1) (PHI, PF/C, us)

- Rate **28.1** · role rate 41.5 · season 31.7 (7) · L7 29.0 (2) · L15 35.2 (5) · L30 31.7 (7)
- ESPN: active
- **Minutes:** 26.0 min over his last 3 games against 19.9 for the season (+6.1)
- News (04 Dec): Barlow is in the starting lineup for Friday's game against the Hawks, Ky Carlin of USA Today reports.
- News (03 Dec): Barlow (back) is off the injury report for Friday's game against the Hawks, Adam Aaronson of PhillyVoice.com reports.
- **Research (verdict: ESPN confirmed; his start lasts only while Jaylen Brown sits; no row):** Dominick Barlow (28.1) started Thu 10 vs DET ([VAVEL lineup, 10 Dec](https://www.vavel.com/en-us/nba/2026/12/10/1283013-pistons-vs-76ers-live-score-nba.html)) and scored 32 FP in 23 min (ESPN box via `gamelog.py`). His four starts have run 18, 30, 25 and 23 min ([Fox Sports](https://www.foxsports.com/nba/dominick-barlow-player); `gamelog.py`). Jaylen Brown (41.6), out with a hamstring injury, missed his sixth straight game Thu but practised fully on Wed. Nurse gave no date ("we'll see"; [Inquirer, 9 Dec](https://www.inquirer.com/sixers/sixers-jaylen-brown-injury-update-nick-nurse-dean-wade-20261209.html)) and called Brown "Pretty good" after the game ([Yahoo, 11 Dec](https://sports.yahoo.com/nba/articles/nba-star-jaylen-brown-gets-021506530.html)). Brown's return: no timetable reported; *ESPN est.* 12 Dec, which is Sat vs ORL ([CBS Philadelphia, 10 Dec](https://www.cbsnews.com/philadelphia/news/sixers-vs-pistons-game-score-lebron-james/)). RotoWire says Barlow's start is "far from a given once Jaylen Brown (hamstring) is ready to return" ([Fox Sports, 2 Dec](https://www.foxsports.com/nba/dominick-barlow-player)). His L7 of 29.0 (2 games, small sample) is 2.7 under his season 31.7, inside the 5-point line.

### Scottie Barnes (55.7) (TOR, SG/SF, us)

- Rate **55.7** · season 55.3 (17) · L7 77.0 (2) · L15 70.4 (5) · L30 63.7 (9) · projected 43.7
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 17–18 Nov back-to-back, playing the games either side; sat the second night of the 01–02 Dec back-to-back, playing the games either side
- News (10 Dec): Barnes amassed 27 points (12-25 FG, 0-2 3Pt, 3-5 FT), six rebounds, 11 assists, two steals and three blocks across 38 minutes during Thursday's 130-119 win over Milwaukee.
- News (07 Dec): Barnes collected 54 points (23-38 FG, 1-3 3Pt, 7-10 FT), seven rebounds, seven assists and one block in 39 minutes during Monday's 117-111 win over Charlotte.
- **Research (verdict: flag cleared, no rest announced for Sun 13 @OKC or Mon 14 @CHA; no row):** Neither of his back-to-back misses was routine rest. On 18 Nov the Raptors held him out for planned "groin injury management" right after a four-game groin absence ([TSN, 18 Nov](https://www.tsn.ca/nba/article/raptors-star-barnes-groin-out-against-wizards-barrett-questionable/)). The 2 Dec miss was a right elbow contusion after a knee scare ([Hoops Rumors, 3 Dec](https://www.hoopsrumors.com/2026/12/raptors-notes-barrett-barnes-jackson-davis.html); [Hoops Rumors, 5 Dec](https://www.hoopsrumors.com/2026/12/raptors-share-injury-updates-on-barnes-barrett-cmb-more.html)). If he sits either night, Mon 14 @CHA (next week) is the more likely one, but nothing reported points to it. His L7 of 77.0 is a small sample (2 games), +21.7 on the season. It comes from a franchise-record-tying 54 points vs CHA ([WSB-TV/AP, 8 Dec](https://www.wsbtv.com/sports/scottie-barnes/HTPAOPBVBA7HJFNB57V7WXO4VQ/?outputType=amp)), plus 38–39 minutes a night while RJ Barrett (33.9) was out with a hamstring strain from 17 Nov ([Hoops Rumors, 5 Dec](https://www.hoopsrumors.com/2026/12/raptors-share-injury-updates-on-barnes-barrett-cmb-more.html)). Barrett returned Thu 10 with 17 points ([GMA/AFP, 11 Dec](https://www.gmanetwork.com/news/sports/basketball/1012330/nba-scottie-barnes-27-points-11-assists-power-raptors-past-bucks/story/)), which may cut into Barnes's usage.

### Trey Murphy III (36.3) (NO, SG/SF, us)

- Rate **36.3** · season 33.9 (16) · L7 35.0 (2) · L15 40.2 (5) · L30 37.7 (7) · projected 36.8
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 20–21 Nov back-to-back, playing the games either side; sat the second night of the 29–30 Nov back-to-back, playing the games either side
- News (11 Dec): Murphy has been traded to Brooklyn along with Jordan Poole in exchange for Michael Porter, Terance Mann, two first-round picks and two second-round picks, Shams Charania of ESPN reports.
- News (08 Dec): Murphy racked up 12 points (3-9 FG, 1-5 3Pt, 5-5 FT), two rebounds, two assists, one block and four steals across 30 minutes during Monday's 120-119 loss to the Warriors.
- **Research (verdict: ESPN corrected, now a Net; no row):**
  - **The trade:** ESPN's Shams Charania reports Murphy and Jordan Poole (21.9) are going to Brooklyn for Michael Porter Jr. (36.8), Terance Mann and four picks ([NBC Sports, 11 Dec](https://www.nbcsports.com/nba/news/blockbuster-trade-sends-nets-porter-jr-poole-to-pelicans-for-murphy-two-first-round-picks)). The deal came hours after Murphy played @BKN Thu 10 ([Yardbarker, 11 Dec](https://www.yardbarker.com/nba/articles/grade_the_trade_nets_land_trey_murphy_iii_in_blockbuster_deal_including_michael_porter_jr/s1_16751_44695744)).
  - **Debut:** the league still has to approve it. NetsDaily expects Murphy available Sun 13 vs BOS if it is approved Friday ([NetsDaily, 11 Dec](https://www.netsdaily.com/nets-free-agency-rumors-news/117263/blockbuster-nets-acquire-trey-murphy-iii-jordan-poole-for-michael-porter-jr-terance-mann-picks)).
  - **Role:** he takes Porter's starting spot ([NBC Sports fantasy, 11 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-11/shams-nets-acquire-trey-murphy-jordan-poole)).
  - **Schedule:** the Nets play on the same days the Pelicans would have (Sun 13; Mon 14, Wed 16, Fri 18, Sun 20) ([ESPN Nets schedule](https://www.espn.com/nba/team/schedule/_/name/bkn/brooklyn-nets)), so his game count does not change.
  - **Rest:** his 21 Nov second-night absence was "bilateral patellar tendinopathy injury maintenance" ([Yahoo, 21 Nov](https://sports.yahoo.com/articles/pelicans-rest-trey-murphy-against-182359369.html)). If Brooklyn keeps that plan, he would likely sit Mon 14 @DET (next week). That has not been announced, and no reason was found for the 30 Nov absence.

### Paul George (33.3) (BOS, SF/PF, us)

- Rate **33.3** · season 36.7 (20) · L7 23.5 (2) · L15 21.2 (5) · L30 32.9 (11) · projected 38.5
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 01–02 Nov back-to-back, playing the games either side; sat the second night of the 10–11 Nov back-to-back, playing the games either side; sat the second night of the 21–22 Nov back-to-back, playing the games either side; sat the second night of the 29–30 Nov back-to-back, playing the games either side
- News (09 Dec): George supplied nine points (3-15 FG, 1-8 3Pt, 2-2 FT), five rebounds, three assists and three steals in 34 minutes during Tuesday's 111-97 victory over the Hawks.
- News (05 Dec): George posted 16 points (5-12 FG, 0-5 3Pt, 6-7 FT), 10 rebounds and three assists across 34 minutes during Saturday's 117-103 win over Detroit.
- **Research (verdict: rest pattern confirmed, likely sits Mon 14 vs WSH (next week), plays Sun 13 @BKN; no row until the Celtics announce it, then `sit 2026-12-14`):**
  - **Rest:** Boston rested him on the second night of back-to-backs on 2 Nov ([HoopsHype, 2 Nov](https://www.hoopshype.com/story/sports/nba/rumors/2026/11/02/paul-george-rest-out/92568567007/)), 22 Nov ([FantasyPros, 22 Nov](https://www.fantasypros.com/nba/news/621898/paul-george-rest-ruled-out-sunday.php)) and 30 Nov. On 30 Nov RotoWire noted that "every absence has come during the second half of a back-to-back set" ([CBS/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/celtics-paul-george-resting-monday/)).
  - **Cup final:** Boston plays the NBA Cup final vs SA Fri 11 in Indianapolis ([CBS Sports, 9 Dec](https://www.cbssports.com/nba/news/nba-cup-semifinals-winners-losers-celtics-hawks-spurs-grizzlies/)). ESPN's fantasy schedule lists no Boston game that day, so the final does not count.
  - **Slump:** his L7 of 23.5 is a small sample (2 games), −13.2 on the season and −15.0 on his projection. The cause is shooting, not minutes. He went 3-of-15 with 1-of-8 threes in 34 minutes on Tue 8, and has hit 19.0% of his threes in December ([CBS/RotoWire, 9 Dec](https://www.cbssports.com/fantasy/basketball/news/celtics-paul-george-struggles-from-field-in-victory/)).

### Jalen Smith (31.2) (CHI, PF/C, us)

- Rate **31.2** · season 34.7 (20) · L7 23.0 (3) · L15 26.6 (5) · L30 37.3 (11) · projected 22.4
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec, Fri 18–Sat 19 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (04 Dec): Smith totaled 13 points (5-9 FG, 2-5 3Pt, 1-2 FT), 10 rebounds, four assists, one block and one steal over 26 minutes during Thursday's 116-104 loss to the Cavaliers.
- News (02 Dec): Smith ended with 26 points (10-15 FG, 6-10 3Pt), one rebound and four assists over 31 minutes during Tuesday's 123-117 victory over New York.
- **Research (verdict: flag cleared, no rest pattern and no role change found; no row):** His 14 Nov miss on the second night of a back-to-back was a left finger sprain from the night before, not rest ([NBC Sports, 14 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-14/jalen-smith-finger-questionable-saturday-vs-min)). No rest is reported for Sun 13 vs HOU or Mon 14 vs MIA. His L7 of 23.0 (3 games, −11.7 on the season) rests on one dud: 1-of-8 shooting in an 18-minute, 27-point blowout loss @BKN on 7 Dec ([IBTimes AU, 8 Dec](https://www.ibtimes.com.au/nets-rout-bulls-danny-wolf-double-double-1880062)). Thu 10 @ORL he had 14 points and 9 rebounds in 24 minutes ([Yardbarker, 11 Dec](https://www.yardbarker.com/nba/articles/chicago_bulls_get_big_update_on_jalen_smith_rumors/s1_17908_44695947)). That piece also says Marc Stein reports Chicago wants a first-round pick for Smith, and trade season opens about 15 Dec, so a trade could change his role.

## Free agents and waivers

### Kon Knueppel (33.5 †) (CHA, SG/SF, free agent)

- Rate **33.5** (small sample) · season -2.0 (1) → — · L7 — · L15 — · L30 — · projected 35.2
- ESPN: out, ESPN est. 18 Dec (Left Hamstring Strain, updated 2026-12-10)
- **Injury:** ESPN est. 18 Dec (Out, Left Hamstring Strain, updated 10 Dec), but the news said on 10 Dec: "Knueppel (hamstring) remains without a timetable for a return, Owen O'Connor of SI.com reports."
- News (10 Dec): Knueppel (hamstring) remains without a timetable for a return, Owen O'Connor of SI.com reports.
- News (08 Dec): Knueppel (hamstring) has progressed to individual basketball activity, Brett Siegel of ClutchPoints.com reports.
- **Research (verdict: ESPN confirmed as a floor, no timetable reported; `return 2026-12-14` removed, since no report supports it and ESPN's 18 Dec stands):** The Hornets said on 8 Dec that re-testing showed progress and that he has moved to individual basketball activity ([Hornets PR, 8 Dec](https://x.com/HornetsPR/status/2130399610267197870); [FantasyPros, 8 Dec](https://www.fantasypros.com/nba/news/625179/kon-knueppel-hamstring-progresses-to-individual-basketball-activity.php)). Charles Lee said on 10 Dec there is still no timetable. Individual work is not clearance for team practice or games, and he was out Thu 10 vs NY ([Heavy, 10 Dec](https://heavy.com/sports/nba/charlotte-hornets/kon-knueppel-injury-return-update/)). No report supports the 14 Dec row (Mon vs TOR). The row's own rule (7 days after the latest out listing, Thu 10) gives Fri 18 vs OKC ([ESPN schedule](https://www.espn.com/nba/team/schedule/_/name/cha)), which matches *ESPN est.* 18 Dec. A floor, not a clearance; it could be early, as he has not practised with the team. Season: one 6-minute game (small sample).

### Zach LaVine (30.5) (SAC, SG/SF, free agent)

- Rate **30.5** · season 32.6 (16) · L7 — · L15 — · L30 34.8 (6) · projected 32.0
- ESPN: out, ESPN est. 16 Dec (Right Knee Soreness, updated 2026-12-02)
- **Injury:** ESPN est. 16 Dec (Out, Right Knee Soreness, updated 02 Dec), but the news said on 02 Dec: "LaVine (knee) remains sidelined for at least two more weeks after an MRI revealed patellofemoral pain, James Ham of ESPN 1320 Sacramento reports."
- **Gap:** listed out, and no news in 5 days (ESPN est. 16 Dec)
- News (02 Dec): LaVine (knee) remains sidelined for at least two more weeks after an MRI revealed patellofemoral pain, James Ham of ESPN 1320 Sacramento reports.
- News (01 Dec): LaVine (knee) is listed as out for Wednesday's game versus Phoenix.
- **Research (verdict: nothing new found; keep the `return 2026-12-17` row):** Nothing has come out since the Kings' 2 Dec statement: the MRI showed patellofemoral pain, and he is out until a re-evaluation in about two weeks, around 16 Dec ([ESPN, 2 Dec](https://www.espn.com/nba/story/_/id/50668386/kings-zach-lavine-least-2-more-weeks-due-knee); [NBC Sports, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/zach-lavine-knee-to-be-re-evaluated-in-two-weeks)). He missed Thu 10 vs MIN, his sixth straight game, and there was no practice or re-evaluation news ([Athlon via Yahoo, 10 Dec](https://sports.yahoo.com/nba/articles/kings-announce-zach-lavine-news-010854781.html)). The re-evaluation is a check, not a return. No timetable has been reported beyond it. *ESPN est.* 16 Dec (Wed @OKC) is the earliest case. The row puts his first possible game at Fri 18 @NO ([ESPN schedule](https://www.espn.com/nba/team/schedule/_/name/sac)), so he should miss Sun 13 vs NO. L30 34.8 (6).

### Anthony Black (31.3 ‡ (29.5)) (ORL, PG/SG, free agent)

- Rate **29.5** · role rate 28.7 · season 32.8 (18) · L7 28.5 (2) · L15 24.5 (4) · L30 29.9 (12) · projected 28.2
- ESPN: active
- **Role:** came off the bench in his last 2 games after starting 13 of 16; 27.5 min in those 2, against 31.4 for the season
- **Rest:** back-to-back Fri 18–Sat 19 Dec; sat the second night of the 01–02 Nov back-to-back, playing the games either side; sat the first night of the 28–29 Nov back-to-back, playing the games either side
- News (09 Dec): Black amassed eight points (1-4 FG, 0-1 3Pt, 6-6 FT), eight rebounds, three assists, one block and three steals over 30 minutes during Sunday's 118-105 win over the Cavaliers.
- News (03 Dec): Black produced 11 points (3-12 FG, 0-3 3Pt, 5-6 FT), eight rebounds and eight assists over 32 minutes during Wednesday's 104-96 win over the Mavericks.
- **Research (verdict: bench role confirmed; `role 30` trimmed to `role 27` through 2026-12-22):** He came off the bench again Thu 10 vs CHI, with Goga Bitadze (19.5) starting: 25 min, 5 pts (2-4 FG), 4 reb, 6 ast ([ESPN box score, 10 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937108)). His four bench games since 29 Nov ran 19, 32, 30 and 25 min ([ESPN game log](https://www.espn.com/nba/player/gamelog/_/id/4712849/anthony-black)), an average of 26.5. Kevin Porter Jr. (33.6) is ramping up behind him (22 min, 24 pts Thu). Paolo Banchero (41.8 †) is "right on schedule" with no timetable reported ([SI, 1 Dec](https://www.si.com/nba/magic/onsi/paolo-banchero-gives-positive-update-about-progress-01m8qazykjkg)), *ESPN est.* 14 Dec, and his return could cut these minutes further. L7 28.5 (2 games, small sample) is −4.3 against the season, from the minutes. No rest announced for Fri 18 @BKN–Sat 19 @ATL; his 28 Nov miss was back soreness ([NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/anthony-black-back-available-vs-detroit)).

### Norman Powell (29.1) (CHI, SG/SF, free agent)

- Rate **29.1** · season 29.0 (14) · L7 15.0 (1) · L15 15.0 (1) · L30 32.7 (6) · projected 36.0
- ESPN: active
- **Role:** news on 10 Dec: "Powell (hamstring) will start and play 22-to-26 minutes during Thursday's game against Orlando, K.C."
- **Minutes:** news on 09 Dec: "Powell has missed Chicago's last seven games, but he's been ramping up in practices."
- News (10 Dec): Powell (hamstring) will start and play 22-to-26 minutes during Thursday's game against Orlando, K.C. Johnson of Chicago Sports Network reports.
- News (09 Dec): Powell (hamstring) is off the injury report for Thursday's game against Orlando.
- **Research (verdict: flag cleared, he is back; expired `return 2026-12-10` removed; no sit row):** He started Thu 10 @ORL under a 22–26 minute cap ([CBS/RotoWire, 10 Dec](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-returning-under-minutes-restriction/)) and played 26 min: 14 pts (6-13 FG), 1 reb, 2 ast, no steals or blocks ([ESPN box score, 10 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937108)). That game is his whole L7 of 15.0 (1 game, small sample, −14.0): capped minutes, little beyond scoring. No setback reported ([ClutchPoints via Yahoo, 11 Dec](https://sports.yahoo.com/nba/articles/norman-powell-instant-reaction-upsetting-052818653.html)) and no listing for Sun 13 vs HOU found yet. Chicago then plays five games in seven days ([Yahoo, 11 Dec](https://sports.yahoo.com/nba/articles/giddey-powell-return-chicago-bulls-025120456.html)), with back-to-backs on Sun 13–Mon 14 vs MIA and Fri 18–Sat 19 ([ESPN schedule](https://www.espn.com/nba/team/schedule/_/name/chi)). No minutes plan or rest night has been announced, so treat Mon 14 as a risk to watch.

### Tre Jones (28.2) (CHI, PG, free agent)

- Rate **28.2** · role rate 38.2 · season 25.9 (23) · L7 27.7 (3) · L15 31.0 (6) · L30 28.3 (14) · projected 25.8
- ESPN: active
- **Role:** started 1 of his last 2 games after 1 of 21 before; 30.0 min in his starts, against 20.3 for the season
- **Role:** news on 07 Dec: "Jones will start Monday's game against Brooklyn."
- News (10 Dec): Jones is coming off the bench in Thursday's game against the Magic.
- News (08 Dec): Jones had 10 points (4-12 FG, 0-2 3Pt, 2-2 FT), five rebounds, six assists and three steals across 24 minutes during Monday's 118-91 loss to Brooklyn.
- **Research (verdict: flag cleared, back to the bench; no row):** With Josh Giddey (37.8) and Norman Powell (29.1) back Thu 10 @ORL, Tre Jones (28.2) and Buddy Hield (23.1) both returned to the bench ([NBC Sports, 10 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-10/chi-starts-giddey-powell-okoro-buzelis-smith)). He played 20 min for 17 pts (6-10 FG), 3 reb and 1 ast, 26 FP ([ESPN box score, 10 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937108)), in line with his 20.3-minute season. His starts were fill-ins: Giddey (37.8) missed Mon 7 vs BKN with hamstring tightness ([SI, 11 Dec](https://www.si.com/nba/bulls/onsi/3-takeaways-after-bulls-show-fight-in-messy-win-over-the-magic-10); [NBC Sports, 9 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-09/josh-giddey-hamstring-gets-in-limited-practice)). The 38.2 role rate should not apply. If either of them rests during the back-to-backs (Sun 13–Mon 14, Fri 18–Sat 19; [ESPN schedule](https://www.espn.com/nba/team/schedule/_/name/chi)), he starts again, but no rest has been announced. L7 27.7 (3), +1.8.

### Daniel Gafford (32.9) (DAL, C, free agent)

- Rate **32.9** · role rate 43.4 · season 31.6 (23) · L7 78.0 (2) · L15 41.4 (5) · L30 32.6 (12) · projected 29.3
- ESPN: active
- **Minutes:** 32.3 min over his last 3 games against 23.5 for the season (+8.8)
- News (05 Dec): Gafford racked up 32 points (12-17 FG, 3-3 3Pt, 5-8 FT), 11 rebounds, five assists, one block and three steals over 33 minutes during Friday's 129-122 loss to San Antonio.
- News (30 Nov): Gafford (shoulder) is available for Monday's matchup with the Celtics.
- **Research (verdict: role confirmed, minutes partly; added `role 28` through 2026-12-21, rather than his last-3 average of 32.3):** He is the full-time starting C ([ClutchPoints, 10 Dec](https://clutchpoints.com/nba/dallas-mavericks/mavericks-news-daniel-gafford-huge-first-half-blazers-unlike-any-other-nba-history)) because Dereck Lively II (21.3) is still out. Lively is in non-contact practice and will be re-evaluated in two weeks ([Yahoo, 7 Dec](https://sports.yahoo.com/nba/breaking-news/article/dereck-lively-ii-injury-update-mavericks-to-re-evaluate-center-in-2-weeks-due-to-foot-injury-154109106.html)); Stein reports the team hopes for January ([SI, 10 Dec](https://si.com/nba/mavericks/onsi/injury-report-dallas-mavericks--portland-trail-blazers-deep-week-off-)); *ESPN est.* 22 Dec. RotoWire credits Lively's absence for the extra time: 27.3 min over his last seven ([CBS, 5 Dec](https://www.cbssports.com/fantasy/basketball/news/mavericks-daniel-gafford-big-double-double-against-spurs/)). He also played 31 min in a 34-point blowout win on Thu 10 ([DSJ box, 10 Dec](https://dallassportsjournal.com/live/portland-trail-blazers-vs-dallas-mavericks-2026-12-10/)). His L7 of 78.0 is a small sample of 2 games, driven by minutes plus hot shooting: 12-17 FG and 3-3 from three on 4 Dec, then 9-11 FG and 2-2 from three on 10 Dec ([DSJ, 10 Dec](https://dallassportsjournal.com/daniel-gafford-mavericks-three-point-shooting-trail-blazers/)).

### Isaiah Joe (30.3) (DET, SG, free agent)

- Rate **30.3** · role rate 40.1 · season 29.8 (13) → 32.1 (12) · L7 38.0 (2) · L15 42.5 (6) · L30 35.4 (10) · projected 20.1
- ESPN: active
- **Minutes:** 33.0 min over his last 3 games against 26.4 for the season (+6.6)
- News (05 Dec): Joe delivered 21 points (8-16 FG, 5-9 3Pt), a rebound and three steals across 32 minutes during Saturday's 117-103 loss to the Celtics.
- News (02 Dec): Joe finished Wednesday's 97-89 victory over the Grizzlies with 15 points (4-11 FG, 4-10 3Pt, 3-3 FT), one assist and four steals in 36 minutes.
- **Research (verdict: role confirmed; added `role 31` through 2026-12-24):** Cade Cunningham (49.0) is not back. Shams reports he will be re-evaluated in two weeks ([NBC Sports, 10 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-10/shams-cade-cunningham-out-at-least-two-more-weeks)), which means at least eight more games ([ClickOnDetroit, 10 Dec](https://www.clickondetroit.com/sports/2026/12/11/cade-cunningham-injury-update-detroit-pistons-star-to-miss-2-more-weeks-with-right-knee-tendinopathy/)); *ESPN est.* 27 Dec. Joe started Thu 10 @PHI and played 30 min, and Rotoworld expects a similar workload while Cunningham is out. He came off the bench once (29 Nov) and still played 33 min ([NBC Sports, 10 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-24/det-starts-jenkins-joe-huerter-ausar-collins)). NBC's minutes report puts him at 33.0, 32.0 and 27.8 min over his last 3, 5 and 10 games ([Yahoo, 10 Dec](https://sports.yahoo.com/nba/articles/2026-27-nba-minutes-report-180135041.html)). His L7 runs +8 over the season because of those starter minutes (small sample: 2 games).

### P.J. Washington (28.5) (DAL, SF/PF, free agent)

- Rate **28.5** · role rate 34.1 · season 28.1 (21) · L7 31.5 (2) · L15 26.8 (5) · L30 26.7 (10) · projected 26.9
- ESPN: active
- **Minutes:** 37.0 min over his last 3 games against 30.8 for the season (+6.2)
- News (10 Dec): Washington (illness) is available for Thursday's game against the Trail Blazers.
- News (09 Dec): Washington (illness) is questionable for Thursday's game against Portland.
- **Research (verdict: flag cleared; no row):** The minutes spike came while Caleb Martin (21.4) missed three games with an ankle sprain ([NBC Sports, 4 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-04/caleb-martin-ankle-out-friday-vs-spurs)). Washington played 44 min on 2 Dec ([DSJ box, 2 Dec](https://dallassportsjournal.com/live/orlando-magic-vs-dallas-mavericks-2026-12-02/)) and 38 on 4 Dec (per the NBC note below). Martin returned to the starting lineup on Thu 10, and NBC flagged that Washington's minutes could drop ([NBC Sports, 10 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-10/mavs-start-kyrie-martin-flagg-p-j-gafford)). He played 28 min in the 129-95 rout ([DSJ box, 10 Dec](https://dallassportsjournal.com/live/portland-trail-blazers-vs-dallas-mavericks-2026-12-10/)). The illness is a repeat: he missed an earlier back-to-back with it, then was questionable and played on 10 Dec ([SI, 10 Dec](https://si.com/nba/mavericks/onsi/injury-report-dallas-mavericks--portland-trail-blazers-deep-week-off-)). Dallas's next game is Mon 14 vs MIL. His L7 is within 5 of his season average (small sample: 2 games).

### Neemias Queta (27.8) (BOS, C, free agent)

- Rate **27.8** · season 27.1 (23) · L7 22.5 (2) · L15 23.3 (6) · L30 28.8 (13) · projected 27.2
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 15–16 Nov back-to-back, playing the games either side
- News (09 Dec): Queta notched eight points (3-3 FG, 1-1 3Pt, 1-2 FT), six rebounds, three assists and one block over 27 minutes during Tuesday's 111-97 win over the Hawks.
- News (07 Dec): Queta supplied 10 points (4-7 FG, 1-1 3Pt, 1-1 FT), six rebounds, two assists and one steal in 19 minutes before fouling out of Saturday's 117-103 victory over the Pistons.
- **Research (verdict: nothing new found; no row, recheck Boston's Sun 13 injury report):** No rest has been announced for this week's back-to-back, Sun 13 @BKN and Mon 14 vs WSH ([FanDuel schedule](https://fanduel.com/research/2026-27-boston-celtics-schedule-results-tv-channel)). The pattern is real. On 16 Nov, Boston listed him questionable for rest on the second night, after 15 min in a blowout the night before, and then ruled him out ([NBC Sports, 16 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-16/neemias-queta-rest-downgraded-to-out-monday)). A Mon 14 sit is plausible but unconfirmed. His minutes dipped (19–27) after Mitchell Robinson (20.7) returned from a five-game illness absence around 30 Nov (same NBC page). He also fouled out in 19 min on 5 Dec. His L7 is −4.6, under the 5-point mark (small sample: 2 games).

### Julian Reese (15.2) (NO, PF, free agent)

- Rate **15.2** · season 4.3 (6) · L7 — · L15 — · L30 6.0 (3)
- ESPN: day-to-day, ESPN est. 11 Dec (Right Knee, updated 2026-11-25)
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (16 Nov): The Pelicans transferred Reese from the G League's Laketown Squadron, and he will be available for New Orleans' game against the Warriors on Monday.
- News (24 Sep): Reese agreed to a two-way contract with the Pelicans on Thursday, Keith Smith of Spotrac.com reports.
- **Research (verdict: ESPN corrected, the knee tag is stale; no row):** The Pelicans' injury report for Thu 10 @BKN listed Reese as "with the G League," which is an assignment, with no injury given ([Yahoo/Athlon, 9 Dec](https://sports.yahoo.com/nba/articles/pelicans-vs-nets-injury-report-215451849.html)). ESPN's day-to-day tag goes back to the right knee contusion that kept him out of a G League game on 24 Nov ([RotoWire, 25 Nov](https://www.rotowire.com/basketball/headlines/julian-reese-injury-sidelined-due-to-injury-540924)). *ESPN est.* 11 Dec; no NBA return timetable has been reported. He is a two-way player who has averaged 4.3 FP in 3–9 min across 6 NBA games. His rate rests on the prior, not on NBA minutes, so the rest flag for the Sun 13–Mon 14 back-to-back does not matter.

### CJ McCollum (30.4) (ATL, PG/SG, free agent)

- Rate **30.4** · season 28.9 (14) · L7 — · L15 — · L30 44.5 (2) · projected 32.4
- ESPN: out, ESPN est. 19 Dec (Left Calf Strain, updated 2026-11-17)
- **Gap:** listed out, and no news in 5 days (ESPN est. 19 Dec)
- News (17 Nov): McCollum (calf) will miss at least four weeks, per Brad Rowland of the Locked On Podcast Network.
- News (16 Nov): McCollum closed Sunday's 113-106 victory over the Bucks with 20 points (5-10 FG, 1-3 3Pt, 9-9 FT), four rebounds, two assists and four steals across 30 minutes.
- **Research (verdict: nothing new found; keep the existing `return 2026-12-16` row, which in effect means Thu 17 @DEN, the Hawks' first game after it):** He is still out with the left calf strain. Atlanta's four-week re-evaluation falls around 15 Dec. He told NBA on Prime he hoped to resume jumping and shooting Mon 7 Dec, and the Hawks have set no return date ([Yahoo/Roundtable, 5 Dec](https://sports.yahoo.com/nba/articles/hawks-cj-mccollum-hopes-resume-014140134.html)). He was ruled out for Tue 8 vs BOS and called "inching closer," "possibly before Christmas" ([Yahoo/Athlon, 8 Dec](https://sports.yahoo.com/nba/articles/atlanta-hawks-announce-injury-report-161121868.html)). No report says whether the 7 Dec shooting session happened. Reported timeline: re-evaluation about 15 Dec, a floor rather than a clearance; *ESPN est.* 19 Dec. Atlanta plays Sat 12 @POR, Mon 14 @PHX, Thu 17 @DEN and Sat 19 vs ORL.

## Opponents: this week and next

### Bones Hyland (25.1) (MIN, PG, Team Nic Kerr)

- Rate **25.1** · role rate 36.7 · season 24.0 (25) · L7 31.5 (2) · L15 33.0 (7) · L30 28.2 (14) · projected 17.1
- ESPN: active
- **Minutes:** 26.0 min over his last 3 games against 17.0 for the season (+9.0)
- News (07 Dec): Hyland closed with 17 points (6-12 FG, 3-7 3Pt, 2-2 FT), five rebounds, four assists, one block and two steals over 28 minutes during Sunday's 105-104 victory over the Clippers.
- News (02 Dec): Hyland contributed 16 points (5-13 FG, 3-6 3Pt, 3-6 FT), five rebounds, eight assists and two steals across 22 minutes during Tuesday's 113-104 victory over the Trail Blazers.
- **Research (verdict: ESPN confirmed (active); the minutes rise is real but lasts only while LaMelo Ball is out, so no row):** Hyland scored 21 (6-12 from three) in 25 minutes off the bench in Thursday's loss at SAC, his sixth straight game with 15+ points. NBC calls him "worth rostering" until LaMelo Ball (35.2) returns ([NBC Sports, 11 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-11/bones-hyland-hits-six-triples-scores-21-points)). He has played 22–28 minutes in all six games since Ball's sprain, against 16–17 before it (`council/gamelog.py`). Ball has no timetable reported (*ESPN est.* 12 Dec), but ESPN's Anthony Slater says he will be back "very soon" ([Heavy, 10 Dec](https://heavy.com/sports/nba/minnesota-timberwolves/timberwolves-lamelo-ball-injury-update-return/)). Anthony Edwards (48.6) (right knee arthroscopy) is "weeks away at minimum", *ESPN est.* 21 Dec ([Yahoo, 10 Dec](https://sports.yahoo.com/nba/articles/mn-timberwolves-rule-young-big-214130636.html)), so some guard minutes stay open after Ball returns. L7 31.5 (2) is +7.5 on the season, a small sample. The cause is minutes.

### Victor Wembanyama (69.6) (SA, C, Cream Abdul-Yammar)

- Rate **69.6** · season 72.7 (23) · L7 63.0 (2) · L15 74.3 (6) · L30 73.8 (12) · projected 60.5
- ESPN: day-to-day, ESPN est. 11 Dec (Left Knee, updated 2026-12-10)
- **Rest:** back-to-back Tue 15–Wed 16 Dec; sat the second night of the 29–30 Nov back-to-back, playing the games either side
- News (10 Dec): Wembanyama is questionable for Friday's NBA Cup championship game against Boston due to a left knee contusion.
- News (09 Dec): Wembanyama finished Tuesday's 109-91 win over the Grizzlies with 35 points (11-24 FG, 4-9 3Pt, 9-11 FT), 14 rebounds, three blocks and one assist in 35 minutes.
- **Research (verdict: ESPN confirmed; no row):** He has a left knee contusion and briefly went to the locker room during Tuesday's semifinal win over Memphis. He is questionable for Friday's NBA Cup final vs Boston ([USA Today via Yahoo, 10 Dec](https://sports.yahoo.com/nba/articles/victor-wembanyama-dylan-harper-questionable-193346873.html)). He practiced Thursday and said "I intend to play every game in my career". Mitch Johnson said the Spurs won't risk his long-term well-being ([Eurohoops, 11 Dec](https://www.eurohoops.net/en/nba-news/2047701/victor-wembanyama-talks-injury-status-cup-final-san-antonio-spurs-nba/)). The final doesn't count toward the regular season (same source), so his next fantasy game is Sun 13 vs LAC. No status has been reported for that game, *ESPN est.* 11 Dec. Rest risk: he sat the second night of the 29–30 Nov back-to-back with a minor lower back injury ([Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/spurs-victor-wembanyama-sitting-against-232625433.html)). No sit has been announced for Wed 16 @TOR. L7 63.0 (2) (−9.7) is a small sample: 64 and 62 FP in 36 and 35 minutes. No cause found beyond the 8 Dec knee knock.

### Luka Doncic (58.8) (LAL, PG, Team Nic Kerr)

- Rate **58.8** · season 60.9 (21) · L7 50.0 (1) · L15 62.0 (5) · L30 52.9 (11) · projected 60.6
- ESPN: day-to-day, ESPN est. 14 Dec (Right Calf Bruise, updated 2026-12-11)
- **Rest:** back-to-back Fri 18–Sat 19 Dec; sat the second night of the 27–28 Oct back-to-back, playing the games either side; sat the first night of the 08–09 Nov back-to-back, playing the games either side
- News (09 Dec): Doncic (calf) has been ruled out for Thursday's game against the Jazz.
- News (08 Dec): Doncic (calf) did not practice Tuesday, Dan Woike of The Athletic reports.
- **Research (verdict: ESPN confirmed; no row):** Right calf contusion: a Thunder player's knee hit the back of his right leg in the first half of Sunday's win at OKC. He played through it (27 points), missed practice Tuesday and Wednesday, and sat Thursday vs Utah ([MyNewsLA, 10 Dec](https://mynewsla.com/sports/2026/12/10/luka-doncic-to-miss-thursday-evenings-game-due-to-calf-injury/)). The team has given no timetable. Redick says he "continues to get better" ([HoopsHype via Yahoo, 10 Dec](https://sports.yahoo.com/nba/articles/luka-don-calf-contusion-continues-020655262.html)). A source told Dave McMenamin it was "caution more so than concern", and Mon 14 vs NO is the likely return ([Heavy, 10 Dec](https://heavy.com/sports/nba/los-angeles-lakers/luka-doncic-playing-tonight-injury-update-and-return-timeline)), which matches *ESPN est.* 14 Dec. After that come Wed 16 @MIN and the Fri 18 @MIN–Sat 19 @DEN back-to-back, with no rest announced. His 8 Nov absence was for low back tightness, not rest ([MyNewsLA, 10 Dec](https://mynewsla.com/sports/2026/12/10/luka-doncic-to-miss-thursday-evenings-game-due-to-calf-injury/)). L7 50.0 (1) is one game played through the bruise, so it is noise.

### Austin Reaves (38.7) (LAL, PG/SG, Cream Abdul-Yammar)

- Rate **38.7** · season 38.5 (18) · L7 54.5 (2) · L15 36.8 (6) · L30 38.0 (7) · projected 43.3
- ESPN: active
- **Rest:** back-to-back Fri 18–Sat 19 Dec; sat the second night of the 08–09 Nov back-to-back, playing the games either side
- News (11 Dec): Reaves totaled 34 points (14-26 FG, 0-5 3Pt, 6-8 FT), three rebounds, seven assists and four steals in 35 minutes during Thursday's 120-119 loss to Utah.
- News (09 Dec): Reaves (heel) is not listed on the injury report for Thursday's game against the Jazz.
- **Research (verdict: flag cleared; no row):** Heel: he missed Tuesday's practice, returned Wednesday and was not on Thursday's report. He then scored 34 points (14-26 FG, 0-5 from three) with 7 assists and 4 steals in 35 minutes vs Utah ([CBS Sports, 11 Dec](https://www.cbssports.com/fantasy/basketball/news/lakers-austin-reaves-drops-34-points-in-loss/); [NBC Sports, 11 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-11/austin-reaves-carries-with-34-3-7-4-in-loss-to-uta)). L7 54.5 (2) is +16.0 on the season, a small sample: 51 FP in 39 minutes on 6 Dec, then 58 FP carrying the offense with Luka Doncic (58.8) out (calf, no timetable reported, *ESPN est.* 14 Dec) ([NBC Sports, 11 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-11/austin-reaves-carries-with-34-3-7-4-in-loss-to-uta)). The Lakers have no game until Mon 14 vs NO ([ESPN schedule](https://www.espn.com/nba/team/schedule/_/name/lal/los-angeles-lakers)), so Cream gets no more games from him this week. No rest has been announced for the Fri 18 @MIN–Sat 19 @DEN back-to-back.

### Immanuel Quickley (37.9) (TOR, PG/SG, Cream Abdul-Yammar)

- Rate **37.9** · season 37.8 (20) · L7 36.0 (2) · L15 48.6 (5) · L30 39.5 (12) · projected 34.9
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 01–02 Dec back-to-back, playing the games either side
- News (08 Dec): Quickley registered eight points (3-13 FG, 1-7 3Pt, 1-1 FT), four rebounds and 10 assists across 32 minutes during Monday's 117-111 victory over Charlotte.
- News (05 Dec): Quickley (foot) is good to go for Monday's game against the Hornets, Vivek Jacob of the Raptors' official site reports.
- **Research (verdict: nothing new found; no row):** He looks healthy: 16 points, 7 rebounds and 11 assists in 34:46 in Thursday's win at MIL ([NBC Sports, 10 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-10/immanuel-quickley-with-16-7-11-in-the-win-vs-bucks)). Rest risk is on Mon 14 @CHA, the second night after Sun 13 @OKC. His one back-to-back sit this season, Wed 2 Dec @SA, was listed as "right plantar fasciitis injury management" ([Heavy, 2 Dec](https://heavy.com/sports/nba/toronto-raptors/immanuel-quickley-injury-raptors-spurs/)). He played both nights of the 1–2 Nov, 11–12 Nov and 17–18 Nov back-to-backs (`council/gamelog.py`). No sit has been announced for 14 Dec. L7 36.0 (2) is within 2 FP of his 37.8 season average, a small sample.

### James Harden (37.0) (CLE, PG/SG, Team Nic Kerr)

- Rate **37.0** · season 34.7 (22) · L7 32.7 (3) · L15 32.8 (5) · L30 40.1 (11) · projected 42.1
- ESPN: active
- **Rest:** back-to-back Tue 15–Wed 16 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (10 Dec): Harden produced 20 points (8-14 FG, 2-3 3Pt, 2-2 FT), five rebounds, four assists and two steals in 26 minutes during Thursday's 139-89 loss to Miami.
- News (06 Dec): Harden ended with 12 points (4-17 FG, 4-11 3Pt), five rebounds and five assists in 35 minutes during Sunday's 118-105 loss to Orlando.
- **Research (verdict: nothing new found; no row):** He looks healthy: 20 points (8-14 FG), 5 rebounds, 4 assists and 2 steals in 26 minutes of Thursday's 139-89 loss in Miami. The low minutes came from the blowout ([Fantasy Alarm, 10 Dec](https://www.fantasyalarm.com/player-news/3846342/harden-scores-20-in-cavaliers-loss-to-heat)). Cleveland (10-14) held a player-driven meeting afterwards, and Harden said "we've got to stop talking and just go out there and do it" ([AP via Yahoo, 11 Dec](https://sports.yahoo.com/nba/articles/cavs-hold-team-meeting-50-042335032.html)). No sit has been announced for Wed 16 @ORL, the second night after Tue 15 vs SA. His one sit, Sat 14 Nov vs DAL, was a rest for four starters after flight delays ([Hoops Rumors, 14 Nov](https://www.hoopsrumors.com/2026/11/cavaliers-resting-four-starters-due-to-flight-issues.html)). He played the second night of the 6–7 Nov back-to-back (34 min, `council/gamelog.py`). L7 32.7 (3) is within 2 FP of his 34.7 season average.

## Other rosters: injury flags only

### Paolo Banchero (41.8 †) (ORL, SF/PF, Dr White Slong)

- Rate **41.8** (small sample) · season 47.0 (2) · L7 — · L15 — · L30 — · projected 39.0
- ESPN: out, ESPN est. 14 Dec (Right Ankle Sprain, updated 2026-12-04)
- **Injury:** ESPN est. 14 Dec (Out, Right Ankle Sprain, updated 04 Dec), but the news said on 04 Dec: "Banchero (ankle) is "progressing well" in his recovery and has done some on-court work, though head coach Sean Sweeney said Friday that he's still without a timetable to return, Jason Beede of the Orlando Sentinel reports."
- **Gap:** listed out, and no news in 5 days (ESPN est. 14 Dec)
- News (04 Dec): Banchero (ankle) is "progressing well" in his recovery and has done some on-court work, though head coach Sean Sweeney said Friday that he's still without a timetable to return, Jason Beede of the Orlando Sentinel reports.
- News (29 Nov): Banchero (ankle) has been participating in on-court work and remains "right on schedule," Jason Beede of the Orlando Sentinel reports.
- **Research (verdict: flag cleared, but ESPN's date is unconfirmed: no timetable reported; no row):** The gap is closed. On 8 Dec Sweeney said Paolo Banchero (41.8 †, small sample) is "doing more and more" but works "more on his own" than with the team, on "his health and then his conditioning". He gave no timeline and said Orlando won't rush him ([Orlando Sentinel via Yahoo, 8 Dec](https://sports.yahoo.com/nba/articles/magic-paolo-banchero-doing-more-223500114.html)). That repeats the 4 Dec "no timetable" line ([CBS/RotoWire, 4 Dec](https://www.cbssports.com/fantasy/basketball/news/magics-paolo-banchero-remains-without-timetable/)). He was listed OUT (ankle) against Chicago on Thursday ([SI, 10 Dec](https://www.si.com/nba/bulls/onsi/bulls-at-magic-6-00-pm-ct-norman-powell-s-return-starting-lineups-how-to-watch-10)). No timetable reported; *ESPN est.* 14 Dec, which looks optimistic with his conditioning still ahead. His L7, L15 and L30 windows are empty because he has played 2 games.

### AJ Dybantsa (33.8) (WSH, SF, Dr White Slong)

- Rate **33.8** · season 32.6 (20) · L7 42.3 (3) · L15 37.2 (5) · L30 35.1 (13) · projected 32.9
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 10 Dec: "Dybantsa (illness) has been downgraded to questionable for Thursday's game against Indiana."
- News (10 Dec): Dybantsa notched 16 points (6-15 FG, 0-2 3Pt, 4-4 FT), 10 rebounds, two assists and one block across 35 minutes during Thursday's 106-105 win over the Pacers.
- News (10 Dec): Dybantsa (illness) will play Thursday against the Pacers, Josh Robbins of The Athletic reports.
- **Research (verdict: flag cleared; no row):** AJ Dybantsa (33.8) was downgraded to questionable with an illness on Thursday ([NBC Sports, 10 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-10/aj-dybantsa-illness-now-questionable-vs-indiana)), then upgraded to available in his usual starting role. He played 35 minutes against Indiana for 16 points and 10 rebounds ([NBC Sports, 10 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-10/aj-dybantsa-illness-upgraded-to-available)). His L7 of 42.3 (3 games) is +9.7 on his season average, and the cause is shooting, not minutes: he played 35 minutes in each of the 3 games, near his usual 34. He set career highs of 25 points and 14 rebounds on 12-of-20 against Miami on 3 Dec ([Yahoo, 4 Dec](https://sports.yahoo.com/nba/articles/wizards-rookie-aj-dybantsa-sets-074624584.html)), then scored 25 on 8-of-14 against New York on 6 Dec (same NBC page). Three games is a short window.

### Anthony Edwards (48.6) (MIN, SG/SF, Melbourne poopoo)

- Rate **48.6** · season 52.5 (4) · L7 — · L15 — · L30 — · projected 47.2
- ESPN: out, ESPN est. 21 Dec (Right Knee Surgery, updated 2026-10-29)
- **Gap:** listed out, and no news in 5 days (ESPN est. 21 Dec)
- News (29 Oct): Edwards underwent a successful arthroscopic procedure on his right knee Thursday, the Timberwolves announced.
- News (27 Oct): Edwards will undergo arthroscopic right knee surgery and is expected to miss up to two months, Shams Charania of ESPN reports.
- **Research (verdict: ESPN corrected, he returns later than 21 Dec; no row: a floor rather than a date, on another roster and outside both our matchups):** No timetable has been reported against *ESPN est.* 21 Dec. Chris Finch doesn't expect Anthony Edwards (48.6) back for the Christmas game against OKC: "I don't think it would be that early" ([Pioneer Press via Yahoo, 19 Nov](https://sports.yahoo.com/articles/anthony-edwards-details-knee-rehab-204000385.html)). Edwards: "I don't know when" ([PFN via Yahoo, 20 Nov](https://sports.yahoo.com/articles/don-t-know-timberwolves-anthony-130001007.html)). The Athletic's Krawczynski: "My guess remains to be sometime in January" ([BasketballNews, 24 Nov](https://www.basketballnews.com/news/basketballnews-nba-active-news-minnesota-timberwolves-insider-provides-anthony-edwards-return-update-amid-lengthy-injury/)). He was out against Sacramento on 10 Dec with no return date given ([SI, 10 Dec](https://si.com/nba/kings/onsi/kings-put-timberwolves-on-upset-watch-with-lopsided-injury-report)). No report of on-court work was found. His L7, L15 and L30 windows are empty because he has played 4 games.

### Cameron Boozer (38.3) (MEM, PF, Lauri Birds)

- Rate **38.3** · season 38.9 (16) · L7 — · L15 — · L30 45.5 (6) · projected 34.3
- ESPN: out, ESPN est. 21 Dec (Right Ankle Sprain, updated 2026-11-23)
- **Gap:** listed out, and no news in 5 days (ESPN est. 21 Dec)
- News (23 Nov): Boozer (ankle) will be re-evaluated in four weeks, Brett Siegel of ClutchPoints.com reports.
- News (22 Nov): Boozer (ankle) won't play in Monday's game against the Hornets.
- **Research (verdict: ESPN confirmed as a re-evaluation date, not a return; no row):** On 23 Nov Memphis announced a moderate-grade, "structurally stable" medial sprain of the right ankle for Cameron Boozer (38.3), with a re-evaluation in four weeks ([NBA.com/AP, 23 Nov](https://www.nba.com/news/memphis-cameron-boozer-to-miss-at-least-a-month-with-sprained-right-ankle)). Four weeks lands on *ESPN est.* 21 Dec, but that date is a checkpoint, so his return could come later. He was OUT for the 8 Dec Cup semifinal against San Antonio and inactive on 5 Dec against Portland, with no new timeline given ([Air Alamo, 8 Dec](https://airalamo.com/spurs-grizzlies-injury-report-ty-jerome-luke-kornet-out-memphis-chasing-last-year-s-spurs-story)). No team update was found since 23 Nov, and no return date has been reported.

## Sources

- ESPN fantasy player news (`site.api.espn.com/apis/fantasy/v2/games/fba/news/players`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-12-11 07:46 UTC.
