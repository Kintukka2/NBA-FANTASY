# News watch: 01 Dec 2026

- Generated 2026-12-01 07:13 UTC by `council/news_watch.py`. This is **data, not a verdict**: each flag is a question for the research step.
- **Scope:** 14 on our roster, 54 free agents and waiver players (the top 40 by rate, and injured ones worth 25+ FP/g last season or on projection), and 98 on other teams' rosters (injury flags only, except this week's and next week's opponents: Dr White Slong, Cream Abdul-Yammar). News is ESPN's fantasy feed (RotoWire's notes); role, minutes and rest read the last 4 days.
- **Flags:** 32 players. *injury*: ESPN's label or date disagrees with the news; *role*: into or out of the starting lineup; *minutes*: last 3 games 5+ min off the season, or a minutes limit; *rest*: a back-to-back in the next 7 days with a rest signal; *gap*: out with no date, or no news in 5 days.
- **Rate** is the weighted, outlier-adjusted rate (`council/gamelog.py`). **Role rate** is FP per minute this season (outliers out) times his minutes in the new role. The plans use it only once the research confirms the role and records it in `council/news_overrides.csv`.

## What changed for us

Changes since last night's run (30 Nov, about 22:00 UTC). Today's official report: [NBA injury report, 1 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_00AM.pdf), plus the [2:15 AM ET update](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_15AM.pdf).

- **Roster move recorded (ESPN sync):** Neemias Queta dropped, Coby White added (1 Dec).
- **Override rows changed:** new rows for Kel'el Ware (role 29 through 15 Dec) and Jock Landale (back 7 Dec). Evan Mobley's return moves from 6 to 7 Dec: he is "at least a week from returning" ([Field Level Media via Yardbarker, 30 Nov](https://yardbarker.com/nba/articles/struggling_pacers_to_get_tyrese_haliburton_back_for_visit_to_skidding_cavs/s1_17045_44643788)), the Cavaliers say one to two weeks, and *ESPN est.* is 10 Dec. RJ Barrett's row keeps its date with a refreshed note. Hield's role row and Edey's sit row end after Tuesday.
- **Our players:**
  - **Kel'el Ware:** NBC/Rotoworld calls him Milwaukee's starting center "for the foreseeable future". Myles Turner (sprained right MCL) is re-evaluated in six weeks (*ESPN est.* 12 Jan). New row: role 29 min through 15 Dec, giving a role rate of 41.3 ‡ against a rate of 37.8. The 29 min comes from two box scores (small sample), not from a coach.
  - **Kawhi Leonard:** out Tue @HOU (left knee injury management). His latest timeline is still 24 Nov: individual workouts, no contact. No timetable reported; *ESPN est.* 7 Dec. His first realistic game is Mon 7 vs CHA.
  - **Coby White:** 31 min in each of his last two games, so the minutes limit looks over, but no Hornets source confirms it. Charlotte plays only Wed @BOS this week, then Mon 7 @TOR.
  - **Saddiq Bey:** back on the bench Monday but still played 29 min, with Trey Murphy III and Herbert Jones out. His L7 dip is shooting.
  - **Scottie Barnes** and **Jalen Smith** are not on Tuesday's report. Toronto's Wed @SA report is not filed yet, and nothing has been said about resting Barnes.
  - **Cade Cunningham** (no timetable reported; *ESPN est.* 2 Dec) and **Jalen Duren** (no timetable reported; *ESPN est.* 2 Dec) are not yet listed for Wed vs MEM.
- **Targets:**
  - **Rui Hachimura** is not on the Clippers' Tue @PHX report. Both of his absences this season were for quad soreness, so he has no pattern of resting on back-to-backs.
  - **Buddy Hield** starts Tue vs NY. Norman Powell (right hamstring; no timetable reported; *ESPN est.* 3 Dec) has not rejoined practice, so a Thu vs CLE return looks doubtful. The row stays Tue-only until Chicago's Wednesday report.
  - **Isaiah Joe:** started Mon with 31 min and 72 FP. He keeps 28–32 min while Cunningham sits.
  - **Ousmane Dieng:** 31 min Mon with Jaquez out. Jaquez could return Wed, which would cut that.
  - **Ryan Rollins** "appears locked into" the starting lineup (34 min Mon).
  - **Jock Landale:** new floor row, back 7 Dec (right great toe sprain, week-to-week; *ESPN est.* 4 Dec).
  - **Zach Edey** sits Tue (row); Wed @DET is likely but unconfirmed (*ESPN est.* 2 Dec).
  - **Dominick Barlow** is probable Tue but at risk Wed: he sat the second night of his only earlier back-to-back.
- **Dr White Slong (this week's opponent):**
  - **Joel Embiid** plays Tue. NBC Sports Philadelphia's Noah Levick thinks it "appears likely" he sits Wed vs DEN. Nothing is announced, so there is no row, but their projection counts that game.
  - **Josh Hart:** questionable Tue @CHI with left calf tightness (no timetable reported; *ESPN est.* 1 Dec).
  - **Paolo Banchero:** no timetable reported (*ESPN est.* 6 Dec). Wed @DAL looks doubtful; Sun @CLE fits.
  - **RJ Barrett:** out all week (row: back 4 Dec, and Toronto has no game 3–6 Dec; *ESPN est.* 13 Dec).
  - **Ja Morant** plays with Lillard out. **Jonathan Kuminga** keeps 32–40 min, with Edwards (no timetable reported; *ESPN est.* 21 Dec) and Ball (no timetable reported; *ESPN est.* 2 Dec) out.

## Overrides (`council/news_overrides.csv`)

| Player | Kind | Value | Until | Source | State |
|---|---|---|---|---|---|
| Aday Mara | role | 27 | 2026-12-05 | [link](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-records-2216-double-double/) | in force |
| Maxime Raynaud | return | 2026-12-02 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_45PM.pdf) | in force |
| Charles Bassey | role | 24 | 2026-12-08 | [link](https://sports.yahoo.com/nba/articles/steve-kerr-addresses-warriors-look-221429191.html) | in force |
| Evan Mobley | return | 2026-12-06 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_45PM.pdf) | in force |
| Kon Knueppel | return | 2026-12-07 | — | [link](https://www.yardbarker.com/nba/articles/hornets_announce_hamstring_injuries_for_kon_knueppel_dennis_schroder/s1_13132_44534366) | in force |
| Dejounte Murray | return | 2026-12-06 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_45PM.pdf) | in force |
| Buddy Hield | role | 30 | 2026-12-01 | [link](https://www.rotowire.com/basketball/headlines/norman-powell-injury-ruled-out-for-tuesday-541730) | in force |
| Zach Edey | sit | 2026-12-01 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf) | in force |
| Jaren Jackson Jr. | return | 2026-12-09 | — | [link](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523) | in force |
| Jerami Grant | return | 2026-12-08 | — | [link](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49) | in force |
| RJ Barrett | return | 2026-12-04 | — | [link](https://sports.yahoo.com/nba/article/raptors-rj-barrett-out-with-strained-right-hamstring-collin-murray-boyles-placed-in-concussion-protocol-213115733.html) | in force |

## Summary

| Player | NBA | League | Flags | Rate | Role rate | ESPN status |
|---|---|---|---|---:|---:|---|
| **Kawhi Leonard** | TOR | us | injury, gap | 43.3 † | — | out, ESPN est. 07 Dec |
| **Kel'el Ware** | MIL | us | role, minutes | 37.8 | 37.0 | active |
| **Jalen Smith** | CHI | us | role | 35.8 | — | active |
| **Saddiq Bey** | NO | us | role | 24.5 | — | active |
| **Coby White** | CHA | us | minutes | 34.8 | 33.2 | active |
| **Scottie Barnes** | TOR | us | rest | 58.6 | — | active |
| **Dejounte Murray** | NO | free agent | injury, minutes, gap | 26.7 | 24.0 | out, ESPN est. 07 Dec |
| **Jock Landale** | ATL | free agent | injury | 19.6 | — | out, ESPN est. 04 Dec |
| **Isaiah Joe** | DET | free agent | role, minutes | 37.4 | 39.3 | active |
| **Tre Jones** | CHI | free agent | role, minutes | 31.9 | 45.4 | active |
| **Buddy Hield** | CHI | free agent | role, minutes | 30.9 | 36.8 | active |
| **Dominick Barlow** | PHI | free agent | role, rest | 29.4 | 34.5 | day-to-day, ESPN est. 01 Dec |
| **Ousmane Dieng** | MIL | free agent | minutes | 36.9 | 20.7 | active |
| **Rui Hachimura** | LAC | free agent | minutes, rest | 31.6 | 32.3 | active |
| **Caleb Wilson** | CHI | free agent | minutes, gap | 31.1 | 26.1 | out, ESPN est. 13 Dec |
| **Ryan Rollins** | MIL | free agent | minutes | 30.1 | 35.1 | active |
| **Zach Edey** | MEM | free agent | minutes | 24.9 | 17.9 | out, ESPN est. 02 Dec |
| **Rudy Gobert** | MIN | free agent | rest | 30.4 | — | active |
| **T.J. McConnell** | IND | free agent | rest | 21.0 | — | day-to-day, ESPN est. 01 Dec |
| **Jaren Jackson Jr.** | UTAH | free agent | gap | 33.5 | — | out, ESPN est. 14 Dec |
| **Jerami Grant** | MEM | free agent | gap | 22.5 | — | out, ESPN est. 12 Dec |
| **Scotty Pippen Jr.** | MEM | free agent | gap | 18.5 | — | out, ESPN est. 12 Dec |
| **Kon Knueppel** | CHA | free agent | gap | 4.0 † | — | out, ESPN est. 12 Dec |
| **Paolo Banchero** | ORL | Dr White Slong | injury | 56.8 † | — | out, ESPN est. 06 Dec |
| **Ja Morant** | POR | Dr White Slong | role, minutes | 43.2 | — | active |
| **Austin Reaves** | LAL | Cream Abdul-Yammar | minutes | 32.3 | — | active |
| **LeBron James** | PHI | Cream Abdul-Yammar | rest | 47.9 | — | active |
| **Joel Embiid** | PHI | Dr White Slong | rest | 44.2 | — | active |
| **Jonathan Kuminga** | MIN | Dr White Slong | rest | 25.8 | — | active |
| **RJ Barrett** | TOR | Dr White Slong | gap | 34.3 | — | out, ESPN est. 13 Dec |
| **Stephen Curry** | GS | Lauri Birds | injury | 49.2 | — | out, ESPN est. 07 Dec |
| **OG Anunoby** | NY | Lauri Birds | injury | 37.8 | — | active |

† Small sample: the rate rests on 2 games or fewer this season (after any dropped outlier).

## Our roster

### Kawhi Leonard (TOR, SF/PF, us)

- Rate **43.3** (small sample) · season 40.0 (2) · L7 — · L15 — · L30 — · projected 45.8
- ESPN: out, ESPN est. 07 Dec (Left Knee Inflammation, updated 2026-11-24)
- **Injury:** ESPN est. 07 Dec (Out, Left Knee Inflammation, updated 24 Nov), but the news said on 24 Nov: "Leonard has begun individual on-court workouts following treatment to address swelling in his left knee, and he will be re-evaluated in one week, Marc J."
- **Gap:** listed out, and no news in 5 days (ESPN est. 07 Dec)
- News (24 Nov): Leonard has begun individual on-court workouts following treatment to address swelling in his left knee, and he will be re-evaluated in one week, Marc J. Spears of ESPN.com reports.
- News (20 Nov): Leonard (knee) could return in the next few weeks, per Shams Charania of ESPN.
- **Research:**
  - Injury and gap: the Raptors' update due about 1 Dec had not been published by 2 AM ET Tue 1 Dec. The latest is still 24 Nov: individual on-court workouts only, out "at least another week" ([CP24, 24 Nov](https://www.cp24.com/news/sports/2026/11/24/kawhi-leonard-out-at-least-another-week-as-he-recovers-from-knee-swelling/)), and not cleared for contact or team practice ([Lindy's Sports via Yahoo, 26 Nov](https://sports.yahoo.com/nba/articles/raptors-share-kawhi-leonard-amid-150300807.html)).
  - New: still Out for Tue 1 @HOU, "left knee injury management" ([NBA injury report, 1 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_00AM.pdf)). Toronto has not yet filed for Wed 2 @SA, and after that it has no game until Mon 7 vs CHA. Form: season 40.0 (2), small sample; no L7/L15/L30 games; rate 43.3, small sample.
  - **Expected return:** no timetable reported; the 1 Dec re-evaluation is pending. *ESPN est.* 7 Dec, which makes Mon 7 vs CHA his first possible game.
  - **Verdict:** ESPN confirmed. He is out Tue 1, and Wed 2 would need contact clearance he hasn't had. Otherwise unchanged since 30 Nov. No row: the "day after re-evaluation" rule would give 2 Dec, which no source supports.

### Kel'el Ware (MIL, C, us)

- Rate **37.8** · role rate 37.0 · season 28.8 (22) · L7 47.2 (5) · L15 38.2 (9) · L30 29.5 (17) · projected 33.8
- ESPN: active
- **Role:** started 1 of his last 2 games after 2 of 20 before; 26.0 min in his starts, against 20.2 for the season
- **Minutes:** 26.7 min over his last 3 games against 20.2 for the season (+6.4)
- News (30 Nov): Ware tallied 20 points (7-13 FG, 2-3 3Pt, 4-4 FT), 11 rebounds, five assists, two steal and two blocks over 29 minutes in Monday's 132-125 win over the Spurs.
- News (30 Nov): Ware is starting Monday's game against the Spurs.
- **Research:**
  - Role: he started Mon 30 vs SA (Rollins, Herro, Ament, Kuzma, Ware) and played 29 min for 20 pts, 10 reb, 5 ast. He "should be the Bucks' starting center for the foreseeable future" ([NBC Sports/Rotoworld, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/mil-starts-rollins-herro-ament-kuzma-ware)). Myles Turner (sprained right MCL) will be re-evaluated in six weeks ([ESPN, 30 Nov](https://www.espn.com/nba/story/_/id/50647144/bucks-myles-turner-6-weeks-sprained-mcl-right-knee); *ESPN est.* 12 Jan). ClutchPoints calls him the "unquestioned starting center for the foreseeable future" ([ClutchPoints, 30 Nov](https://clutchpoints.com/nba/milwaukee-bucks/bucks-news-kelel-ware-channels-inner-victor-wembanyama-in-spurs-stunner)).
  - Minutes: Turner's injury explains the rise. Ware played 31 min Sat 28 vs OKC after Turner left in the third quarter, then 29 in Monday's start. Jenkins has given no minutes figure. The 29 comes from the box score and rests on 2 games (small sample). L7 47.2 (5) is 18.4 over his season 28.8 (22), driven by the minutes. L15 38.2 (9), L30 29.5 (17), rate 37.8, current role rate 37.0.
  - **Verdict:** ESPN confirmed (active). The starting role is ongoing, likely until Turner returns in about six weeks. I propose a role row at 29 min, capped at 15 Dec. It rests on one start, so flag it as provisional.
  - Override proposed: role 29

### Jalen Smith (CHI, PF/C, us)

- Rate **35.8** · season 36.6 (16) → 38.3 (15) · L7 27.5 (2) · L15 42.4 (5) · L30 39.1 (10) → 42.3 (9) · projected 22.4
- ESPN: active
- **Role:** news on 28 Nov: "Smith is in the starting lineup for Saturday's game against the Pacers."
- News (28 Nov): Smith is in the starting lineup for Saturday's game against the Pacers.
- News (28 Nov): Smith is available for Saturday's game against the Pacers.
- **Research:**
  - Role: unchanged since 30 Nov. This is not a role change: he has started all 15 of his appearances, and Claxton started only Wed 25, when Smith was ill. He started Sat 28 vs IND ([CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/bulls-jalen-smith-getting-start-saturday/)). Chicago did not play Mon 30.
  - New: he is still off Chicago's report for Tue 1 vs NY, which lists Awaka, Giddey (probable), Leonard Miller (questionable), Powell, Sellers and Caleb Wilson ([NBA injury report, 1 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_00AM.pdf)). Form: season 36.6 (16) → 38.3 (15). L7 27.5 (2) is a small sample (noise) and 9.1 under the season. Both games came around his stomach illness: 31 FP on 23 Nov while unwell, then he missed 25 Nov, then 24 FP in his first game back on 28 Nov. L15 42.4 (5), L30 39.1 (10) → 42.3 (9), rate 35.8.
  - **Verdict:** ESPN confirmed: active starting center for Tue 1 and Thu 3.

### Saddiq Bey (NO, SF/PF, us)

- Rate **24.5** · season 27.5 (22) · L7 19.2 (4) · L15 24.2 (8) · L30 29.1 (17) · projected 25.9
- ESPN: active
- **Role:** news on 30 Nov: "Bey is not in the starting lineup for Monday's matchup with the Kings, James Ham of ESPN 1320 Sacramento reports."
- News (01 Dec): Bey racked up 12 points (3-12 FG, 2-7 3Pt, 4-4 FT) and three rebounds over 29 minutes during Monday's 113-105 victory over the Kings.
- News (30 Nov): Bey is not in the starting lineup for Monday's matchup with the Kings, James Ham of ESPN 1320 Sacramento reports.
- **Research:**
  - Role: back to the bench. With Zion Williamson back Mon 30 @SAC (34 pts), Trendon Watford started in Bey's place. Bey came off the bench for 29 min: 12 pts (3-12 FG), 3 reb ([CBS/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/pelicans-saddiq-bey-struggles-with-shot-monday/); [Yardbarker/AP, 1 Dec](https://www.yardbarker.com/nba/articles/zion_williamson_pelicans_finish_strong_to_fend_off_kings/s1_17045_44645031)). The Sun 29 start depended on Zion sitting.
  - Minutes stay high (25, 31, 29 in his last three) because Trey Murphy, Herbert Jones and Dejounte Murray are out ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). New Orleans has not yet filed for Wed 2 vs LAL. L7 19.2 (4) is 8.3 under his season 27.5 (22), mainly from shooting (1-11 Sun, 3-12 Mon) and partly from 25 bench minutes on 27 Nov. L15 24.2 (8), L30 29.1 (17), rate 24.5.
  - **Verdict:** ESPN confirmed (active). He is a bench wing playing about 29 min while Murphy and Jones are out. No row.

### Coby White (CHA, PG/SG, us)

- Rate **34.8** · role rate 33.2 · season 26.2 (12) · L7 43.2 (4) · L15 37.0 (7) · L30 26.2 (12) · projected 32.9
- ESPN: active
- **Minutes:** 29.0 min over his last 3 games against 23.1 for the season (+5.9)
- News (30 Nov): White totaled 32 points (11-20 FG, 7-12 3Pt, 3-4 FT), two rebounds and two assists in 31 minutes during Monday's 115-103 win over Washington.
- News (28 Nov): White posted 37 points (12-18 FG, 5-9 3Pt, 8-9 FT), three rebounds, four assists, three steals and one block across 31 minutes during Saturday's 118-116 loss to the Nets.
- **Research:**
  - Minutes: he played 31 min in each of his last two games (28 Nov vs BKN, 30 Nov vs WSH). On Mon he scored 32 pts with 7 threes ([NBC Sports/Rotoworld, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/coby-white-drops-game-high-32-points-vs-wizards)). Rotoworld's 23 Nov note says the Hornets "had him on a strict minutes restriction to start the year" (past tense, same page).
  - No Hornets source has said the limit is lifted or given a minutes figure. The DK writer's "no longer under any restrictions" ([DK Network, 30 Nov](https://dknetwork.draftkings.com/2026/11/30/fantasy-basketball-value-picks-top-draftkings-nba-dfs-bargain-plays-for-monday-11-30-26/)) is still the only claim of that, and it is the writer's own reading. Charlotte has not yet filed for Wed 2 @BOS. L7 43.2 (4) is 17.0 over his season 26.2 (12), driven by minutes rising from about 25 to 31 and the hot shooting (72 and 40 FP). L15 37.0 (7); L30 equals the season (early season). Rate 34.8, current role rate 33.2.
  - **Verdict:** ESPN confirmed (active). The restriction looks effectively over (31, 31 min), but no team source confirms it. No row.

### Scottie Barnes (TOR, SG/SF, us)

- Rate **58.6** · season 51.0 (14) → 54.0 (13) · L7 66.3 (3) · L15 57.8 (6) · L30 53.3 (9) · projected 43.7
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 17–18 Nov back-to-back, playing the games either side
- News (29 Nov): Barnes totaled 41 points (16-29 FG, 2-5 3Pt, 7-8 FT), 10 rebounds, four assists and a block in 37 minutes during Sunday's 118-105 win over the Nuggets.
- News (28 Nov): Barnes produced 34 points (11-20 FG, 2-4 3Pt, 10-10 FT), one rebound, five assists and three blocks in 36 minutes during Friday's 124-100 victory over the Nets.
- **Research:**
  - Rest: unchanged since 30 Nov. He is still off Toronto's report for Tue 1 @HOU, which lists only Barrett (out; *ESPN est.* 13 Dec), Allen Graves (questionable, left hip pointer) and Leonard (out, left knee injury management; *ESPN est.* 7 Dec) ([NBA injury report, 1 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_00AM.pdf)). Toronto's Wed 2 @SA entry is "not yet submitted" in that report, and no beat writer has said anything about Wed 2.
  - Pattern: his only back-to-back sit, 18 Nov, was groin injury management straight after a four-game groin absence ([CP24, 18 Nov](https://www.cp24.com/news/sports/2026/11/18/raptors-forward-barnes-out-against-wizards-barrett-questionable/)). He played both nights of 1–2 Nov, and he has logged 36–38 min in each of his last five games without a workload comment from Rajakovic ([Yardbarker, 29 Nov](https://yardbarker.com/nba/articles/raptors_hc_darko_rajakovic_drops_unicorn_praise_on_scottie_barnes_after_41_point_explosion/s1_13132_44638958)).
  - **Verdict:** ESPN confirmed. He plays Tue 1. Wed 2 is an unannounced risk, so there is no sit row. Check Toronto's Wed 2 report, due Tue afternoon ET.

## Free agents and waivers

### Dejounte Murray (NO, PG/SG, free agent)

- Rate **26.7** · role rate 24.0 · season 30.6 (9) · L7 — · L15 — · L30 20.8 (5) · projected 39.0
- ESPN: out, ESPN est. 07 Dec (Ankle, updated 2026-11-13)
- **Injury:** ESPN est. 07 Dec (Out, Ankle, updated 13 Nov), but the news said on 13 Nov: "Shams Charania of ESPN noted Friday that the star guard won't be available for New Orleans for the time being, so Murray can be considered out indefinitely while the team tries to find him another home."
- **Minutes:** 24.7 min over his last 3 games against 31.4 for the season (−6.8)
- **Gap:** listed out, and no news in 5 days (ESPN est. 07 Dec)
- News (13 Nov): Murray (ankle) is out for Friday's game against Memphis.
- News (13 Nov): Murray (ankle) requested a trade from the Pelicans on Friday, per Shams Charania of ESPN.
- **Research:**
  - Injury and gap: unchanged since 30 Nov. He was out (left ankle sprain) Mon 30 @SAC ([NBA injury report, 30 Nov 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf)). No trade has been reported through 1 Dec. The Pelicans "aren't going to be in a hurry," and he "almost certainly won't ever wear a Pelicans uniform again" (Rod Walker via [Bleacher Report, 22 Nov](https://bleacherreport.com/articles/25536410-dejounte-murray-hasnt-been-pelicans-arena-trade-request-latest-nba-rumors-suns-talks)). New Orleans's Wed 2 vs LAL entry is not yet submitted.
  - Minutes: the flag comes from his 8–11 Nov games. It doesn't matter while he sits.
  - **Expected return:** no timetable reported. He is out until traded. *ESPN est.* 7 Dec.
  - **Verdict:** nothing new found. The existing row (return 2026-12-06, a floor that has not passed) stays as it is.
  - Override proposed: return 2026-12-06

### Jock Landale (ATL, C, free agent)

- Rate **19.6** · season 16.8 (9) → 18.9 (8) · L7 — · L15 — · L30 12.0 (3) → 18.0 (2)
- ESPN: out, ESPN est. 04 Dec (Right Toe Sprain, updated 2026-11-30)
- **Injury:** ESPN est. 04 Dec (Out, Right Toe Sprain, updated 30 Nov), but the news said on 30 Nov: "The team has yet to provide a timeline for his return, so he can be considered week-to-week until further notice."
- News (30 Nov): Landale (toe) is out for Tuesday's game against Miami.
- News (28 Nov): Landale (toe) has been ruled out for Sunday's game against the Knicks.
- **Research:**
  - Injury: he is out Tue 1 @MIA with a right great toe sprain ([NBA injury report, 1 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_00AM.pdf)). That makes seven straight absences: five for a hip injury, then the toe from 29 Nov. Atlanta has given no timeline, and he "can be considered week-to-week until further notice" ([RotoWire, 30 Nov](https://www.rotowire.com/basketball/headlines/jock-landale-injury-listed-out-for-tuesday-541749)). His last game was 13 Nov.
  - **Expected return:** no timetable reported. Week-to-week puts the floor at 7 Dec. *ESPN est.* 4 Dec, which looks too early.
  - **Verdict:** ESPN corrected, to a floor of 7 Dec (week-to-week from the 30 Nov note). He is a low-value backup big (rate 19.6) either way.
  - Override proposed: return 2026-12-07

### Isaiah Joe (DET, SG, free agent)

- Rate **37.4** · role rate 39.3 · season 28.3 (10) → 31.2 (9) · L7 45.5 (4) · L15 35.7 (7) · L30 35.7 (7) · projected 20.1
- ESPN: active
- **Role:** started 1 of his last 2 games after 1 of 8 before; 30.5 min in his starts, against 22.2 for the season
- **Role:** news on 30 Nov: "Joe is listed in the starting lineup for Monday's game against the Nuggets."
- **Minutes:** 30.3 min over his last 3 games against 24.2 for the season (+6.1)
- News (30 Nov): Joe ended with 18 points (6-13 FG, 4-10 3Pt, 2-2 FT), eight rebounds, 10 assists, two blocks and three steals over 31 minutes during Monday's 112-99 win over the Nuggets.
- News (30 Nov): Joe is listed in the starting lineup for Monday's game against the Nuggets.
- **Research:**
  - Role: Cunningham (right knee tendinopathy; no timetable reported; *ESPN est.* 2 Dec), Duren (right hamstring strain; no timetable reported; *ESPN est.* 2 Dec), Huerter (left calf contusion; day-to-day; *ESPN est.* 2 Dec) and Reed (wrist; day-to-day; *ESPN est.* 2 Dec) all sat Mon 30 vs DEN ([Yahoo Sports, 1 Dec](https://sports.yahoo.com/nba/articles/john-collins-erupts-leads-detroit-024340165.html)). Joe started and put up 18 pts, 10 ast, 8 reb, 3 stl and 2 blk in 31 min (72 FP). Duncan Robinson returned in that game after seven absences (same link), and Joe still started.
  - Next game: Wed 2 vs MEM. Detroit's report is not yet submitted. Bickerstaff wants to "give Cunningham time to recover" ([NBC Sports, 27 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-27/pistons-want-to-give-cunningham-time-to-recover)). A Wed 2 return is only an outside doctor's guess, not a team estimate ([Hoops Wire](https://hoopswire.com/cade-cunningham-injury-update-expert-weighs-in-on-potential-return-timeline/)). Expect 28–32 min if Cunningham and Huerter sit again, and about 20–24 once Cunningham is back.
  - **Verdict:** ESPN confirmed (active). The start and the extra minutes run game to game and depend on Cunningham, so there is no row.

### Tre Jones (CHI, PG, free agent)

- Rate **31.9** · role rate 45.4 · season 25.5 (19) · L7 37.3 (3) · L15 32.4 (7) · L30 26.2 (13) · projected 25.8
- ESPN: active
- **Role:** started 1 of his last 2 games after 0 of 17 before; 36.0 min in his starts, against 20.3 for the season
- **Role:** news on 28 Nov: "Jones is in the starting lineup ahead of Saturday's game against the Pacers."
- **Minutes:** 27.7 min over his last 3 games against 20.3 for the season (+7.4)
- News (28 Nov): Jones is in the starting lineup ahead of Saturday's game against the Pacers.
- News (23 Nov): Jones finished with 16 points (4-12 G, 1-5 3Pt, 7-8 FT), four rebounds, nine assists, two steals and one block in 27 minutes during Monday's 122-108 victory over Cleveland.
- **Research:**
  - Role: Giddey (right ankle soreness) is still probable for Tue 1 vs NY in the latest report ([NBA injury report, 1 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_00AM.pdf); *ESPN est.* 1 Dec). He practised Monday, and Jones would "likely shift back to his usual bench role" ([RotoWire, 30 Nov](https://www.rotowire.com/basketball/headlines/josh-giddey-injury-practices-monday-541694)).
  - Minutes: the 36-min start on 28 Nov was a one-off. Expect about 20–25 min off the bench.
  - **Verdict:** ESPN confirmed (active). The start ends with Giddey's return Tue 1. No row. Unchanged since 30 Nov.

### Buddy Hield (CHI, SG/SF, free agent)

- Rate **30.9** · role rate 36.8 · season 23.1 (17) · L7 36.3 (3) · L15 33.0 (7) · L30 29.4 (11) · projected 16.9
- ESPN: active
- **Role:** started 2 of his last 2 games after 2 of 15 before; 31.5 min in his starts, against 19.8 for the season
- **Minutes:** 28.7 min over his last 3 games against 19.8 for the season (+8.9)
- News (29 Nov): Hield ended Saturday's 108-107 victory over the Pacers with 19 points (7-15 FG, 5-11 3Pt), six rebounds, eight assists, one block and one steal across 32 minutes.
- News (26 Nov): Hield posted nine points (3-7 FG, 3-6 3Pt), four rebounds, four assists and one steal over 27 minutes during Wednesday's 107-105 win over the Hornets.
- **Research:**
  - Role: unchanged since 30 Nov. Norman Powell (right hamstring strain) is **out** Tue 1 vs NY on the 2:00 AM ET report ([NBA injury report, 1 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_00AM.pdf)). Powell "has yet to rejoin the Bulls on the practice court" and has only been running and shooting on his own ([SI/Bulls On SI, 30 Nov](https://www.si.com/nba/bulls/onsi/bulls-injury-updates-josh-giddey-s-status-caleb-wilson-shooting-again-more-30); [Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/bulls-tiago-splitter-provides-injury-000304171.html)). Powell: no timetable reported, *ESPN est.* 3 Dec. Giddey is probable and practised in full. Hield started beside Giddey on 22, 23 and 25 Nov, so Giddey's return should not cost Hield the start.
  - Thu 3 vs CLE: because Powell has not practised, his return Thu looks doubtful, but nothing official yet. CHI's Thu report comes out Wed afternoon ET. Recheck it before extending the row.
  - Form: L7 36.3 (3), L15 33.0 (7), L30 29.4 (11), season 23.1 (17), rate 30.9, role rate 36.8. L7 is 13.2 over his season average because he is starting at 27–32 min.
  - **Verdict:** ESPN confirmed (active). He starts Tue 1 in Powell's place. The existing row (role 30 through 1 Dec) stands as written, so no new OVERRIDE line.

### Dominick Barlow (PHI, PF/C, free agent)

- Rate **29.4** · role rate 34.5 · season 29.2 (4) · L7 31.0 (3) · L15 29.2 (4) · L30 29.2 (4)
- ESPN: day-to-day, ESPN est. 01 Dec (Back, updated 2026-11-30)
- **Role:** started 1 of his last 2 games after 0 of 2 before; 18.0 min in his starts, against 15.2 for the season
- **Role:** news on 27 Nov: "Barlow is in the starting lineup for Friday's game against Indiana, Austin Krell of Vertical 76 reports."
- **Rest:** back-to-back Tue 01–Wed 02 Dec; news on 30 Nov: "Barlow is expected to return from a one-game absence due to lower-back injury management."
- News (30 Nov): Barlow (back) is listed as probable for Tuesday's game against Memphis.
- News (28 Nov): Barlow is out for Saturday's game against the Rockets due to lower-back injury management.
- **Research:**
  - Injury/rest: still **probable** Tue 1 vs MEM for low-back injury management ([NBA injury report, 1 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_00AM.pdf)). PHI's report for Wed 2 vs DEN is "NOT YET SUBMITTED", and the team has said nothing about the second night. On his only earlier back-to-back he sat the second night (Sat 28 at HOU) for injury management ([NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/dominick-barlow-back-out-saturday-vs-rockets)). Treat Wed 2 as a real risk, not a confirmed sit.
  - Role: Jaylen Brown (left hamstring injury management; no timetable reported, *ESPN est.* 2 Dec) and Dean Wade (left hamstring; no timetable reported, *ESPN est.* 2 Dec) are both out Tue. Nurse said after Monday's practice that Embiid and LeBron will play ([Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/76ers-receive-another-jaylen-brown-013852234.html)). That matches 27 Nov, when he started at PF with Embiid (18 min, 46 FP), but no source confirms a start for Tuesday. Expect 15–20 min.
  - Form: L7 31.0 (3), L15 29.2 (4), L30 29.2 (4), season 29.2 (4); L15/L30 equal the season (early return), rate 29.4.
  - **Expected return:** probable Tue 1 vs MEM; day-to-day, no timetable reported. *ESPN est.* 1 Dec.
  - **Verdict:** ESPN confirmed. Unchanged since 30 Nov. No sit row, because nothing has been announced for Wed 2, and no role row, because no start is confirmed.

### Ousmane Dieng (MIL, SF, free agent)

- Rate **36.9** · role rate 20.7 · season 14.8 (12) · L7 50.0 (2) · L15 50.0 (2) · L30 19.0 (8)
- ESPN: active
- **Minutes:** 21.3 min over his last 3 games against 15.2 for the season (+6.2)
- News (29 Nov): Dieng had 13 points (5-7 FG, 3-5 3Pt), nine rebounds, nine assists, two blocks and one steal in 28 minutes during Saturday's 119-111 victory over the Thunder.
- News (23 Nov): Dieng (finger) is available for Monday's game against the Raptors.
- **Research:**
  - Minutes: Mon 30 vs SA he played 31 min off the bench: 17 pts (6-10 FG, 3 3PM), 7 reb, 7 ast, 1 stl, 43 FP. NBC credits the extra minutes to Jaime Jaquez Jr. (right ankle) missing the last two games, and says he's worth a flier in deep leagues, "especially if Jaquez stays out" ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/ousmane-dieng-records-17-7-7-1-line-vs-spurs)). With Myles Turner out (right MCL sprain, re-evaluated in six weeks ([ESPN, 30 Nov](https://www.espn.com/nba/story/_/id/50647144/bucks-myles-turner-6-weeks-sprained-mcl-right-knee)); *ESPN est.* 12 Jan), Ware starts and Dieng is named the top backup big ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/myles-turner-knee-out-at-least-six-weeks)).
  - Will it last: partly. Turner's absence is long, but Jaquez (day-to-day, no timetable reported, *ESPN est.* 2 Dec) could return Wed 2 vs NY and take back wing minutes ([HoopsNightly preview, 1 Dec](https://hoopsnightly.com/games/2026-12-02-nyk-at-mil)). MIL is idle Tue. Dieng was a DNP-CD in the three full-roster games on 23–27 Nov.
  - Form: L7 50.0 (2) and L15 50.0 (2) are a **small sample**. L30 19.0 (8), season 14.8 (12), rate 36.9, role rate 20.7. L7 is 35 over his season average because of the 28- and 31-min games with Turner and Jaquez out.
  - **Verdict:** ESPN confirmed (active). His minutes depend on Jaquez's Wed status and no source gives a number, so no row.

### Rui Hachimura (LAC, SF/PF, free agent)

- Rate **31.6** · role rate 32.3 · season 27.2 (17) · L7 36.5 (4) · L15 31.0 (8) · L30 30.8 (13) · projected 24.0
- ESPN: active
- **Minutes:** 36.0 min over his last 3 games against 30.3 for the season (+5.7)
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 01–02 Nov back-to-back, playing the games either side
- News (30 Nov): Hachimura logged 19 points (8-15 FG, 3-6 3Pt), seven rebounds, two assists and two steals in 33 minutes during Sunday's 105-103 loss to the Warriors.
- News (28 Nov): Hachimura had 14 points (5-12 FG, 4-8 3Pt), seven rebounds, four assists and one block across 38 minutes during Friday's 105-104 loss to the Pelicans.
- **Research:**
  - Tue 1 @PHX: not on the Clippers' report, which lists only Beal (out), Jordan Miller (out) and Niederhauser (questionable) ([NBA injury report, 1 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_00AM.pdf); [FOX Sports ABQ, 1 Dec](https://foxsportsabq.iheart.com/content/2026-12-01-clippers-vs-suns-injury-report-dec-1/)). He is expected to start and play.
  - Rest on Tue 1–Wed 2 (vs MIN, 10:30 PM ET): LAC's Wed report is "NOT YET SUBMITTED" and no rest plan was found. His two absences this season (late Oct and 2 Nov) were for left quad soreness, not rest ([NBA injury report, 2 Nov 8:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-02_08_00PM.pdf)). He has no rest pattern. Bradley Beal is still out (right knee; no timetable reported, *ESPN est.* 6 Dec).
  - Form: L7 36.5 (4), L15 31.0 (8), L30 30.8 (13), season 27.2 (17), rate 31.6, role rate 32.3. L7 is 9.3 over his season average because of 33–38 min as a starter in close games and efficient shooting.
  - **Verdict:** nothing new found. He is healthy and starts Tue 1 @PHX. Check LAC's Wed report Tuesday afternoon ET. No row.

### Caleb Wilson (CHI, SF, free agent)

- Rate **31.1** · role rate 26.1 · season 34.9 (10) · L7 — · L15 — · L30 27.2 (4) · projected 34.9
- ESPN: out, ESPN est. 13 Dec (Right Hand, updated 2026-11-12)
- **Minutes:** 23.0 min over his last 3 games against 30.7 for the season (−7.7)
- **Gap:** listed out, and no news in 5 days (ESPN est. 13 Dec)
- News (12 Nov): Wilson is undergoing surgery for a fractured right hand and will miss at least four to six weeks, Shams Charania of ESPN reports.
- News (11 Nov): Wilson won't return to Wednesday's game against the Spurs due to a right hand injury. He'll finish with 15 points (5-7 FG, 2-2 3Pt, 3-3 FT), five rebounds and one steal in 15 minutes.
- **Research:**
  - Gap: still **out** Tue 1 vs NY (right metacarpal fracture) ([NBA injury report, 1 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_00AM.pdf)). New on Mon 30: he shot without a brace on his right hand, but Splitter says he has not progressed to contact. He is re-evaluated **3 Dec**, and Wilson himself hopes to return "in the next couple of weeks" ([Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/bulls-tiago-splitter-provides-injury-000304171.html)).
  - Minutes: the drop comes from his 15-min injury exit on 11 Nov. It does not matter while he is out.
  - **Expected return:** 4 to 6 weeks from his 12 Nov surgery, which is 10 to 24 Dec ([ESPN, 12 Nov](https://www.espn.com/nba/story/_/id/50464091/sources-bulls-wilson-surgery-hand-4-6-weeks)). The 3 Dec re-evaluation is a checkpoint, and with no contact work yet it does not support a 4 Dec return. He will not play this week. *ESPN est.* 13 Dec.
  - **Verdict:** ESPN confirmed. 13 Dec falls inside the reported range and fits his "couple of weeks" target. No row.

### Ryan Rollins (MIL, PG/SG, free agent)

- Rate **30.1** · role rate 35.1 · season 25.9 (20) · L7 31.8 (5) · L15 30.9 (7) · L30 26.7 (15) · projected 31.9
- ESPN: active
- **Minutes:** 34.0 min over his last 3 games against 25.1 for the season (+8.9)
- News (29 Nov): Rollins amassed 28 points (9-17 FG, 7-12 3Pt, 3-4 FT), four rebounds, six assists and one steal over 38 minutes during Saturday's 119-111 win over the Thunder.
- News (27 Nov): Rollins registered 12 points (5-13 FG, 2-7 3Pt), four rebounds, six assists and six steals in 30 minutes during Friday's 113-98 loss to the Pistons.
- **Research:**
  - Minutes (new): he started again on Mon 30 vs SA and played 34 min with Herro and Kuzma back: 21 pts, 8 reb, 8 ast, 5 threes, 49 FP ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910066)). NBC/RotoWire writes that he "appears locked into the starting lineup" ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/ryan-rollins-posts-21-8-8-1-line-five-triples)). Turner sprained his right MCL on 28 Nov and will be re-evaluated in six weeks ([Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/bucks-center-myles-turner-least-194112144.html)). Kel'el Ware starts at center, so Turner's absence mostly opens frontcourt minutes, not Rollins's.
  - Why it may not last: Jaquez (right ankle impingement) and Jakucionis (left ankle) were also out Mon ([NBA injury report, 30 Nov 7:45 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_07_45PM.pdf)). Jaquez's next chance is Wed 2 vs NY ([CBS, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/bucks-jaime-jaquez-ruled-out-monday/)). His starts on 23 and 25 Nov lasted only 22 and 19 min. His L7 of 31.8 (5) is 5.9 over his 25.9 season average because of the minutes. Role rate 35.1 (at 34 min) against a rate of 30.1.
  - **Verdict:** ESPN confirmed (active). He is starting, but no source puts his minutes at 34 once Jaquez returns, so no role row. MIL is idle Tue 1; next game Wed 2 vs NY.

### Zach Edey (MEM, C, free agent)

- Rate **24.9** · role rate 17.9 · season 24.2 (16) · L7 22.0 (3) · L15 26.5 (6) · L30 23.3 (12) · projected 33.2
- ESPN: out, ESPN est. 02 Dec (Left Ankle Soreness, updated 2026-11-30)
- **Minutes:** 14.7 min over his last 3 games against 19.8 for the season (−5.1)
- News (30 Nov): Edey (ankle) has been ruled out for Tuesday's game against the 76ers.
- News (29 Nov): Edey (ankle) has been ruled out for Sunday's game against the Lakers.
- **Research:**
  - Injury: Memphis still lists him out for Tue 1 @PHI, left ankle injury management ([NBA injury report, 1 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_15AM.pdf)). MEM has not filed for Wed 2 @DET. Memphis said on 29 Nov that he is "not expected to play both legs" of 1–2 Dec ([Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/grizzlies-reveal-zach-edey-isaiah-201410881.html)). Wed 2 is still his likely return but is not confirmed.
  - Minutes: unchanged since 30 Nov. The drop came from an injury exit (9 min, 25 Nov) and a foul-out (12 min, 27 Nov). His cap is about 25 min ([Hoops Rumors, 24 Nov](https://www.hoopsrumors.com/2026/11/grizzlies-notes-boozer-edey-lineups-jerome.html)).
  - **Expected return:** no timetable reported. First chance is Wed 2 @DET (unconfirmed). *ESPN est.* 2 Dec.
  - **Verdict:** ESPN confirmed. Out Tue 1 and est. 2 Dec both match. The existing sit row for 1 Dec stands.

### Rudy Gobert (MIN, C, free agent)

- Rate **30.4** · season 27.4 (20) · L7 32.0 (4) · L15 29.0 (8) · L30 29.0 (14) · projected 34.3
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 30–31 Oct back-to-back, playing the games either side
- News (30 Nov): Gobert closed with 15 points (6-9 FG, 3-8 FT), 11 rebounds, two assists and one block across 26 minutes during Sunday's 116-98 win over Sacramento.
- News (29 Nov): Gobert (foot) is available for Sunday's game against the Kings.
- **Research:**
  - Rest/foot (new): he is not on Minnesota's report for Tue 1 @POR, so the right foot soreness from 29 Nov is no longer listed ([NBA injury report, 1 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_15AM.pdf)). MIN has not filed for Wed 2 @LAC, and no rest has been announced for either night. His only absence this season (31 Oct) was back spasms, not rest. He played both nights of the 25–26 Oct and 16–17 Nov back-to-backs ([NBA injury report, 31 Oct 6:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-10-31_06_00PM.pdf)). The CBS "may be rested" note that searches turn up is from 8 Apr 2026, last season ([CBS, 8 Apr](https://www.cbssports.com/fantasy/basketball/news/timberwolves-rudy-gobert-may-be-rested/)). Edwards (knee) and Ball (ankle) are out, so his role is secure.
  - **Verdict:** ESPN confirmed (active). He has no rest pattern and no reported sit, so no row. Check MIN's Wed 2 report.

### T.J. McConnell (IND, PG, free agent)

- Rate **21.0** · season 20.0 (8) · L7 20.0 (1) · L15 22.5 (4) · L30 20.0 (8) · projected 24.4
- ESPN: day-to-day, ESPN est. 01 Dec (Left Hamstring, updated 2026-11-30)
- **Rest:** back-to-back Tue 01–Wed 02 Dec; news on 30 Nov: "McConnell is iffy to play due to left hamstring injury management, as he's missed a total of 12 games in 2026-27 because of the issue."
- News (30 Nov): McConnell (hamstring) is questionable for Tuesday's game against Cleveland.
- News (29 Nov): McConnell finished with eight points (3-7 FG, 2-2 FT), one rebound, two assists, one block and one steal across 12 minutes during Saturday's 108-107 loss to the Bulls.
- **Research:**
  - Rest/hamstring (new): he is still questionable for Tue 1 @CLE with left hamstring injury management, and Haliburton is probable to return ([NBA injury report, 1 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_15AM.pdf)). NBC/RotoWire calls the listing unsurprising given his hamstring history ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/t-j-mcconnell-hamstring-questionable-tuesday)). He sat the first night of the last back-to-back (27 Nov) and played the second (28 Nov, 12 min). IND has not filed for Wed 2 @ATL, and the team has not said which night he will sit.
  - Role: with Haliburton back, his backup minutes (11 to 19, and 12 last game) shrink further. His L7 of 20.0 rests on 1 game: small sample, noise.
  - **Expected return:** day-to-day, questionable Tue 1, with no timetable reported. Expect him to miss one night of 1–2 Dec. *ESPN est.* 1 Dec.
  - **Verdict:** ESPN confirmed. He is questionable Tue 1, but no sit has been announced, so no row.

### Jaren Jackson Jr. (UTAH, PF/C, free agent)

- Rate **33.5** · season 27.0 (4) → 32.3 (3) · L7 — · L15 — · L30 — · projected 38.1
- ESPN: out, ESPN est. 14 Dec (Right Knee, updated 2026-10-27)
- **Gap:** listed out, and no news in 5 days (ESPN est. 14 Dec)
- News (27 Oct): Jackson has been diagnosed with a torn MCL in his right knee and will be sidelined for 6-to-8 weeks, per Shams Charania of ESPN.
- News (26 Oct): Jackson has been ruled out for the rest of Monday's game against the Grizzlies due to a right knee injury.
- **Research:**
  - Gap: unchanged since 30 Nov. He is out for Tue 1 @GSW with the right MCL tear ([NBA injury report, 1 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_15AM.pdf)). On 27 Oct the Jazz said he would be re-evaluated in six weeks, about 8 Dec ([KSL Sports, 27 Oct](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523)). ESPN reported 6 to 8 weeks ([ESPN, 27 Oct](https://www.espn.com/nba/story/_/id/50300264/jazz-jaren-jackson-jr-knee-6-8-weeks-sources-say)).
  - **Expected return:** re-evaluation about 8 Dec, so a return between 9 and 22 Dec. He will not play this week. *ESPN est.* 14 Dec.
  - **Verdict:** ESPN corrected, unchanged since 30 Nov. The existing return row for 9 Dec (a floor, not a clearance) stands.

### Jerami Grant (MEM, PF, free agent)

- Rate **22.5** · season 20.3 (15) → 21.6 (14) · L7 — · L15 14.3 (3) → 20.5 (2) · L30 21.4 (10) → 23.6 (9) · projected 27.0
- ESPN: out, ESPN est. 12 Dec (Left Calf, updated 2026-11-23)
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (22 Nov): Grant was diagnosed with a grade 1 left calf strain and will be re-evaluated in two weeks.
- News (22 Nov): Grant (calf) has been ruled out for Monday's game against the Hornets.
- **Research:**
  - Gap: still out, with nothing new since 30 Nov. MEM lists him Out (left calf strain) for Tue 1 Dec @PHI ([NBA injury report, 1 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_00AM.pdf)). MEM has not yet filed for Wed 2 @DET. The team said "grade 1 left calf strain ... will be reevaluated in two weeks" ([Grizzlies medical update, 23 Nov](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49)), and that re-evaluation is due "next week" ([Heavy, 29 Nov](https://heavy.com/sports/nba/memphis-grizzlies/injury-report-vs-lakers-november-29/)).
  - **Expected return:** re-evaluation about 7 Dec, so 8 Dec at the earliest (a floor, not a clearance). He is out all this week. *ESPN est.* 12 Dec.
  - **Verdict:** ESPN corrected, unchanged since 30 Nov. The existing 8 Dec row stands.

### Scotty Pippen Jr. (MEM, PG/SG, free agent)

- Rate **18.5** · season 14.2 (5) · L7 — · L15 — · L30 — · projected 30.6
- ESPN: out, ESPN est. 12 Dec (Back Soreness, updated 2026-11-24)
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (24 Nov): Pippen (back) is out for Wednesday's game against the Clippers.
- News (16 Nov): Pippen (back) is progressing in his recovery but is still considered week-to-week.
- **Research:**
  - Gap: unchanged since 30 Nov. He is listed Out (lumbar disc herniation) for Tue 1 Dec @PHI ([NBA injury report, 1 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_00AM.pdf)) and is still "week-to-week" ([Heavy, 29 Nov](https://heavy.com/sports/nba/memphis-grizzlies/injury-report-vs-lakers-november-29/)). He has not played since 29 Oct, and no practice or rehab news was found.
  - **Expected return:** no timetable reported (week-to-week). *ESPN est.* 12 Dec. No source supports a date, so no row.
  - **Verdict:** ESPN confirmed. He is out all of this week, and no source gives a date.

### Kon Knueppel (CHA, SG/SF, free agent)

- Rate **4.0** (small sample) · season -2.0 (1) · L7 — · L15 — · L30 -2.0 (1) · projected 35.2
- ESPN: out, ESPN est. 12 Dec (Left Hamstring Strain, updated 2026-11-08)
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (08 Nov): Knueppel (hamstring) was diagnosed with a left hamstring strain Sunday and will be re-evaluated in four weeks.
- News (05 Nov): Knueppel (hamstring) is out for Friday's game against the Celtics.
- **Research:**
  - Gap: unchanged since 30 Nov. He was Out (left hamstring strain) for Mon 30 vs WAS ([NBA injury report, 30 Nov 11:45 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_11_45PM.pdf)). A Mon 30 preview says "there have been no recent updates on Kon Knueppel's potential return" ([Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/where-watch-hornets-vs-wizards-164352250.html)). The Hornets said he "will be reevaluated in four weeks" ([Yardbarker, 8 Nov](https://www.yardbarker.com/nba/articles/hornets_announce_hamstring_injuries_for_kon_knueppel_dennis_schroder/s1_13132_44534366)).
  - **Expected return:** re-evaluation about 6 Dec, so 7 Dec at the earliest (a floor, not a clearance). That rules out Wed 2 @BOS and the rest of this week. *ESPN est.* 12 Dec.
  - **Verdict:** ESPN corrected (unchanged). The existing 7 Dec row stands.

## Opponents: this week and next

### Paolo Banchero (ORL, SF/PF, Dr White Slong)

- Rate **56.8** (small sample) · season 47.0 (2) → 65.0 (1) · L7 — · L15 — · L30 — · projected 39.0
- ESPN: out, ESPN est. 06 Dec (Right Ankle Sprain, updated 2026-11-29)
- **Injury:** ESPN est. 06 Dec (Out, Right Ankle Sprain, updated 29 Nov), but the news said on 29 Nov: "He was initially expected to miss between four and six weeks, and, barring any setbacks, it appears likely he'll return within that window."
- News (29 Nov): Banchero (ankle) has been participating in on-court work and remains "right on schedule," Jason Beede of the Orlando Sentinel reports.
- News (29 Nov): Banchero (ankle) has been ruled out for Sunday's game against Detroit.
- **Research:**
  - Injury: nothing new since 30 Nov. The latest is still "right on schedule": on court and shooting, but not yet sprinting or cutting ([Orlando Sentinel via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/magic-star-paolo-banchero-schedule-182500068.html)). 1 Dec pieces only repeat that quote with no date ([SI, 30 Nov–1 Dec](https://www.si.com/nba/magic/onsi/paolo-banchero-gives-positive-update-about-progress-01m8qazykjkg)). ORL has not filed its Wed 2 @DAL report ([NBA injury report, 1 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_00AM.pdf)). Preview sites that list him "Out" for Wed 2 are only projecting, since no team report exists yet.
  - **Expected return:** no timetable reported. The original 4–6-week window (Shams Charania, 24 Oct, per ESPN's news feed) ends about 5 Dec, so Wed 2 @DAL is doubtful and Sun 6 @CLE fits. *ESPN est.* 6 Dec.
  - **Verdict:** ESPN confirmed. No source gives an earlier or later date.

### Ja Morant (POR, PG, Dr White Slong)

- Rate **43.2** · season 36.0 (5) · L7 45.0 (1) · L15 45.0 (1) · L30 45.0 (1) · projected 37.5
- ESPN: active
- **Role:** news on 29 Nov: "Morant will start Sunday's game against the Pelicans."
- **Minutes:** news on 29 Nov: "However, it wouldn't be shocking to see the 27-year-old point guard operate under a minutes restriction in his return to action."
- News (29 Nov): Morant recorded 24 points (9-17 FG, 2-6 3Pt, 4-4 FT), 10 assists, three rebounds, one steal and a block in 28 minutes during Sunday's 112-109 win over the Pelicans.
- News (29 Nov): Morant will start Sunday's game against the Pelicans.
- **Research:**
  - Minutes: no limit. He played 28 min in his return on Sun 29 (24 pts, 10 ast, 9 TO). A 30 Nov preview of Tue 1 vs MIN reports no restriction, only Nori's "JA — Too Many" note about the turnovers ([JOX FM/AP, 30 Nov](https://www.joxfm.com/2026/11/30/ja-morant-wants-more-efficiency-as-blazers-host-wolves/)). He is not on POR's Tue 1 report, so he is fully available ([NBA injury report, 1 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_00AM.pdf)).
  - Role: he is the starting PG, and that is ongoing. Lillard is now **Out** Tue 1 vs MIN (right calf tightness/soreness), his third straight game missed. Avdija (right quad contusion) and R. Williams III (illness) are Questionable ([NBA injury report, 1 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_00AM.pdf)), so Morant stays the main playmaker.
  - **Verdict:** ESPN confirmed (active). There is no stated minutes figure, so no role row. The rate of 43.2 stands.

### Austin Reaves (LAL, PG/SG, Cream Abdul-Yammar)

- Rate **32.3** · season 37.3 (15) · L7 29.0 (3) · L15 29.0 (3) · L30 35.9 (9) · projected 43.3
- ESPN: active
- **Minutes:** news on 27 Nov: "After entering the day as questionable, Reaves is set to return from a multi-game absence caused by the heel issue and could be facing a minutes restriction."
- News (30 Nov): Reaves registered 27 points (5-13 FG, 3-6 3Pt, 14-16 FT), eight rebounds, six assists and one steal in 37 minutes during Sunday's 103-95 victory over the Grizzlies.
- News (28 Nov): Reaves finished with 21 points (8-15 FG, 5-9 3Pt), eight rebounds and one assist across 36 minutes during Friday's 99-96 loss to the Spurs.
- **Research:**
  - Minutes: unchanged since 30 Nov. Redick said before the 27 Nov return that Reaves had no minutes restriction ([Basketnews, 28 Nov](https://basketnews.com/news-260357-.html)). New: he played 40 min in Mon 30's 110-105 loss @HOU but shot 6-19 for 18 points, four assists and three threes (20 FP) ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/austin-reaves-hits-three-triples-scores-18-points); [NBA.com box score, 30 Nov](https://www.nba.com/game/lal-vs-hou-0022600315/box-score)). That makes 36, 37 and 40 min since his return. The low FP came from poor shooting, not from minutes.
  - LAL plays next on Wed 2 @NOP. LAL's report for that game was not yet submitted at 2:15 AM ET 1 Dec ([NBA injury report, 1 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_15AM.pdf)).
  - **Verdict:** ESPN confirmed (active). He has no restriction and a full workload, so no row is needed.

### LeBron James (PHI, SF/PF, Cream Abdul-Yammar)

- Rate **47.9** · season 42.0 (16) · L7 53.0 (3) · L15 50.0 (6) · L30 41.5 (11) · projected 42.5
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; news on 30 Nov: "James sat out Saturday's loss to Houston, the second leg of a back-to-back set, though he's trending toward playing Tuesday."; sat the first night of the 24–25 Oct back-to-back, playing the games either side; sat the second night of the 30–31 Oct back-to-back, playing the games either side; sat the second night of the 15–16 Nov back-to-back, playing the games either side
- News (30 Nov): James (back) has been cleared to play Tuesday against Memphis.
- News (30 Nov): James (back) participated in Monday's practice, and head coach Nick Nurse said he thinks the veteran forward will play in Tuesday's game against the Grizzlies, Noah Levick of NBC Sports Philadelphia reports.
- **Research:**
  - Tue 1 vs MEM: he is cleared. PHI lists only Barlow (probable), Brown, Edwards, Hukporti and Wade, and James is not among them ([NBA injury report, 1 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_15AM.pdf)). Nurse expects him to play the first leg ([NBC Sports Philadelphia, Noah Levick, 30 Nov](https://www.nbcsportsphiladelphia.com/nba/philadelphia-76ers/sixers-injuries-lebron-james-joel-embiid-sixers-vs-grizzlies/770704/)).
  - Rest on Wed 2 vs DEN: beat writer Levick wrote that "it appears likely" James and Embiid will sit Wednesday. That is his own read: Nurse has not announced it (same source; [Basketnews, 30 Nov](https://basketnews.com/news-260486-76ers-coach-delivers-major-lebron-james-joel-embiid-injury-update.html)). James has not played both nights of any back-to-back this season. PHI's 2 Dec report was not yet submitted at 2:15 AM ET.
  - **Verdict:** ESPN confirmed. A sit on Wed 2 is likely but has not been announced, so there is no sit row. Recheck PHI's 2 Dec report on Wed afternoon ET.

### Joel Embiid (PHI, C, Dr White Slong)

- Rate **44.2** · season 39.5 (15) · L7 41.0 (1) · L15 54.0 (4) · L30 39.0 (10) · projected 45.4
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; news on 30 Nov: "He sat out the second half of a back-to-back Saturday against Houston due to right foot plantar fasciitis management but will be back out there Tuesday after a few days off."; sat the second night of the 24–25 Oct back-to-back, playing the games either side; sat the second night of the 30–31 Oct back-to-back, playing the games either side; sat the first night of the 15–16 Nov back-to-back, playing the games either side
- News (30 Nov): Embiid (foot) isn't listed on the injury report ahead of Tuesday's game against Memphis.
- News (30 Nov): Embiid (foot) participated in Monday's practice, and head coach Nick Nurse said he thinks the big man will play in Tuesday's game against Memphis, Noah Levick of NBC Sports Philadelphia reports.
- **Research:**
  - Tue 1 vs MEM: he is not on PHI's report, and Nurse expects him to play ([NBA injury report, 1 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_15AM.pdf); [NBC Sports Philadelphia, 30 Nov](https://www.nbcsportsphiladelphia.com/nba/philadelphia-76ers/sixers-injuries-lebron-james-joel-embiid-sixers-vs-grizzlies/770704/)).
  - Rest on Wed 2 vs DEN: the beat writer says a sit "appears likely", but the team has not confirmed it (same source). Embiid has sat one night of all four PHI back-to-backs, three of them the second night. He said on 29 Nov that playing both nights is "gonna happen at some point" ([Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/going-happen-joel-embiid-says-124500658.html)). PHI's third game this week is Fri 4.
  - **Verdict:** ESPN confirmed. A Wed 2 sit is likely but has not been announced, so there is no sit row. Recheck PHI's 2 Dec report on Wed afternoon ET.

### Jonathan Kuminga (MIN, SF/PF, Dr White Slong)

- Rate **25.8** · season 27.9 (20) · L7 24.5 (4) · L15 26.4 (7) · L30 26.9 (14) · projected 26.3
- ESPN: active
- **Rest:** back-to-back Tue 01–Wed 02 Dec; sat the second night of the 16–17 Nov back-to-back, playing the games either side
- News (30 Nov): Kuminga had 14 points (5-14 FG, 2-6 3Pt, 2-2 FT), four rebounds, three assists, one block and one steal over 32 minutes during Sunday's 116-98 win over Sacramento.
- News (28 Nov): Kuminga racked up 19 points (8-14 FG, 1-4 3Pt, 2-4 FT), six rebounds, one assist and one steal over 40 minutes during Friday's 114-109 loss to the Grizzlies.
- **Research:**
  - He is not on MIN's report for Tue 1 @POR. MIN lists Beringer (available), Ball, Clark, DiVincenzo and Edwards (out) ([NBA injury report, 1 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_15AM.pdf); [Timberwolves PR on X, 30 Nov](https://x.com/Twolves_PR/status/2127534575740235985)). There is no rest news for Wed 2 @LAC, and MIN's 2 Dec report was not yet submitted. Unchanged since 30 Nov: his only back-to-back miss (17 Nov) was a shoulder contusion, not rest.
  - His starting load of 32–40 min holds while Edwards (knee surgery, no timetable reported, *ESPN est.* 21 Dec) and Ball (left ankle sprain, out Tue 1 for his third straight game, no timetable reported, *ESPN est.* 2 Dec) are out ([Basketnews, 30 Nov](https://basketnews.com/news-260504-timberwolves-provide-latest-lamelo-ball-injury-status-update.html)).
  - **Verdict:** nothing new found. His rest risk for 1–2 Dec is low.

### RJ Barrett (TOR, SG/SF, Dr White Slong)

- Rate **34.3** · season 36.4 (14) · L7 — · L15 31.5 (2) · L30 37.1 (9) · projected 32.6
- ESPN: out, ESPN est. 13 Dec (Right Hamstring Strain, updated 2026-11-19)
- **Gap:** listed out, and no news in 5 days (ESPN est. 13 Dec)
- News (19 Nov): Barrett has been diagnosed with a right hamstring strain and will be re-evaluated in two weeks, Brett Siegel of ClutchPoints.com reports.
- News (18 Nov): Barrett (hamstring) is out for Wednesday's game against the Wizards, Michael Grange of Sportsnet.ca reports.
- **Research:**
  - He is still Out for Tue 1 @HOU with a right hamstring strain ([NBA injury report, 1 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_15AM.pdf)). Otherwise there has been no news since the 19 Nov diagnosis: a mild strain, to be re-evaluated in two weeks, about Thu 3 Dec ([Yahoo Sports, 19 Nov](https://sports.yahoo.com/nba/article/raptors-rj-barrett-out-with-strained-right-hamstring-collin-murray-boyles-placed-in-concussion-protocol-213115733.html); [NBA.com, 19 Nov](https://www.nba.com/news/raptors-updates-barrett-murray-boyles)).
  - TOR plays Tue 1 @HOU and Wed 2 @SA, both before the re-evaluation, then not again until Mon 7 vs CHA. He plays no game this week.
  - **Expected return:** re-evaluation about 3 Dec, so Mon 7 vs CHA at the earliest. That is a floor, not a clearance. *ESPN est.* 13 Dec.
  - **Verdict:** ESPN corrected, slightly. Unchanged since 30 Nov: the existing 4 Dec row (a floor) still holds.
  - Override proposed: return 2026-12-04

## Other rosters: injury flags only

### Stephen Curry (GS, PG, Lauri Birds)

- Rate **49.2** · season 44.4 (10) → 49.2 (9) · L7 — · L15 — · L30 41.0 (5) → 51.0 (4) · projected 43.0
- ESPN: out, ESPN est. 07 Dec (Right Abdomen, updated 2026-11-30)
- **Injury:** ESPN est. 07 Dec (Out, Right Abdomen, updated 30 Nov), but the news said on 30 Nov: "Curry hasn't played since Nov. 11 due to an oblique abdominal tear, though he's progressing in his recovery and may need to miss just one more game."
- News (30 Nov): Curry is expected to join the Warriors in full practices at the end of the week and could return as soon as next Monday against the Pelicans, Nick Friedell of The Athletic reports.
- News (29 Nov): Curry (abdomen) told reporters he expects to return to play next week, Brett Siegel of ClutchPoints.com reports.
- **Research:**
  - Unchanged since 30 Nov. He is aiming for Mon 7 Dec @NO, with Thu 10 Dec vs DEN as the fallback, and the team re-evaluates him Wed 2 Dec ([ESPN, 29 Nov](https://www.espn.com/nba/story/_/id/50640635/warriors-stephen-curry-targeting-december-7-return-oblique-injury-vs-pelicans)). Nick Friedell (The Athletic) reports he should join full practices at the end of the week and may start on a restriction ([CBS/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/warriors-stephen-curry-inching-closer-to-return/)).
  - New: the official report lists him out for Tue 1 vs UTA with a right oblique tear ([NBA injury report, 1 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_00AM.pdf)). That is his ninth straight miss. GS then has no game until 7 Dec, which leaves room for practices; Curry says he can do everything except physical defensive contact ([Roundtable via Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/steph-curry-targets-dec-7-194026068.html)). He has no game left in our week (to 6 Dec).
  - Form: season 44.4 (10) → 49.2 (9), no L7 or L15 games, L30 41.0 (5) → 51.0 (4), rate 49.2.
  - **Expected return:** Mon 7 Dec @NO at the earliest (fallback 10 Dec vs DEN), pending the 2 Dec re-evaluation. *ESPN est.* 7 Dec.
  - **Verdict:** ESPN confirmed. The reported 7 Dec target matches ESPN's estimate, so no row is needed.

### OG Anunoby (NY, SF/PF, Lauri Birds)

- Rate **37.8** · season 30.9 (16) · L7 44.0 (1) · L15 38.5 (4) · L30 32.0 (10) · projected 33.1
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 29 Nov: "Anunoby (calf) is listed as questionable for Sunday's game against the Hawks."
- News (30 Nov): Anunoby ended with 10 points (4-10 FG, 0-2 3Pt, 2-2 FT), five rebounds, one assist, two blocks and five steals across 32 minutes during Sunday's 132-108 loss to the Hawks.
- News (29 Nov): Anunoby (calf) is available for Sunday's game against the Hawks.
- **Research:**
  - Unchanged since 30 Nov. He returned Sun 29 vs ATL with no minutes restriction and scored 44 FP in 32 minutes ([NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/og-anunoby-calf-plays-32-minutes-in-return)). Afterwards he said "Not much caution… I felt pretty good as time went on" ([Roundtable via Yahoo, 1 Dec](https://sports.yahoo.com/nba/articles/og-anunoby-optimistic-injury-knicks-022624349.html)).
  - New: he is not on the report for Tue 1 @CHI. NYK lists Drummond as out (concussion; no timetable reported, *ESPN est.* 2 Dec), Josh Hart as questionable (left calf tightness; no timetable reported, *ESPN est.* 1 Dec) and Clarkson as questionable (plantar fasciitis; no timetable reported, *ESPN est.* 1 Dec) ([NBA injury report, 1 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_00AM.pdf)). NYK has not yet submitted its report for Wed 2 @MIL. No source says he will sit either night of the back-to-back, so there is no sit row.
  - Form: season 30.9 (16), L7 44.0 (1) (small sample: one game is noise; it is 13.1 over the season on 5 steals and 2 blocks), L15 38.5 (4), L30 32.0 (10), rate 37.8.
  - **Expected return:** already back and active. *ESPN est.* none (listed active).
  - **Verdict:** ESPN confirmed. He is cleared for Tue 1. Wed 2, the second night of the back-to-back, is unannounced.

## Sources

- ESPN fantasy player news (`site.api.espn.com/apis/fantasy/v2/games/fba/news/players`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-12-01 07:13 UTC.
- **Research links:** [NBA injury report, 1 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_00AM.pdf) · [2:15 AM ET update](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_15AM.pdf) · [link](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-records-2216-double-double/) · [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_45PM.pdf) · [link](https://sports.yahoo.com/nba/articles/steve-kerr-addresses-warriors-look-221429191.html) · [link](https://www.yardbarker.com/nba/articles/hornets_announce_hamstring_injuries_for_kon_knueppel_dennis_schroder/s1_13132_44534366) · [link](https://www.rotowire.com/basketball/headlines/norman-powell-injury-ruled-out-for-tuesday-541730) · [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf) · [link](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523) · [link](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49) · [link](https://sports.yahoo.com/nba/article/raptors-rj-barrett-out-with-strained-right-hamstring-collin-murray-boyles-placed-in-concussion-protocol-213115733.html) · [CP24, 24 Nov](https://www.cp24.com/news/sports/2026/11/24/kawhi-leonard-out-at-least-another-week-as-he-recovers-from-knee-swelling/) · [Lindy's Sports via Yahoo, 26 Nov](https://sports.yahoo.com/nba/articles/raptors-share-kawhi-leonard-amid-150300807.html) · [NBC Sports/Rotoworld, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/mil-starts-rollins-herro-ament-kuzma-ware) · [ESPN, 30 Nov](https://www.espn.com/nba/story/_/id/50647144/bucks-myles-turner-6-weeks-sprained-mcl-right-knee) · [ClutchPoints, 30 Nov](https://clutchpoints.com/nba/milwaukee-bucks/bucks-news-kelel-ware-channels-inner-victor-wembanyama-in-spurs-stunner) · [CBS/RotoWire, 28 Nov](https://www.cbssports.com/fantasy/basketball/news/bulls-jalen-smith-getting-start-saturday/) · [CBS/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/pelicans-saddiq-bey-struggles-with-shot-monday/) · [Yardbarker/AP, 1 Dec](https://www.yardbarker.com/nba/articles/zion_williamson_pelicans_finish_strong_to_fend_off_kings/s1_17045_44645031) · [NBC Sports/Rotoworld, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/coby-white-drops-game-high-32-points-vs-wizards) · [DK Network, 30 Nov](https://dknetwork.draftkings.com/2026/11/30/fantasy-basketball-value-picks-top-draftkings-nba-dfs-bargain-plays-for-monday-11-30-26/) · [CP24, 18 Nov](https://www.cp24.com/news/sports/2026/11/18/raptors-forward-barnes-out-against-wizards-barrett-questionable/) · [Yardbarker, 29 Nov](https://yardbarker.com/nba/articles/raptors_hc_darko_rajakovic_drops_unicorn_praise_on_scottie_barnes_after_41_point_explosion/s1_13132_44638958) · [Bleacher Report, 22 Nov](https://bleacherreport.com/articles/25536410-dejounte-murray-hasnt-been-pelicans-arena-trade-request-latest-nba-rumors-suns-talks) · [RotoWire, 30 Nov](https://www.rotowire.com/basketball/headlines/jock-landale-injury-listed-out-for-tuesday-541749) · [Yahoo Sports, 1 Dec](https://sports.yahoo.com/nba/articles/john-collins-erupts-leads-detroit-024340165.html) · [NBC Sports, 27 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-27/pistons-want-to-give-cunningham-time-to-recover) · [Hoops Wire](https://hoopswire.com/cade-cunningham-injury-update-expert-weighs-in-on-potential-return-timeline/) · [RotoWire, 30 Nov](https://www.rotowire.com/basketball/headlines/josh-giddey-injury-practices-monday-541694) · [SI/Bulls On SI, 30 Nov](https://www.si.com/nba/bulls/onsi/bulls-injury-updates-josh-giddey-s-status-caleb-wilson-shooting-again-more-30) · [Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/bulls-tiago-splitter-provides-injury-000304171.html) · [NBC Sports, 28 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-28/dominick-barlow-back-out-saturday-vs-rockets) · [Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/76ers-receive-another-jaylen-brown-013852234.html) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/ousmane-dieng-records-17-7-7-1-line-vs-spurs) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/myles-turner-knee-out-at-least-six-weeks) · [HoopsNightly preview, 1 Dec](https://hoopsnightly.com/games/2026-12-02-nyk-at-mil) · [FOX Sports ABQ, 1 Dec](https://foxsportsabq.iheart.com/content/2026-12-01-clippers-vs-suns-injury-report-dec-1/) · [NBA injury report, 2 Nov 8:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-02_08_00PM.pdf) · [ESPN, 12 Nov](https://www.espn.com/nba/story/_/id/50464091/sources-bulls-wilson-surgery-hand-4-6-weeks) · [ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910066) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/ryan-rollins-posts-21-8-8-1-line-five-triples) · [Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/bucks-center-myles-turner-least-194112144.html) · [NBA injury report, 30 Nov 7:45 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_07_45PM.pdf) · [CBS, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/bucks-jaime-jaquez-ruled-out-monday/) · [Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/grizzlies-reveal-zach-edey-isaiah-201410881.html) · [Hoops Rumors, 24 Nov](https://www.hoopsrumors.com/2026/11/grizzlies-notes-boozer-edey-lineups-jerome.html) · [NBA injury report, 31 Oct 6:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-10-31_06_00PM.pdf) · [CBS, 8 Apr](https://www.cbssports.com/fantasy/basketball/news/timberwolves-rudy-gobert-may-be-rested/) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/t-j-mcconnell-hamstring-questionable-tuesday) · [ESPN, 27 Oct](https://www.espn.com/nba/story/_/id/50300264/jazz-jaren-jackson-jr-knee-6-8-weeks-sources-say) · [Heavy, 29 Nov](https://heavy.com/sports/nba/memphis-grizzlies/injury-report-vs-lakers-november-29/) · [NBA injury report, 30 Nov 11:45 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_11_45PM.pdf) · [Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/where-watch-hornets-vs-wizards-164352250.html) · [Orlando Sentinel via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/magic-star-paolo-banchero-schedule-182500068.html) · [SI, 30 Nov–1 Dec](https://www.si.com/nba/magic/onsi/paolo-banchero-gives-positive-update-about-progress-01m8qazykjkg) · [JOX FM/AP, 30 Nov](https://www.joxfm.com/2026/11/30/ja-morant-wants-more-efficiency-as-blazers-host-wolves/) · [Basketnews, 28 Nov](https://basketnews.com/news-260357-.html) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/austin-reaves-hits-three-triples-scores-18-points) · [NBA.com box score, 30 Nov](https://www.nba.com/game/lal-vs-hou-0022600315/box-score) · [NBC Sports Philadelphia, Noah Levick, 30 Nov](https://www.nbcsportsphiladelphia.com/nba/philadelphia-76ers/sixers-injuries-lebron-james-joel-embiid-sixers-vs-grizzlies/770704/) · [Basketnews, 30 Nov](https://basketnews.com/news-260486-76ers-coach-delivers-major-lebron-james-joel-embiid-injury-update.html) · [Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/going-happen-joel-embiid-says-124500658.html) · [Timberwolves PR on X, 30 Nov](https://x.com/Twolves_PR/status/2127534575740235985) · [Basketnews, 30 Nov](https://basketnews.com/news-260504-timberwolves-provide-latest-lamelo-ball-injury-status-update.html) · [NBA.com, 19 Nov](https://www.nba.com/news/raptors-updates-barrett-murray-boyles) · [ESPN, 29 Nov](https://www.espn.com/nba/story/_/id/50640635/warriors-stephen-curry-targeting-december-7-return-oblique-injury-vs-pelicans) · [CBS/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/warriors-stephen-curry-inching-closer-to-return/) · [Roundtable via Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/steph-curry-targets-dec-7-194026068.html) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/og-anunoby-calf-plays-32-minutes-in-return) · [Roundtable via Yahoo, 1 Dec](https://sports.yahoo.com/nba/articles/og-anunoby-optimistic-injury-knicks-022624349.html)
