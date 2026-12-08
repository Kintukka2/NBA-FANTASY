# News watch: 08 Dec 2026

- Generated 2026-12-08 19:34 UTC by `council/news_watch.py`. This is **data, not a verdict**: each flag is a question for the research step.
- **Scope:** 14 on our roster, 46 free agents and waiver players (the top 40 by rate, and injured ones worth 25+ FP/g last season or on projection), and 97 on other teams' rosters (injury flags only, except this week's and next week's opponents: Cream Abdul-Yammar, Team Nic Kerr). News is ESPN's fantasy feed (RotoWire's notes); role, minutes and rest read the last 4 days.
- **Flags:** 28 players. *injury*: ESPN's label or date disagrees with the news; *role*: into or out of the starting lineup; *minutes*: last 3 games 5+ min off the season, or a minutes limit; *rest*: a back-to-back in the next 7 days with a rest signal; *gap*: out with no date, or no news in 5 days.
- **Rate** is the v2 rate (`council/gamelog.py`). **Role rate** is FP per minute this season (games cut short left out) times his minutes in the new role. The plans use it only once the research confirms the role and records it in `council/news_overrides.csv`.

## What changed for us

All 28 flags were checked on Tue 8 Dec, about 2:45 PM ET. The 7 Dec findings are now over 24 hours old, so every flag was searched again (CLAUDE.md, *Research once*); findings from the 05:57 UTC run that nothing has superseded carry their links.

- **Our players:**
  - Kawhi Leonard (45.0 †): still in "return to play protocols"; the beat target is Mon 14 @CHA ([TSN, 1 Dec](https://www.tsn.ca/nba/article/raptors-leonard-expected-to-be-cleared-for-live-contact-this-week/)), *ESPN est.* 13 Dec, `return 2026-12-14` kept.
  - Jalen Duren (43.4 †): Thu 10 @PHI "could mark the potential return" ([Detroit News via Yahoo, 7 Dec](https://sports.yahoo.com/nba/articles/pistons-hope-healthy-soon-following-050134830.html)); no timetable reported, *ESPN est.* 10 Dec.
  - Kel'el Ware (43.5 ‡ (35.0)): still starting at 29–32 min with Myles Turner out "at least five more weeks"; his role row now runs to 22 Dec at 30 min.
  - Coby White (28.5): back from the back soreness; 30–31 min a game now that his calf limit has ended.
  - The rest flags on Barnes, Murphy, George and Smith change nothing this week: Sun 13 is the first night of their back-to-backs. Mon 14 (next week) is a likely sit for Murphy (36.1) and George (34.4).
- **Targets whose value moved:**
  - Norman Powell (30.4): Thu 10 @ORL or Sun 13 vs HOU ([On Tap, 8 Dec](https://ontapsportsnet.com/nba/chicago-bulls/bulls-josh-giddey-day-to-day-hamstring-tightness-orlando/)); `return 2026-12-10` kept.
  - Dominick Barlow (27.9) keeps starting while Jaylen Brown (41.6) has no full-court work yet ([Sixers Wire/Yahoo, 8 Dec](https://sports.yahoo.com/nba/articles/sixers-injury-updates-nick-nurse-182618921.html)); no timetable reported, *ESPN est.* 10 Dec.
  - Tre Jones (28.4) and Peyton Watson (28.2) hold stand-in starts that end when Josh Giddey (37.7) and Evan Mobley (39.0) return (both *ESPN est.* 10 Dec).
  - Isaiah Joe (29.7) starts while Cade Cunningham (49.0) is out (no timetable reported, *ESPN est.* 10 Dec).
- **Overrides:**
  - **Changed:** Kel'el Ware `role 29` to 19 Dec → `role 30` to 22 Dec ([Hoops Rumors, 6 Dec](https://hoopsrumors.com/2026/12/fischers-latest-green-mathurin-turner-lopez-love-warriors.html)).
  - **Added:** Zach LaVine (30.5) `return 2026-12-17`, the day after his two-week re-evaluation ([Hoops Rumors, 2 Dec](https://www.hoopsrumors.com/2026/12/zach-lavine-to-be-reevaluated-in-two-weeks-for-pain-in-right-knee.html)).
  - **Removed after the injury research:** Jaren Jackson Jr. (33.3) `return 2026-12-09` (the Jazz's 8 Dec update gave no date, so ESPN's 23 Dec stands, [SI, 8 Dec](https://www.si.com/nba/jazz/onsi/utah-jazz-share-latest-on-lauri-markkanen-jaren-jackson-jr-s-injuries)) and Scotty Pippen Jr. (18.7) `return 2026-12-12` (questionable Tue 8, [RotoBaller, 8 Dec](https://www.rotoballer.com/player-news/scotty-pippen-jr-iffy-for-tuesday/2015724)).
  - The table below shows the file as it stood when the script ran. The matchup was re-run with the changes; its plan is unchanged (+100.6).

## Overrides (`council/news_overrides.csv`)

| Player | Kind | Value | Until | Source | State |
|---|---|---|---|---|---|
| Jaren Jackson Jr. (33.3) | return | 2026-12-09 | — | [link](https://sports.ksl.com/nba/utah-jazz/utah-jazz-bucks-young-win/579444) | in force |
| Kon Knueppel (33.5 †) | return | 2026-12-14 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf) | in force |
| Kel'el Ware (42.0 ‡ (35.0)) | role | 29 | 2026-12-19 | [link](https://sports.yahoo.com/nba/articles/bucks-brutal-myles-turner-injury-170900146.html) | in force |
| Scotty Pippen Jr. (18.7) | return | 2026-12-12 | — | [link](https://550thezone.iheart.com/content/2026-12-05-grizzlies-vs-trail-blazers-injury-report-dec-5/) | in force |
| CJ McCollum (30.4) | return | 2026-12-16 | — | [link](https://www.nbcsports.com/nba/news/rough-hawks-injury-news-cj-mccollum-out-4-weeks-calf-strain-asa-newell-likely-out-for-season-toe) | in force |
| Kawhi Leonard (45.0 †) | return | 2026-12-14 | — | [link](https://www.tsn.ca/nba/article/raptors-leonard-expected-to-be-cleared-for-live-contact-this-week/) | in force |
| Dejounte Murray (31.2) | return | 2026-12-10 | — | [link](https://arizonasports.com/nba/phoenix-suns/dejounte-murray-out-rockets) | in force |
| Caleb Wilson (34.3) | return | 2026-12-16 | — | [link](https://heavy.com/sports/nba/chicago-bulls/caleb-wilson-injury-news-return-nears/) | in force |
| Joan Beringer (20.3 ‡ (22.5)) | role | 16 | 2026-12-13 | [link](https://www.espn.com/nba/boxscore/_/gameId/401937100) | in force |
| Norman Powell (30.4) | return | 2026-12-10 | — | [link](https://clutchpoints.com/nba/chicago-bulls/bulls-news-tiago-splitter-target-date-norman-powell-return) | in force |
| Cameron Boozer (38.3) | return | 2026-12-22 | — | [link](https://www.nba.com/news/memphis-cameron-boozer-to-miss-at-least-a-month-with-sprained-right-ankle) | in force |
| Anthony Black (31.5 ‡ (30.2)) | role | 30 | 2026-12-22 | [link](https://www.cbssports.com/fantasy/basketball/news/magics-anthony-black-flirts-with-triple-double-off-bench/) | in force |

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
| **Anthony Black** | ORL | free agent | role | 30.2 | 32.5 | active |
| **Isaiah Joe** | DET | free agent | role, minutes | 29.7 | 39.0 | active |
| **Tre Jones** | CHI | free agent | role | 28.4 | 38.2 | active |
| **Dominick Barlow** | PHI | free agent | role, minutes | 27.9 | 39.9 | active |
| **Peyton Watson** | CLE | free agent | rest | 28.2 | — | active |
| **Neemias Queta** | BOS | free agent | rest | 28.0 | — | active |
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
- **Research (verdict: nothing new found; `return 2026-12-14` kept; *ESPN est.* 13 Dec):** Rajakovic again would not confirm that he has been cleared for contact; he is in "return to play protocols" with no firm timeline ([TSN, 7 Dec](https://www.tsn.ca/nba/article/raptors-look-to-snap-skid-as-they-return-home-to-face-hornets-on-tsn/)). He sat Mon 7 vs CHA for "left knee injury management" ([ESPN game page, 7 Dec](https://www.espn.com/nba/game/_/gameId/401937104/hornets-raptors)). The only beat target is still **Mon 14 @CHA** ([TSN, 1 Dec](https://www.tsn.ca/nba/article/raptors-leonard-expected-to-be-cleared-for-live-contact-this-week/)), the second night of a back-to-back and next week. No source backs ESPN's 13 Dec (Sun @OKC). Rate 45.0, a small sample.

### Kel'el Ware (42.0 ‡ (35.0)) (MIL, C, us)

- Rate **35.0** · role rate 40.6 · season 30.2 (24) → 31.4 (23) · L7 45.0 (2) · L15 46.6 (7) · L30 34.3 (15) → 36.6 (14) · projected 33.8
- ESPN: active
- **Role:** started 2 of his last 2 games after 3 of 22 before; 28.0 min in his starts, against 21.1 for the season
- **Minutes:** 30.3 min over his last 3 games against 21.7 for the season (+8.7)
- News (07 Dec): Ware ended with eight points (4-10 FG, 0-5 3Pt), nine rebounds, one assist and two steals over 32 minutes during Sunday's 136-109 loss to the Jazz.
- News (03 Dec): Ware produced 18 points (7-9 FG, 0-1 3Pt, 4-4 FT), 13 rebounds, two assists, two blocks and three steals over 30 minutes during Wednesday's 114-103 win over the Knicks.
- **Research (verdict: ESPN confirmed; role row extended to `role 30` through 22 Dec):** three straight starts at 29, 30 and 32 min ([ESPN box, 6 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937097)), and he is "not going back to the bench" at this level ([CBS, 3 Dec](https://www.cbssports.com/nba/news/bucks-winning-streak-spurs-knicks-thunder-kelel-ware-tyler-herro/)). Myles Turner (29.0) (right MCL sprain) is "expected to be out at least five more weeks" ([Hoops Rumors, 6 Dec](https://hoopsrumors.com/2026/12/fischers-latest-green-mathurin-turner-lopez-love-warriors.html)); *ESPN est.* 12 Jan. His L7 45.0 (2), a small sample, is 14.8 over his season average because of the start. MIL has not played since Sun 6.

### Coby White (28.5) (CHA, PG/SG, us)

- Rate **28.5** · role rate 33.8 · season 26.4 (14) · L7 27.5 (2) · L15 38.0 (6) · L30 32.5 (11) · projected 32.9
- ESPN: active
- **Minutes:** 30.7 min over his last 3 games against 24.1 for the season (+6.5)
- News (08 Dec): White logged 20 points (8-22 FG, 4-9 3Pt), two rebounds and three assists over 31 minutes during Monday's 117-111 loss to the Raptors.
- News (07 Dec): White (back) is available for Monday's game against the Raptors.
- **Research (verdict: ESPN confirmed, active; no row):** upgraded to available Mon 7 @TOR after the back soreness ([Hornets PR, 7 Dec](https://x.com/HornetsPR/status/2130083875317793132)) and played 31 min for 20 points on 8-22 ([NBC, 7 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-07/coby-white-hits-four-triples-scores-20-points)). The minutes flag is his calf limit ending: November topped out at 26 min ([Hoops Rumors, Nov](https://www.hoopsrumors.com/2026/11/hornets-notes-white-james-allen-steinbach.html)); his last four games were 30–31. NBC expects him to stay the starting PG. Kon Knueppel's (33.5 †) return could trim him (no timetable reported; *ESPN est.* 12 Dec; override 14 Dec). No source gives a minutes figure, so no role row.

### Scottie Barnes (54.5) (TOR, SG/SF, us)

- Rate **54.5** · season 54.2 (16) · L7 76.5 (2) · L15 70.4 (5) · L30 62.5 (8) · projected 43.7
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 17–18 Nov back-to-back, playing the games either side; sat the second night of the 01–02 Dec back-to-back, playing the games either side
- News (07 Dec): Barnes collected 54 points (23-38 FG, 1-3 3Pt, 7-10 FT), seven rebounds, seven assists and one block in 39 minutes during Monday's 117-111 win over Charlotte.
- News (05 Dec): Barnes (knee/elbow) will play in Monday's game against the Hornets, Vivek Jacob of the Raptors' official site reports.
- **Research (verdict: flag cleared):** no rest announced for Sun 13 @OKC – Mon 14 @CHA. Both of his second-night absences were injury management, not rest: groin on 18 Nov ([CP24, 18 Nov](https://www.cp24.com/news/sports/2026/11/18/raptors-forward-barnes-out-against-wizards-barrett-questionable/)) and elbow/knee on 2 Dec ([Hoops Rumors, 5 Dec](https://www.hoopsrumors.com/2026/12/raptors-share-injury-updates-on-barnes-barrett-cmb-more.html)). He scored a franchise-record-tying 54 points in 39 min Mon 7 with no injury reported after ([CBS/AP, 7 Dec](https://www.cbssports.com/nba/news/scottie-barnes-scores-54-ties-franchise-record-as-raptors-win/)). His L7 76.5 (2), a small sample, is 22.3 over his season average: he is carrying the offense while Kawhi Leonard (45.0 †) (no timetable reported, *ESPN est.* 13 Dec) and RJ Barrett (34.8) (no timetable reported, *ESPN est.* 10 Dec) are out.

### Trey Murphy III (36.1) (NO, SG/SF, us)

- Rate **36.1** · season 33.7 (15) · L7 28.0 (2) · L15 37.6 (5) · L30 38.6 (7) · projected 36.8
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 20–21 Nov back-to-back, playing the games either side; sat the second night of the 29–30 Nov back-to-back, playing the games either side
- News (08 Dec): Murphy racked up 12 points (3-9 FG, 1-5 3Pt, 5-5 FT), two rebounds, two assists, one block and four steals across 30 minutes during Monday's 120-119 loss to the Warriors.
- News (02 Dec): Murphy logged 21 points (6-17 FG, 3-10 3Pt, 6-8 FT), six rebounds, three assists and one steal over 35 minutes during the Pelicans' 129-123 win over the Lakers on Wednesday.
- **Research (verdict: nothing new found; no `sit` row, a pattern alone does not support one):** since returning from bilateral patellar tendinopathy he has sat the second night of both back-to-backs, 21 Nov ([RotoBaller](https://www.rotoballer.com/?p=2000513)) and 30 Nov ([Athlon/Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/final-injury-report-pelicans-kings-230000523.html)). **Mon 14 @LAL (next week) is a likely sit**; Sun 13 @SAC is the first night and looks safe. His L7 28.0 (2), a small sample, is 5.7 under his season average: 30 min Mon 7 against his usual 35, no reason found ([NBC, 7 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-07/trey-murphy-limited-to-12-points-vs-warriors)).

### Paul George (34.4) (BOS, SF/PF, us)

- Rate **34.4** · season 37.6 (19) · L7 30.0 (2) · L15 29.2 (5) · L30 35.3 (11) · projected 38.5
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 01–02 Nov back-to-back, playing the games either side; sat the second night of the 10–11 Nov back-to-back, playing the games either side; sat the second night of the 21–22 Nov back-to-back, playing the games either side; sat the second night of the 29–30 Nov back-to-back, playing the games either side
- News (05 Dec): George posted 16 points (5-12 FG, 0-5 3Pt, 6-7 FT), 10 rebounds and three assists across 34 minutes during Saturday's 117-103 win over Detroit.
- News (02 Dec): George notched 21 points (8-18 FG, 3-8 3Pt, 2-2 FT), one rebound, five assists and one steal in 33 minutes during Wednesday's 105-99 win over Charlotte.
- **Research (verdict: nothing new found; no `sit` row):** he has sat the second night of 4 of his 5 back-to-backs, each listed as rest ([CBS/RotoWire citing WEEI, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/celtics-paul-george-resting-monday/)). **Mon 14 vs WSH (next week) is the likely rest night**; Sun 13 @BKN looks safe. He is not on the 8 Dec report for tonight @ATL ([NBA injury report, 8 Dec 2:30 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-08_02_30PM.pdf)). His L7 30.0 (2), a small sample, is 7.6 under his season average because of shooting (0-5 from three Sat 5); his minutes are intact at 33–34.

### Jalen Smith (31.7) (CHI, PF/C, us)

- Rate **31.7** · season 35.1 (19) · L7 27.3 (3) · L15 27.4 (5) · L30 39.3 (11) · projected 22.4
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (04 Dec): Smith totaled 13 points (5-9 FG, 2-5 3Pt, 1-2 FT), 10 rebounds, four assists, one block and one steal over 26 minutes during Thursday's 116-104 loss to the Cavaliers.
- News (02 Dec): Smith ended with 26 points (10-15 FG, 6-10 3Pt), one rebound and four assists over 31 minutes during Tuesday's 123-117 victory over New York.
- **Research (verdict: flag cleared; no row):** no rest signal for Sun 13 vs HOU – Mon 14 vs MIA, both at home. His only back-to-back miss, 14 Nov, was a left finger sprain ([NBC, 14 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-14/jalen-smith-finger-downgraded-to-out-vs-wolves)). Mon 7 vs BKN he went 1-8 for 2 points in 18 min of a 118-91 loss ([Bleacher Nation, 7 Dec](https://www.bleachernation.com/bulls/2026/12/07/bulls-nets-post-game/)), and he "remains the starter". His L7 27.3 (3) is 7.8 under his season average: that blowout and a cold stretch, no role change.

### Jalen Duren (43.4 †) (DET, C, us)

- Rate **43.4** (small sample) · season 33.5 (2) → 44.0 (1) · L7 — · L15 — · L30 — · projected 42.2
- ESPN: out, ESPN est. 10 Dec (Left Ankle Sprain, updated 2026-12-02)
- **Gap:** listed out, and no news in 5 days (ESPN est. 10 Dec)
- News (02 Dec): Duren is expected to remain sidelined for at least one more week after suffering a left ankle sprain during his rehab for a right hamstring strain, Brett Siegel of ClutchPoints.com reports.
- News (01 Dec): Duren (hamstring) has been ruled out for Wednesday's game against the Grizzlies.
- **Research (verdict: ESPN confirmed as a target, not a clearance; no row):** he did conditioning work after shootaround Sat 5, his first time back on the floor with teammates, and **Thu 10 @PHI "could mark the potential return"** ([Detroit News via Yahoo, 7 Dec](https://sports.yahoo.com/nba/articles/pistons-hope-healthy-soon-following-050134830.html)). The re-evaluation due about 7–9 Dec has no reported result. No timetable reported; *ESPN est.* 10 Dec. If he misses Thu, his next game is Sun 13 @IND. Rate 43.4, a small sample (one 44-FP game after his 23 Oct exit was dropped).

## Free agents and waivers

### Caleb Wilson (34.3) (CHI, SF, free agent)

- Rate **34.3** · season 34.9 (10) → 35.9 (9) · L7 — · L15 — · L30 25.0 (2) → 24.0 (1) · projected 34.9
- ESPN: out, ESPN est. 13 Dec (Right Hand, updated 2026-11-12)
- **Injury:** ESPN est. 13 Dec (Out, Right Hand, updated 12 Nov), but the news said on 12 Nov: "Wilson is undergoing surgery for a fractured right hand and will miss at least four to six weeks, Shams Charania of ESPN reports."
- **Gap:** listed out, and no news in 5 days (ESPN est. 13 Dec)
- News (12 Nov): Wilson is undergoing surgery for a fractured right hand and will miss at least four to six weeks, Shams Charania of ESPN reports.
- News (11 Nov): Wilson won't return to Wednesday's game against the Spurs due to a right hand injury. He'll finish with 15 points (5-7 FG, 2-2 3Pt, 3-3 FT), five rebounds and one steal in 15 minutes.
- **Research (verdict: ESPN corrected; `return 2026-12-16` kept, source updated):** out Mon 7 vs BKN, his 12th straight miss; he "will likely be evaluated later this week" to set a timeline ([Heavy, 7 Dec](https://heavy.com/sports/nba/chicago-bulls/injury-report-vs-nets-december-7/)). No full-contact practice as of 5 Dec, and a minutes restriction is likely at first ([Chicago Sun-Times, 5 Dec](https://chicago.suntimes.com/bulls/2026/12/05/bulls-matas-buzelis-dismisses-team-better-without-caleb-wilson)). Splitter: "probably around five (weeks)" ([Heavy via Yahoo, 2 Dec](https://sports.yahoo.com/nba/articles/chicago-bulls-reveal-caleb-wilson-230936244.html)). *ESPN est.* 13 Dec is too early.

### Kon Knueppel (33.5 †) (CHA, SG/SF, free agent)

- Rate **33.5** (small sample) · season -2.0 (1) → — · L7 — · L15 — · L30 — · projected 35.2
- ESPN: out, ESPN est. 12 Dec (Left Hamstring Strain, updated 2026-11-08)
- **Injury:** ESPN est. 12 Dec (Out, Left Hamstring Strain, updated 08 Nov), but the news said on 08 Nov: "Knueppel (hamstring) was diagnosed with a left hamstring strain Sunday and will be re-evaluated in four weeks."
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (08 Nov): Knueppel (hamstring) was diagnosed with a left hamstring strain Sunday and will be re-evaluated in four weeks.
- News (05 Nov): Knueppel (hamstring) is out for Friday's game against the Celtics.
- **Research (verdict: nothing new found; `return 2026-12-14` kept):** out Mon 7 @TOR ([NBA injury report, 7 Dec 11:30 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-07_11_30PM.pdf)). No outlet has reported the four-week re-evaluation due about 6 Dec. No timetable reported; *ESPN est.* 12 Dec is probably early. Rate 33.5, a small sample (one game).

### Anthony Black (31.5 ‡ (30.2)) (ORL, PG/SG, free agent)

- Rate **30.2** · role rate 32.5 · season 33.4 (17) · L7 29.5 (2) · L15 19.8 (4) · L30 30.6 (11) · projected 28.2
- ESPN: active
- **Role:** came off the bench in his last 2 games after starting 13 of 15; 31.0 min in those 2, against 31.8 for the season
- News (03 Dec): Black produced 11 points (3-12 FG, 0-3 3Pt, 5-6 FT), eight rebounds and eight assists over 32 minutes during Wednesday's 104-96 win over the Mavericks.
- News (29 Nov): Black won't start Sunday's game against Detroit.
- **Research (verdict: ESPN confirmed; `role 30` through 22 Dec kept):** Sweeney has started Goga Bitadze (19.5) beside Wendell Carter Jr. for four straight games, all wins ([Orlando Sentinel via Yahoo, 7 Dec](https://sports.yahoo.com/nba/articles/road-success-powering-magic-nba-205900321.html)), so Black stays on the bench at about 30 min. Paolo Banchero's (41.8 †) return would reshuffle it: "no timetable necessarily. Still just ramping up" ([Cavaliers Nation, 5 Dec](https://cavaliersnation.com/2026/12/05/magic-rule-out-paolo-banchero-and-jonathan-isaac-for-cavs-game/)); *ESPN est.* 14 Dec.

### Isaiah Joe (29.7) (DET, SG, free agent)

- Rate **29.7** · role rate 39.0 · season 29.0 (12) → 31.5 (11) · L7 32.5 (2) · L15 41.2 (6) · L30 35.0 (9) · projected 20.1
- ESPN: active
- **Role:** started 2 of his last 2 games after 2 of 10 before; 32.2 min in his starts, against 24.2 for the season
- **Minutes:** 33.0 min over his last 3 games against 26.0 for the season (+7.0)
- News (05 Dec): Joe delivered 21 points (8-16 FG, 5-9 3Pt), a rebound and three steals across 32 minutes during Saturday's 117-103 loss to the Celtics.
- News (02 Dec): Joe finished Wednesday's 97-89 victory over the Grizzlies with 15 points (4-11 FG, 4-10 3Pt, 3-3 FT), one assist and four steals in 36 minutes.
- **Research (verdict: nothing new found; no row):** his start lasts while Cade Cunningham (49.0) is out. Bickerstaff's last word on Cade was "Nothing yet" ([Heavy, 4 Dec](https://heavy.com/sports/nba/detroit-pistons/pistons-cade-cunningham-injury-update-celtics/)): no timetable reported, *ESPN est.* 10 Dec. Detroit is off until Thu 10 @PHI ([Yahoo, 7 Dec](https://sports.yahoo.com/nba/articles/detroit-pistons-catch-timely-break-053004757.html)). No news on Joe since the 5 Dec game.

### Tre Jones (28.4) (CHI, PG, free agent)

- Rate **28.4** · role rate 38.2 · season 25.9 (22) · L7 28.3 (3) · L15 32.8 (6) · L30 27.1 (14) · projected 25.8
- ESPN: active
- **Role:** started 1 of his last 2 games after 1 of 20 before; 30.0 min in his starts, against 20.4 for the season
- **Role:** news on 07 Dec: "Jones will start Monday's game against Brooklyn."
- News (08 Dec): Jones had 10 points (4-12 FG, 0-2 3Pt, 2-2 FT), five rebounds, six assists and three steals across 24 minutes during Monday's 118-91 loss to Brooklyn.
- News (07 Dec): Jones will start Monday's game against Brooklyn.
- **Research (verdict: nothing new found; no row):** a stand-in start for Josh Giddey (37.7), who is day-to-day with hamstring tightness and expected to travel for Thu 10 @ORL ([Bulls On SI, 8 Dec](https://www.si.com/nba/bulls/onsi/bulls-injury-news-josh-giddey-a-late-scratch-norman-powell-return-days-away-7)); *ESPN est.* 10 Dec. Norman Powell (30.4) is also due back: Thu 10 @ORL or Sun 13 vs HOU, per KC Johnson ([On Tap, 8 Dec](https://ontapsportsnet.com/nba/chicago-bulls/bulls-josh-giddey-day-to-day-hamstring-tightness-orlando/)); *ESPN est.* 10 Dec, override 10 Dec.

### Dominick Barlow (27.9) (PHI, PF/C, free agent)

- Rate **27.9** · role rate 39.9 · season 31.7 (6) · L7 36.5 (2) · L15 33.2 (5) · L30 31.7 (6)
- ESPN: active
- **Role:** started 2 of his last 2 games after 1 of 4 before; 24.3 min in his starts, against 19.3 for the season
- **Role:** news on 04 Dec: "Barlow is in the starting lineup for Friday's game against the Hawks, Ky Carlin of USA Today reports."
- **Minutes:** 24.3 min over his last 3 games against 19.3 for the season (+5.0)
- News (04 Dec): Barlow is in the starting lineup for Friday's game against the Hawks, Ky Carlin of USA Today reports.
- News (03 Dec): Barlow (back) is off the injury report for Friday's game against the Hawks, Adam Aaronson of PhillyVoice.com reports.
- **Research (verdict: ESPN confirmed; no row):** he starts while Jaylen Brown (41.6) is out; he started 3 of Brown's 5 missed games ([NBC, 7 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-07/jaylen-brown-hamstring-sits-out-monday-practice)). Brown practised in part on Tue 8: "some half court… Live work", but "still no full court yet… a couple steps to go" ([Sixers Wire/Yahoo, 8 Dec](https://sports.yahoo.com/nba/articles/sixers-injury-updates-nick-nurse-182618921.html)). No timetable reported; *ESPN est.* 10 Dec is a best case. Dean Wade (18.6) missed Tuesday's practice ([RotoWire, 8 Dec](https://www.rotowire.com/basketball/headlines/dean-wade-injury-doesnt-practice-tuesday-542790)), so Barlow probably starts Thu 10 vs DET if Brown sits.

### Peyton Watson (28.2) (CLE, SF/PF, free agent)

- Rate **28.2** · season 27.3 (19) · L7 34.0 (3) · L15 32.3 (6) · L30 26.6 (11) · projected 29.3
- ESPN: active
- **Rest:** back-to-back Tue 15–Wed 16 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (06 Dec): Watson posted 18 points (7-13 FG, 4-7 3Pt, 0-2 FT), four rebounds and four steals in 31 minutes during Sunday's 118-105 loss to the Magic.
- News (04 Dec): Watson posted 18 points (7-15 FG, 1-6 3Pt, 3-3 FT), four rebounds, two assists, two blocks and one steal in 28 minutes during Thursday's 116-104 victory over Chicago.
- **Research (verdict: flag cleared):** the rest flag is a false positive: his 14 Nov miss came when a flight delay stranded Cleveland and four players sat ([Hoops Rumors, 14 Nov](https://www.hoopsrumors.com/2026/11/cavaliers-resting-four-starters-due-to-flight-issues.html)). He starts at power forward while Evan Mobley (39.0) is out ([Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/cavaliers-injury-evan-mobley-still-184654187.html)). His L7 34.0 (3) is 6.7 over his season average because of the start (28–31 min); Mobley's return (below) ends it.

### Neemias Queta (28.0) (BOS, C, free agent)

- Rate **28.0** · season 27.3 (22) · L7 19.5 (2) · L15 27.3 (6) · L30 29.5 (13) · projected 27.2
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 15–16 Nov back-to-back, playing the games either side
- News (07 Dec): Queta supplied 10 points (4-7 FG, 1-1 3Pt, 1-1 FT), six rebounds, two assists and one steal in 19 minutes before fouling out of Saturday's 117-103 victory over the Pistons.
- News (01 Dec): Queta provided 12 points (5-8 FG, 2-3 FT), four rebounds and two assists in 21 minutes during Monday's 125-101 victory over the Mavericks.
- **Research (verdict: nothing new found; no `sit` row):** he sat one second night this season, 16 Nov, as rest ([NESN, 16 Nov](https://nesn.com/boston-celtics/news/why-neemias-queta-isnt-playing-tonight-vs-magic/4d25961bd26a8a5079076ef0)), and played both nights of five others. Occasional, not systematic. He is not on the 8 Dec report for tonight @ATL. His L7 19.5 (2), a small sample, is 7.8 under his season average: 19–24 min lately, and he fouled out Sat 5.

### Julian Reese (15.2) (NO, PF, free agent)

- Rate **15.2** · season 4.3 (6) · L7 — · L15 — · L30 4.6 (5)
- ESPN: day-to-day, ESPN est. 11 Dec (Right Knee, updated 2026-11-25)
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (16 Nov): The Pelicans transferred Reese from the G League's Laketown Squadron, and he will be available for New Orleans' game against the Warriors on Monday.
- News (24 Sep): Reese agreed to a two-way contract with the Pelicans on Thursday, Keith Smith of Spotrac.com reports.
- **Research (verdict: ESPN corrected; no row):** the rest flag is a false positive. He is a two-way player on G League assignment: Out, "G League – Two-Way", on the 7 Dec report ([NBA injury report, 7 Dec 6 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-07_06_00PM.pdf)). ESPN's right-knee label comes from a G League knee issue on 24 Nov ([RotoWire, 25 Nov](https://www.rotowire.com/basketball/headlines/julian-reese-injury-sidelined-due-to-injury-540924)): no timetable reported, *ESPN est.* 11 Dec. He has not played for NO since 16 Nov. Not a stream candidate.

### Zach LaVine (30.5) (SAC, SG/SF, free agent)

- Rate **30.5** · season 32.6 (16) · L7 — · L15 32.0 (1) · L30 33.0 (7) · projected 32.0
- ESPN: out, ESPN est. 16 Dec (Right Knee Soreness, updated 2026-12-02)
- **Gap:** listed out, and no news in 5 days (ESPN est. 16 Dec)
- News (02 Dec): LaVine (knee) remains sidelined for at least two more weeks after an MRI revealed patellofemoral pain, James Ham of ESPN 1320 Sacramento reports.
- News (01 Dec): LaVine (knee) is listed as out for Wednesday's game versus Phoenix.
- **Research (verdict: ESPN confirmed; added `return 2026-12-17`):** no update since 2 Dec, when the Kings said he would be re-evaluated in two weeks ([Hoops Rumors, 2 Dec](https://www.hoopsrumors.com/2026/12/zach-lavine-to-be-reevaluated-in-two-weeks-for-pain-in-right-knee.html)). CBS still shows "out until at least Dec 16" ([CBS](https://www.cbssports.com/nba/teams/sac/sacramento-kings/injuries/)). *ESPN est.* 16 Dec; the row starts him the day after the re-evaluation, as a floor.

### CJ McCollum (30.4) (ATL, PG/SG, free agent)

- Rate **30.4** · season 28.9 (14) · L7 — · L15 — · L30 40.0 (3) · projected 32.4
- ESPN: out, ESPN est. 19 Dec (Left Calf Strain, updated 2026-11-17)
- **Gap:** listed out, and no news in 5 days (ESPN est. 19 Dec)
- News (17 Nov): McCollum (calf) will miss at least four weeks, per Brad Rowland of the Locked On Podcast Network.
- News (16 Nov): McCollum closed Sunday's 113-106 victory over the Bucks with 20 points (5-10 FG, 1-3 3Pt, 9-9 FT), four rebounds, two assists and four steals across 30 minutes.
- **Research (verdict: nothing new found; `return 2026-12-16` kept):** out tonight vs BOS ([NBA injury report, 8 Dec 1 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-08_01_00PM.pdf)); he is "inching closer to his return, possibly before Christmas" ([Yahoo, 8 Dec](https://sports.yahoo.com/nba/articles/atlanta-hawks-announce-injury-report-161121868.html)). Re-evaluation about 15 Dec. *ESPN est.* 19 Dec.

## Opponents: this week and next

### Luka Doncic (58.8) (LAL, PG, Team Nic Kerr)

- Rate **58.8** · season 60.9 (21) · L7 76.5 (2) · L15 58.0 (6) · L30 55.3 (12) · projected 60.6
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 06 Dec: "Doncic (undisclosed) exited Sunday's game against the Thunder, Law Murray of The Athletic reports."
- News (06 Dec): Doncic finished with 27 points (8-22 FG, 3-10 3Pt, 8-10 FT), 10 rebounds, eight assists and one steal across 37 minutes in Sunday's 117-113 win over the Thunder.
- News (06 Dec): Doncic (leg) returned to Sunday's game versus Oklahoma City, Benjamin Royer of The Orange County Register reports.
- **Research (verdict: ESPN confirmed, active):** right calf bruise from a knee on Sun 6 @OKC: "probably should be fine. We'll see" ([BasketNews, 7 Dec](https://basketnews.com/news-260829-luka-doncic-reveals-what-happened-behind-new-injury-in-lakers-win-over-okc.html)). LAL has 72 hours off before Thu 10 vs UTAH, its only game this week ([Yahoo, 7 Dec](https://sports.yahoo.com/nba/articles/lakers-bold-luka-doncic-austin-210300444.html)). No timetable reported; not in ESPN's injury feed. His L7 76.5 (2), a small sample, is 15.6 over his season average, from one 103-FP game on Wed 2.

### Bones Hyland (25.3) (MIN, PG, Team Nic Kerr)

- Rate **25.3** · role rate 35.9 · season 24.0 (24) · L7 43.7 (3) · L15 34.6 (7) · L30 28.2 (14) · projected 17.1
- ESPN: active
- **Minutes:** 25.0 min over his last 3 games against 16.7 for the season (+8.3)
- News (07 Dec): Hyland closed with 17 points (6-12 FG, 3-7 3Pt, 2-2 FT), five rebounds, four assists, one block and two steals over 28 minutes during Sunday's 105-104 victory over the Clippers.
- News (02 Dec): Hyland contributed 16 points (5-13 FG, 3-6 3Pt, 3-6 FT), five rebounds, eight assists and two steals across 22 minutes during Tuesday's 113-104 victory over the Trail Blazers.
- **Research (verdict: ESPN confirmed; no row):** his minutes come from Minnesota's injured backcourt. LaMelo Ball (35.2) did "very light parts" of practice Sat 5; Finch: "no definite answer" ([BasketNews, 7 Dec](https://basketnews.com/news-260819-timberwolves-earn-new-major-lamelo-ball-injury-update.html)); no timetable reported, *ESPN est.* 10 Dec. Anthony Edwards (48.6) is "into January" (below). His L7 43.7 (3) is 19.7 over his season average on minutes (25.0 against 16.7). It lasts only while Ball is out, perhaps just until Thu 10.

### Victor Wembanyama (70.5) (SA, C, Cream Abdul-Yammar)

- Rate **70.5** · season 73.2 (22) · L7 70.0 (2) · L15 76.8 (5) · L30 77.2 (12) · projected 60.5
- ESPN: active
- **Rest:** back-to-back Tue 15–Wed 16 Dec; sat the second night of the 29–30 Nov back-to-back, playing the games either side
- News (05 Dec): Wembanyama erupted for 40 points (13-21 FG, 3-7 3Pt, 11-13 FT), six rebounds, two assists, one steal and two blocks over 36 minutes in Friday's 129-122 win over the Mavs.
- News (02 Dec): Wembanyama ended with 34 points (11-19 FG, 3-5 3Pt, 9-10 FT), 11 rebounds, five assists, two steals and two blocks over 35 minutes in Wednesday's 120-109 win over Toronto.
- **Research (verdict: nothing new found):** not on the report for tonight's NBA Cup semifinal @MEM and projected to start ([Total Apex Sports, 8 Dec](https://totalapexsports.com/spurs-vs-grizzlies-nba-cup-semifinal/)). He sat one second night in four, 30 Nov @MIL, for "low back injury management" ([KENS5, 30 Nov](https://www.kens5.com/article/sports/nba/spurs/spurs-victor-wembanyama-milwaukee-bucks-second-night-back-to-back/273-6d111c19-f0c4-47e4-950f-d07e8177f533)). Wed 16 is a risk, not a confirmed sit, and falls next week.

### Immanuel Quickley (37.0) (TOR, PG/SG, Cream Abdul-Yammar)

- Rate **37.0** · season 37.2 (19) · L7 30.0 (2) · L15 42.0 (5) · L30 38.6 (11) · projected 34.9
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; news on 05 Dec: "Quickley is set to return to action after sitting out Wednesday's loss to the Spurs in the second leg of a back-to-back set."; sat the second night of the 01–02 Dec back-to-back, playing the games either side
- News (08 Dec): Quickley registered eight points (3-13 FG, 1-7 3Pt, 1-1 FT), four rebounds and 10 assists across 32 minutes during Monday's 117-111 victory over Charlotte.
- News (05 Dec): Quickley (foot) is good to go for Monday's game against the Hornets, Vivek Jacob of the Raptors' official site reports.
- **Research (verdict: nothing new found):** he played Mon 7 vs CHA: 8 points on 3-of-13 and 10 assists in 32 min ([NBC, 7 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-07/immanuel-quickley-dishes-out-10-assists-vs-cha)). His one second-night miss, 2 Dec, was "right plantar fasciitis injury management" ([CBS/RotoWire, 2 Dec](https://www.cbssports.com/fantasy/basketball/news/raptors-immanuel-quickley-sitting-out-wednesday/)). Sun 13 @OKC is the first night; the risk night is Mon 14 @CHA, next week. His L7 30.0 (2), a small sample, is 7.2 under his season average because of that shooting.

### James Harden (36.9) (CLE, PG/SG, Team Nic Kerr)

- Rate **36.9** · season 34.6 (21) · L7 30.0 (2) · L15 29.8 (5) · L30 38.4 (11) · projected 42.1
- ESPN: active
- **Rest:** back-to-back Tue 15–Wed 16 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (06 Dec): Harden ended with 12 points (4-17 FG, 4-11 3Pt), five rebounds and five assists in 35 minutes during Sunday's 118-105 loss to Orlando.
- News (04 Dec): Harden accumulated 19 points (5-10 FG, 4-7 3Pt, 5-7 FT), five rebounds, nine assists and one steal over 32 minutes during Thursday's 116-104 victory over the Bulls.
- **Research (verdict: flag cleared):** no rest pattern. He played both nights of 28–29 Oct and 6–7 Nov; the 14 Nov miss came when CLE sat four starters after flight delays ([Hoops Rumors, 14 Nov](https://www.hoopsrumors.com/2026/11/cavaliers-resting-four-starters-due-to-flight-issues.html)), and 1 Dec was an illness ([Yahoo, 3 Dec](https://sports.yahoo.com/nba/articles/bad-news-hit-cavaliers-james-172549551.html)). Nothing said about Tue 15–Wed 16.

## Other rosters: injury flags only

### Paolo Banchero (41.8 †) (ORL, SF/PF, Dr White Slong)

- Rate **41.8** (small sample) · season 47.0 (2) · L7 — · L15 — · L30 — · projected 39.0
- ESPN: out, ESPN est. 14 Dec (Right Ankle Sprain, updated 2026-12-04)
- **Injury:** ESPN est. 14 Dec (Out, Right Ankle Sprain, updated 04 Dec), but the news said on 04 Dec: "Banchero (ankle) is "progressing well" in his recovery and has done some on-court work, though head coach Sean Sweeney said Friday that he's still without a timetable to return, Jason Beede of the Orlando Sentinel reports."
- News (04 Dec): Banchero (ankle) is "progressing well" in his recovery and has done some on-court work, though head coach Sean Sweeney said Friday that he's still without a timetable to return, Jason Beede of the Orlando Sentinel reports.
- News (29 Nov): Banchero (ankle) has been participating in on-court work and remains "right on schedule," Jason Beede of the Orlando Sentinel reports.
- **Research (verdict: nothing new found; no row):** short shots at practice Sat 5, ruled out Sun 6 @CLE ([Cavaliers Nation, 5 Dec](https://cavaliersnation.com/2026/12/05/magic-rule-out-paolo-banchero-and-jonathan-isaac-for-cavs-game/)); Sweeney: "no timetable necessarily. Still just ramping up" ([Hoops Rumors, 4 Dec](https://www.hoopsrumors.com/2026/12/magic-notes-wagner-da-silva-bane-banchero-penda-more.html)). No full practice reported, so Thu 10 vs CHI looks unlikely. No timetable reported; *ESPN est.* 14 Dec. Rate 41.8, a small sample.

### Evan Mobley (39.0) (CLE, PF/C, Matt Wright's Foxies)

- Rate **39.0** · season 39.9 (12) · L7 — · L15 — · L30 24.5 (2) · projected 43.3
- ESPN: out, ESPN est. 10 Dec (Left Toe Sprain, updated 2026-11-30)
- **Injury:** ESPN est. 10 Dec (Out, Left Toe Sprain, updated 30 Nov), but the news said on 30 Nov: "Mobley (toe) has been cleared for full basketball activities and is expected to progress toward a return to play over the next 1-2 weeks."
- **Gap:** listed out, and no news in 5 days (ESPN est. 10 Dec)
- News (30 Nov): Mobley (toe) has been cleared for full basketball activities and is expected to progress toward a return to play over the next 1-2 weeks.
- News (16 Nov): Mobley will receive treatment and participate in rehab after the team confirmed a diagnosis of a left great toe sprain, and he'll be re-evaluated in the next 7-to-10 days.
- **Research (verdict: ESPN confirmed; no row):** no team update since 30 Nov: cleared for full activities, back "over the next 1–2 weeks" ([Cavaliers, 30 Nov](https://www.nba.com/cavaliers/news/releases-mobley-tomlin-status-update-261130)). Out Sun 6 vs ORL. An aggregator says he "could return Thursday against Miami" ([BVM Sports, 7 Dec](https://bvmsports.com/2026/12/07/cavaliers-earn-f-grade-after-10-13-start-and-fifth-loss-in-six/)), unconfirmed. *ESPN est.* 10 Dec is the earliest game; the window runs to 14 Dec.

### Anthony Edwards (48.6) (MIN, SG/SF, Melbourne poopoo)

- Rate **48.6** · season 52.5 (4) · L7 — · L15 — · L30 — · projected 47.2
- ESPN: out, ESPN est. 21 Dec (Right Knee Surgery, updated 2026-10-29)
- **Gap:** listed out, and no news in 5 days (ESPN est. 21 Dec)
- News (29 Oct): Edwards underwent a successful arthroscopic procedure on his right knee Thursday, the Timberwolves announced.
- News (27 Oct): Edwards will undergo arthroscopic right knee surgery and is expected to miss up to two months, Shams Charania of ESPN reports.
- **Research (verdict: ESPN corrected; no row, low stakes, we don't face him):** no December update. Krawczynski (The Athletic): "into January before we see Anthony Edwards on the court" ([BasketballNews, 24 Nov](https://www.basketballnews.com/news/basketballnews-nba-active-news-minnesota-timberwolves-insider-provides-anthony-edwards-return-update-amid-lengthy-injury/)). *ESPN est.* 21 Dec looks early.

### Cameron Boozer (38.3) (MEM, PF, Lauri Birds)

- Rate **38.3** · season 38.9 (16) · L7 — · L15 — · L30 44.9 (7) · projected 34.3
- ESPN: out, ESPN est. 21 Dec (Right Ankle Sprain, updated 2026-11-23)
- **Gap:** listed out, and no news in 5 days (ESPN est. 21 Dec)
- News (23 Nov): Boozer (ankle) will be re-evaluated in four weeks, Brett Siegel of ClutchPoints.com reports.
- News (22 Nov): Boozer (ankle) won't play in Monday's game against the Hornets.
- **Research (verdict: nothing new found; `return 2026-12-22` kept):** out for the 5 Dec quarterfinal @POR; no return date since the 23 Nov plan to re-evaluate in four weeks ([Yahoo/Roundtable, 5 Dec](https://sports.yahoo.com/nba/articles/grizzlies-rule-cameron-boozer-jerami-014832987.html)). *ESPN est.* 21 Dec.

## Sources

- ESPN fantasy player news (`site.api.espn.com/apis/fantasy/v2/games/fba/news/players`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-12-08 19:34 UTC.
