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

## After research

All 31 flags were checked on the web. Each verdict is under the player's **Research** line. **Overrides now in `council/news_overrides.csv`** (17 rows; the matchup reports apply them):

| Change | Row | Why |
|---|---|---|
| removed | Aday Mara `role 27` | expired 5 Dec |
| replaced | Kon Knueppel `return 2026-12-14` (was 07 Dec) | ruled out Mon 7 @TOR (Hornets PR); 7 days after the latest out listing |
| added | Julian Reese `sit 2026-12-07` | official report: out on G League two-way duty; ESPN's knee label is stale |
| added | Joan Beringer `role 16` through 13 Dec | Gobert back in the starting five Sun 6; Beringer 16 min off the bench |
| re-sourced | Evan Mobley `return 2026-12-07`, Dejounte Murray `return 2026-12-10`, Jaren Jackson Jr. `return 2026-12-09`, RJ Barrett `return 2026-12-07` | confirmed with newer sources (Cavs release; Arizona Sports 6 Dec; KSL 6 Dec; NBA report 6 Dec) |
| re-noted | Grant 08 Dec, Pippen 12 Dec, Caleb Wilson 16 Dec, Kawhi Leonard 14 Dec | confirmed; floors, not clearances |
| kept | Bassey `role 24`, Ware `role 29`, McCollum 16 Dec, Landale 07 Dec, Hield `role 28`, Powell 08 Dec | confirmed or unchanged. **Bassey's row is at risk with Curry back**: remove it if he comes off the bench or plays under about 18 min Mon 7 |

The `return 2026-12-07` rows (Mobley, Landale, Barrett) lapse on Mon 7, and ESPN's estimate then applies.

**What changed for us**

- **Our roster:**
  - **Coby White** is questionable Mon 7 @TOR (low back soreness, no timetable reported, *ESPN est.* 07 Dec). We'll know about 90 min before tip, Tue 8 10:00 AM Melbourne.
  - **Charles Bassey's** start is at risk now that Curry is back. Bassey averaged about 12.5 min when Curry played. The plan drops him after his Mon 7 game @NO either way.
  - **Kel'el Ware** stays the starting center (32 min Sun 6), and his `role 29` row holds.
  - **No rest on Sun 13** is likely for Barnes, J. Smith, Murphy or George, since it's the first night of a back-to-back. **Next week**, George and Murphy are likely to sit Mon 14, and Barnes is a moderate risk.
  - **Kawhi Leonard** is out Mon 7. TSN's Mon 14 @CHA date is still the only target, and the team won't confirm the contact clearance.
- **Free agents:**
  - **Grant** (Tue 8) and **Jaren Jackson Jr.** (Sat 12) are floors with no practice reported. Each add waits for that team's report, which lands before the add deadline.
  - **Barlow's** start probably ends when Jaylen Brown returns (Thu 10 at the earliest).
  - **Beringer** and **Hyland** lose their bumps once Gobert and Ball are back. Gobert is already back; Ball's next chance is Thu 10.
