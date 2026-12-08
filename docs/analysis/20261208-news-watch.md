# News watch: 08 Dec 2026

- Generated 2026-12-08 05:46 UTC by `council/news_watch.py`. This is **data, not a verdict**: each flag is a question for the research step.
- **Scope:** 14 on our roster, 46 free agents and waiver players (the top 40 by rate, and injured ones worth 25+ FP/g last season or on projection), and 97 on other teams' rosters (injury flags only, except this week's and next week's opponents: Cream Abdul-Yammar, Team Nic Kerr). News is ESPN's fantasy feed (RotoWire's notes); role, minutes and rest read the last 4 days.
- **Flags:** 30 players. *injury*: ESPN's label or date disagrees with the news; *role*: into or out of the starting lineup; *minutes*: last 3 games 5+ min off the season, or a minutes limit; *rest*: a back-to-back in the next 7 days with a rest signal; *gap*: out with no date, or no news in 5 days.
- **Rate** is the v2 rate (`council/gamelog.py`). **Role rate** is FP per minute this season (games cut short left out) times his minutes in the new role. The plans use it only once the research confirms the role and records it in `council/news_overrides.csv`.

## What changed for us

All 30 flags were checked. Findings under 24 hours old from the 7 Dec run carry forward with their links (CLAUDE.md, *Research once*); Monday's games and the newly flagged players were researched fresh.

- **Our players:**
  - Coby White (28.5): the back soreness cleared; he started Mon 7 @TOR, 31 min.
  - Kawhi Leonard (45.0 †): still out; the beat target is Mon 14 @CHA ([TSN, 1 Dec](https://www.tsn.ca/nba/article/raptors-leonard-expected-to-be-cleared-for-live-contact-this-week/)), *ESPN est.* 13 Dec, `return 2026-12-14` kept.
  - Jalen Duren (43.4 †): re-evaluation about 9 Dec, no timetable reported ([NBA.com, 2 Dec](https://www.nba.com/news/jalen-duren-suffers-ankle-sprain)), *ESPN est.* 10 Dec.
  - The rest flags on Barnes, Murphy, George and Smith change nothing this week: Sun 13 is the first night of their back-to-backs. Mon 14 (next week) is a likely sit for Murphy (36.1) and George (34.4).
  - Yaxel Lendeborg (33.8) (ours) started for Golden State Mon 7 in Curry's first lineup back ([NBC/Rotoworld, 7 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-07/gsw-starts-curry-podz-lendeborg-santos-green)).
- **Targets whose value moved:**
  - Charles Bassey (34.7 ‡ (24.8)), dropped by us on 8 Dec, went to the bench Mon 7 with Curry back (18 min) ([CBS, 7 Dec](https://www.cbssports.com/fantasy/basketball/news/warriors-charles-bassey-sliding-to-bench-vs-pelicans/)). His role row is gone, so he is valued at his rate (24.8).
  - Norman Powell (30.4) is due back Thu 10 @ORL at the earliest ([ClutchPoints](https://clutchpoints.com/nba/chicago-bulls/bulls-news-tiago-splitter-target-date-norman-powell-return)), which ends Buddy Hield's (22.9) starting role.
  - Josh Giddey (37.7) (our opponent's) is day-to-day with a sore hamstring, *ESPN est.* 10 Dec ([ABC7/ESPN, 8 Dec](https://abc7chicago.com/post/bulls-josh-giddey-nets-due-hamstring/20129819/)). Tre Jones (28.4) started for him, a stand-in start.
  - Anthony Black (30.2) is a bench player at about 30 min, the same minutes as before.
- **Overrides:** added `return 2026-12-10` Norman Powell, `return 2026-12-22` Cameron Boozer and `role 30` Anthony Black. Removed `role` Charles Bassey and `role` Buddy Hield (the roles ended), and the six expired rows: Evan Mobley, Jock Landale, Jerami Grant, RJ Barrett, Norman Powell (8 Dec) and Julian Reese's sit. Powell's and Bassey's changes move this week's streamer values, so the matchup is re-run.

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
- **Research (carried from the 7 Dec run, under 24 hours old; verdict: nothing new found; `return 2026-12-14` floor kept; *ESPN est.* 13 Dec):** he sat Mon 7 vs CHA ("left knee injury management", [NBA injury report, 6 Dec 11 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf)). Charania reported him cleared for live contact (4 Dec), but the team won't confirm it ([Toronto Sun via Yahoo, 5 Dec](https://ca.news.yahoo.com/raptors-pour-cold-water-imminent-220451763.html)). The only beat target is Lewenberg's **Mon 14 @CHA** ([TSN, 1 Dec](https://www.tsn.ca/nba/article/raptors-leonard-expected-to-be-cleared-for-live-contact-this-week/)), the second night of a back-to-back. Sportsnet calls the timeline "unclear" ([BVM, 6 Dec](https://bvmsports.com/2026/12/06/raptors-notebook-leonard-barrett-injury-updates-graves-shines/)). Under the row he has no game for us this week. His rate rests on 2 games: small sample.

### Kel'el Ware (42.0 ‡ (35.0)) (MIL, C, us)

- Rate **35.0** · role rate 40.6 · season 30.2 (24) → 31.4 (23) · L7 53.0 (3) · L15 46.6 (7) · L30 34.3 (15) → 36.6 (14) · projected 33.8
- ESPN: active
- **Role:** started 2 of his last 2 games after 3 of 22 before; 28.0 min in his starts, against 21.1 for the season
- **Minutes:** 30.3 min over his last 3 games against 21.7 for the season (+8.7)
- News (07 Dec): Ware ended with eight points (4-10 FG, 0-5 3Pt), nine rebounds, one assist and two steals over 32 minutes during Sunday's 136-109 loss to the Jazz.
- News (03 Dec): Ware produced 18 points (7-9 FG, 0-1 3Pt, 4-4 FT), 13 rebounds, two assists, two blocks and three steals over 30 minutes during Wednesday's 114-103 win over the Knicks.
- **Research (carried from the 7 Dec run, under 24 hours old; verdict: ESPN confirmed; `role 29` through 19 Dec kept):** three straight starts at 29–32 min ([ESPN box, 6 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937097)). NBC calls him Milwaukee's "primary center until further notice" ([NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/kelel-ware-posts-eight-points-nine-boards)). Myles Turner (MCL sprain) is out at least six weeks from 30 Nov ([Yahoo, 1 Dec](https://sports.yahoo.com/nba/articles/bucks-brutal-myles-turner-injury-170900146.html)); *ESPN est.* 12 Jan. MIL has not played since Sun 6. His L7 53.0 (3) is 22.8 over his season average. Reason: the starting role (30.3 min against 21.7).

### Coby White (28.5) (CHA, PG/SG, us)

- Rate **28.5** · role rate 33.8 · season 26.4 (14) · L7 31.7 (3) · L15 38.0 (6) · L30 32.5 (11) · projected 32.9
- ESPN: active
- **Minutes:** 30.7 min over his last 3 games against 24.1 for the season (+6.5)
- News (07 Dec): White (back) is available for Monday's game against the Raptors.
- News (06 Dec): White (back) is listed as questionable for Monday's game in Toronto.
- **Research (verdict: ESPN corrected to active; the back soreness cleared; no override):** he started Mon 7 @TOR and played 31 min for 17 FP in a 117-111 loss ([ESPN box, 7 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937104)). The 7 Dec run had him questionable with low back soreness ([NBA injury report, 6 Dec 11 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf)). The minutes flag is his calf ramp-up ending (7 Dec run): 30.7 min over his last 3 games. His L7 31.7 (3) is 5.3 over his season average for the same reason. CHA plays Thu 10 and Sat 12.

### Scottie Barnes (54.5) (TOR, SG/SF, us)

- Rate **54.5** · season 54.2 (16) · L7 76.5 (2) · L15 70.4 (5) · L30 62.5 (8) · projected 43.7
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 17–18 Nov back-to-back, playing the games either side; sat the second night of the 01–02 Dec back-to-back, playing the games either side
- News (07 Dec): Barnes collected 54 points (23-38 FG, 1-3 3Pt, 7-10 FT), seven rebounds, seven assists and one block in 39 minutes during Monday's 117-111 win over Charlotte.
- News (05 Dec): Barnes (knee/elbow) will play in Monday's game against the Hornets, Vivek Jacob of the Raptors' official site reports.
- **Research (carried from the 7 Dec run, under 24 hours old; verdict: ESPN confirmed, active; no override; a Sun 13 rest is unlikely):** his two second-night absences (18 Nov groin, 2 Dec elbow/knee) were injury management, not rest ([CP24, 18 Nov](https://www.cp24.com/news/sports/2026/11/18/raptors-forward-barnes-out-against-wizards-barrett-questionable/); [Hoops Rumors, 5 Dec](https://www.hoopsrumors.com/2026/12/raptors-share-injury-updates-on-barnes-barrett-cmb-more.html)). **Sun 13 @OKC is the first night.** Mon 14 @CHA, next week, is the riskier night. He scored 54 points on 23-38 in 39 min Mon 7 vs CHA ([ESPN box, 7 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937104)). His L7 76.5 (2) is a small sample and 22.3 over his season average. Reason: carrying the scoring with Leonard and Barrett out.

### Trey Murphy III (36.1) (NO, SG/SF, us)

- Rate **36.1** · season 33.7 (15) · L7 28.0 (2) · L15 37.6 (5) · L30 38.6 (7) · projected 36.8
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 20–21 Nov back-to-back, playing the games either side; sat the second night of the 29–30 Nov back-to-back, playing the games either side
- News (02 Dec): Murphy logged 21 points (6-17 FG, 3-10 3Pt, 6-8 FT), six rebounds, three assists and one steal over 35 minutes during the Pelicans' 129-123 win over the Lakers on Wednesday.
- News (02 Dec): Murphy (knees) is available for Wednesday's game against the Lakers.
- **Research (carried from the 7 Dec run, under 24 hours old; verdict: nothing new found; no override; Sun 13 is safe):** since returning on 20 Nov from bilateral patellar tendinopathy, NO has sat him on the second night of both back-to-backs: 21 Nov @SA ([RotoBaller](https://www.rotoballer.com/?p=2000513)) and 30 Nov @SAC ([Athlon/Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/final-injury-report-pelicans-kings-230000523.html)). **Sun 13 @SAC is the first night.** Mon 14 @LAL, next week, is a likely sit. He started Mon 7 vs GS with 30 min ([ESPN box, 7 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937106)). His L7 28.0 (2) is a small sample and 5.7 under his season average; no report explains it beyond two games.

### Paul George (34.4) (BOS, SF/PF, us)

- Rate **34.4** · season 37.6 (19) · L7 30.0 (2) · L15 29.2 (5) · L30 35.3 (11) · projected 38.5
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 01–02 Nov back-to-back, playing the games either side; sat the second night of the 10–11 Nov back-to-back, playing the games either side; sat the second night of the 21–22 Nov back-to-back, playing the games either side; sat the second night of the 29–30 Nov back-to-back, playing the games either side
- News (05 Dec): George posted 16 points (5-12 FG, 0-5 3Pt, 6-7 FT), 10 rebounds and three assists across 34 minutes during Saturday's 117-103 win over Detroit.
- News (02 Dec): George notched 21 points (8-18 FG, 3-8 3Pt, 2-2 FT), one rebound, five assists and one steal in 33 minutes during Wednesday's 105-99 win over Charlotte.
- **Research (carried from the 7 Dec run, under 24 hours old; verdict: nothing new found; no override; Sun 13 is safe):** he has sat the second night of 4 of his 5 back-to-backs ("Every absence has come during the second half of a back-to-back set", [CBS/RotoWire citing WEEI, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/celtics-paul-george-resting-monday/)). He has never sat a first night. **Sun 13 @BKN is the first night.** Mon 14 vs WSH, next week, is a likely rest. His L7 30.0 (2) is a small sample and 7.6 under his season average. Reason: shooting, with his minutes intact (33–34) (7 Dec run).

### Jalen Smith (31.7) (CHI, PF/C, us)

- Rate **31.7** · season 35.1 (19) · L7 27.3 (3) · L15 33.0 (6) · L30 39.3 (11) · projected 22.4
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (04 Dec): Smith totaled 13 points (5-9 FG, 2-5 3Pt, 1-2 FT), 10 rebounds, four assists, one block and one steal over 26 minutes during Thursday's 116-104 loss to the Cavaliers.
- News (02 Dec): Smith ended with 26 points (10-15 FG, 6-10 3Pt), one rebound and four assists over 31 minutes during Tuesday's 123-117 victory over New York.
- **Research (carried from the 7 Dec run, under 24 hours old; verdict: flag cleared; no override):** his 14 Nov absence, the second night of 13–14 Nov, was a **left finger sprain**, not rest ([NBC, 14 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-14/jalen-smith-finger-downgraded-to-out-vs-wolves)). He played both nights of 22–23 Nov. No rest signal for Sun 13 or Mon 14. He started Mon 7 vs BKN but played only 18 min in a 118-91 blowout loss ([ESPN box, 7 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937105)). His L7 27.3 (3) is 7.8 under his season average. Reason: that blowout and a cold stretch; no role change reported.

### Jalen Duren (43.4 †) (DET, C, us)

- Rate **43.4** (small sample) · season 33.5 (2) → 44.0 (1) · L7 — · L15 — · L30 — · projected 42.2
- ESPN: out, ESPN est. 10 Dec (Left Ankle Sprain, updated 2026-12-02)
- **Gap:** listed out, and no news in 5 days (ESPN est. 10 Dec)
- News (02 Dec): Duren is expected to remain sidelined for at least one more week after suffering a left ankle sprain during his rehab for a right hamstring strain, Brett Siegel of ClutchPoints.com reports.
- News (01 Dec): Duren (hamstring) has been ruled out for Wednesday's game against the Grizzlies.
- **Research (carried from the 7 Dec injury watch; verdict: nothing new found; no override; *ESPN est.* 10 Dec):** left ankle sprain on top of a right hamstring strain. The re-evaluation is due about 9 Dec, **no timetable reported** ([NBA.com, 2 Dec](https://www.nba.com/news/jalen-duren-suffers-ankle-sprain)). DET has not played since Sat 5. He is in our IR slot. His rate rests on one game after his 23 Oct exit was dropped: small sample.

## Free agents and waivers

### Caleb Wilson (34.3) (CHI, SF, free agent)

- Rate **34.3** · season 34.9 (10) → 35.9 (9) · L7 — · L15 — · L30 25.0 (2) → 24.0 (1) · projected 34.9
- ESPN: out, ESPN est. 13 Dec (Right Hand, updated 2026-11-12)
- **Injury:** ESPN est. 13 Dec (Out, Right Hand, updated 12 Nov), but the news said on 12 Nov: "Wilson is undergoing surgery for a fractured right hand and will miss at least four to six weeks, Shams Charania of ESPN reports."
- **Gap:** listed out, and no news in 5 days (ESPN est. 13 Dec)
- News (12 Nov): Wilson is undergoing surgery for a fractured right hand and will miss at least four to six weeks, Shams Charania of ESPN reports.
- News (11 Nov): Wilson won't return to Wednesday's game against the Spurs due to a right hand injury. He'll finish with 15 points (5-7 FG, 2-2 3Pt, 3-3 FT), five rebounds and one steal in 15 minutes.
- **Research (carried from the 7 Dec run, under 24 hours old; verdict: ESPN corrected; `return 2026-12-16` row kept; *ESPN est.* 13 Dec):** as of Sat 5 Dec he "is yet to go through a full practice with contact" and "will likely be on a minutes restriction initially" ([Chicago Sun-Times, 5 Dec](https://chicago.suntimes.com/bulls/2026/12/05/bulls-matas-buzelis-dismisses-team-better-without-caleb-wilson)). Splitter still says "probably around five (weeks)" ([Heavy via Yahoo, 2 Dec](https://sports.yahoo.com/nba/articles/chicago-bulls-reveal-caleb-wilson-230936244.html)). His return matters for **Buzelis and Jalen Smith** (ours, CHI frontcourt).

### Kon Knueppel (33.5 †) (CHA, SG/SF, free agent)

- Rate **33.5** (small sample) · season -2.0 (1) → — · L7 — · L15 — · L30 — · projected 35.2
- ESPN: out, ESPN est. 12 Dec (Left Hamstring Strain, updated 2026-11-08)
- **Injury:** ESPN est. 12 Dec (Out, Left Hamstring Strain, updated 08 Nov), but the news said on 08 Nov: "Knueppel (hamstring) was diagnosed with a left hamstring strain Sunday and will be re-evaluated in four weeks."
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (08 Nov): Knueppel (hamstring) was diagnosed with a left hamstring strain Sunday and will be re-evaluated in four weeks.
- News (05 Nov): Knueppel (hamstring) is out for Friday's game against the Celtics.
- **Research (carried from the 7 Dec run, under 24 hours old; verdict: ESPN corrected; `return 2026-12-14` row kept; no timetable reported; *ESPN est.* 12 Dec):** ruled out Mon 7 @TOR ([Hornets PR on X, 6 Dec](https://x.com/HornetsPR/status/2129701663791288638); [NBA injury report, 6 Dec 11 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf)). The four-week re-evaluation due about 6 Dec has produced no reported result, and he re-aggravated the same hamstring after his last comeback. His rate rests on one 6-minute game: small sample.

### Jaren Jackson Jr. (33.3) (UTAH, PF/C, free agent)

- Rate **33.3** · season 27.0 (4) → 32.3 (3) · L7 — · L15 — · L30 — · projected 38.1
- ESPN: out, ESPN est. 14 Dec (Right Knee, updated 2026-10-27)
- **Injury:** ESPN est. 14 Dec (Out, Right Knee, updated 27 Oct), but the news said on 27 Oct: "Jackson has been diagnosed with a torn MCL in his right knee and will be sidelined for 6-to-8 weeks, per Shams Charania of ESPN."
- **Gap:** listed out, and no news in 5 days (ESPN est. 14 Dec)
- News (27 Oct): Jackson has been diagnosed with a torn MCL in his right knee and will be sidelined for 6-to-8 weeks, per Shams Charania of ESPN.
- News (26 Oct): Jackson has been ruled out for the rest of Monday's game against the Grizzlies due to a right knee injury.
- **Research (carried from the 7 Dec run, under 24 hours old; verdict: re-evaluation timing confirmed, nothing on clearance; `return 2026-12-09` floor kept; *ESPN est.* 14 Dec):** KSL's Chandler Holt says Jackson will be **re-evaluated this week**, by Sun 13, and has done some on-court work pregame ([KSL, 6 Dec](https://sports.ksl.com/nba/utah-jazz/utah-jazz-bucks-young-win/579444)). No practice, contact or clearance has been reported. The injury flag repeats the 27 Oct "6-to-8 weeks" note, which runs to 8–22 Dec. UTA has not played since Sun 6. Any add of his waits for UTA's injury report before that day's deadline.

### Anthony Black (30.2) (ORL, PG/SG, free agent)

- Rate **30.2** · role rate 32.5 · season 33.4 (17) · L7 29.5 (2) · L15 21.6 (5) · L30 33.2 (12) · projected 28.2
- ESPN: active
- **Role:** came off the bench in his last 2 games after starting 13 of 15; 31.0 min in those 2, against 31.8 for the season
- News (03 Dec): Black produced 11 points (3-12 FG, 0-3 3Pt, 5-6 FT), eight rebounds and eight assists over 32 minutes during Wednesday's 104-96 win over the Mavericks.
- News (29 Nov): Black won't start Sunday's game against Detroit.
- **Research (verdict: ESPN confirmed; `role 30` row added through 22 Dec):** he has come off the bench in all three games since his back-soreness absence on 28 Nov. Goga Bitadze kept the starting spot, and RotoWire says Black "lost his starting spot after an injury absence" ([RotoWire, 30 Nov](https://www.rotowire.com/basketball/headlines/anthony-black-news-not-starting-sunday-541544); [CBS/RotoWire, 3 Dec](https://www.cbssports.com/fantasy/basketball/news/magics-anthony-black-flirts-with-triple-double-off-bench/)). The Bitadze lineup has won four straight ([NBA.com box, 6 Dec](https://www.nba.com/game/orl-vs-cle-0022601207/box-score)). His minutes held at 32 and 30 off the bench, against 31.8 for the season, so the bench role costs him little. Paolo Banchero's (41.8 †) return is more likely to push Bitadze out than to restore Black. Override: role 30. His L7 29.5 (2) is a small sample.

### Isaiah Joe (29.7) (DET, SG, free agent)

- Rate **29.7** · role rate 39.0 · season 29.0 (12) → 31.5 (11) · L7 45.7 (3) · L15 41.1 (7) · L30 35.0 (9) · projected 20.1
- ESPN: active
- **Role:** started 2 of his last 2 games after 2 of 10 before; 32.2 min in his starts, against 24.2 for the season
- **Minutes:** 33.0 min over his last 3 games against 26.0 for the season (+7.0)
- News (05 Dec): Joe delivered 21 points (8-16 FG, 5-9 3Pt), a rebound and three steals across 32 minutes during Saturday's 117-103 loss to the Celtics.
- News (02 Dec): Joe finished Wednesday's 97-89 victory over the Grizzlies with 15 points (4-11 FG, 4-10 3Pt, 3-3 FT), one assist and four steals in 36 minutes.
- **Research (carried from the 7 Dec run, under 24 hours old; verdict: ESPN confirmed; no override):** he started Sat 5 vs BOS and scored 21 in 32 min ([ESPN box, 5 Dec](https://www.espn.com/nba/boxscore/_/gameId/401909452)). **The start lasts only while Cade Cunningham is out**; for Cade, no timetable reported ("Nothing yet", Bickerstaff 4 Dec, [Heavy](https://heavy.com/sports/nba/detroit-pistons/pistons-cade-cunningham-injury-update-celtics/)), *ESPN est.* 10 Dec. His L7 45.7 (3) is 16.7 over his season average. Reason: the start (32.2 min against 24.2). He is on waivers, so adding him is a 24-hour claim. DET has not played since Sat 5.

### Tre Jones (28.4) (CHI, PG, free agent)

- Rate **28.4** · role rate 38.2 · season 25.9 (22) · L7 28.3 (3) · L15 30.9 (7) · L30 27.1 (14) · projected 25.8
- ESPN: active
- **Role:** started 1 of his last 2 games after 1 of 20 before; 30.0 min in his starts, against 20.4 for the season
- **Role:** news on 07 Dec: "Jones will start Monday's game against Brooklyn."
- News (07 Dec): Jones will start Monday's game against Brooklyn.
- News (04 Dec): Jones totaled 13 points (5-11 FG, 0-4 3Pt, 3-4 FT), four rebounds, one assist and one steal in 19 minutes during Thursday's 116-104 loss to the Cavaliers.
- **Research (verdict: nothing new found; no override; a stand-in start):** he started Mon 7 vs BKN because Josh Giddey (37.7) was a late scratch with a sore right hamstring ([CBS/RotoWire, 7 Dec](https://www.cbssports.com/fantasy/basketball/news/bulls-josh-giddey-ruled-out-monday/)). He played 24 min for 35 FP in a 118-91 blowout loss, in which no Chicago starter passed 24 min ([ESPN box, 7 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937105)). His other start (28 Nov) also came with Giddey out. Giddey is day-to-day, no timetable reported beyond that, *ESPN est.* 10 Dec, and is expected to travel to Orlando for Thu 10 ([ABC7/ESPN, 8 Dec](https://abc7chicago.com/post/bulls-josh-giddey-nets-due-hamstring/20129819/); [Bulls On SI, 8 Dec](https://www.si.com/nba/bulls/onsi/bulls-injury-news-josh-giddey-a-late-scratch-norman-powell-return-days-away-7)). Norman Powell (30.4) is also due back, from Thu 10. So the role rate (38.2) does not apply. His L7 28.3 (3) is within 5 of his season average.

### Dominick Barlow (27.9) (PHI, PF/C, free agent)

- Rate **27.9** · role rate 39.9 · season 31.7 (6) · L7 36.5 (2) · L15 33.2 (5) · L30 31.7 (6)
- ESPN: active
- **Role:** started 2 of his last 2 games after 1 of 4 before; 24.3 min in his starts, against 19.3 for the season
- **Role:** news on 04 Dec: "Barlow is in the starting lineup for Friday's game against the Hawks, Ky Carlin of USA Today reports."
- **Minutes:** 24.3 min over his last 3 games against 19.3 for the season (+5.0)
- News (04 Dec): Barlow is in the starting lineup for Friday's game against the Hawks, Ky Carlin of USA Today reports.
- News (03 Dec): Barlow (back) is off the injury report for Friday's game against the Hawks, Adam Aaronson of PhillyVoice.com reports.
- **Research (carried from the 7 Dec run, under 24 hours old; verdict: ESPN confirmed; no override; the start probably ends when Jaylen Brown returns):** PHI hasn't played since Fri 4. For Brown and Dean Wade (hamstrings), no timetable reported, *ESPN est.* 10 Dec; Nurse wants one live, competitive session first ([PhillyVoice, 4 Dec](https://www.phillyvoice.com/sixers-news-analysis-76ers-injury-update-status-jaylen-brown-stats-dean-wade-nick-nurse-roster-depth-chart-atl/)). RotoWire calls a 30-minute role "far from a given" once Brown is back ([Fox/RotoWire, 2 Dec](https://www.foxsports.com/nba/dominick-barlow-player)). His L7 36.5 (2) is a small sample, and L15 and L30 equal the season average (6 games).

### Peyton Watson (28.2) (CLE, SF/PF, free agent)

- Rate **28.2** · season 27.3 (19) · L7 34.0 (3) · L15 32.3 (6) · L30 27.5 (12) · projected 29.3
- ESPN: active
- **Rest:** back-to-back Tue 15–Wed 16 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (06 Dec): Watson posted 18 points (7-13 FG, 4-7 3Pt, 0-2 FT), four rebounds and four steals in 31 minutes during Sunday's 118-105 loss to the Magic.
- News (04 Dec): Watson posted 18 points (7-15 FG, 1-6 3Pt, 3-3 FT), four rebounds, two assists, two blocks and one steal in 28 minutes during Thursday's 116-104 victory over Chicago.
- **Research (verdict: nothing new found; no override; the rest flag is a false positive):** his 14 Nov absence came when Cleveland sat four players after an FAA ground stop left the team stranded in Miami, home less than 8 hours before tip-off. It was a travel decision, not a rest pattern ([Hoops Rumors, 14 Nov](https://www.hoopsrumors.com/2026/11/cavaliers-resting-four-starters-due-to-flight-issues.html)). Nothing has been said about Tue 15–Wed 16, which is next week. He played 31 min Sun 6. His L7 34.0 (3) is 6.7 over his season average. Reason: starting at forward with Mobley out (31 min Sun 6, 7 Dec run, [CBS/RotoWire, 6 Dec](https://www.cbssports.com/fantasy/basketball/news/cavaliers-peyton-watson-adept-from-deep-in-loss/)); Mobley's return threatens it.

### Neemias Queta (28.0) (BOS, C, free agent)

- Rate **28.0** · season 27.3 (22) · L7 17.7 (3) · L15 27.0 (7) · L30 29.5 (13) · projected 27.2
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 15–16 Nov back-to-back, playing the games either side
- News (07 Dec): Queta supplied 10 points (4-7 FG, 1-1 3Pt, 1-1 FT), six rebounds, two assists and one steal in 19 minutes before fouling out of Saturday's 117-103 victory over the Pistons.
- News (01 Dec): Queta provided 12 points (5-8 FG, 2-3 FT), four rebounds and two assists in 21 minutes during Monday's 125-101 victory over the Mavericks.
- **Research (verdict: nothing new found; no override; a Sun 13 or Mon 14 rest is possible, not announced):** his 16 Nov absence was listed "Rest", on the second night of a back-to-back ([NESN, 16 Nov](https://nesn.com/boston-celtics/news/why-neemias-queta-isnt-playing-tonight-vs-magic/4d25961bd26a8a5079076ef0)). He played both nights of his other five back-to-backs (box scores), so the pattern is weak. He is not on the report for Tue 8 @ATL ([NBA injury report, 8 Dec 12:30 AM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-08_12_30AM.pdf)). His L7 17.7 (3) is 9.6 under his season average. Reason: minutes, 19–24 lately, and he fouled out after 19 min Sat 5 vs DET ([RotoWire, 7 Dec](https://www.rotowire.com/basketball/headlines/neemias-queta-news-sitting-out-monday-539449)).

### Collin Murray-Boyles (27.2) (TOR, PF, waivers)

- Rate **27.2** · season 25.6 (19) → 26.9 (18) · L7 26.5 (2) · L15 30.0 (5) · L30 26.6 (10) → 29.3 (9) · projected 24.8
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 01–02 Dec back-to-back, playing the games either side
- News (05 Dec): Murray-Boyles is now fully healthy after getting kicked in the shin during Tuesday's loss to the Rockets, Vivek Jacob of the Raptors' official site reports.
- News (02 Dec): Murray-Boyles (shin) is out for Wednesday's game against the Spurs, Josh Lewenberg of TSN.ca reports.
- **Research (verdict: nothing new found; no override; the rest flag is a false positive):** his 2 Dec miss was a shin injury from a kick on 1 Dec, not rest. He was cleared for Mon 7 ([NBC Sports, 5 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-05/collin-murray-boyles-shin-available-vs-hornets)). He played both nights of all three earlier back-to-backs. He played only 14 min off the bench Mon 7 vs CHA (23 FP) with Barnes and Quickley back ([ESPN box, 7 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937104)); no reason was reported. His L7 26.5 (2) is a small sample.

### Julian Reese (15.2) (NO, PF, free agent)

- Rate **15.2** · season 4.3 (6) · L7 — · L15 — · L30 4.6 (5)
- ESPN: day-to-day, ESPN est. 11 Dec (Right Knee, updated 2026-11-25)
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (16 Nov): The Pelicans transferred Reese from the G League's Laketown Squadron, and he will be available for New Orleans' game against the Warriors on Monday.
- News (24 Sep): Reese agreed to a two-way contract with the Pelicans on Thursday, Keith Smith of Spotrac.com reports.
- **Research (verdict: ESPN corrected; no override; the expired `sit 2026-12-07` row removed):** a two-way player who is not with New Orleans. The 7 Dec official report lists him Out, "G League – Two-Way", with no injury ([NBA injury report, 7 Dec 6 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-07_06_00PM.pdf)). His 14 Nov absence was the same reason, not rest ([NBA injury report, 14 Nov 6 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-14_06_00PM.pdf)). ESPN's day-to-day right-knee label (*ESPN est.* 11 Dec) traces to a G League knee contusion on 24 Nov ([RotoWire, 25 Nov](https://www.rotowire.com/basketball/headlines/julian-reese-injury-sidelined-due-to-injury-540924)); no timetable reported. He hasn't played for NO since 16 Nov. Not a stream candidate.

### Zach LaVine (30.5) (SAC, SG/SF, free agent)

- Rate **30.5** · season 32.6 (16) · L7 — · L15 32.0 (1) · L30 33.0 (7) · projected 32.0
- ESPN: out, ESPN est. 16 Dec (Right Knee Soreness, updated 2026-12-02)
- **Gap:** listed out, and no news in 5 days (ESPN est. 16 Dec)
- News (02 Dec): LaVine (knee) remains sidelined for at least two more weeks after an MRI revealed patellofemoral pain, James Ham of ESPN 1320 Sacramento reports.
- News (01 Dec): LaVine (knee) is listed as out for Wednesday's game versus Phoenix.
- **Research (carried from the 7 Dec injury watch; verdict: ESPN confirmed as the earliest date; no override; *ESPN est.* 16 Dec):** out at least two more weeks from 2 Dec, then re-evaluated ([ESPN, 2 Dec](https://espn.com/nba/story/_/id/50668386/kings-zach-lavine-least-2-more-weeks-due-knee)). The gap flag is the quiet period before that re-evaluation.

### CJ McCollum (30.4) (ATL, PG/SG, free agent)

- Rate **30.4** · season 28.9 (14) · L7 — · L15 — · L30 36.2 (4) · projected 32.4
- ESPN: out, ESPN est. 19 Dec (Left Calf Strain, updated 2026-11-17)
- **Gap:** listed out, and no news in 5 days (ESPN est. 19 Dec)
- News (17 Nov): McCollum (calf) will miss at least four weeks, per Brad Rowland of the Locked On Podcast Network.
- News (16 Nov): McCollum closed Sunday's 113-106 victory over the Bucks with 20 points (5-10 FG, 1-3 3Pt, 9-9 FT), four rebounds, two assists and four steals across 30 minutes.
- **Research (carried from the 7 Dec run, under 24 hours old; verdict: nothing new found; `return 2026-12-16` row kept; *ESPN est.* 19 Dec):** the Hawks set a four-week re-evaluation on 17 Nov ([NBC Sports, 17 Nov](https://www.nbcsports.com/nba/news/rough-hawks-injury-news-cj-mccollum-out-4-weeks-calf-strain-asa-newell-likely-out-for-season-toe)). He hoped to resume jumping and shooting Mon 7, with no return date set ([Roundtable, 5 Dec](https://roundtable.io/sports/nba/hawks/news/hawks-cj-mccollum-hopes-to-resume-jumping-and-shooting-monday)), so the 16 Dec floor is optimistic.

## Opponents: this week and next

### Luka Doncic (58.8) (LAL, PG, Team Nic Kerr)

- Rate **58.8** · season 60.9 (21) · L7 62.0 (3) · L15 58.0 (6) · L30 55.3 (12) · projected 60.6
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 06 Dec: "Doncic (undisclosed) exited Sunday's game against the Thunder, Law Murray of The Athletic reports."
- News (06 Dec): Doncic finished with 27 points (8-22 FG, 3-10 3Pt, 8-10 FT), 10 rebounds, eight assists and one steal across 37 minutes in Sunday's 117-113 win over the Thunder.
- News (06 Dec): Doncic (leg) returned to Sunday's game versus Oklahoma City, Benjamin Royer of The Orange County Register reports.
- **Research (carried from the 7 Dec run, under 24 hours old; verdict: ESPN confirmed, active; no override):** a bruise, not an injury listing. Redick said Doncic "got kneed in the back of his right leg" ([Heavy, 6 Dec](https://heavy.com/sports/nba/los-angeles-lakers/jj-redick-luka-doncic-injury-update/)). He returned in the fourth and finished with 27/10/8 in 37 min ([BasketNews, 7 Dec](https://basketnews.com/news-260824-jj-redick-shares-tough-luka-doncic-news-after-concerning-injury-vs-okc-thunder.html)). LAL is off until Thu 10 vs UTAH; Wednesday's report settles it.

### Bones Hyland (25.3) (MIN, PG, Team Nic Kerr)

- Rate **25.3** · role rate 35.9 · season 24.0 (24) · L7 43.7 (3) · L15 34.6 (7) · L30 28.2 (14) · projected 17.1
- ESPN: active
- **Minutes:** 25.0 min over his last 3 games against 16.7 for the season (+8.3)
- News (07 Dec): Hyland closed with 17 points (6-12 FG, 3-7 3Pt, 2-2 FT), five rebounds, four assists, one block and two steals over 28 minutes during Sunday's 105-104 victory over the Clippers.
- News (02 Dec): Hyland contributed 16 points (5-13 FG, 3-6 3Pt, 3-6 FT), five rebounds, eight assists and two steals across 22 minutes during Tuesday's 113-104 victory over the Trail Blazers.
- **Research (carried from the 7 Dec run, under 24 hours old; verdict: ESPN confirmed; no override; the role lasts only until LaMelo Ball returns):** Ball missed his 5th straight game Sun 6; no timetable reported, *ESPN est.* 10 Dec; next chance Thu 10 @SAC ([RotoWire, 5 Dec](https://www.rotowire.com/basketball/headlines/lamelo-ball-injury-ruled-out-for-sunday-542458)). Hyland had 28 min and 38 FP off the bench Sun 6 ([NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/bones-hyland-records-17-5-4-1-1-line-vs-clippers)). His L7 43.7 (3) is 19.7 over his season average. Reason: minutes (25.0 against 16.7) with Ball out. MIN has not played since Sun 6.

### Victor Wembanyama (70.5) (SA, C, Cream Abdul-Yammar)

- Rate **70.5** · season 73.2 (22) · L7 70.0 (2) · L15 76.8 (5) · L30 75.5 (13) · projected 60.5
- ESPN: active
- **Rest:** back-to-back Tue 15–Wed 16 Dec; sat the second night of the 29–30 Nov back-to-back, playing the games either side
- News (05 Dec): Wembanyama erupted for 40 points (13-21 FG, 3-7 3Pt, 11-13 FT), six rebounds, two assists, one steal and two blocks over 36 minutes in Friday's 129-122 win over the Mavs.
- News (02 Dec): Wembanyama ended with 34 points (11-19 FG, 3-5 3Pt, 9-10 FT), 11 rebounds, five assists, two steals and two blocks over 35 minutes in Wednesday's 120-109 win over Toronto.
- **Research (verdict: nothing new found; no override; Wed 16 is a risk, not a plan):** he has missed two games, both for his back: 23 Nov @SAC with low back tightness, not a back-to-back ([KSAT, 24 Nov](https://www.ksat.com/sports/2026/11/24/spurs-rule-out-wembanyama-fox-for-game-at-kings/)), and 30 Nov @MIL, the second night of a back-to-back, for "low back injury management" ([KENS5, 30 Nov](https://www.kens5.com/article/sports/nba/spurs/spurs-victor-wembanyama-milwaukee-bucks-second-night-back-to-back/273-6d111c19-f0c4-47e4-950f-d07e8177f533)). San Antonio has announced no back-to-back policy. The Tue 15–Wed 16 pair is next week, after this matchup ends. His L7 70.0 (2) is a small sample.

### Immanuel Quickley (37.0) (TOR, PG/SG, Cream Abdul-Yammar)

- Rate **37.0** · season 37.2 (19) · L7 30.0 (2) · L15 42.0 (5) · L30 38.6 (11) · projected 34.9
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; news on 05 Dec: "Quickley is set to return to action after sitting out Wednesday's loss to the Spurs in the second leg of a back-to-back set."; sat the second night of the 01–02 Dec back-to-back, playing the games either side
- News (05 Dec): Quickley (foot) is good to go for Monday's game against the Hornets, Vivek Jacob of the Raptors' official site reports.
- News (02 Dec): Quickley has been ruled out for Wednesday's game against San Antonio due to right plantar fasciitis injury management, Esfandiar Baraheni of The Athletic reports.
- **Research (carried from the 7 Dec run, under 24 hours old; verdict: nothing new found; no override):** he sat only the second night of 1–2 Dec, for "right plantar fasciitis injury management" ([CBS/RotoWire, 2 Dec](https://www.cbssports.com/fantasy/basketball/news/raptors-immanuel-quickley-sitting-out-wednesday/)), and played both nights of the three earlier back-to-backs ([ESPN game log](https://www.espn.com/nba/player/gamelog/_/id/4395724/immanuel-quickley)). **Sun 13 @OKC is the first night, so a rest is unlikely.** Mon 14 @CHA falls in next week. His L7 30.0 (2) is a small sample and 7.2 under his season average.

### James Harden (36.9) (CLE, PG/SG, Team Nic Kerr)

- Rate **36.9** · season 34.6 (21) · L7 30.0 (2) · L15 29.8 (5) · L30 36.8 (12) · projected 42.1
- ESPN: active
- **Rest:** back-to-back Tue 15–Wed 16 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (06 Dec): Harden ended with 12 points (4-17 FG, 4-11 3Pt), five rebounds and five assists in 35 minutes during Sunday's 118-105 loss to Orlando.
- News (04 Dec): Harden accumulated 19 points (5-10 FG, 4-7 3Pt, 5-7 FT), five rebounds, nine assists and one steal over 32 minutes during Thursday's 116-104 victory over the Bulls.
- **Research (verdict: nothing new found; no override):** he sat on 14 Nov for the same travel reason ([Hoops Rumors, 14 Nov](https://www.hoopsrumors.com/2026/11/cavaliers-resting-four-starters-due-to-flight-issues.html)), and his 1 Dec absence was an illness, not on a back-to-back ([Yahoo, 3 Dec](https://sports.yahoo.com/nba/articles/bad-news-hit-cavaliers-james-172549551.html)). No word on Tue 15–Wed 16, which falls in next week, when Team Nic Kerr is our opponent. His L7 30.0 (2) is a small sample and 4.6 under his season average.

## Other rosters: injury flags only

### Paolo Banchero (41.8 †) (ORL, SF/PF, Dr White Slong)

- Rate **41.8** (small sample) · season 47.0 (2) · L7 — · L15 — · L30 — · projected 39.0
- ESPN: out, ESPN est. 14 Dec (Right Ankle Sprain, updated 2026-12-04)
- **Injury:** ESPN est. 14 Dec (Out, Right Ankle Sprain, updated 04 Dec), but the news said on 04 Dec: "Banchero (ankle) is "progressing well" in his recovery and has done some on-court work, though head coach Sean Sweeney said Friday that he's still without a timetable to return, Jason Beede of the Orlando Sentinel reports."
- News (04 Dec): Banchero (ankle) is "progressing well" in his recovery and has done some on-court work, though head coach Sean Sweeney said Friday that he's still without a timetable to return, Jason Beede of the Orlando Sentinel reports.
- News (29 Nov): Banchero (ankle) has been participating in on-court work and remains "right on schedule," Jason Beede of the Orlando Sentinel reports.
- **Research (verdict: nothing new found; no override; *ESPN est.* 14 Dec stands):** right high ankle sprain. Sweeney on 4 Dec: "progressing well… But no timetable necessarily. Still just ramping up" ([Hoops Rumors, 4 Dec](https://www.hoopsrumors.com/2026/12/magic-notes-wagner-da-silva-bane-banchero-penda-more.html)). He took short shots at practice on 5 Dec and was out Sun 6 @CLE ([Cavaliers Nation, 5 Dec](https://cavaliersnation.com/2026/12/05/magic-rule-out-paolo-banchero-and-jonathan-isaac-for-cavs-game/)). **No timetable reported.** No full practice has been reported, so Thu 10 vs CHI looks unlikely. His rate rests on 2 games: small sample.

### Evan Mobley (39.0) (CLE, PF/C, Matt Wright's Foxies)

- Rate **39.0** · season 39.9 (12) · L7 — · L15 — · L30 25.3 (3) · projected 43.3
- ESPN: out, ESPN est. 10 Dec (Left Toe Sprain, updated 2026-11-30)
- **Injury:** ESPN est. 10 Dec (Out, Left Toe Sprain, updated 30 Nov), but the news said on 30 Nov: "Mobley (toe) has been cleared for full basketball activities and is expected to progress toward a return to play over the next 1-2 weeks."
- **Gap:** listed out, and no news in 5 days (ESPN est. 10 Dec)
- News (30 Nov): Mobley (toe) has been cleared for full basketball activities and is expected to progress toward a return to play over the next 1-2 weeks.
- News (16 Nov): Mobley will receive treatment and participate in rehab after the team confirmed a diagnosis of a left great toe sprain, and he'll be re-evaluated in the next 7-to-10 days.
- **Research (verdict: ESPN confirmed; the expired `return 2026-12-07` row removed, no new row):** the Cavs' 30 Nov release says he was "cleared for full basketball activities" and is "expected to progress toward a return to play over the next 1-2 weeks" ([Cavaliers, 30 Nov](https://www.nba.com/cavaliers/news/releases-mobley-tomlin-status-update-261130)). That window runs 7–14 Dec. He was out Sun 6 vs ORL ([Cavaliers Nation, 5 Dec](https://cavaliersnation.com/2026/12/05/jarrett-allen-questionable-for-cavs-magic-with-evan-mobley-out/)), and the team has named no return game. CLE next plays Thu 10 @MIA, so *ESPN est.* 10 Dec is his first possible game and the optimistic end; Sat 12, Sun 13 or Mon 14 are as likely. A row would only repeat ESPN's date.

### Anthony Edwards (48.6) (MIN, SG/SF, Melbourne poopoo)

- Rate **48.6** · season 52.5 (4) · L7 — · L15 — · L30 — · projected 47.2
- ESPN: out, ESPN est. 21 Dec (Right Knee Surgery, updated 2026-10-29)
- **Gap:** listed out, and no news in 5 days (ESPN est. 21 Dec)
- News (29 Oct): Edwards underwent a successful arthroscopic procedure on his right knee Thursday, the Timberwolves announced.
- News (27 Oct): Edwards will undergo arthroscopic right knee surgery and is expected to miss up to two months, Shams Charania of ESPN reports.
- **Research (carried from the 7 Dec run; verdict: ESPN's 21 Dec is early; no override):** he is reported out "into January" after knee surgery ([Heavy, 24 Nov](https://heavy.com/sports/nba/minnesota-timberwolves/anthony-edwards-concerning-return-timeline-update/)); *ESPN est.* 21 Dec. The gap flag is the quiet rehab period. Not on a roster we face this week or next.

### Cameron Boozer (38.3) (MEM, PF, Lauri Birds)

- Rate **38.3** · season 38.9 (16) · L7 — · L15 — · L30 44.9 (7) · projected 34.3
- ESPN: out, ESPN est. 21 Dec (Right Ankle Sprain, updated 2026-11-23)
- **Gap:** listed out, and no news in 5 days (ESPN est. 21 Dec)
- News (23 Nov): Boozer (ankle) will be re-evaluated in four weeks, Brett Siegel of ClutchPoints.com reports.
- News (22 Nov): Boozer (ankle) won't play in Monday's game against the Hornets.
- **Research (verdict: ESPN corrected by a day; `return 2026-12-22` row added):** moderate-grade medial sprain of the right ankle, structurally stable; Memphis set a four-week re-evaluation on 23 Nov and called it at least a month out ([NBA.com/AP, 23 Nov](https://www.nba.com/news/memphis-cameron-boozer-to-miss-at-least-a-month-with-sprained-right-ankle); [TSN, 23 Nov](https://www.tsn.ca/nba/article/grizzlies-rookie-forward-boozer-to-miss-at-least-a-month-with-sprained-right-ankle/)). He was still out on the 5 Dec report, and a first game back "is still open" ([Heavy, 7 Dec](https://heavy.com/sports/nba/memphis-grizzlies/cameron-boozer-injury-rehab-update/)). *ESPN est.* 21 Dec is the re-evaluation date itself, so the first playable day is 22 Dec. Override: return 2026-12-22.

## Sources

- ESPN fantasy player news (`site.api.espn.com/apis/fantasy/v2/games/fba/news/players`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-12-08 05:46 UTC.

**Research (checked Mon 7 Dec 2026, US time):** the links in each player's Research line, plus:

- [ESPN box, 7 Dec: CHA @ TOR](https://www.espn.com/nba/boxscore/_/gameId/401937104) · [BKN @ CHI](https://www.espn.com/nba/boxscore/_/gameId/401937105) · [GS @ NO](https://www.espn.com/nba/boxscore/_/gameId/401937106)
- [CBS, 7 Dec (Bassey)](https://www.cbssports.com/fantasy/basketball/news/warriors-charles-bassey-sliding-to-bench-vs-pelicans/) · [NBC/Rotoworld, 7 Dec (GSW lineup)](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-07/gsw-starts-curry-podz-lendeborg-santos-green) · [NBC Sports Bay Area, 8 Dec](https://www.nbcsportsbayarea.com/nba/golden-state-warriors/steph-curry-return-47-points-pelicans/1986670/)
- [ClutchPoints (Powell target date)](https://clutchpoints.com/nba/chicago-bulls/bulls-news-tiago-splitter-target-date-norman-powell-return) · [ABC7/ESPN, 8 Dec](https://abc7chicago.com/post/bulls-josh-giddey-nets-due-hamstring/20129819/) · [Bulls On SI, 8 Dec](https://www.si.com/nba/bulls/onsi/bulls-injury-news-josh-giddey-a-late-scratch-norman-powell-return-days-away-7) · [NBC, 7 Dec (Powell out Mon)](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-07/norman-powell-hamstring-out-again-monday-vs-bkn)
- [TSN, 23 Nov (Boozer)](https://www.tsn.ca/nba/article/grizzlies-rookie-forward-boozer-to-miss-at-least-a-month-with-sprained-right-ankle/) · [ClutchPoints (Boozer)](https://clutchpoints.com/nba/memphis-grizzlies/grizzlies-news-cameron-boozer-re-evaluated-4-weeks-ankle-sprain)
