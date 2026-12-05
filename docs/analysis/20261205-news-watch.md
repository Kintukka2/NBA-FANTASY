# News watch: 05 Dec 2026

- Generated 2026-12-05 18:38 UTC by `council/news_watch.py`. This is **data, not a verdict**: each flag is a question for the research step.
- **Scope:** 14 on our roster, 52 free agents and waiver players (the top 40 by rate, and injured ones worth 25+ FP/g last season or on projection), and 97 on other teams' rosters (injury flags only, except this week's and next week's opponents: Dr White Slong, Cream Abdul-Yammar). News is ESPN's fantasy feed (RotoWire's notes); role, minutes and rest read the last 4 days.
- **Flags:** 23 players. *injury*: ESPN's label or date disagrees with the news; *role*: into or out of the starting lineup; *minutes*: last 3 games 5+ min off the season, or a minutes limit; *rest*: a back-to-back in the next 7 days with a rest signal; *gap*: out with no date, or no news in 5 days.
- **Rate** is the weighted, outlier-adjusted rate (`council/gamelog.py`). **Role rate** is FP per minute this season (outliers out) times his minutes in the new role. The plans use it only once the research confirms the role and records it in `council/news_overrides.csv`.

## Overrides (`council/news_overrides.csv`)

| Player | Kind | Value | Until | Source | State |
|---|---|---|---|---|---|
| Aday Mara | role | 27 | 2026-12-05 | [link](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-records-2216-double-double/) | in force |
| Charles Bassey | role | 24 | 2026-12-13 | [link](https://sports.yahoo.com/nba/articles/steve-kerr-addresses-warriors-look-221429191.html) | in force |
| Evan Mobley | return | 2026-12-07 | — | [link](https://yardbarker.com/nba/articles/struggling_pacers_to_get_tyrese_haliburton_back_for_visit_to_skidding_cavs/s1_17045_44643788) | in force |
| Kel'el Ware | role | 29 | 2026-12-15 | [link](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/mil-starts-rollins-herro-ament-kuzma-ware) | in force |
| Dejounte Murray | return | 2026-12-06 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf) | in force |
| Jock Landale | return | 2026-12-07 | — | [link](https://www.rotowire.com/basketball/headlines/jock-landale-injury-listed-out-for-tuesday-541749) | in force |
| Jaren Jackson Jr. | return | 2026-12-09 | — | [link](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523) | in force |
| Jerami Grant | return | 2026-12-08 | — | [link](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49) | in force |
| Scotty Pippen Jr. | return | 2026-12-08 | — | [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_08_00PM.pdf) | in force |
| Kon Knueppel | return | 2026-12-07 | — | [link](https://www.yardbarker.com/nba/articles/hornets_announce_hamstring_injuries_for_kon_knueppel_dennis_schroder/s1_13132_44534366) | in force |
| Jalen Green | team | NO | 2026-12-17 | [link](https://www.espn.com/nba/story/_/id/50670615/sources-suns-trading-jalen-green-pels-dejounte-murray) | in force |
| Dejounte Murray | team | PHX | 2026-12-17 | [link](https://www.espn.com/nba/story/_/id/50670615/sources-suns-trading-jalen-green-pels-dejounte-murray) | in force |
| RJ Barrett | return | 2026-12-04 | — | [link](https://sports.yahoo.com/nba/article/raptors-rj-barrett-out-with-strained-right-hamstring-collin-murray-boyles-placed-in-concussion-protocol-213115733.html) | expired: remove it |
| Dominick Barlow | sit | 2026-12-04 | — | [link](https://www.fanduel.com/research/nba/player-news/injuries/dominick-barlow-out-december-4-2026-against-hawks-back) | expired: remove it |

## Notes

Findings recorded in `council/notes.csv` (`python council/notes.py add`). A note is *triggered* when the teammate it names is out (ESPN's injury feed, any status, or a news override).

**About players in this report:**

- **Ousmane Dieng** (MIL, free agent), when Jaime Jaquez Jr. is out (Jaime Jaquez Jr. is playing now, so this is not in force): 57 FP in 28 min (Sat 28 Nov) and 43 FP in 31 min (Mon 30 Nov), the two games Jaquez missed with his right ankle. In his 10 games before that he averaged 7.7 FP in about 12 min. Myles Turner (right MCL) was also out in both, so part of the gain is his absence. *(Recorded 02 Dec; ESPN box scores, 28 and 30 Nov (council/gamelog.py).)*

## Summary

| Player | NBA | League | Flags | Rate | Role rate | ESPN status |
|---|---|---|---|---:|---:|---|
| **Kel'el Ware** | MIL | us | role, minutes | 47.8 | 39.7 | active |
| **Coby White** | CHA | us | minutes | 38.9 | 35.5 | active |
| **Scoot Henderson** | POR | us | minutes | 26.4 | 21.4 | active |
| **Jerami Grant** | MEM | free agent | injury, gap | 24.5 | — | out, ESPN est. 12 Dec |
| **Scotty Pippen Jr.** | MEM | free agent | injury, gap | 18.5 | — | out, ESPN est. 12 Dec |
| **Kon Knueppel** | CHA | free agent | injury, gap | 10.0 † | — | out, ESPN est. 12 Dec |
| **Kelly Oubre Jr.** | IND | free agent | role, minutes | 32.9 | 27.9 | active |
| **Dominick Barlow** | PHI | free agent | role, minutes | 32.6 | 39.0 | active |
| **Joan Beringer** | MIN | free agent | role, minutes | 30.4 | 46.5 | active |
| **Buddy Hield** | CHI | free agent | role, minutes | 30.2 | 32.9 | active |
| **Ryan Rollins** | MIL | free agent | minutes | 31.7 | 35.1 | active |
| **Mikal Bridges** | NY | free agent | minutes | 30.8 | 27.5 | active |
| **Bones Hyland** | MIN | free agent | minutes | 30.7 | 34.2 | active |
| **Ousmane Dieng** | MIL | free agent | minutes | 30.3 | 25.3 | active |
| **Caleb Wilson** | CHI | free agent | minutes, gap | 30.0 | 26.1 | out, ESPN est. 13 Dec |
| **CJ McCollum** | ATL | free agent | gap | 33.8 | — | out, ESPN est. 19 Dec |
| **Jaren Jackson Jr.** | UTAH | free agent | gap | 33.5 | — | out, ESPN est. 14 Dec |
| **Keyonte George** | UTAH | Cream Abdul-Yammar | minutes | 36.5 | 41.6 | active |
| **Dejounte Murray** | PHX | Cream Abdul-Yammar | minutes | 23.5 | 24.0 | out, ESPN est. 06 Dec |
| **Stephen Curry** | GS | Lauri Birds | injury | 48.7 | — | out, ESPN est. 07 Dec |
| **Jaylen Brown** | PHI | Snow Time Lakers | injury | 40.7 | — | out, ESPN est. 12 Dec |
| **Evan Mobley** | CLE | Matt Wright's Foxies | injury | 36.6 | — | out, ESPN est. 10 Dec |
| **Brandon Ingram** | LAC | Melbourne poopoo | injury | 33.9 | — | day-to-day, ESPN est. 06 Dec |

† Small sample: the rate rests on 2 games or fewer this season (after any dropped outlier).

## After research

**Overrides now in `council/news_overrides.csv`** (16 rows; the matchup reports apply them):

| Change | Row | Why |
|---|---|---|
| removed | RJ Barrett `return 2026-12-04` | expired; re-added at 7 Dec (injury watch) |
| removed | Dominick Barlow `sit 2026-12-04` | expired |
| removed | Jalen Green `team NO`, Dejounte Murray `team PHX` | ESPN's fantasy feed now lists both with their new teams |
| removed | Dejounte Murray `return 2026-12-06` | replaced by 10 Dec |
| replaced | Kel'el Ware `role 29` until 2026-12-19 | starting C while Turner is out about six weeks |
| replaced | Scotty Pippen Jr. `return 2026-12-12` | week-to-week; listed out 5 Dec |
| added | Dejounte Murray `return 2026-12-10` | no contact practice yet; Thu 10 vs OKC the likely debut |
| added | Caleb Wilson `return 2026-12-16` | Splitter: about five weeks from 11 Nov |
| added | CJ McCollum `return 2026-12-16` | re-evaluation about 15 Dec |
| added | Buddy Hield `role 28` until 2026-12-09; Norman Powell `return 2026-12-08` | Powell out Mon 7, back possibly Thu 10 |
| added | Kawhi Leonard `return 2026-12-14`, RJ Barrett `return 2026-12-07` | injury watch research (see that report) |
| kept | Mobley 7 Dec (source refreshed), Grant 8 Dec, Knueppel 7 Dec, Jackson 9 Dec, Landale 7 Dec, Bassey `role 24`, Mara `role 27` | confirmed or unchanged |

**What changed for us**

- **Our roster:**
  - **Kel'el Ware's** starting role is confirmed into January. The role row puts him at 39.7 for the plans, below his rate of 47.8.
  - **Coby White's** minutes limit is over.
  - **Scoot Henderson** keeps his 31-minute bench role while Lillard is out (no timetable reported; *ESPN est.* 12 Dec). He plays tonight vs MEM in the Cup quarterfinal.
- **Free agents:**
  - **Buddy Hield** starts until Powell returns, possibly Thu 10.
  - **Jerami Grant** and **Jaren Jackson Jr.** are re-evaluated around 7–9 Dec. Treat both as floors, not clearances.
  - **Caleb Wilson** is out until about 16 Dec. **Pippen** is out at least until 12 Dec. **McCollum** is out at least until 16 Dec.
- **Cream Abdul-Yammar, next week:**
  - **Dejounte Murray** debuts Thu 10 at the earliest, so 2 games, not 4.
  - **Keyonte George** keeps 40-minute games until Markkanen or Jackson returns (about 9–14 Dec).
- **Dropped streamers:** **Dominick Barlow's** start ends when Jaylen Brown returns. Philadelphia has no game until Sat 12, so he is no longer an option this week.

## Our roster

### Kel'el Ware (MIL, C, us)

- Rate **47.8** · role rate 39.7 · season 30.4 (23) · L7 67.0 (3) · L15 47.4 (7) · L30 33.1 (15) · projected 33.8
- ESPN: active
- **Role:** started 2 of his last 2 games after 2 of 21 before; 27.0 min in his starts, against 20.7 for the season
- **Minutes:** 30.0 min over his last 3 games against 20.7 for the season (+9.3)
- News (03 Dec): Ware produced 18 points (7-9 FG, 0-1 3Pt, 4-4 FT), 13 rebounds, two assists, two blocks and three steals over 30 minutes during Wednesday's 114-103 win over the Knicks.
- News (30 Nov): Ware tallied 20 points (7-13 FG, 2-3 3Pt, 4-4 FT), 11 rebounds, five assists, two steals and two blocks over 29 minutes in Monday's 132-125 win over the Spurs.
- **Research:**
  - Myles Turner (right MCL sprain) is to be re-evaluated in six weeks from 30 Nov, so he is out into January (*ESPN est.* 12 Jan). Ware "steps into an everyday starting role" ([Yahoo/Lindy's, 1 Dec](https://sports.yahoo.com/nba/articles/bucks-brutal-myles-turner-injury-170900146.html)).
  - He started vs SA on 30 Nov ([CBS, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/bucks-kelel-ware-starting-monday/)) and vs NY on 2 Dec. He played 29 and 30 minutes in those starts, and 31 in the game Turner left. The minutes come from the injury, not from blowouts.
  - **Verdict: ESPN confirmed. Override:** `role 29` until 2026-12-19, which replaces the 30 Nov row. His role rate (39.7) sits under his rate (47.8), so the matchup now values him more cautiously.

### Coby White (CHA, PG/SG, us)

- Rate **38.9** · role rate 35.5 · season 27.2 (13) · L7 50.0 (3) · L15 40.2 (6) · L30 30.9 (11) · projected 32.9
- ESPN: active
- **Minutes:** 30.7 min over his last 3 games against 23.6 for the season (+7.1)
- News (02 Dec): White closed with 25 points (8-18 FG, 4-10 3Pt, 5-5 FT), three rebounds, four assists and one steal across 30 minutes during Wednesday's 105-99 loss to Boston.
- News (30 Nov): White totaled 32 points (11-20 FG, 7-12 3Pt, 3-4 FT), two rebounds and two assists in 31 minutes during Monday's 115-103 win over Washington.
- **Research:**
  - He returned from a left calf strain on 2 Nov under a minutes limit. He averaged a "restricted 20.3" minutes over his first 8 games, then 28.8 over the four-game homestand ([NBA.com, 2 Dec](https://www.nba.com/hornets/news/coby-white-rounding-into-form-as-hornets-head-into-december)), then 30 at BOS on 2 Dec. White said he didn't know when the limit would end ([Hoops Rumors, 20 Nov](https://www.hoopsrumors.com/2026/11/hornets-notes-white-james-allen-steinbach.html)).
  - The rise in minutes is the ramp-up ending. No source says the limit was formally lifted.
  - **Verdict: nothing new found.** No override: no source gives a set minutes figure, and his role rate (35.5) is already below his rate (38.9).

### Scoot Henderson (POR, PG/SG, us)

- Rate **26.4** · role rate 21.4 · season 16.7 (22) · L7 34.3 (3) · L15 26.7 (7) · L30 19.7 (15) · projected 25.4
- ESPN: active
- **Minutes:** 31.7 min over his last 3 games against 24.7 for the season (+6.9)
- News (04 Dec): Henderson contributed 26 points (9-15 FG, 4-7 3Pt, 4-4 FT), three rebounds, two assists and one steal in 33 minutes during Thursday's 118-109 win over the Jazz.
- News (30 Nov): Henderson racked up 20 points (7-17 FG, 2-8 3Pt, 4-6 FT), five rebounds, four assists and one block over 34 minutes during Sunday's 112-109 win over the Pelicans.
- **Research:**
  - He came off the bench Thu 3 Dec vs UTAH: 26 points in 33 minutes. Coach Micah Nori called him "the one guy who turned the whole game for us" ([ClutchPoints, 4 Dec](https://clutchpoints.com/nba/portland-trail-blazers/blazers-news-scoot-henderson-confidence-boost-micah-nori-praise)).
  - He averaged 31.5 minutes in the four games Damian Lillard missed.
  - Lillard (right calf) is out tonight vs MEM in the Cup quarterfinal, his 5th straight missed game. He is listed as "injury management", with no timetable reported (*ESPN est.* 12 Dec). Jrue Holiday (left shoulder) is questionable, which could add to Henderson's minutes ([Yahoo, 5 Dec](https://sports.yahoo.com/nba/articles/portland-trail-blazers-damian-lillard-044548684.html); [ClutchPoints, 4 Dec](https://clutchpoints.com/nba/portland-trail-blazers/blazers-news-damian-lillard-already-ruled-out-nba-cup-clash-grizzlies)).
  - **Verdict: nothing new found.** No override: the extra minutes last only while Lillard is out, and Lillard is day-to-day.

## Free agents and waivers

### Jerami Grant (MEM, PF, free agent)

- Rate **24.5** · season 20.3 (15) → 21.6 (14) · L7 — · L15 — · L30 21.7 (7) → 25.0 (6) · projected 27.0
- ESPN: out, ESPN est. 12 Dec (Left Calf, updated 2026-11-23)
- **Injury:** ESPN est. 12 Dec (Out, Left Calf, updated 23 Nov), but the news said on 22 Nov: "Grant was diagnosed with a grade 1 left calf strain and will be re-evaluated in two weeks."
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (22 Nov): Grant was diagnosed with a grade 1 left calf strain and will be re-evaluated in two weeks.
- News (22 Nov): Grant (calf) has been ruled out for Monday's game against the Hornets.
- **Research:**
  - Grade 1 left calf strain. The Grizzlies said on 23 Nov he would be re-evaluated in two weeks, which is about 7 Dec ([Grizzlies, 23 Nov](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49)).
  - He is out tonight @POR. There has been no update since 23 Nov ([Roundtable, 5 Dec](https://roundtable.io/sports/nba/grizzlies/news/grizzlies-rule-out-cameron-boozer-jerami-grant-vs-blazers)).
  - **Verdict: ESPN corrected. Override:** `return 2026-12-08` kept, with its note refreshed (*ESPN est.* 12 Dec). The date is a floor, not a clearance.

### Scotty Pippen Jr. (MEM, PG/SG, free agent)

- Rate **18.5** · season 14.2 (5) · L7 — · L15 — · L30 — · projected 30.6
- ESPN: out, ESPN est. 12 Dec (Back Soreness, updated 2026-11-24)
- **Injury:** ESPN est. 12 Dec (Out, Back Soreness, updated 24 Nov), but the news said on 24 Nov: "He can be deemed week-to-week going forward, though his absence could extend into mid-December if the Grizzlies don't advance in the NBA Cup."
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (24 Nov): Pippen (back) is out for Wednesday's game against the Clippers.
- News (16 Nov): Pippen (back) is progressing in his recovery but is still considered week-to-week.
- **Research:**
  - Lumbar disc herniation, out since 29 Oct, on "a week-to-week evaluation" with no timetable reported ([ClutchPoints, 4 Dec](https://clutchpoints.com/nba/memphis-grizzlies/grizzlies-news-memphis-6-players-nba-cup-clash-blazers)).
  - He is listed out tonight @POR ([iHeart injury report, 5 Dec](https://550thezone.iheart.com/content/2026-12-05-grizzlies-vs-trail-blazers-injury-report-dec-5/)). No practice reported since mid-November.
  - **Verdict: ESPN confirmed. Override:** `return 2026-12-12`, which replaces the 8 Dec row (*ESPN est.* 12 Dec). The floor has passed, so the date is 7 days after the latest out listing.

### Kon Knueppel (CHA, SG/SF, free agent)

- Rate **10.0** (small sample) · season -2.0 (1) · L7 — · L15 — · L30 — · projected 35.2
- ESPN: out, ESPN est. 12 Dec (Left Hamstring Strain, updated 2026-11-08)
- **Injury:** ESPN est. 12 Dec (Out, Left Hamstring Strain, updated 08 Nov), but the news said on 08 Nov: "Knueppel (hamstring) was diagnosed with a left hamstring strain Sunday and will be re-evaluated in four weeks."
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (08 Nov): Knueppel (hamstring) was diagnosed with a left hamstring strain Sunday and will be re-evaluated in four weeks.
- News (05 Nov): Knueppel (hamstring) is out for Friday's game against the Celtics.
- **Research:**
  - Left hamstring strain. On 8 Nov the Hornets said he would be re-evaluated in four weeks, which is about 6 Dec ([RotoWire, 8 Nov](https://www.rotowire.com/basketball/headlines/kon-knueppel-injury-practicing-in-g-league-536714)). On 30 Nov SI said "re-evaluated in about a week" ([SI, 30 Nov](https://www.si.com/nba/hornets/onsi/hornets-look-to-snap-seven-game-losing-streak-during-matchup-with-washington-)).
  - No news since he was listed out for 2 Dec @BOS. This is his second hamstring setback, so ESPN's 12 Dec is a realistic outcome.
  - **Verdict: ESPN corrected on the floor. Override:** `return 2026-12-07` kept (*ESPN est.* 12 Dec).

### Kelly Oubre Jr. (IND, SG/SF, free agent)

- Rate **32.9** · role rate 27.9 · season 25.6 (20) · L7 38.7 (3) · L15 32.9 (7) · L30 29.8 (13) · projected 23.2
- ESPN: active
- **Role:** came off the bench in his last 2 games after starting 14 of 18; 27.5 min in those 2, against 25.2 for the season
- **Minutes:** 30.7 min over his last 3 games against 25.2 for the season (+5.4)
- News (02 Dec): Oubre totaled 17 points (6-10 FG, 3-7 3Pt, 2-2 FT), four rebounds, two assists, one block and one steal over 31 minutes during Tuesday's 124-107 win over the Cavaliers.
- News (01 Dec): Oubre is not starting Tuesday's game against Cleveland, per Tony East of Forbes.com.
- **Research:**
  - He went to the bench when Tyrese Haliburton returned on 1 Dec, and stayed there on 2 Dec when Braden Smith started for a resting Haliburton ([NBC, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/pacers-start-smith-nembhard-aaron-siakam-zubac)).
  - Quenton Jackson has a Jones fracture, out 10–12 weeks (*ESPN est.* 26 Feb), and Ben Sheppard (knee) is out with no timetable reported (*ESPN est.* 2 Jan). Carlisle said "Oubre could see more action playing at the two guard" ([Yahoo/Roundtable, 4 Dec](https://sports.yahoo.com/nba/articles/pacers-lose-key-role-player-192623921.html)).
  - **Verdict: ESPN confirmed** (active, bench role). No override: 31 and 24 minutes in two bench games is a small sample, and no coach gave a figure.

### Dominick Barlow (PHI, PF/C, free agent)

- Rate **32.6** · role rate 39.0 · season 31.7 (6) · L7 36.5 (2) · L15 31.7 (6) · L30 31.7 (6)
- ESPN: active
- **Role:** started 2 of his last 2 games after 1 of 4 before; 24.3 min in his starts, against 19.3 for the season
- **Role:** news on 04 Dec: "Barlow is in the starting lineup for Friday's game against the Hawks, Ky Carlin of USA Today reports."
- **Minutes:** 24.3 min over his last 3 games against 19.3 for the season (+5.0)
- News (04 Dec): Barlow is in the starting lineup for Friday's game against the Hawks, Ky Carlin of USA Today reports.
- News (03 Dec): Barlow (back) is off the injury report for Friday's game against the Hawks, Adam Aaronson of PhillyVoice.com reports.
- **Research:**
  - He started Fri 4 Dec @ATL, with 8 points, 5 rebounds and 2 blocks in 25 minutes ([Yahoo, 5 Dec](https://sports.yahoo.com/nba/articles/3-biggest-takeaways-sixers-following-103111474.html)).
  - The start lasts only while Jaylen Brown (left hamstring) is out. Brown has no timetable reported (*ESPN est.* 12 Dec) ([Wisevoter, 4 Dec](https://wisevoter.com/world/us/pa/philadelphia/2026/12/05/sixers-sit-brown-wade-nba-cup-atlanta)).
  - Philadelphia is out of the Cup and has no game until Sat 12 vs ORL. We dropped Barlow for Scoot Henderson on 3 Dec.
  - **Verdict: ESPN confirmed.** The expired `sit` row has been removed.

### Joan Beringer (MIN, C, free agent)

- Rate **30.4** · role rate 46.5 · season 22.7 (23) · L7 41.7 (3) · L15 30.3 (7) · L30 23.4 (14)
- ESPN: active
- **Role:** started 1 of his last 2 games after 1 of 21 before; 37.0 min in his starts, against 18.0 for the season
- **Role:** news on 02 Dec: "Beringer will start in Wednesday's game against the Clippers."
- **Minutes:** 26.7 min over his last 3 games against 18.0 for the season (+8.6)
- **Minutes:** news on 02 Dec: "Beringer continues to rack up blocked shots despite playing limited minutes off the bench."
- News (03 Dec): Beringer notched 21 points (7-10 FG, 7-7 FT), 12 rebounds, four assists, two blocks and one steal in 40 minutes during Wednesday's 124-122 win over the Clippers.
- News (02 Dec): Beringer will start in Wednesday's game against the Clippers.
- **Research:**
  - His start on 2 Dec was a one-off: Rudy Gobert sat with a sore right foot ([NBC, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/rudy-gobert-has-been-ruled-out-against-clippers)). Rotoworld calls him "worth streaming until Gobert returns" ([NBC, 3 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-03/joan-beringer-posts-21-12-4-1-2-line-vs-clippers)).
  - Gobert is day-to-day for Sun 6 vs LAC, with no timetable reported (*ESPN est.* 6 Dec) ([HoopsNightly, 5 Dec](https://hoopsnightly.com/games/2026-12-06-lac-at-min)).
  - **Verdict: nothing new found.** No override.

### Buddy Hield (CHI, SG/SF, free agent)

- Rate **30.2** · role rate 32.9 · season 23.0 (19) · L7 32.7 (3) · L15 34.3 (7) · L30 30.5 (11) · projected 16.9
- ESPN: active
- **Role:** started 2 of his last 2 games after 4 of 17 before; 28.8 min in his starts, against 20.2 for the season
- **Minutes:** 26.3 min over his last 3 games against 20.2 for the season (+6.2)
- News (03 Dec): Hield had 17 points (5-7 FG, 5-6 3Pt, 2-3 FT), eight rebounds, one assist and one steal across 30 minutes in Thursday's 116-104 loss to the Cavaliers.
- News (29 Nov): Hield ended Saturday's 108-107 victory over the Pacers with 19 points (7-15 FG, 5-11 3Pt), six rebounds, eight assists, one block and one steal across 32 minutes.
- **Research:**
  - He has started every game since Norman Powell (right hamstring) went out on 22 Nov. On 5 Dec Splitter said Powell is doing parts of practice but is **out Mon 7 Dec vs BKN**, and could return "sometime next week", possibly Thu 10 @ORL. "Hield and Jordan Hawkins will keep their expanded roles until Powell returns" ([CBS/RotoWire, 5 Dec](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-practicing-but-wont-play-monday/)).
  - **Verdict: ESPN confirmed. Override:** `role 28` until 2026-12-09 (28.8 min in his starts). Also added: Norman Powell `return 2026-12-08` (*ESPN est.* 10 Dec), from the same source.

### Ryan Rollins (MIL, PG/SG, free agent)

- Rate **31.7** · role rate 35.1 · season 25.6 (21) · L7 39.0 (3) · L15 28.1 (7) · L30 26.6 (13) · projected 31.9
- ESPN: active
- **Minutes:** 35.0 min over his last 3 games against 25.5 for the season (+9.5)
- News (03 Dec): Rollins notched 13 points (5-15 FG, 3-10 3Pt), six assists and one block across 33 minutes during Wednesday's 114-103 victory over the Knicks.
- News (01 Dec): Rollins had 21 points (8-18 FG, 5-8 3Pt), seven rebounds, eight assists and one steal in 33 minutes during Monday's 132-125 win over the Spurs.
- **Research:**
  - He played 38 minutes on 28 Nov while Tyler Herro sat, then 34 and 33 as a starter beside Herro. He started on 2 Dec ([NBC, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/mil-starts-rollins-herro-jaquez-kuzma-ware)).
  - Turner is out for six weeks ([ESPN, 30 Nov](https://www.espn.com/nba/story/_/id/50647144/bucks-myles-turner-6-weeks-sprained-mcl-right-knee)), which thins the rotation. Burries has taken the starting job from him before ([Bleacher Report](https://bleacherreport.com/articles/25539200-new-report-card-grades-every-nba-teams-starting-lineup)).
  - **Verdict: nothing new found.** No override.

### Mikal Bridges (NY, SG/SF, free agent)

- Rate **30.8** · role rate 27.5 · season 23.0 (22) · L7 36.3 (3) · L15 29.6 (7) · L30 27.2 (14) · projected 32.8
- ESPN: active
- **Minutes:** 33.7 min over his last 3 games against 28.2 for the season (+5.4)
- News (03 Dec): Bridges posted 16 points (6-22 FG, 4-16 3Pt), three rebounds, two assists, two blocks and two steals across 35 minutes during Wednesday's 114-103 loss to the Bucks.
- News (02 Dec): Bridges amassed 22 points (10-14 FG, 2-5 3Pt), four rebounds and seven assists in 37 minutes during Tuesday's 123-117 loss to the Bulls.
- **Research:**
  - His extra minutes came from absences that are ending. OG Anunoby returned on 29 Nov with no restrictions ([Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/knicks-og-anunoby-returns-four-225900241.html)). Josh Hart was cleared on 2 Dec ([HoopsNightly, 2 Dec](https://hoopsnightly.com/injuries/3121-josh-hart-cleared)).
  - Karl-Anthony Towns (right Achilles soreness) sat on 2 Dec and is day-to-day, with no timetable reported (*ESPN est.* 6 Dec) ([Bleacher Report, 2 Dec](https://bleacherreport.com/articles/25540667-karl-anthony-towns-injured-latest-knicks-stars-status-after-being-ruled-out-vs-bucks)).
  - **Verdict: nothing new found.** No override.

### Bones Hyland (MIN, PG, free agent)

- Rate **30.7** · role rate 34.2 · season 23.3 (23) · L7 39.0 (3) · L15 31.1 (7) · L30 25.5 (14) · projected 17.1
- ESPN: active
- **Minutes:** 23.7 min over his last 3 games against 16.2 for the season (+7.5)
- News (02 Dec): Hyland contributed 16 points (5-13 FG, 3-6 3Pt, 3-6 FT), five rebounds, eight assists and two steals across 22 minutes during Tuesday's 113-104 victory over the Trail Blazers.
- News (30 Nov): Hyland supplied 15 points (5-12 FG, 3-8 3Pt, 2-2 FT), four rebounds and four assists across 24 minutes off the bench during Sunday's 116-98 win over the Kings.
- **Research:**
  - He is still coming off the bench: 32 points in 25 minutes, with the game-winner vs LAC ([ClutchPoints, 3 Dec](https://clutchpoints.com/nba/minnesota-timberwolves/timberwolves-news-bones-hyland-gets-real-on-game-winner-against-former-team-la-clippers)).
  - The minutes come from the injured backcourt:
    - LaMelo Ball (left ankle) is day-to-day, no timetable reported (*ESPN est.* 6 Dec) ([SI, 2 Dec](https://www.si.com/betting/lamelo-ball-injury-update-betting-impact-for-timberwolves-vs-clippers-dec-2)).
    - Edwards (*ESPN est.* 21 Dec) and DiVincenzo (*ESPN est.* 3 Jan) are also out.
  - SI expects his minutes to be cut as the backcourt gets healthier ([SI](https://si.com/nba/timberwolves/onsi/bones-hyland-electric-play-comes-harsh-timberwolves-reality-01m91bnj3ag5)).
  - **Verdict: ESPN confirmed.** No override: the role ends when Ball returns.

### Ousmane Dieng (MIL, SF, free agent)

- Rate **30.3** · role rate 25.3 · season 14.6 (13) · L7 37.7 (3) · L15 37.7 (3) · L30 23.1 (7)
- ESPN: active
- **Minutes:** 27.3 min over his last 3 games against 15.8 for the season (+11.6)
- **Note:** when Jaime Jaquez Jr. is out (Jaime Jaquez Jr. is playing now, so this is not in force): 57 FP in 28 min (Sat 28 Nov) and 43 FP in 31 min (Mon 30 Nov), the two games Jaquez missed with his right ankle. In his 10 games before that he averaged 7.7 FP in about 12 min. Myles Turner (right MCL) was also out in both, so part of the gain is his absence. *(Recorded 02 Dec; ESPN box scores, 28 and 30 Nov (council/gamelog.py).)*
- News (01 Dec): Dieng closed with 17 points (6-10 FG, 3-6 3Pt, 2-4 FT), seven rebounds, seven assists and one steal in 31 minutes during Monday's 132-125 win over the Spurs.
- News (29 Nov): Dieng had 13 points (5-7 FG, 3-5 3Pt), nine rebounds, nine assists, two blocks and one steal in 28 minutes during Saturday's 119-111 victory over the Thunder.
- **Research:**
  - Jaime Jaquez Jr. was cleared on 2 Dec ([NBC, 2 Dec](https://nbcsports.com/fantasy/basketball/jaime-jaquez-jr-ankle-available-wednesday)). Dieng then played 23 minutes for 13 FP (1 game, small sample).
  - His note is **not triggered**: Jaquez is playing. Turner is still out, so only half the condition behind his big games holds.
  - **Verdict: ESPN confirmed.** No override.

### Caleb Wilson (CHI, SF, free agent)

- Rate **30.0** · role rate 26.1 · season 34.9 (10) · L7 — · L15 — · L30 25.0 (2) · projected 34.9
- ESPN: out, ESPN est. 13 Dec (Right Hand, updated 2026-11-12)
- **Minutes:** 23.0 min over his last 3 games against 30.7 for the season (−7.7)
- **Gap:** listed out, and no news in 5 days (ESPN est. 13 Dec)
- News (12 Nov): Wilson is undergoing surgery for a fractured right hand and will miss at least four to six weeks, Shams Charania of ESPN reports.
- News (11 Nov): Wilson won't return to Wednesday's game against the Spurs due to a right hand injury. He'll finish with 15 points (5-7 FG, 2-2 3Pt, 3-3 FT), five rebounds and one steal in 15 minutes.
- **Research:**
  - The team said he would be re-evaluated three weeks after his 12 Nov surgery ([Bulls, 12 Nov](https://www.nba.com/bulls/news/caleb-wilson-medical-update)). No result has been reported.
  - As of 30 Nov he was not doing contact ([Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/bulls-tiago-splitter-provides-injury-000304171.html)). Splitter put the recovery at "probably around five (weeks)" from 11 Nov, which means about 16 Dec ([Heavy, 2 Dec](https://heavy.com/sports/nba/chicago-bulls/caleb-wilson-injury-news-return-nears/)).
  - The minutes flag is stale: it comes from his 15-minute injury exit.
  - **Verdict: ESPN corrected. Override:** `return 2026-12-16` (*ESPN est.* 13 Dec).

### CJ McCollum (ATL, PG/SG, free agent)

- Rate **33.8** · season 28.9 (14) → 30.8 (13) · L7 — · L15 — · L30 30.0 (5) → 36.2 (4) · projected 32.4
- ESPN: out, ESPN est. 19 Dec (Left Calf Strain, updated 2026-11-17)
- **Gap:** listed out, and no news in 5 days (ESPN est. 19 Dec)
- News (17 Nov): McCollum (calf) will miss at least four weeks, per Brad Rowland of the Locked On Podcast Network.
- News (16 Nov): McCollum closed Sunday's 113-106 victory over the Bucks with 20 points (5-10 FG, 1-3 3Pt, 9-9 FT), four rebounds, two assists and four steals across 30 minutes.
- **Research:**
  - Left calf strain. The Hawks said on 17 Nov he would be re-evaluated in about four weeks, which is about 15 Dec ([NBC Sports, 17 Nov](https://www.nbcsports.com/nba/news/rough-hawks-injury-news-cj-mccollum-out-4-weeks-calf-strain-asa-newell-likely-out-for-season-toe)).
  - He hopes to be "back on the court jumping and shooting Monday, Dec. 7" ([Yahoo/Roundtable, 5 Dec](https://sports.yahoo.com/nba/articles/hawks-cj-mccollum-hopes-resume-014140134.html)). So he misses the Cup semifinal.
  - **Verdict: ESPN confirmed (roughly). Override:** `return 2026-12-16` (*ESPN est.* 19 Dec). The date is a floor, not a clearance.

### Jaren Jackson Jr. (UTAH, PF/C, free agent)

- Rate **33.5** · season 27.0 (4) → 32.3 (3) · L7 — · L15 — · L30 — · projected 38.1
- ESPN: out, ESPN est. 14 Dec (Right Knee, updated 2026-10-27)
- **Gap:** listed out, and no news in 5 days (ESPN est. 14 Dec)
- News (27 Oct): Jackson has been diagnosed with a torn MCL in his right knee and will be sidelined for 6-to-8 weeks, per Shams Charania of ESPN.
- News (26 Oct): Jackson has been ruled out for the rest of Monday's game against the Grizzlies due to a right knee injury.
- **Research:**
  - Torn right MCL, no surgery. The Jazz said on 27 Oct he would be re-evaluated in six weeks, which is about 8 Dec ([KSL, 27 Oct](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523)).
  - He was listed out on 3 Dec @POR ([iHeart, 3 Dec](https://ripcityradio.iheart.com/content/2026-12-03-jazz-vs-trail-blazers-injury-report-dec-3/)). No news of practice.
  - **Verdict: nothing new found. Override:** `return 2026-12-09` kept as a floor (*ESPN est.* 14 Dec).

## Opponents: this week and next

### Keyonte George (UTAH, PG/SG, Cream Abdul-Yammar)

- Rate **36.5** · role rate 41.6 · season 35.8 (22) · L7 39.7 (3) · L15 32.3 (7) · L30 36.3 (14) · projected 36.8
- ESPN: active
- **Minutes:** 39.7 min over his last 3 games against 34.2 for the season (+5.5)
- News (04 Dec): George accumulated 19 points (5-13 FG, 1-4 3Pt, 8-8 FT), three rebounds and three assists over 40 minutes during Thursday's 118-109 loss to the Trail Blazers.
- News (02 Dec): George notched 18 points (6-13 FG, 2-5 3Pt, 4-5 FT), four rebounds, five assists and four steals in 40 minutes during Tuesday's 114-110 win over the Warriors.
- **Research:**
  - His 40-minute games come from the Jazz's frontcourt injuries:
    - Lauri Markkanen (hand fractures) is to be re-evaluated about 9 Dec ([Jazz, 11 Nov](https://www.nba.com/jazz/news/lauri-markkanen-injury-update)). *ESPN est.* 4 Jan.
    - Jaren Jackson Jr. (MCL tear) has no timetable reported. *ESPN est.* 14 Dec.
  - Both are out Sun 6 vs MIL ([iHeart, 5 Dec](https://foxsports1070.iheart.com/content/2026-12-05-bucks-vs-jazz-predictions-odds-stats-dec-6)).
  - New signing Cam Thomas could take some minutes.
  - **Verdict: ESPN confirmed.** No override. His heavy minutes last at least until about 9–14 Dec. He is Cream Abdul-Yammar's player next week.

### Dejounte Murray (PHX, PG/SG, Cream Abdul-Yammar)

- Rate **23.5** · role rate 24.0 · season 30.6 (9) · L7 — · L15 — · L30 14.5 (4) · projected 39.0
- ESPN: out, ESPN est. 06 Dec (Ankle, updated 2026-12-03)
- **Minutes:** 24.7 min over his last 3 games against 31.4 for the season (−6.8)
- News (03 Dec): The Pelicans traded Murray (ankle), a second-round pick and a second-round pick swap to Phoenix on Wednesday in exchange for Jalen Green (illness), Shams Charania of ESPN reports.
- News (13 Nov): Murray (ankle) is out for Friday's game against Memphis.
- **Research:**
  - He has had no on-court practice as of 4 Dec, and coach Ott wants him to play against contact in practice first ([Arizona Sports, 4 Dec](https://arizonasports.com/nba/phoenix-suns/dejounte-murray-suns-debut-hold)).
  - Gambadoro: if he isn't ready for Sun 6 @HOU, he debuts Thu 10 vs OKC ([Arizona Sports, 3 Dec](https://arizonasports.com/nba/phoenix-suns/dejounte-murray-debut-suns)). He is listed out Sun 6.
  - He is to share minutes with Gillespie at first and "eventually starts" ([BasketballNews, 3 Dec](https://www.basketballnews.com/news/basketballnews-nba-active-news-phoenix-suns-insider-gives-update-on-dejounte-murrays-debut-after-new-orleans-pelicans-trade-for-jalen-green/)).
  - **Verdict: ESPN corrected. Override:** `return 2026-12-10`, which replaces the 6 Dec row and the `team` row (*ESPN est.* 6 Dec). Next week he is Cream's player, with Thu 10 and Sat 12.

## Other rosters: injury flags only

### Stephen Curry (GS, PG, Lauri Birds)

- Rate **48.7** · season 44.4 (10) → 49.2 (9) · L7 — · L15 — · L30 37.8 (4) → 50.0 (3) · projected 43.0
- ESPN: out, ESPN est. 07 Dec (Right Abdomen, updated 2026-11-30)
- **Injury:** ESPN est. 07 Dec (Out, Right Abdomen, updated 30 Nov), but the news said on 30 Nov: "Curry hasn't played since Nov. 11 due to an oblique abdominal tear, though he's progressing in his recovery and may need to miss just one more game."
- News (30 Nov): Curry is expected to join the Warriors in full practices at the end of the week and could return as soon as next Monday against the Pelicans, Nick Friedell of The Athletic reports.
- News (29 Nov): Curry (abdomen) told reporters he expects to return to play next week, Brett Siegel of ClutchPoints.com reports.
- **Research:**
  - He is still targeting Mon 7 Dec @NO. He came out of Friday's controlled scrimmage "fine". Curry said a setback would push his return to 10 Dec vs DEN ([Yardbarker, 4 Dec](https://www.yardbarker.com/nba/articles/warriors_steph_curry_practices_on_target_for_return_monday_at_pelicans/s1_17045_44665458); [Yahoo, 4 Dec](https://sports.yahoo.com/nba/articles/steve-kerr-stephen-curry-latest-231851702.html)).
  - **Verdict: ESPN confirmed** (*ESPN est.* 7 Dec). No override. His minutes are likely to be managed.

### Jaylen Brown (PHI, SG/SF, Snow Time Lakers)

- Rate **40.7** · season 38.5 (16) → 40.7 (15) · L7 — · L15 22.5 (2) → 40.0 (1) · L30 35.8 (8) → 40.1 (7) · projected 38.6
- ESPN: out, ESPN est. 12 Dec (Left Hamstring, updated 2026-12-03)
- **Injury:** ESPN est. 12 Dec (Out, Left Hamstring, updated 03 Dec), but the news said on 03 Dec: "He's been participating in individual drills, though the Sixers have yet to provide a firm timeline for his return after he underwent an MRI on Friday to rule out a new injury or re-aggravation."
- News (03 Dec): Brown (hamstring) is outfor Friday's game against Atlanta.
- News (02 Dec): Brown (hamstring) has been ruled out for Wednesday's game against Denver.
- **Research:**
  - He was out on 4 Dec @ATL with "left hamstring injury management", his 5th straight absence ([NBA injury report, 4 Dec](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-04_07_00PM.pdf)).
  - Nurse said he is "getting closer to returning" but gave no timetable ([ClutchPoints, 4 Dec](https://clutchpoints.com/nba/philadelphia-76ers/76ers-vs-hawks-injury-report-jaylen-brown-returning-nba-cup-quarterfinals)).
  - Philadelphia's next game is Sat 12 vs ORL.
  - **Verdict: nothing new found** (*ESPN est.* 12 Dec). No override.

### Evan Mobley (CLE, PF/C, Matt Wright's Foxies)

- Rate **36.6** · season 39.9 (12) · L7 — · L15 — · L30 31.8 (4) · projected 43.3
- ESPN: out, ESPN est. 10 Dec (Left Toe Sprain, updated 2026-11-30)
- **Injury:** ESPN est. 10 Dec (Out, Left Toe Sprain, updated 30 Nov), but the news said on 30 Nov: "Mobley (toe) has been cleared for full basketball activities and is expected to progress toward a return to play over the next 1-2 weeks."
- News (30 Nov): Mobley (toe) has been cleared for full basketball activities and is expected to progress toward a return to play over the next 1-2 weeks.
- News (16 Nov): Mobley will receive treatment and participate in rehab after the team confirmed a diagnosis of a left great toe sprain, and he'll be re-evaluated in the next 7-to-10 days.
- **Research:**
  - The Cavs said on 30 Nov he would return "over the next 1-2 weeks" ([Yahoo, 1 Dec](https://sports.yahoo.com/nba/articles/cavs-evan-mobley-receives-promising-210823840.html)).
  - He is listed out (toe) for Sun 6 vs ORL ([Yahoo/Field Level Media, 5 Dec](https://sports.yahoo.com/nba/articles/orlando-takes-road-win-streak-070347648.html)). His first possible game is Thu 10 @MIA.
  - **Verdict: ESPN confirmed. Override:** `return 2026-12-07` kept, with its source refreshed (*ESPN est.* 10 Dec).

### Brandon Ingram (LAC, SF/PF, Melbourne poopoo)

- Rate **33.9** · season 30.2 (5) · L7 40.0 (2) · L15 30.2 (5) · L30 30.2 (5) · projected 38.5
- ESPN: day-to-day, ESPN est. 06 Dec (Achilles, updated 2026-12-03)
- **Injury:** ESPN est. 06 Dec (Day-To-Day, Achilles, updated 03 Dec), but the news said on 02 Dec: "Ingram has been struggling with his shot to begin the year, but some rust should be expected given that he missed all of training camp and the preseason while recovering from a partially torn Achilles and heel surgery."
- News (02 Dec): Ingram (Achilles) is out for Wednesday's game against Minnesota, per NBA writer Justin Russo.
- News (02 Dec): Ingram logged 18 points (6-16 FG, 4-6 3Pt, 2-3 FT), six rebounds, nine assists, two blocks and four steals over 34 minutes during Tuesday's 104-94 win over the Suns.
- **Research:**
  - He sat the second night of the 2 Dec back-to-back with "right heel injury management" ([RotoWire, 2 Dec](https://www.rotowire.com/basketball/headlines/brandon-ingram-injury-sitting-out-wednesday-542104)). He was upgraded to day-to-day, with an expected return of 6 Dec ([HoopsNightly, 3 Dec](https://hoopsnightly.com/injuries/3159-brandon-ingram-day-to-day)).
  - **Verdict: ESPN confirmed** (*ESPN est.* 6 Dec). No override: the Clippers have no back-to-back before 20 Dec.

## Sources

- ESPN fantasy player news (`site.api.espn.com/apis/fantasy/v2/games/fba/news/players`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-12-05 18:38 UTC.

**Research (checked Sat 5 Dec 2026, US time):**

- [Yahoo/Lindy's, 1 Dec](https://sports.yahoo.com/nba/articles/bucks-brutal-myles-turner-injury-170900146.html)
- [CBS, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/bucks-kelel-ware-starting-monday/)
- [NBA.com, 2 Dec](https://www.nba.com/hornets/news/coby-white-rounding-into-form-as-hornets-head-into-december)
- [Hoops Rumors, 20 Nov](https://www.hoopsrumors.com/2026/11/hornets-notes-white-james-allen-steinbach.html)
- [ClutchPoints, 4 Dec](https://clutchpoints.com/nba/portland-trail-blazers/blazers-news-scoot-henderson-confidence-boost-micah-nori-praise)
- [Yahoo, 5 Dec](https://sports.yahoo.com/nba/articles/portland-trail-blazers-damian-lillard-044548684.html)
- [ClutchPoints, 4 Dec](https://clutchpoints.com/nba/portland-trail-blazers/blazers-news-damian-lillard-already-ruled-out-nba-cup-clash-grizzlies)
- [Grizzlies, 23 Nov](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49)
- [Roundtable, 5 Dec](https://roundtable.io/sports/nba/grizzlies/news/grizzlies-rule-out-cameron-boozer-jerami-grant-vs-blazers)
- [ClutchPoints, 4 Dec](https://clutchpoints.com/nba/memphis-grizzlies/grizzlies-news-memphis-6-players-nba-cup-clash-blazers)
- [iHeart injury report, 5 Dec](https://550thezone.iheart.com/content/2026-12-05-grizzlies-vs-trail-blazers-injury-report-dec-5/)
- [RotoWire, 8 Nov](https://www.rotowire.com/basketball/headlines/kon-knueppel-injury-practicing-in-g-league-536714)
- [SI, 30 Nov](https://www.si.com/nba/hornets/onsi/hornets-look-to-snap-seven-game-losing-streak-during-matchup-with-washington-)
- [NBC, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/pacers-start-smith-nembhard-aaron-siakam-zubac)
- [Yahoo/Roundtable, 4 Dec](https://sports.yahoo.com/nba/articles/pacers-lose-key-role-player-192623921.html)
- [Yahoo, 5 Dec](https://sports.yahoo.com/nba/articles/3-biggest-takeaways-sixers-following-103111474.html)
- [Wisevoter, 4 Dec](https://wisevoter.com/world/us/pa/philadelphia/2026/12/05/sixers-sit-brown-wade-nba-cup-atlanta)
- [NBC, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/rudy-gobert-has-been-ruled-out-against-clippers)
- [NBC, 3 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-03/joan-beringer-posts-21-12-4-1-2-line-vs-clippers)
- [HoopsNightly, 5 Dec](https://hoopsnightly.com/games/2026-12-06-lac-at-min)
- [CBS/RotoWire, 5 Dec](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-practicing-but-wont-play-monday/)
- [NBC, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/mil-starts-rollins-herro-jaquez-kuzma-ware)
- [ESPN, 30 Nov](https://www.espn.com/nba/story/_/id/50647144/bucks-myles-turner-6-weeks-sprained-mcl-right-knee)
- [Bleacher Report](https://bleacherreport.com/articles/25539200-new-report-card-grades-every-nba-teams-starting-lineup)
- [Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/knicks-og-anunoby-returns-four-225900241.html)
- [HoopsNightly, 2 Dec](https://hoopsnightly.com/injuries/3121-josh-hart-cleared)
- [Bleacher Report, 2 Dec](https://bleacherreport.com/articles/25540667-karl-anthony-towns-injured-latest-knicks-stars-status-after-being-ruled-out-vs-bucks)
- [ClutchPoints, 3 Dec](https://clutchpoints.com/nba/minnesota-timberwolves/timberwolves-news-bones-hyland-gets-real-on-game-winner-against-former-team-la-clippers)
- [SI, 2 Dec](https://www.si.com/betting/lamelo-ball-injury-update-betting-impact-for-timberwolves-vs-clippers-dec-2)
- [SI](https://si.com/nba/timberwolves/onsi/bones-hyland-electric-play-comes-harsh-timberwolves-reality-01m91bnj3ag5)
- [NBC, 2 Dec](https://nbcsports.com/fantasy/basketball/jaime-jaquez-jr-ankle-available-wednesday)
- [Bulls, 12 Nov](https://www.nba.com/bulls/news/caleb-wilson-medical-update)
- [Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/bulls-tiago-splitter-provides-injury-000304171.html)
- [Heavy, 2 Dec](https://heavy.com/sports/nba/chicago-bulls/caleb-wilson-injury-news-return-nears/)
- [NBC Sports, 17 Nov](https://www.nbcsports.com/nba/news/rough-hawks-injury-news-cj-mccollum-out-4-weeks-calf-strain-asa-newell-likely-out-for-season-toe)
- [Yahoo/Roundtable, 5 Dec](https://sports.yahoo.com/nba/articles/hawks-cj-mccollum-hopes-resume-014140134.html)
- [KSL, 27 Oct](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523)
- [iHeart, 3 Dec](https://ripcityradio.iheart.com/content/2026-12-03-jazz-vs-trail-blazers-injury-report-dec-3/)
- [Jazz, 11 Nov](https://www.nba.com/jazz/news/lauri-markkanen-injury-update)
- [iHeart, 5 Dec](https://foxsports1070.iheart.com/content/2026-12-05-bucks-vs-jazz-predictions-odds-stats-dec-6)
- [Arizona Sports, 4 Dec](https://arizonasports.com/nba/phoenix-suns/dejounte-murray-suns-debut-hold)
- [Arizona Sports, 3 Dec](https://arizonasports.com/nba/phoenix-suns/dejounte-murray-debut-suns)
- [BasketballNews, 3 Dec](https://www.basketballnews.com/news/basketballnews-nba-active-news-phoenix-suns-insider-gives-update-on-dejounte-murrays-debut-after-new-orleans-pelicans-trade-for-jalen-green/)
- [Yardbarker, 4 Dec](https://www.yardbarker.com/nba/articles/warriors_steph_curry_practices_on_target_for_return_monday_at_pelicans/s1_17045_44665458)
- [Yahoo, 4 Dec](https://sports.yahoo.com/nba/articles/steve-kerr-stephen-curry-latest-231851702.html)
- [NBA injury report, 4 Dec](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-04_07_00PM.pdf)
- [ClutchPoints, 4 Dec](https://clutchpoints.com/nba/philadelphia-76ers/76ers-vs-hawks-injury-report-jaylen-brown-returning-nba-cup-quarterfinals)
- [Yahoo, 1 Dec](https://sports.yahoo.com/nba/articles/cavs-evan-mobley-receives-promising-210823840.html)
- [Yahoo/Field Level Media, 5 Dec](https://sports.yahoo.com/nba/articles/orlando-takes-road-win-streak-070347648.html)
- [RotoWire, 2 Dec](https://www.rotowire.com/basketball/headlines/brandon-ingram-injury-sitting-out-wednesday-542104)
- [HoopsNightly, 3 Dec](https://hoopsnightly.com/injuries/3159-brandon-ingram-day-to-day)