- **Cream Abdul-Yammar (this week's opponent):**
  - **Dejounte Murray** debuts Thu 10 at the earliest.
  - **Quickley** has no rest risk on Sun 13.
  - **LaMelo Ball** (in their IR slot) could return Thu 10 (slump watch).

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
- **Research (verdict: nothing new found; `return 2026-12-14` floor kept; *ESPN est.* 13 Dec):** **out Mon 7 vs CHA** ("left knee injury management", [NBA injury report, 6 Dec 11 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf)). Charania reported him cleared for live contact (4 Dec), but the team won't confirm it. Rajakovic on Sat 5: "No update on Kawhi this morning" ([Toronto Sun via Yahoo, 5 Dec](https://ca.news.yahoo.com/raptors-pour-cold-water-imminent-220451763.html); [Heavy via Yahoo, 5 Dec](https://sports.yahoo.com/nba/articles/raptors-decline-confirm-kawhi-leonard-212314174.html)). The only beat target is still Lewenberg's **Mon 14 @CHA** ([TSN, 1 Dec](https://www.tsn.ca/nba/article/raptors-leonard-expected-to-be-cleared-for-live-contact-this-week/)), the second night of a back-to-back. Sportsnet calls the timeline "unclear" ([BVM, 6 Dec](https://bvmsports.com/2026/12/06/raptors-notebook-leonard-barrett-injury-updates-graves-shines/)). He has no game this week either way (0.0 added this week). 14 Dec is a real risk for next week.

### Kel'el Ware (MIL, C, us)

- Rate **42.3** · role rate 40.0 · season 30.2 (24) · L7 53.0 (3) · L15 44.6 (8) · L30 32.6 (16) · projected 33.8
- ESPN: active
- **Role:** started 2 of his last 2 games after 3 of 22 before; 28.0 min in his starts, against 21.1 for the season
- **Minutes:** 30.3 min over his last 3 games against 21.1 for the season (+9.2)
- News (03 Dec): Ware produced 18 points (7-9 FG, 0-1 3Pt, 4-4 FT), 13 rebounds, two assists, two blocks and three steals over 30 minutes during Wednesday's 114-103 win over the Knicks.
- News (30 Nov): Ware tallied 20 points (7-13 FG, 2-3 3Pt, 4-4 FT), 11 rebounds, five assists, two steals and two blocks over 29 minutes in Monday's 132-125 win over the Spurs.
- **Research (verdict: ESPN confirmed; `role 29` through 19 Dec kept):** he started a third straight game Sun 6 @UTAH: 32 min, 25 FP in a 136-109 loss. The low score came from cold shooting (4-10, 0-5 from three, no free throws), not lost minutes ([ESPN box, 6 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937097)). He has played 29, 30 and 32 min in his starts. NBC calls him Milwaukee's "primary center until further notice" ([NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/kelel-ware-posts-eight-points-nine-boards)). Myles Turner (MCL sprain) is out at least six weeks from 30 Nov ([Yahoo, 1 Dec](https://sports.yahoo.com/nba/articles/bucks-brutal-myles-turner-injury-170900146.html)); *ESPN est.* 12 Jan. His L7 53.0 (3) is 22.8 over his season average. Reason: the starting role (30.3 min against 21.1).

### Coby White (CHA, PG/SG, us)

- Rate **35.8** · role rate 35.5 · season 27.2 (13) · L7 39.0 (2) · L15 42.2 (5) · L30 30.9 (11) · projected 32.9
- ESPN: day-to-day, ESPN est. 07 Dec (Back Soreness, updated 2026-12-06)
- **Minutes:** 30.7 min over his last 3 games against 23.6 for the season (+7.1)
- News (06 Dec): White (back) is listed as questionable for Monday's game in Toronto.
- News (02 Dec): White closed with 25 points (8-18 FG, 4-10 3Pt, 5-5 FT), three rebounds, four assists and one steal across 30 minutes during Wednesday's 105-99 loss to Boston.
- **Research (verdict: ESPN confirmed, questionable/day-to-day, *ESPN est.* 07 Dec; no timetable reported; no override now):** he is **questionable Mon 7 @TOR with low back soreness**, added Sunday after four days off ([NBA injury report, 6 Dec 11 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf); [Hornets PR on X](https://x.com/HornetsPR/status/2129701663791288638)). His last game was 2 Dec @BOS (30 min, 25 pts), with no injury mentioned ([Rookie Wire/Yahoo, 6 Dec](https://sports.yahoo.com/nba/articles/injuries-dennis-schroder-rj-barrett-231751895.html)). There is no practice report or coach comment. No source confirms a minutes limit ([Heavy, 6 Dec](https://heavy.com/sports/nba/charlotte-hornets/coby-white-injury-update-raptors/); [FantasyPros, 6 Dec](https://www.fantasypros.com/nba/news/624774/coby-white-back-listed-questionable-monday.php)). Schröder (hamstring) is off the report and would take his minutes if he sits ([NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/coby-white-back-questionable-monday-vs-toronto)). **When we'll know:** usually by about 90 min before tip, 6:00 PM ET, which is Tue 8 10:00 AM Melbourne, an hour before Mon 7's add deadline. CHA also plays Thu 10 and Sat 12. His L7 39.0 (2) is a small sample and 11.8 over his season average. Reason: minutes (30.5 against 23.6) once his calf ramp-up ended. If he is ruled out Monday, add a `sit 2026-12-07` row.

### Charles Bassey (GS, C, us)

- Rate **28.9** · role rate 31.7 · season 24.1 (19) · L7 32.5 (2) · L15 31.0 (5) · L30 27.0 (12) · projected 14.5
- ESPN: active
- **Minutes:** 22.7 min over his last 3 games against 17.1 for the season (+5.6)
- News (30 Nov): Bassey amassed 17 points (8-12 FG, 1-2 FT), 12 rebounds, one block and one steal in 23 minutes during Sunday's 105-103 victory over the Clippers.
- News (28 Nov): Bassey registered 12 points (6-9 FG), five rebounds and two assists across 23 minutes during Friday's 116-94 loss to Portland.
- **Research (verdict: nothing new found, but **the risk to his role has gone up**; `role 24` through 13 Dec kept, re-check after Mon 7 @NO):** GS hasn't played since Tue 1 Dec. That night he made his 7th straight start (22 min, 21 FP), and he has played 22–26 min in each of his last eight games. Horford came off the bench for 16 ([ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910075)). **Curry returns** (questionable Mon 7, expected to play, capped at about 30 min; *ESPN est.* 07 Dec) ([Heavy/Yahoo, 7 Dec](https://sports.yahoo.com/nba/articles/warriors-announce-stephen-curry-injury-024401173.html)). The natural swap is Curry for Melton. One opinion piece floats Green at center and Bassey at about 16 min ([On SI/Yahoo, 5 Dec](https://sports.yahoo.com/nba/articles/warriors-starting-lineup-rotation-projection-223348919.html)). **When Curry played (24 Oct – 11 Nov), Bassey averaged about 12.5 min.** There has been no team or beat statement. Porzingis is "Not With Team", and Butler (ACL) and Payton II (knee) are out. **If he comes off the bench or plays under about 18 min Mon 7, remove the row.** The matchup plan drops him after that game in any case. His L7 32.5 (2) is a small sample and 8.4 over his season average. Reason: the starting role (22.5 min against 17.1).

### Scottie Barnes (TOR, SG/SF, us)

- Rate **64.2** · season 52.4 (15) → 55.3 (14) · L7 71.0 (2) · L15 67.8 (4) · L30 59.9 (7) · projected 43.7
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; news on 02 Dec: "After racking up 39 points, nine assists, four rebounds, three steals and a block across 38 minutes in Tuesday's loss to the Rockets, Barnes is in danger of missing the second leg of this back-to-back due to right knee soreness."; sat the second night of the 17–18 Nov back-to-back, playing the games either side
- News (05 Dec): Barnes (knee/elbow) will play in Monday's game against the Hornets, Vivek Jacob of the Raptors' official site reports.
- News (02 Dec): Barnes (knee) is listed as out for Wednesday's game against the Spurs, Josh Lewenberg of TSN.ca reports.
- **Research (verdict: ESPN confirmed, active; no override; a Sun 13 rest is unlikely):** the team says "both his elbow and knee are fine", and he plays Mon 7 vs CHA (Raptors.com via [NBC, 5 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-05/scottie-barnes-elbow-knee-to-play-vs-charlotte); [Hoops Rumors, 5 Dec](https://www.hoopsrumors.com/2026/12/raptors-share-injury-updates-on-barnes-barrett-cmb-more.html)). He played both nights of 1–2 Nov. His two second-night absences (18 Nov groin, 2 Dec elbow/knee) were injury management ([CP24, 18 Nov](https://www.cp24.com/news/sports/2026/11/18/raptors-forward-barnes-out-against-wizards-barrett-questionable/)). No rest policy has been reported. **Sun 13 @OKC is the first night.** Mon 14 @CHA, next week, is the riskier night. His L7 71.0 (2) is a small sample and 15.7 over his season average (55.3 outlier-adjusted). Reason: carrying the scoring with Leonard and Barrett out (34, 41 and 39 points in his last three).

### Jalen Smith (CHI, PF/C, us)

- Rate **39.5** · season 37.0 (18) → 38.6 (17) · L7 40.5 (2) · L15 39.4 (5) · L30 43.1 (10) · projected 22.4
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (04 Dec): Smith totaled 13 points (5-9 FG, 2-5 3Pt, 1-2 FT), 10 rebounds, four assists, one block and one steal over 26 minutes during Thursday's 116-104 loss to the Cavaliers.
- News (02 Dec): Smith ended with 26 points (10-15 FG, 6-10 3Pt), one rebound and four assists over 31 minutes during Tuesday's 123-117 victory over New York.
- **Research (verdict: flag cleared; no override):** his 14 Nov absence, the second night of 13–14 Nov, was a **left finger sprain**, not rest ([NBC, 14 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-14/jalen-smith-finger-downgraded-to-out-vs-wolves)). He played both nights of 22–23 Nov. Sun 13 and Mon 14 are both at home, and he is not on the Mon 7 report. No rest signal for either night. His L7 40.5 (2) is a small sample.

### Trey Murphy III (NO, SG/SF, us)

- Rate **38.3** · season 33.8 (14) · L7 38.5 (2) · L15 39.0 (4) · L30 38.7 (7) · projected 36.8
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; news on 02 Dec: "He'll have some additional time to rest ahead of New Orleans' next contest Monday against Golden State."; sat the second night of the 20–21 Nov back-to-back, playing the games either side; sat the second night of the 29–30 Nov back-to-back, playing the games either side
- News (02 Dec): Murphy logged 21 points (6-17 FG, 3-10 3Pt, 6-8 FT), six rebounds, three assists and one steal over 35 minutes during the Pelicans' 129-123 win over the Lakers on Wednesday.
- News (02 Dec): Murphy (knees) is available for Wednesday's game against the Lakers.
- **Research (verdict: nothing new found; no override; Sun 13 is safe):** since returning on 20 Nov from bilateral patellar tendinopathy, NO has sat him on the **second night of both back-to-backs**: 21 Nov @SA ([RotoBaller](https://www.rotoballer.com/?p=2000513)) and 30 Nov @SAC ([Athlon/Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/final-injury-report-pelicans-kings-230000523.html)). He played the first night each time. **Sun 13 @SAC is the first night.** Mon 14 @LAL, next week, is a likely sit. He is available Mon 7 vs GS. A trade with GS is not imminent ([BasketballNews, 4 Dec](https://basketballnews.com/news/basketballnews-nba-active-news-warriors-news-trey-murphy-pursuit-gets-major-update-as-nba-insider-sets-expectations-for-trade-talks)). His L7 38.5 (2) is a small sample.

### Paul George (BOS, SF/PF, us)

- Rate **31.2** · season 37.6 (19) · L7 25.7 (3) · L15 31.8 (6) · L30 33.8 (12) · projected 38.5
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 01–02 Nov back-to-back, playing the games either side; sat the second night of the 10–11 Nov back-to-back, playing the games either side; sat the second night of the 21–22 Nov back-to-back, playing the games either side; sat the second night of the 29–30 Nov back-to-back, playing the games either side
- News (05 Dec): George posted 16 points (5-12 FG, 0-5 3Pt, 6-7 FT), 10 rebounds and three assists across 34 minutes during Saturday's 117-103 win over Detroit.
- News (02 Dec): George notched 21 points (8-18 FG, 3-8 3Pt, 2-2 FT), one rebound, five assists and one steal in 33 minutes during Wednesday's 105-99 win over Charlotte.
- **Research (verdict: nothing new found; no override; Sun 13 is safe):** he sat the second night of 4 of his 5 back-to-backs. "Every absence has come during the second half of a back-to-back set" ([CBS/RotoWire citing WEEI, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/celtics-paul-george-resting-monday/)). He has never sat a first night. **Sun 13 @BKN is the first night.** Mon 14 vs WSH, next week, is a likely rest. If BOS wins the Tue 8 semi @ATL, the Fri 11 final doesn't count but adds a game two days before the Sun–Mon pair. His L7 25.7 (3) is 11.9 under his season average. Reason: shooting (under 40% in four of his last five, 0-5 from three on 5 Dec), with his minutes intact (33–34).

## Free agents and waivers

### Caleb Wilson (CHI, SF, free agent)

- Rate **30.0** · role rate 26.1 · season 34.9 (10) · L7 — · L15 — · L30 25.0 (2) · projected 34.9
- ESPN: out, ESPN est. 13 Dec (Right Hand, updated 2026-11-12)
- **Injury:** ESPN est. 13 Dec (Out, Right Hand, updated 12 Nov), but the news said on 12 Nov: "Wilson is undergoing surgery for a fractured right hand and will miss at least four to six weeks, Shams Charania of ESPN reports."
- **Minutes:** 23.0 min over his last 3 games against 30.7 for the season (−7.7)
- **Gap:** listed out, and no news in 5 days (ESPN est. 13 Dec)
- News (12 Nov): Wilson is undergoing surgery for a fractured right hand and will miss at least four to six weeks, Shams Charania of ESPN reports.
- News (11 Nov): Wilson won't return to Wednesday's game against the Spurs due to a right hand injury. He'll finish with 15 points (5-7 FG, 2-2 3Pt, 3-3 FT), five rebounds and one steal in 15 minutes.
- **Research (verdict: ESPN corrected; `return 2026-12-16` row kept with a refreshed note; *ESPN est.* 13 Dec):** as of Sat 5 Dec he "is yet to go through a full practice with contact" and "will likely be on a minutes restriction initially" ([Chicago Sun-Times, 5 Dec](https://chicago.suntimes.com/bulls/2026/12/05/bulls-matas-buzelis-dismisses-team-better-without-caleb-wilson)). Splitter still says "probably around five (weeks)" ([Heavy via Yahoo, 2 Dec](https://sports.yahoo.com/nba/articles/chicago-bulls-reveal-caleb-wilson-230936244.html)). He is out Mon 7 vs BKN ([NBA injury report, 6 Dec 11 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf)). **The minutes flag is stale:** it comes from his injury exit and one 22-minute game. When he returns, the restriction matters for **Buzelis and Jalen Smith** (ours, CHI frontcourt). No number has been reported, so there is no role row.

### Jerami Grant (MEM, PF, free agent)

- Rate **24.5** · season 20.3 (15) → 21.6 (14) · L7 — · L15 — · L30 21.7 (7) → 25.0 (6) · projected 27.0
- ESPN: out, ESPN est. 08 Dec (Left Calf, updated 2026-11-23)
- **Injury:** ESPN est. 08 Dec (Out, Left Calf, updated 23 Nov), but the news said on 22 Nov: "Grant was diagnosed with a grade 1 left calf strain and will be re-evaluated in two weeks."
- **Gap:** listed out, and no news in 5 days (ESPN est. 08 Dec)
- News (22 Nov): Grant was diagnosed with a grade 1 left calf strain and will be re-evaluated in two weeks.
- News (22 Nov): Grant (calf) has been ruled out for Monday's game against the Hornets.
- **Research (verdict: ESPN confirmed as a floor; `return 2026-12-08` row kept; *ESPN est.* 08 Dec, a next-game placeholder):** the Grizzlies set a two-week re-evaluation on 23 Nov ([Grizzlies, 23 Nov](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49)), and no result has been reported. He was out Sat 5 @POR ([NBA injury report, 5 Dec](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-05_07_30PM.pdf)) and is still sidelined as of 6 Dec ([Yahoo, 6 Dec](https://sports.yahoo.com/nba/articles/memphis-grizzlies-keep-finding-ways-110228405.html)). No practice has been reported. MEM's Tue 8 vs SA Cup semifinal counts, but the Fri 11 final would not ([CP via infonews, 6 Dec](https://infonews.ca/news/8003184/nba-cup-semifinal-matchups-set-celtics-hawks-spurs-grizzlies/)). MEM's report for Tue is due Mon 5 PM CT (Tue 8 10:00 AM Melbourne). That is a day before Tue's add deadline (Wed 9 11:00 AM Melbourne), so a Grant add can wait for it.

### Scotty Pippen Jr. (MEM, PG/SG, free agent)

- Rate **18.5** · season 14.2 (5) · L7 — · L15 — · L30 — · projected 30.6
- ESPN: out, ESPN est. 08 Dec (Back Soreness, updated 2026-11-24)
- **Injury:** ESPN est. 08 Dec (Out, Back Soreness, updated 24 Nov), but the news said on 24 Nov: "He can be deemed week-to-week going forward, though his absence could extend into mid-December if the Grizzlies don't advance in the NBA Cup."
- **Gap:** listed out, and no news in 5 days (ESPN est. 08 Dec)
- News (24 Nov): Pippen (back) is out for Wednesday's game against the Clippers.
- News (16 Nov): Pippen (back) is progressing in his recovery but is still considered week-to-week.
- **Research (verdict: ESPN corrected; `return 2026-12-12` row kept; no timetable reported; *ESPN est.* 08 Dec is a next-game placeholder):** the Grizzlies call him out "indefinitely" ([Grizzlies, 23 Nov](https://www.nba.com/grizzlies/news/mikecheck-as-continuity-lacks-grizzlies-adapt-to-endure-challenging-stretch)), and the last specific word was week-to-week ([RotoWire, 24 Nov](https://www.rotowire.com/basketball/headlines/scotty-pippen-injury-still-sidelined-540870)). No December news. Out Sat 5 @POR ([NBA injury report, 5 Dec](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-05_07_30PM.pdf)).

### Kon Knueppel (CHA, SG/SF, free agent)

- Rate **10.0** (small sample) · season -2.0 (1) · L7 — · L15 — · L30 — · projected 35.2
- ESPN: out, ESPN est. 12 Dec (Left Hamstring Strain, updated 2026-11-08)
- **Injury:** ESPN est. 12 Dec (Out, Left Hamstring Strain, updated 08 Nov), but the news said on 08 Nov: "Knueppel (hamstring) was diagnosed with a left hamstring strain Sunday and will be re-evaluated in four weeks."
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (08 Nov): Knueppel (hamstring) was diagnosed with a left hamstring strain Sunday and will be re-evaluated in four weeks.
- News (05 Nov): Knueppel (hamstring) is out for Friday's game against the Celtics.
- **Research (verdict: ESPN corrected; row moved from 07 Dec to `return 2026-12-14`; no timetable reported; *ESPN est.* 12 Dec):** the Hornets ruled him **out Mon 7 @TOR** ([Hornets PR on X, 6 Dec](https://x.com/HornetsPR/status/2129701663791288638); [NBA injury report, 6 Dec 11 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf)), which broke the old row's 7 Dec floor. The four-week re-evaluation due about 6 Dec has produced no reported result. He re-aggravated the same hamstring after his last comeback, so expect caution. The new row uses the convention of 7 days after the latest out listing. CHA next: Thu 10 vs NY, Sat 12 @WSH. His rate of 10.0 rests on one 6-minute game, a small sample.

### Isaiah Joe (DET, SG, waivers)

- Rate **38.5** · role rate 39.0 · season 29.0 (12) → 31.5 (11) · L7 44.8 (4) · L15 41.1 (7) · L30 35.0 (9) · projected 20.1
- ESPN: active
- **Role:** started 2 of his last 2 games after 2 of 10 before; 32.2 min in his starts, against 24.2 for the season
- **Minutes:** 33.0 min over his last 3 games against 26.0 for the season (+7.0)
- News (05 Dec): Joe delivered 21 points (8-16 FG, 5-9 3Pt), a rebound and three steals across 32 minutes during Saturday's 117-103 loss to the Celtics.
- News (02 Dec): Joe finished Wednesday's 97-89 victory over the Grizzlies with 15 points (4-11 FG, 4-10 3Pt, 3-3 FT), one assist and four steals in 36 minutes.
- **Research (verdict: ESPN confirmed; no override, since the rate 38.5 ≈ role rate 39.0):** he started Sat 5 vs BOS and scored 21 in 32 min ([ESPN box, 5 Dec](https://www.espn.com/nba/boxscore/_/gameId/401909452); [NBC, 5 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-05/isaiah-joe-drops-five-three-pointers-scores-21)). Javonte Green (groin) and Paul Reed (ankle) were hurt in that game. Both are day-to-day, no timetable reported, *ESPN est.* 10 Dec. **The start lasts only while Cade is out.** For Cade (no timetable reported; "Nothing yet", Bickerstaff 4 Dec, [Heavy](https://heavy.com/sports/nba/detroit-pistons/pistons-cade-cunningham-injury-update-celtics/)), *ESPN est.* 10 Dec. Off the bench with Cade out, Joe still played 27 and 33 min. His L7 44.8 (4) is 15.8 over his season average. Reason: the start (33.0 min against 24.2), including a 72-FP game on 30 Nov. He is on **waivers**, so adding him is a 24-hour claim. DET plays Thu 10 (full day for us) and Sun 13.

### Dominick Barlow (PHI, PF/C, free agent)

- Rate **32.6** · role rate 39.0 · season 31.7 (6) · L7 36.5 (2) · L15 31.7 (6) · L30 31.7 (6)
- ESPN: active
- **Role:** started 2 of his last 2 games after 1 of 4 before; 24.3 min in his starts, against 19.3 for the season
- **Role:** news on 04 Dec: "Barlow is in the starting lineup for Friday's game against the Hawks, Ky Carlin of USA Today reports."
- **Minutes:** 24.3 min over his last 3 games against 19.3 for the season (+5.0)
- News (04 Dec): Barlow is in the starting lineup for Friday's game against the Hawks, Ky Carlin of USA Today reports.
- News (03 Dec): Barlow (back) is off the injury report for Friday's game against the Hawks, Adam Aaronson of PhillyVoice.com reports.
- **Research (verdict: ESPN confirmed; no override; the start probably ends when Brown returns):** PHI hasn't played since Fri 4 @ATL (started, 8 pts, 25 min, [ESPN box](https://www.espn.com/nba/boxscore/_/gameId/401909450)). For Jaylen Brown and Dean Wade (hamstrings), no timetable reported, *ESPN est.* 10 Dec. Nurse wants one live, competitive session first ([PhillyVoice, 4 Dec](https://www.phillyvoice.com/sixers-news-analysis-76ers-injury-update-status-jaylen-brown-stats-dean-wade-nick-nurse-roster-depth-chart-atl/)). RotoWire calls a 30-minute role "far from a given" once Brown is back ([Fox/RotoWire, 2 Dec](https://www.foxsports.com/nba/dominick-barlow-player)). Off the bench on 23 and 25 Nov he played 16 min for 22 and 25 FP. **For the Sat 12 add:** PHI plays Thu 10 vs DET (tips Fri 11 11:00 AM Melbourne), before Sat's deadline (Sun 13 9:00 AM Melbourne). Wait for Brown's status and Barlow's minutes. His L7 36.5 (2) is a small sample, and L15 and L30 equal the season average (6 games).

### Kelly Oubre Jr. (IND, SG/SF, free agent)

- Rate **32.1** · role rate 27.9 · season 25.6 (20) · L7 36.5 (2) · L15 32.5 (6) · L30 29.8 (13) · projected 23.2
- ESPN: active
- **Role:** came off the bench in his last 2 games after starting 14 of 18; 27.5 min in those 2, against 25.2 for the season
- **Minutes:** 30.7 min over his last 3 games against 25.2 for the season (+5.4)
- News (02 Dec): Oubre totaled 17 points (6-10 FG, 3-7 3Pt, 2-2 FT), four rebounds, two assists, one block and one steal over 31 minutes during Tuesday's 124-107 win over the Cavaliers.
- News (01 Dec): Oubre is not starting Tuesday's game against Cleveland, per Tony East of Forbes.com.
- **Research (verdict: ESPN confirmed; no override, since no coach has given a minutes figure):** Haliburton is off the Mon 7 report ([FantasyPros, 6 Dec](https://www.fantasypros.com/nba/news/624777/tyrese-haliburton-hamstring-off-injury-report-monday.php)). Even when Haliburton rested on 2 Dec, Braden Smith started and Oubre came off the bench for 24 min ([ESPN box, 2 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910085)). Thin wing depth protects his minutes. Quenton Jackson (Jones fracture) is out 10–12 weeks, *ESPN est.* 26 Feb. Ben Sheppard (knee) has no timetable reported, *ESPN est.* 02 Jan ([Yahoo/Roundtable, 4 Dec](https://sports.yahoo.com/nba/articles/pacers-lose-key-role-player-192623921.html)). **Through Sun 13:** a bench role at 24–31 min, so the role rate (27.9) is the better guide than the rate (32.1). His L7 36.5 (2) is a small sample and 10.9 over his season average. Reason: 31 and 24 min with Haliburton limited, and 6-of-10 shooting on 1 Dec.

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
- **Research (verdict: the starting role is over; `role 16` row added through 13 Dec):** **Gobert played Sun 6 vs LAC.** He started with 32 min and assisted Kuminga's game-winner ([ESPN box, 6 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937100); [ClutchPoints, 6 Dec](https://clutchpoints.com/nba/minnesota-timberwolves/timberwolves-news-chris-finch-speaks-rudy-goberts-impact-win-clippers); [Star Tribune, 6 Dec](https://www.startribune.com/minnesota-timberwolves-clippers-score-today-lamelo-ball-injury-rudy-gobert-ayo-dosunmu-stats/601931331)). Beringer was back on the bench: 16 min, 27 FP. **The note "when Gobert is out" is not triggered.** MIN plays Thu 10 @SAC and Sat 12 @PHX. Neither is a back-to-back, the situation in which Gobert sat on 2 Dec. In his 21 games with Gobert playing he averaged 20.3 FP in 16.2 min. His L7 38.0 (4) is 15.2 over his season average because it includes the 64-FP start. The row cuts his plan value from the rate (29.1) to a role rate near 20.

### Alex Caruso (OKC, PG/SG, free agent)

- Rate **28.2** · role rate 35.2 · season 25.5 (17) · L7 30.0 (3) · L15 32.8 (5) · L30 24.5 (12) · projected 24.0
- ESPN: active
- **Role:** started 1 of his last 2 games after 1 of 15 before; 29.5 min in his starts, against 21.4 for the season
- **Role:** news on 06 Dec: "Caruso is listed in the starting lineup for Sunday's game against the Lakers, Clemente Almanza of USA Today reports."
- **Minutes:** 27.3 min over his last 3 games against 21.4 for the season (+6.0)
- News (06 Dec): Caruso is listed in the starting lineup for Sunday's game against the Lakers, Clemente Almanza of USA Today reports.
- News (03 Dec): Caruso notched 19 points (7-9 FG, 2-4 3Pt, 3-4 FT), four rebounds and four assists across 27 minutes during Wednesday's 119-111 loss to the Nets.
- **Research (verdict: nothing new found; no override):** he started Sun 6 vs LAL, his second start of the season, as OKC benched Stirtz and Kenrich Williams ([NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/okc-starts-sga-mccain-mitchell-caruso-ihart)). The preview had him guarding Dončić ([On SI, 6 Dec](https://www.si.com/nba/thunder/onsi/okc-thunder-reveal-starting-lineup-vs-los-angeles-lakers-01m96s115ezx)), so it looks like a matchup choice. He had 30 min, 9 pts and 17 FP, his worst game in five, and a late fumble in the 117-113 loss ([ESPN box](https://www.espn.com/nba/boxscore/_/gameId/401937101)). Daigneault hasn't said whether the lineup continues. He plays 24–30 min starting or not. OKC: Thu 10 @PHX, Sun 13 vs TOR.

### Mikal Bridges (NY, SG/SF, free agent)

- Rate **31.4** · role rate 28.8 · season 23.7 (23) · L7 36.8 (4) · L15 30.6 (8) · L30 27.9 (15) · projected 32.8
- ESPN: active
- **Minutes:** 34.3 min over his last 3 games against 28.3 for the season (+6.0)
- News (03 Dec): Bridges posted 16 points (6-22 FG, 4-16 3Pt), three rebounds, two assists, two blocks and two steals across 35 minutes during Wednesday's 114-103 loss to the Bucks.
- News (02 Dec): Bridges amassed 22 points (10-14 FG, 2-5 3Pt), four rebounds and seven assists in 37 minutes during Tuesday's 123-117 loss to the Bulls.
- **Research (verdict: ESPN confirmed; no override):** a starter all season. Towns returned Sun 6 (33 min). OG Anunoby (right hamstring tightness) was a late scratch; he is day-to-day, no timetable reported, *ESPN est.* 10 Dec ([NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/og-anunoby-hamstring-downgraded-to-out-sunday)). Shamet took the spare minutes (34), and Bridges played 31, down from 37 and 35, with 9 assists ([ESPN box](https://www.espn.com/nba/boxscore/_/gameId/401937099); [NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/mikal-bridges-records-team-high-nine-assists)). His L7 36.8 (4) is 13.1 over his season average. Reason: minutes (33.0 against 28.3) with Towns and Anunoby out. The extra minutes fade once Anunoby is back, so the role rate (28.8) is the careful figure. NY: Thu 10 @CHA, Sat 12 @MIA.

### Bones Hyland (MIN, PG, free agent)

- Rate **31.1** · role rate 35.9 · season 24.0 (24) · L7 38.8 (4) · L15 32.0 (8) · L30 26.3 (15) · projected 17.1
- ESPN: active
- **Minutes:** 25.0 min over his last 3 games against 16.7 for the season (+8.3)
- News (02 Dec): Hyland contributed 16 points (5-13 FG, 3-6 3Pt, 3-6 FT), five rebounds, eight assists and two steals across 22 minutes during Tuesday's 113-104 victory over the Trail Blazers.
- News (30 Nov): Hyland supplied 15 points (5-12 FG, 3-8 3Pt, 2-2 FT), four rebounds and four assists across 24 minutes off the bench during Sunday's 116-98 win over the Kings.
- **Research (verdict: ESPN confirmed; no override; the role lasts only until Ball returns):** **LaMelo Ball did not return Sun 6** (5th straight game missed; no timetable reported, *ESPN est.* 10 Dec; next chance Thu 10 @SAC) ([RotoWire, 5 Dec](https://www.rotowire.com/basketball/headlines/lamelo-ball-injury-ruled-out-for-sunday-542458)). Hyland had 28 min, 17 pts and 38 FP off the bench Sun 6 ([NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/bones-hyland-records-17-5-4-1-1-line-vs-clippers)). McDaniels (illness) also sat; he is day-to-day, no timetable reported, *ESPN est.* 10 Dec. Edwards is reported out "into January", *ESPN est.* 21 Dec ([Heavy, 24 Nov](https://heavy.com/sports/nba/minnesota-timberwolves/anthony-edwards-concerning-return-timeline-update/)). DiVincenzo targets January, *ESPN est.* 03 Jan ([Basketnews, 24 Nov](https://basketnews.com/news-260150-donte-divincenzo-return-timeline-revealed-in-massive-timberwolves-update.html)). His L7 38.8 (4) is 14.8 over his season average. Reason: minutes (24.8 against 16.7) with Ball out.

### Julian Reese (NO, PF, free agent)

- Rate **9.4** · season 4.3 (6) · L7 — · L15 — · L30 4.6 (5)
- ESPN: day-to-day, ESPN est. 06 Dec (Right Knee, updated 2026-11-25)
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the second night of the 13–14 Nov back-to-back, playing the games either side
- News (16 Nov): The Pelicans transferred Reese from the G League's Laketown Squadron, and he will be available for New Orleans' game against the Warriors on Monday.
- News (24 Sep): Reese agreed to a two-way contract with the Pelicans on Thursday, Keith Smith of Spotrac.com reports.
- **Research (verdict: ESPN corrected; `sit 2026-12-07` row added):** the official report lists him **Out, "G League – Two-Way"** for Mon 7 vs GS, not injured ([NBA injury report, 6 Dec 11 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf)). ESPN's day-to-day right-knee label (25 Nov, *ESPN est.* 06 Dec) is stale; no timetable reported for the knee. **The rest flag is a false positive.** His 14 Nov listing was the same two-way reason. **Correction to the 5 Dec injury watch:** its "available Mon 7" came from a HoopsNightly page repeating ESPN's 16 Nov note ([HoopsNightly](https://hoopsnightly.com/injuries/2708-julian-reese-day-to-day)). He has not played for NO since 16 Nov. Not a stream candidate (rate 9.4).

### Bennedict Mathurin (NO, SG/SF, free agent)

- Rate **2.8** · season 8.0 (13) · L7 -1.0 (1) · L15 -1.0 (1) · L30 2.4 (5) · projected 25.1
- ESPN: day-to-day, ESPN est. 07 Dec (Foot, updated 2026-12-06)
- **Rest:** back-to-back Sun 13–Mon 14 Dec; news on 02 Dec: "Given that Wednesday is neither the front nor back end of a back-to-back for the Pelicans, it's unclear if Mathurin's absence with plantar fasciitis is for maintenance purposes or due to a re-aggravation of the issue."
- News (06 Dec): Mathurin (foot) is questionable to play in Monday's game against the Warriors.
- News (02 Dec): Mathurin (foot) is out for Wednesday's game against the Lakers.
- **Research (verdict: ESPN confirmed; no row):** **questionable** Mon 7 vs GS with left plantar fasciitis; no timetable reported, *ESPN est.* 07 Dec ([NBA injury report, 6 Dec 11 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf); [NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/bennedict-mathurin-foot-questionable-vs-gsw)). His absences follow the foot, not the schedule. He played both nights of all three earlier back-to-backs ([ESPN game log](https://www.espn.com/nba/player/gamelog/_/id/4683634/bennedict-mathurin)). He is out of the rotation, and Jalen Green's debut pushes him further down. His L7 −1.0 (1) is a small sample: one 6-minute game, so noise, and the cause is minutes.

### CJ McCollum (ATL, PG/SG, free agent)

- Rate **33.8** · season 28.9 (14) → 30.8 (13) · L7 — · L15 — · L30 30.0 (5) → 36.2 (4) · projected 32.4
- ESPN: out, ESPN est. 19 Dec (Left Calf Strain, updated 2026-11-17)
- **Gap:** listed out, and no news in 5 days (ESPN est. 19 Dec)
- News (17 Nov): McCollum (calf) will miss at least four weeks, per Brad Rowland of the Locked On Podcast Network.
- News (16 Nov): McCollum closed Sunday's 113-106 victory over the Bucks with 20 points (5-10 FG, 1-3 3Pt, 9-9 FT), four rebounds, two assists and four steals across 30 minutes.
- **Research (verdict: nothing new found; `return 2026-12-16` row kept; *ESPN est.* 19 Dec):** the Hawks set a four-week re-evaluation on 17 Nov ([NBC Sports, 17 Nov](https://www.nbcsports.com/nba/news/rough-hawks-injury-news-cj-mccollum-out-4-weeks-calf-strain-asa-newell-likely-out-for-season-toe)). He hoped to resume "jumping and shooting Monday, Dec. 7", with no return date set ([Roundtable, 5 Dec](https://roundtable.io/sports/nba/hawks/news/hawks-cj-mccollum-hopes-to-resume-jumping-and-shooting-monday)). He is only now starting to jump, so the 16 Dec floor is optimistic. Under the row, his first eligible game is Thu 17 @DEN.

### Jaren Jackson Jr. (UTAH, PF/C, free agent)

- Rate **33.5** · season 27.0 (4) → 32.3 (3) · L7 — · L15 — · L30 — · projected 38.1
- ESPN: out, ESPN est. 14 Dec (Right Knee, updated 2026-10-27)
- **Gap:** listed out, and no news in 5 days (ESPN est. 14 Dec)
- News (27 Oct): Jackson has been diagnosed with a torn MCL in his right knee and will be sidelined for 6-to-8 weeks, per Shams Charania of ESPN.
- News (26 Oct): Jackson has been ruled out for the rest of Monday's game against the Grizzlies due to a right knee injury.
- **Research (verdict: re-evaluation timing confirmed, nothing on clearance; `return 2026-12-09` floor kept and re-sourced; *ESPN est.* 14 Dec):** KSL's Chandler Holt says Jackson and Markkanen will be **re-evaluated this week**, Jackson first and both by Sun 13. Both "have done some on-court work pregame" ([KSL, 6 Dec](https://sports.ksl.com/nba/utah-jazz/utah-jazz-bucks-young-win/579444)). No practice, contact or clearance has been reported, and he was out Sun 6 vs MIL ([NBA injury report, 6 Dec 11 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf)). **For our Sat 12 add, he is a contingency, not the base case.** UTA's report for Sat 12 vs DEN is due Fri 11 5 PM MT (Sat 12 11:00 AM Melbourne). That lands before Sat's add deadline (Sun 13 9:00 AM Melbourne), so the decision waits for it.

## Opponents: this week and next

### RJ Barrett (TOR, SG/SF, Dr White Slong)

- Rate **35.3** · season 36.4 (14) · L7 — · L15 — · L30 35.3 (6) · projected 32.6
- ESPN: out, ESPN est. 07 Dec (Right Hamstring Strain, updated 2026-12-06)
- **Injury:** ESPN est. 07 Dec (Out, Right Hamstring Strain, updated 06 Dec), but the news said on 05 Dec: "The veteran swingman still has to go through live action in practice and can be considered week-to-week until the Raptors provide another update on his progress."
- News (06 Dec): Barrett (hamstring) is listed as questionable for Monday's game against the Hornets, Blake Murphy of Sportsnet.ca reports.
- News (05 Dec): Head coach Darko Rajakovic said Saturday that Barrett (hamstring) is progressing well in his recovery but still has a few more steps to complete before being cleared to play, Michael Grange of Sportsnet.ca reports.
- **Research (verdict: ESPN confirmed, *ESPN est.* 07 Dec; `return 2026-12-07` row kept as a floor):** he is **questionable** Mon 7 vs CHA. The official reason changed from "Right Hamstring Strain" to "Return to Competition Reconditioning" ([NBA injury report, 6 Dec 11 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf); [Hoops Rumors, 6 Dec](https://www.hoopsrumors.com/2026/12/atlantic-notes-pritchard-robinson-barrett-anunoby.html)). On Sat 5 Rajakovic said he was "progressing well" with steps left, including live practice work ([TSN, 5 Dec](https://www.tsn.ca/nba/article/barrett-progressing-for-raptors-still-no-update-on-leonard/)). If he sits Mon 7, the next game is Thu 10 @MIL ([RotoWire, 6 Dec](https://www.rotowire.com/basketball/headlines/rj-barrett-injury-iffy-for-monday-542534)). No minutes limit reported. He is on Dr White Slong (last week's opponent), so he doesn't affect this week's plan.

### Dejounte Murray (PHX, PG/SG, Cream Abdul-Yammar)

- Rate **23.5** · role rate 24.0 · season 30.6 (9) · L7 — · L15 — · L30 14.5 (4) · projected 39.0
- ESPN: out, ESPN est. 10 Dec (Not Injury Related, updated 2026-12-06)
- **Minutes:** 24.7 min over his last 3 games against 31.4 for the season (−6.8)
- News (06 Dec): Murray (reconditioning) won't play in Sunday's game against the Rockets, Duane Rankin of The Arizona Republic reports.
- News (05 Dec): Murray is questionable for Sunday's game against the Rockets due to return to competition reconditioning.
- **Research (verdict: ESPN confirmed, *ESPN est.* 10 Dec; `return 2026-12-10` row kept, re-sourced):** he did not debut Sun 6 @HOU. He was ruled out for "Return to Competition Reconditioning" ([Arizona Sports, 6 Dec](https://arizonasports.com/nba/phoenix-suns/dejounte-murray-out-rockets); [SI, 6 Dec](https://www.si.com/nba/suns/onsi/dejounte-murray-playing-phoenix-suns-make-final-call-before-houston-rockets-battle)). Sat 5 was his first practice with the Suns. Gambadoro names **Thu 10 vs OKC** as the target, then Sat 12 vs MIN. **The minutes flag is stale:** it comes from his last Pelicans games (8–11 Nov). Gambadoro expects an even split with Gillespie at first ([BasketballNews, 3 Dec](https://www.basketballnews.com/news/basketballnews-nba-active-news-phoenix-suns-insider-gives-update-on-dejounte-murrays-debut-after-new-orleans-pelicans-trade-for-jalen-green/)). That's no basis for a role row. For Cream this week: Thu 10 and Sat 12 at a rate of 23.5.

### Immanuel Quickley (TOR, PG/SG, Cream Abdul-Yammar)

- Rate **42.7** · season 37.9 (18) · L7 44.0 (2) · L15 46.8 (4) · L30 40.2 (10) · projected 34.9
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; news on 05 Dec: "Quickley is set to return to action after sitting out Wednesday's loss to the Spurs in the second leg of a back-to-back set."
- News (05 Dec): Quickley (foot) is good to go for Monday's game against the Hornets, Vivek Jacob of the Raptors' official site reports.
- News (02 Dec): Quickley has been ruled out for Wednesday's game against San Antonio due to right plantar fasciitis injury management, Esfandiar Baraheni of The Athletic reports.
- **Research (verdict: nothing new found; no row):** he is not on TOR's Mon 7 report ([NBA injury report, 6 Dec 11 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf); [Heavy, 6 Dec](https://heavy.com/sports/nba/toronto-raptors/major-boost-key-players-hornets-game/)). He sat only the second night of the 1–2 Dec back-to-back, for "right plantar fasciitis injury management" ([CBS/RotoWire, 2 Dec](https://www.cbssports.com/fantasy/basketball/news/raptors-immanuel-quickley-sitting-out-wednesday/)). He played both nights of the three earlier back-to-backs ([ESPN game log](https://www.espn.com/nba/player/gamelog/_/id/4395724/immanuel-quickley)). **Sun 13 @OKC is the first night, so a rest is unlikely.** The risk is Mon 14 @CHA, which falls in next week. His L7 44.0 (2) is a small sample and 6.1 over his season average. Reason: a heavy playmaking load with Barrett out (14 and 9 assists).

### Derrick White (BOS, PG/SG, Dr White Slong)

- Rate **34.1** · season 30.8 (22) · L7 37.8 (4) · L15 31.7 (7) · L30 31.9 (14) · projected 37.0
- ESPN: active
- **Rest:** back-to-back Sun 13–Mon 14 Dec; sat the first night of the 21–22 Nov back-to-back, playing the games either side
- News (05 Dec): White registered 12 points (4-6 FG, 2-2 3Pt, 2-2 FT), six rebounds, eight assists, a steal and a block across 34 minutes during Saturday's 117-103 win over the Pistons.
- News (03 Dec): White posted 18 points (6-14 FG, 4-8 3Pt, 2-2 FT), two rebounds, four assists, one block and one steal over 28 minutes during Wednesday's 105-99 win over Charlotte.
- **Research (verdict: nothing new found; rest flag a false positive; no row):** he missed Sat 21 Nov @SAC with a **left AC joint contusion**, an injury. Tatum was the Celtic resting that night ([NBA injury report, 21 Nov](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-21_05_00PM.pdf); [ClutchPoints, 21 Nov](https://clutchpoints.com/nba/nba-stories/celtics-kings-injury-report-jayson-tatum-derrick-white)). He played both nights of BOS's five other back-to-backs ([ESPN game log](https://www.espn.com/nba/player/gamelog/_/id/3078576/derrick-white)). Sun 13 @BKN is a first night. His L7 37.8 (4) is 6.9 over his season average. Reason: a 52-FP game Sat 5 @DET (34 min, 8 ast, 0 TO) and better three-point shooting. On Dr White Slong, so not in this week's plan.

## Other rosters: injury flags only

### Luka Doncic (LAL, PG, Team Nic Kerr)

- Rate **60.4** · season 60.9 (21) → 63.0 (20) · L7 63.5 (4) · L15 58.0 (6) · L30 56.4 (13) · projected 60.6
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 06 Dec: "Doncic (undisclosed) exited Sunday's game against the Thunder, Law Murray of The Athletic reports."
- News (06 Dec): Doncic finished with 27 points (8-22 FG, 3-10 3Pt, 8-10 FT), 10 rebounds, eight assists and one steal across 37 minutes in Sunday's 117-113 win over the Thunder.
- News (06 Dec): Doncic (leg) returned to Sunday's game versus Oklahoma City, Benjamin Royer of The Orange County Register reports.
- **Research (verdict: ESPN confirmed, active; no override):** a bruise, not an injury listing. Redick said Doncic "got kneed in the back of his right leg" late in the third, which caused the swelling and the heavy calf wrap ([McMenamin on X, 6 Dec](https://x.com/mcten/status/2129767718849003746); [Heavy, 6 Dec](https://heavy.com/sports/nba/los-angeles-lakers/jj-redick-luka-doncic-injury-update/)). He returned in the fourth and finished with 27/10/8 in 37 min in a 117-113 win ([BasketNews, 7 Dec](https://basketnews.com/news-260824-jj-redick-shares-tough-luka-doncic-news-after-concerning-injury-vs-okc-thunder.html)). No imaging or listing has been announced. Heavy's "MRI" line is about April's hamstring. LAL is off until Thu 10 vs UTAH, so check Wednesday's report. Form: L7 63.5 (4) · L15 58.0 (6) · L30 56.4 (13), season 60.9 (21) → 63.0 (20).

### Stephen Curry (GS, PG, Lauri Birds)

- Rate **49.4** · season 44.4 (10) → 49.2 (9) · L7 — · L15 — · L30 34.7 (3) → 51.5 (2) · projected 43.0
- ESPN: out, ESPN est. 07 Dec (Right Abdomen, updated 2026-12-05)
- **Injury:** ESPN est. 07 Dec (Out, Right Abdomen, updated 05 Dec), but the news said on 05 Dec: "Curry has missed the last nine games with an oblique abdominal tear but is nearing a return to action."
- News (05 Dec): Head coach Steve Kerr said Saturday that Curry (abdomen) will be listed as questionable for Monday's game against the Pelicans, Luca Evans of the San Francisco Chronicle reports.
- News (30 Nov): Curry is expected to join the Warriors in full practices at the end of the week and could return as soon as next Monday against the Pelicans, Nick Friedell of The Athletic reports.
- **Research (verdict: ESPN's date confirmed, *ESPN est.* 07 Dec; no override):** he is **questionable** (right oblique tear) for Mon 7 @NO on the official report ([NBA injury report, 6 Dec 10 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_10_00PM.pdf)). ESPN's "Out" label lags. Shams reported that the Warriors expect him back Monday ([NBC Sports Bay Area, 5 Dec](https://www.nbcsportsbayarea.com/nba/golden-state-warriors/steph-curry-injury-return-monday-pelicans/1985787/)). He practised fully Fri and Sat with scrimmaging ([NBC Sports, 5 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-05/stephen-curry-oblique-to-be-questionable-monday)). Kerr said he'll be capped at about 30 min ([Yahoo, 7 Dec](https://sports.yahoo.com/nba/articles/warriors-announce-stephen-curry-injury-024401173.html)), close to his usual, so a role row would barely change his rate. Form: L30 34.7 (3) → 51.5 (2), a small sample (6-minute exit dropped).

### Jaylen Brown (PHI, SG/SF, Snow Time Lakers)

- Rate **40.7** · season 38.5 (16) → 40.7 (15) · L7 — · L15 22.5 (2) → 40.0 (1) · L30 35.8 (8) → 40.1 (7) · projected 38.6
- ESPN: out, ESPN est. 10 Dec (Left Hamstring, updated 2026-12-03)
- **Injury:** ESPN est. 10 Dec (Out, Left Hamstring, updated 03 Dec), but the news said on 03 Dec: "He's been participating in individual drills, though the Sixers have yet to provide a firm timeline for his return after he underwent an MRI on Friday to rule out a new injury or re-aggravation."
- News (03 Dec): Brown (hamstring) is outfor Friday's game against Atlanta.
- News (02 Dec): Brown (hamstring) has been ruled out for Wednesday's game against Denver.
- **Research (verdict: nothing new found; no timetable reported, *ESPN est.* 10 Dec):** he sat the 4 Dec game @ATL for hamstring management, his 5th straight absence ([FantasyPros, 4 Dec](https://www.fantasypros.com/nba/news/624507/jaylen-brown-hamstring-remains-out-friday.php)). Nurse said he is "getting there", with 3-4 days of on-court work, and hoped for a practice soon ([Aaronson on X, 4 Dec](https://x.com/SixersAdam/status/2128982407160426500)). No full practice has been reported since. The 27 Nov MRI showed no new damage ([ESPN, 27 Nov](https://www.espn.com/nba/story/_/id/50616033/mri-76ers-star-brown-hamstring-showed-no-new-injury)). ESPN's 10 Dec is just PHI's next game (Thu 10 vs DET). This is his third hamstring episode, so expect his minutes eased. No override.

### Evan Mobley (CLE, PF/C, Matt Wright's Foxies)

- Rate **36.6** · season 39.9 (12) · L7 — · L15 — · L30 31.8 (4) · projected 43.3
- ESPN: out, ESPN est. 10 Dec (Left Toe Sprain, updated 2026-11-30)
- **Injury:** ESPN est. 10 Dec (Out, Left Toe Sprain, updated 30 Nov), but the news said on 30 Nov: "Mobley (toe) has been cleared for full basketball activities and is expected to progress toward a return to play over the next 1-2 weeks."
- **Gap:** listed out, and no news in 5 days (ESPN est. 10 Dec)
- News (30 Nov): Mobley (toe) has been cleared for full basketball activities and is expected to progress toward a return to play over the next 1-2 weeks.
- News (16 Nov): Mobley will receive treatment and participate in rehab after the team confirmed a diagnosis of a left great toe sprain, and he'll be re-evaluated in the next 7-to-10 days.
- **Research (verdict: ESPN confirmed, *ESPN est.* 10 Dec; return row kept, source refreshed):** he was **out** Sun 6 vs ORL (left great toe sprain) ([NBA injury report, 6 Dec 10 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_10_00PM.pdf)). The latest team word is still the Cavs' 30 Nov release: "cleared for full basketball activities… expected to progress toward a return to play over the next 1-2 weeks" ([Cavaliers, 30 Nov](https://www.nba.com/cavaliers/news/releases-mobley-tomlin-status-update-261130)). So 7 Dec is a floor, not a clearance. CLE has no game until Thu 10 @MIA, so the row works out the same as 10 Dec. Source changed to the team release.

## Sources

- ESPN fantasy player news (`site.api.espn.com/apis/fantasy/v2/games/fba/news/players`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-12-07 04:22 UTC.

**Research (checked Sun 6 Dec 2026, US time):**

- [link](https://sports.yahoo.com/nba/articles/steve-kerr-addresses-warriors-look-221429191.html)
- [link](https://sports.yahoo.com/nba/articles/orlando-takes-road-win-streak-070347648.html)
- [link](https://www.rotowire.com/basketball/headlines/jock-landale-injury-listed-out-for-tuesday-541749)
- [link](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523)
- [link](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49)
- [link](https://www.yardbarker.com/nba/articles/hornets_announce_hamstring_injuries_for_kon_knueppel_dennis_schroder/s1_13132_44534366)
- [link](https://sports.yahoo.com/nba/articles/bucks-brutal-myles-turner-injury-170900146.html)
- [link](https://550thezone.iheart.com/content/2026-12-05-grizzlies-vs-trail-blazers-injury-report-dec-5/)
- [link](https://www.nbcsports.com/nba/news/rough-hawks-injury-news-cj-mccollum-out-4-weeks-calf-strain-asa-newell-likely-out-for-season-toe)
- [link](https://www.tsn.ca/nba/article/raptors-leonard-expected-to-be-cleared-for-live-contact-this-week/)
- [link](https://www.hoopsrumors.com/2026/12/raptors-notes-barrett-barnes-jackson-davis.html)
- [link](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-practicing-but-wont-play-monday/)
- [link](https://arizonasports.com/nba/phoenix-suns/dejounte-murray-suns-debut-hold)
- [link](https://heavy.com/sports/nba/chicago-bulls/caleb-wilson-injury-news-return-nears/)
- [link](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-records-2216-double-double/)
- [NBA injury report, 6 Dec 11 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf)
- [Toronto Sun via Yahoo, 5 Dec](https://ca.news.yahoo.com/raptors-pour-cold-water-imminent-220451763.html)
- [Heavy via Yahoo, 5 Dec](https://sports.yahoo.com/nba/articles/raptors-decline-confirm-kawhi-leonard-212314174.html)
- [BVM, 6 Dec](https://bvmsports.com/2026/12/06/raptors-notebook-leonard-barrett-injury-updates-graves-shines/)
- [ESPN box, 6 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937097)
- [NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/kelel-ware-posts-eight-points-nine-boards)
- [Hornets PR on X](https://x.com/HornetsPR/status/2129701663791288638)
- [Rookie Wire/Yahoo, 6 Dec](https://sports.yahoo.com/nba/articles/injuries-dennis-schroder-rj-barrett-231751895.html)
- [Heavy, 6 Dec](https://heavy.com/sports/nba/charlotte-hornets/coby-white-injury-update-raptors/)
- [FantasyPros, 6 Dec](https://www.fantasypros.com/nba/news/624774/coby-white-back-listed-questionable-monday.php)
- [NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/coby-white-back-questionable-monday-vs-toronto)
- [ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910075)
- [Heavy/Yahoo, 7 Dec](https://sports.yahoo.com/nba/articles/warriors-announce-stephen-curry-injury-024401173.html)
- [On SI/Yahoo, 5 Dec](https://sports.yahoo.com/nba/articles/warriors-starting-lineup-rotation-projection-223348919.html)
- [NBC, 5 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-05/scottie-barnes-elbow-knee-to-play-vs-charlotte)
- [Hoops Rumors, 5 Dec](https://www.hoopsrumors.com/2026/12/raptors-share-injury-updates-on-barnes-barrett-cmb-more.html)
- [CP24, 18 Nov](https://www.cp24.com/news/sports/2026/11/18/raptors-forward-barnes-out-against-wizards-barrett-questionable/)
- [NBC, 14 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-14/jalen-smith-finger-downgraded-to-out-vs-wolves)
- [RotoBaller](https://www.rotoballer.com/?p=2000513)
- [Athlon/Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/final-injury-report-pelicans-kings-230000523.html)
- [BasketballNews, 4 Dec](https://basketballnews.com/news/basketballnews-nba-active-news-warriors-news-trey-murphy-pursuit-gets-major-update-as-nba-insider-sets-expectations-for-trade-talks)
- [CBS/RotoWire citing WEEI, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/celtics-paul-george-resting-monday/)
- [Chicago Sun-Times, 5 Dec](https://chicago.suntimes.com/bulls/2026/12/05/bulls-matas-buzelis-dismisses-team-better-without-caleb-wilson)
- [Heavy via Yahoo, 2 Dec](https://sports.yahoo.com/nba/articles/chicago-bulls-reveal-caleb-wilson-230936244.html)
- [NBA injury report, 5 Dec](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-05_07_30PM.pdf)
- [Yahoo, 6 Dec](https://sports.yahoo.com/nba/articles/memphis-grizzlies-keep-finding-ways-110228405.html)
- [CP via infonews, 6 Dec](https://infonews.ca/news/8003184/nba-cup-semifinal-matchups-set-celtics-hawks-spurs-grizzlies/)
- [Grizzlies, 23 Nov](https://www.nba.com/grizzlies/news/mikecheck-as-continuity-lacks-grizzlies-adapt-to-endure-challenging-stretch)
- [RotoWire, 24 Nov](https://www.rotowire.com/basketball/headlines/scotty-pippen-injury-still-sidelined-540870)
- [ESPN box, 5 Dec](https://www.espn.com/nba/boxscore/_/gameId/401909452)
- [NBC, 5 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-05/isaiah-joe-drops-five-three-pointers-scores-21)
- [Heavy](https://heavy.com/sports/nba/detroit-pistons/pistons-cade-cunningham-injury-update-celtics/)
- [ESPN box](https://www.espn.com/nba/boxscore/_/gameId/401909450)
- [PhillyVoice, 4 Dec](https://www.phillyvoice.com/sixers-news-analysis-76ers-injury-update-status-jaylen-brown-stats-dean-wade-nick-nurse-roster-depth-chart-atl/)
- [Fox/RotoWire, 2 Dec](https://www.foxsports.com/nba/dominick-barlow-player)
- [FantasyPros, 6 Dec](https://www.fantasypros.com/nba/news/624777/tyrese-haliburton-hamstring-off-injury-report-monday.php)
- [ESPN box, 2 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910085)
- [Yahoo/Roundtable, 4 Dec](https://sports.yahoo.com/nba/articles/pacers-lose-key-role-player-192623921.html)
- [ESPN box, 6 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937100)
- [ClutchPoints, 6 Dec](https://clutchpoints.com/nba/minnesota-timberwolves/timberwolves-news-chris-finch-speaks-rudy-goberts-impact-win-clippers)
- [Star Tribune, 6 Dec](https://www.startribune.com/minnesota-timberwolves-clippers-score-today-lamelo-ball-injury-rudy-gobert-ayo-dosunmu-stats/601931331)
- [NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/okc-starts-sga-mccain-mitchell-caruso-ihart)
- [On SI, 6 Dec](https://www.si.com/nba/thunder/onsi/okc-thunder-reveal-starting-lineup-vs-los-angeles-lakers-01m96s115ezx)
- [ESPN box](https://www.espn.com/nba/boxscore/_/gameId/401937101)
- [NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/og-anunoby-hamstring-downgraded-to-out-sunday)
- [ESPN box](https://www.espn.com/nba/boxscore/_/gameId/401937099)
- [NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/mikal-bridges-records-team-high-nine-assists)
- [RotoWire, 5 Dec](https://www.rotowire.com/basketball/headlines/lamelo-ball-injury-ruled-out-for-sunday-542458)
- [NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/bones-hyland-records-17-5-4-1-1-line-vs-clippers)
- [Heavy, 24 Nov](https://heavy.com/sports/nba/minnesota-timberwolves/anthony-edwards-concerning-return-timeline-update/)
- [Basketnews, 24 Nov](https://basketnews.com/news-260150-donte-divincenzo-return-timeline-revealed-in-massive-timberwolves-update.html)
- [HoopsNightly](https://hoopsnightly.com/injuries/2708-julian-reese-day-to-day)
- [NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/bennedict-mathurin-foot-questionable-vs-gsw)
- [ESPN game log](https://www.espn.com/nba/player/gamelog/_/id/4683634/bennedict-mathurin)
- [Roundtable, 5 Dec](https://roundtable.io/sports/nba/hawks/news/hawks-cj-mccollum-hopes-to-resume-jumping-and-shooting-monday)
- [KSL, 6 Dec](https://sports.ksl.com/nba/utah-jazz/utah-jazz-bucks-young-win/579444)
- [Hoops Rumors, 6 Dec](https://www.hoopsrumors.com/2026/12/atlantic-notes-pritchard-robinson-barrett-anunoby.html)
- [TSN, 5 Dec](https://www.tsn.ca/nba/article/barrett-progressing-for-raptors-still-no-update-on-leonard/)
- [RotoWire, 6 Dec](https://www.rotowire.com/basketball/headlines/rj-barrett-injury-iffy-for-monday-542534)
- [Arizona Sports, 6 Dec](https://arizonasports.com/nba/phoenix-suns/dejounte-murray-out-rockets)
- [SI, 6 Dec](https://www.si.com/nba/suns/onsi/dejounte-murray-playing-phoenix-suns-make-final-call-before-houston-rockets-battle)
- [BasketballNews, 3 Dec](https://www.basketballnews.com/news/basketballnews-nba-active-news-phoenix-suns-insider-gives-update-on-dejounte-murrays-debut-after-new-orleans-pelicans-trade-for-jalen-green/)
- [Heavy, 6 Dec](https://heavy.com/sports/nba/toronto-raptors/major-boost-key-players-hornets-game/)
- [CBS/RotoWire, 2 Dec](https://www.cbssports.com/fantasy/basketball/news/raptors-immanuel-quickley-sitting-out-wednesday/)
- [ESPN game log](https://www.espn.com/nba/player/gamelog/_/id/4395724/immanuel-quickley)
- [NBA injury report, 21 Nov](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-21_05_00PM.pdf)
- [ClutchPoints, 21 Nov](https://clutchpoints.com/nba/nba-stories/celtics-kings-injury-report-jayson-tatum-derrick-white)
- [ESPN game log](https://www.espn.com/nba/player/gamelog/_/id/3078576/derrick-white)
- [McMenamin on X, 6 Dec](https://x.com/mcten/status/2129767718849003746)
- [Heavy, 6 Dec](https://heavy.com/sports/nba/los-angeles-lakers/jj-redick-luka-doncic-injury-update/)
- [BasketNews, 7 Dec](https://basketnews.com/news-260824-jj-redick-shares-tough-luka-doncic-news-after-concerning-injury-vs-okc-thunder.html)
- [NBA injury report, 6 Dec 10 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_10_00PM.pdf)
- [NBC Sports Bay Area, 5 Dec](https://www.nbcsportsbayarea.com/nba/golden-state-warriors/steph-curry-injury-return-monday-pelicans/1985787/)
- [NBC Sports, 5 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-05/stephen-curry-oblique-to-be-questionable-monday)
- [FantasyPros, 4 Dec](https://www.fantasypros.com/nba/news/624507/jaylen-brown-hamstring-remains-out-friday.php)
- [Aaronson on X, 4 Dec](https://x.com/SixersAdam/status/2128982407160426500)
- [ESPN, 27 Nov](https://www.espn.com/nba/story/_/id/50616033/mri-76ers-star-brown-hamstring-showed-no-new-injury)
- [Cavaliers, 30 Nov](https://www.nba.com/cavaliers/news/releases-mobley-tomlin-status-update-261130)
