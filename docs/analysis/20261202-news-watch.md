# News watch: 02 Dec 2026

- Generated 2026-12-02 07:16 UTC by `council/news_watch.py`. This is **data, not a verdict**: each flag is a question for the research step.
- **Scope:** 14 on our roster, 50 free agents and waiver players (the top 40 by rate, and injured ones worth 25+ FP/g last season or on projection), and 98 on other teams' rosters (injury flags only, except this week's and next week's opponents: Dr White Slong, Cream Abdul-Yammar). News is ESPN's fantasy feed (RotoWire's notes); role, minutes and rest read the last 4 days.
- **Flags:** 28 players. *injury*: ESPN's label or date disagrees with the news; *role*: into or out of the starting lineup; *minutes*: last 3 games 5+ min off the season, or a minutes limit; *rest*: a back-to-back in the next 7 days with a rest signal; *gap*: out with no date, or no news in 5 days.
- **Rate** is the weighted, outlier-adjusted rate (`council/gamelog.py`). **Role rate** is FP per minute this season (outliers out) times his minutes in the new role. The plans use it only once the research confirms the role and records it in `council/news_overrides.csv`.

## What changed for us

Changes since yesterday's run (1 Dec, about 07:20 UTC). Today's official reports: [NBA injury report, 2 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_00AM.pdf), plus the [2:15 AM ET update](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf).

- **Roster moves recorded (ESPN sync, 2 Dec):** Saddiq Bey dropped, Rui Hachimura added; Jaylin Jenkins dropped, Dominick Barlow added. No moves since.
- **Override rows changed:**
  - Removed, all expired: Maxime Raynaud's return row, Buddy Hield's role row and Zach Edey's sit row.
  - New: Scotty Pippen Jr., back 8 Dec at the earliest. He has a lumbar disc herniation and is week-to-week (no timetable reported; *ESPN est.* 12 Dec).
  - Kept, with refreshed notes:
    - Dejounte Murray: back 6 Dec at the earliest. Out again Wed vs LAL, and Yahoo calls a trade "not close" (*ESPN est.* 7 Dec).
    - Jock Landale: back 7 Dec (*ESPN est.* 4 Dec).
    - Jaren Jackson Jr.: back 9 Dec (*ESPN est.* 14 Dec).
    - Jerami Grant: back 8 Dec (*ESPN est.* 12 Dec).
    - Kon Knueppel: back 7 Dec (*ESPN est.* 12 Dec).
    - Kel'el Ware: role 29 through 15 Dec.
- **Triggered note:** **Ousmane Dieng** scored 57 and 43 FP in the two games Jaime Jaquez Jr. missed. Myles Turner was out in both games too. Jaquez is questionable Wed vs NY (right ankle; no timetable reported; *ESPN est.* 2 Dec). If he plays, the note stops applying.
- **Our players:**
  - **Jamal Murray** and **Paul George** are off Wednesday's report. Both sat the second night of a back-to-back on Mon 30, and neither team has another back-to-back this week.
  - **Kel'el Ware** stays Milwaukee's starting center. Turner is re-evaluated in six weeks ([ESPN, 30 Nov](https://www.espn.com/nba/story/_/id/50647144/bucks-myles-turner-6-weeks-sprained-mcl-right-knee); *ESPN est.* 12 Jan), so the role row holds.
  - **Jalen Smith** started Tue vs NY and played 31 min ([NBC Sports/Rotoworld, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/bulls-start-giddey-hield-okoro-buzelis-smith)).
  - **Dominick Barlow** started Tue for Jaylen Brown and scored 43 FP in 30 min.
    - Brown (left hamstring) could return "at some point this week", Wed vs DEN or Fri @ATL, per ESPN's Kris Rhim ([Heavy via Yahoo, 2 Dec](https://sports.yahoo.com/nba/articles/jaylen-brown-76ers-return-timeline-010057447.html); *ESPN est.* 2 Dec).
    - Philadelphia has not said whether Barlow plays Wednesday, the second night of a back-to-back. No role row.
  - **Cade Cunningham** (right knee tendinopathy) is questionable Wed vs MEM after missing four straight games ([RotoWire, 1 Dec](https://www.rotowire.com/basketball/headlines/cade-cunningham-injury-questionable-to-suit-up-wednesday-541922); no timetable reported; *ESPN est.* 2 Dec). Kevin Huerter and Paul Reed are questionable too.
  - **Jalen Duren** is out Wed (right hamstring strain; no timetable reported; *ESPN est.* 13 Dec). He moves to IR when Kawhi Leonard returns (left knee inflammation; no timetable reported; *ESPN est.* 7 Dec).
  - **Trey Murphy III** is probable Wed vs LAL (bilateral patellar tendinopathy; *ESPN est.* 2 Dec).
  - **Coby White** is off the Wed @BOS report. Dennis Schröder and Knueppel are out, so his minutes hold. This is Charlotte's only game this week, and the plan drops him after it.
- **Targets:**
  - **Isaiah Joe:** all four games in his L7 of 45.5 came after Cunningham's last game (Sun 22 Nov): 31, 37, 42 and 72 FP in 27–33 min. In his three games before that he played 16–26 min. If Cunningham returns Wed, Joe's Saturday value falls (`council/gamelog.py`).
  - **Aday Mara** is cleared for Wed vs BKN ([NBC Sports, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/aday-mara-shin-removed-from-injury-report)). The talk of a minutes limit is RotoWire's guess. His role row (27 min) runs through 5 Dec.
  - **Matas Buzelis** started Tue. **Tre Jones** is back on the bench now that Josh Giddey has returned.
  - **Buddy Hield** played only 17 min Tue (9 FP); Jaden Hawkins played 31. Norman Powell (right hamstring; no timetable reported; *ESPN est.* 3 Dec) has missed five straight games.
  - **Mikal Bridges** scored 46 FP in 37 min with Josh Hart out. Hart has left calf tightness (no timetable reported; *ESPN est.* 2 Dec).
  - **Caleb Wilson** is out and re-evaluated 3 Dec, with a 10–24 Dec return reported (*ESPN est.* 13 Dec).
  - **Zach Edey** is likely to play Wed @DET (*ESPN est.* 2 Dec).
  - **Ryan Rollins** is still starting (Cream Abdul-Yammar).
- **Dr White Slong (this week's opponent):**
  - **Paolo Banchero** is out Wed @DAL. Sun 6 @CLE is his first possible game ([Orlando Sentinel via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/magic-star-paolo-banchero-schedule-182500068.html); no timetable reported; *ESPN est.* 6 Dec).
  - **Nickeil Alexander-Walker** played through his illness. Atlanta has not filed its report for Wednesday, the second night of a back-to-back.
  - **Ja Morant** keeps starting ([NBC Sports/Rotoworld, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/ja-morant-limited-to-12-points-vs-timberwolves)). Damian Lillard is out (no timetable reported; *ESPN est.* 3 Dec).
- **Other rosters:**
  - **Victor Wembanyama** returns Wed (Cream Abdul-Yammar, next week's opponent).
  - **Keyonte George** is playing 38–40 min because of Utah's injuries.
  - **Stephen Curry** is targeting Mon 7 @NO (*ESPN est.* 7 Dec).
  - **Dylan Harper** is active.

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
- **Research:**
  - Injury: he sat Mon 30 vs DET, the second night of Denver's back-to-back, for left knee injury management. It was his first absence of the season, and Braun and DeRozan sat too. He is now off the injury report for Wed 2 vs PHI ([NBC Sports/Rotoworld, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/jamal-murray-knee-removed-from-injury-report); [CBS/RotoWire, 1 Dec](https://www.cbssports.com/fantasy/basketball/news/nuggets-jamal-murray-absent-from-injury-report-541914/)). The official report for Wed 2 lists only Braun (questionable, illness), Spencer Jones and three G League players for DEN ([NBA injury report, 2 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_00AM.pdf)). DEN plays Wed 2 and Sun 6 and has no back-to-back through 16 Dec, so the next rest spot is not this week.
  - Form: L7 38.0 (3) is 10.3 under his season 48.3 (18) → 50.7 (17). The reason is shooting: 6-17 FG on 24 Nov and 7-19 (0-5 3PT) on 29 Nov, with normal minutes (34–36). L15 45.9 (7), L30 48.5 (13), rate 44.5.
  - **Expected return:** cleared for Wed 2 vs PHI. *ESPN est.* none (ESPN lists him active).
  - **Verdict:** ESPN confirmed. ESPN lists him active, and the news agrees: a one-game injury-management rest, now over.

### Paul George (BOS, SF/PF, us)

- Rate **33.3** · season 38.5 (17) · L7 28.7 (3) · L15 33.3 (6) · L30 36.5 (12) · projected 38.5
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 30 Nov: "George (rest) has been ruled out for Monday's game against the Mavericks, Justin Turpin of WEEI.com reports."
- News (01 Dec): George (rest) is available for Wednesday's game against the Hornets.
- News (30 Nov): George (rest) has been ruled out for Monday's game against the Mavericks, Justin Turpin of WEEI.com reports.
- **Research:**
  - Injury/rest: he sat Mon 30 vs DAL as rest on the second night of a back-to-back and is off the report for Wed 2 vs CHA ([NBC Sports/Rotoworld, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/paul-george-off-injury-report-vs-charlotte); [CBS/RotoWire, 1 Dec](https://www.cbssports.com/fantasy/basketball/news/celtics-paul-george-cleared-from-injury-report/)). The official report for Wed 2 lists only two two-way players for BOS ([NBA injury report, 2 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_00AM.pdf)). Pattern: all three of his absences came on the second night of a back-to-back, including 2 Nov ([Yahoo, 2 Nov](https://sports.yahoo.com/articles/paul-george-rest-191654371.html)). BOS plays Wed 2 and Sat 5 this week with no back-to-back. The next one is 13–14 Dec, so expect him to sit Mon 14 (not announced, so no row).
  - Form: L7 28.7 (3) is 9.8 under his season 38.5 (17). The reasons are poor shooting (3-8 FG on 27 Nov, 4-13 on 29 Nov) and lighter minutes (29 and 26). L15 33.3 (6), L30 36.5 (12), rate 33.3.
  - **Expected return:** available Wed 2 vs CHA. *ESPN est.* none (ESPN lists him active).
  - **Verdict:** ESPN confirmed. It was scheduled back-to-back rest and he plays both games this week.

### Kel'el Ware (MIL, C, us)

- Rate **39.4** · role rate 37.0 · season 28.8 (22) · L7 52.0 (4) · L15 38.9 (8) · L30 28.6 (16) · projected 33.8
- ESPN: active
- **Role:** started 1 of his last 2 games after 2 of 20 before; 26.0 min in his starts, against 20.2 for the season
- **Minutes:** 26.7 min over his last 3 games against 20.2 for the season (+6.4)
- News (30 Nov): Ware tallied 20 points (7-13 FG, 2-3 3Pt, 4-4 FT), 11 rebounds, five assists, two steals and two blocks over 29 minutes in Monday's 132-125 win over the Spurs.
- News (30 Nov): Ware is starting Monday's game against the Spurs.
- **Research:**
  - Role/minutes: unchanged since 1 Dec. He is the starting C while Myles Turner (sprained right MCL) is out. The Bucks will re-evaluate Turner in six weeks ([ESPN, 30 Nov](https://www.espn.com/nba/story/_/id/50647144/bucks-myles-turner-6-weeks-sprained-mcl-right-knee); *ESPN est.* 12 Jan), and Ware moves into "an everyday starting role" ([Lindy's Sports via Yahoo, 1 Dec](https://sports.yahoo.com/nba/articles/bucks-brutal-myles-turner-injury-170900146.html)). Turner is listed out for Wed 2 vs NYK and Ware is not listed ([NBA injury report, 2 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_00AM.pdf)). MIL did not play Tue 1, and no coach has given a minutes figure. He played 31 and 29 min in the two games since Turner went down.
  - Form: L7 52.0 (4) is 23.2 over his season 28.8 (22) because of the minutes (Turner out). L15 38.9 (8), L30 28.6 (16), rate 39.4, role rate 37.0 ‡ at 29 min.
  - **Verdict:** ESPN confirmed (active). The starting role holds until Turner returns. Keep the existing role row (29 min to 15 Dec), shown again below.
  - Override proposed: role 29

### Jalen Smith (CHI, PF/C, us)

- Rate **37.1** · season 36.8 (17) → 38.4 (16) · L7 32.0 (2) · L15 42.0 (6) · L30 39.2 (11) → 42.1 (10) · projected 22.4
- ESPN: active
- **Role:** news on 28 Nov: "Smith is in the starting lineup for Saturday's game against the Pacers."
- News (28 Nov): Smith is in the starting lineup for Saturday's game against the Pacers.
- News (28 Nov): Smith is available for Saturday's game against the Pacers.
- **Research:**
  - Role: not a role change. He has started every game he has played, and Claxton started only Wed 25, when Smith was ill. He started again Tue 1 vs NY with Giddey, Hield, Okoro and Buzelis ([NBC Sports/Rotoworld, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/bulls-start-giddey-hield-okoro-buzelis-smith)), and played 31 min for 40 FP. He was off Chicago's report for that game ([NBA injury report, 1 Dec 11:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_11_30PM.pdf)). CHI's report for Thu 3 vs CLE is not yet submitted.
  - Form: L7 32.0 (2) is a small sample (noise), 4.8 under his season 36.8 (17) → 38.4 (16). L15 42.0 (6), L30 39.2 (11) → 42.1 (10), rate 37.1.
  - **Verdict:** ESPN confirmed. He is the active starting C for Thu 3; unchanged since 1 Dec apart from Tuesday's start.

### Dominick Barlow (PHI, PF/C, us)

- Rate **33.3** · role rate 42.2 · season 32.0 (5) · L7 38.0 (3) · L15 32.0 (5) · L30 32.0 (5)
- ESPN: active
- **Role:** started 2 of his last 2 games after 0 of 3 before; 24.0 min in his starts, against 18.2 for the season
- News (01 Dec): Barlow (back) is available and starting in Tuesday's game against the Grizzlies.
- News (30 Nov): Barlow (back) is listed as probable for Tuesday's game against Memphis.
- **Research:**
  - Role: he started Tue 1 vs MEM at forward for Jaylen Brown in a lineup of Maxey, Edgecombe, LeBron, Barlow and Embiid ([NBC Sports/Rotoworld, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/sixers-to-start-maxey-vj-lebron-barlow-embiid)). He had a season-high 16 points and 8 rebounds ([Inquirer, 1 Dec](https://www.inquirer.com/sixers/sixers-grizzlies-score-highlights-lebron-james-tyrese-maxey-20261201.html)), with 30 min and 43 FP. The start depends on Brown's absence. Brown (left hamstring) could return "at some point this week", Wed 2 vs DEN or Fri 4 at ATL, per ESPN's Kris Rhim ([Heavy via Yahoo, 2 Dec](https://sports.yahoo.com/nba/articles/jaylen-brown-76ers-return-timeline-010057447.html); *ESPN est.* 2 Dec). No source calls the role ongoing, so there is no role row. Dean Wade (left hamstring; no timetable reported, *ESPN est.* 2 Dec) was also out Tue.
  - Rest: he was "available" Tue for low-back injury management ([NBA injury report, 1 Dec 11:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_11_30PM.pdf)). PHI's report for Wed 2 (second night of the back-to-back) was "NOT YET SUBMITTED" at 2:00 AM ET ([NBA injury report, 2 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_00AM.pdf)), and the team has said nothing about Wednesday. He sat the second night of his only earlier back-to-back (Sat 28 at HOU). Wed 2 is a real risk, but no sit is announced.
  - Form: L7 38.0 (3), L15/L30/season 32.0 (5) (early return: L15 and L30 equal the season), rate 33.3, role rate 42.2.
  - **Expected return:** active, played Tue 1. Wed 2 is unannounced (back management). *ESPN est.* none (ESPN lists him active).
  - **Verdict:** ESPN confirmed. The start is real while Brown is out, but it can end Wed 2 or Fri 4, and Wednesday's back-to-back status is unannounced.

### Coby White (CHA, PG/SG, us)

- Rate **37.1** · role rate 33.2 · season 26.2 (12) · L7 48.0 (3) · L15 39.5 (6) · L30 26.2 (12) · projected 32.9
- ESPN: active
- **Minutes:** 29.0 min over his last 3 games against 23.1 for the season (+5.9)
- News (30 Nov): White totaled 32 points (11-20 FG, 7-12 3Pt, 3-4 FT), two rebounds and two assists in 31 minutes during Monday's 115-103 win over Washington.
- News (28 Nov): White posted 37 points (12-18 FG, 5-9 3Pt, 8-9 FT), three rebounds, four assists, three steals and one block across 31 minutes during Saturday's 118-116 loss to the Nets.
- **Research:**
  - Minutes: unchanged since 1 Dec. He played 31 min in each of his last two games (37 pts at BKN on 28 Nov, 32 pts with 7 threes vs WSH on 30 Nov) ([NBC Sports/Rotoworld, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/coby-white-drops-game-high-32-points-vs-wizards)). No Hornets source has said the minutes limit is lifted or given a minutes figure. Rotoworld's restriction notes are all from before 25 Nov ([NBC Sports player page](https://www.nbcsports.com/nba/coby-white/00000188-9cf1-da6b-abd8-fcfd6bf901ba/news)).
  - He is not on Charlotte's report for Wed 2 @BOS. Schröder (left hamstring strain) and Knueppel (left hamstring strain) are both out ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)). Schröder's two-week re-evaluation from 8 Nov ([Yardbarker/Hornets PR, 8 Nov](https://www.yardbarker.com/nba/articles/hornets_announce_hamstring_injuries_for_kon_knueppel_dennis_schroder/s1_13132_44534366)) has passed with no update. While both guards sit, White's 29–31 min should hold.
  - L7 48.0 (3) is 21.8 over his season 26.2 (12). The gap comes from his minutes rising from about 25 to 31 and his hot shooting (72 and 40 FP).
  - **Verdict:** ESPN confirmed (active). The restriction looks effectively over, but no team source gives his minutes, so no row.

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
  - Injury and gap: he is out Wed 2 vs LAL with a left ankle sprain ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)). The Pelicans "are still looking for a trade for Dejounte Murray, but that is not close" ([Yahoo Sports, 1 Dec](https://sports.yahoo.com/nba/articles/nba-trade-rumors-2026-27-232039086.html)). He "almost certainly won't ever wear a Pelicans uniform again" (Rod Walker via [Bleacher Report, 22 Nov](https://bleacherreport.com/articles/25536410-dejounte-murray-hasnt-been-pelicans-arena-trade-request-latest-nba-rumors-suns-talks)).
  - Minutes: the flag comes from his 8–11 Nov games and doesn't matter while he sits.
  - **Expected return:** no timetable reported. He sits until he is traded, and no trade is close. *ESPN est.* 7 Dec.
  - **Verdict:** nothing new found. The existing floor (6 Dec, 7 days after his 29 Nov out listing) has not passed, so the row stays as it is with the 2 Dec listing added.
  - Override proposed: return 2026-12-06

### Jock Landale (ATL, C, free agent)

- Rate **19.6** · season 16.8 (9) → 18.9 (8) · L7 — · L15 — · L30 18.0 (2)
- ESPN: out, ESPN est. 04 Dec (Right Toe Sprain, updated 2026-11-30)
- **Injury:** ESPN est. 04 Dec (Out, Right Toe Sprain, updated 30 Nov), but the news said on 30 Nov: "The team has yet to provide a timeline for his return, so he can be considered week-to-week until further notice."
- News (30 Nov): Landale (toe) is out for Tuesday's game against Miami.
- News (28 Nov): Landale (toe) has been ruled out for Sunday's game against the Knicks.
- **Research:**
  - Injury: he was out Tue 1 @MIA with a right great toe sprain ([NBA injury report, 1 Dec 11:45 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_11_45PM.pdf)), his seventh straight absence. Atlanta has not yet filed for Wed 2 vs IND ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)). No team timeline has been given since the 30 Nov "week-to-week until further notice" ([RotoWire, 30 Nov](https://www.rotowire.com/basketball/headlines/jock-landale-injury-listed-out-for-tuesday-541749)). Preview sites showing a 4 Dec return are only repeating ESPN's estimate.
  - **Expected return:** no timetable reported. Week-to-week puts the floor at 7 Dec. *ESPN est.* 4 Dec, which looks too early.
  - **Verdict:** ESPN corrected, to the 7 Dec floor. Unchanged since 1 Dec.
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
  - Role: for Wed 2 vs MEM, Cunningham (right knee tendinopathy) is questionable after missing four straight games ([RotoWire, 1 Dec](https://www.rotowire.com/basketball/headlines/cade-cunningham-injury-questionable-to-suit-up-wednesday-541922)). Huerter (left calf contusion) and Reed (right wrist sprain) are also questionable, and Duren (right hamstring strain) is out ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)). Cunningham moving from out to questionable is the first sign of a return. *ESPN est.* 2 Dec for Cunningham, Duren, Huerter and Reed. No team timetable has been reported for any of them.
  - RotoWire: "If he sits again, Isaiah Joe could keep his starting spot," with Daniss Jenkins at point guard (same link). Expect 28–32 min if Cunningham and Huerter sit, and about 20–24 once Cunningham is back.
  - **Verdict:** ESPN confirmed (active). The start and the extra minutes are decided game to game and depend on Cunningham, so no row.

### Tre Jones (CHI, PG, free agent)

- Rate **30.8** · role rate 45.6 · season 25.6 (20) · L7 34.3 (3) · L15 31.9 (8) · L30 26.4 (14) · projected 25.8
- ESPN: active
- **Role:** started 1 of his last 2 games after 0 of 18 before; 36.0 min in his starts, against 20.2 for the season
- **Role:** news on 28 Nov: "Jones is in the starting lineup ahead of Saturday's game against the Pacers."
- **Minutes:** 25.3 min over his last 3 games against 20.2 for the season (+5.1)
- News (28 Nov): Jones is in the starting lineup ahead of Saturday's game against the Pacers.
- News (23 Nov): Jones finished with 16 points (4-12 G, 1-5 3Pt, 7-8 FT), four rebounds, nine assists, two steals and one block in 27 minutes during Monday's 122-108 victory over Cleveland.
- **Research:**
  - Role: the start was a one-off. Giddey returned Tue 1 vs NY after missing one game and played 31 min. The Bulls started Giddey, Hield, Okoro, Buzelis and Smith, and "Tre Jones will head back to the bench" ([NBC Sports/Rotoworld, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/bulls-start-giddey-hield-okoro-buzelis-smith)). Jones played 20 min off the bench (28 FP) in the 123-117 win.
  - Minutes: the 36 min on 28 Nov came with the start. Expect about 20–25 min off the bench. Chicago plays Wed 2 vs CLE on the second night of a back-to-back and had not yet filed its report ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)). Another start would only come if Giddey's ankle keeps him out.
  - **Verdict:** ESPN confirmed (active). He is back on the bench since Giddey returned, so no row.

### Buddy Hield (CHI, SG/SF, free agent)

- Rate **27.1** · role rate 32.5 · season 22.3 (18) · L7 28.7 (3) · L15 30.0 (8) · L30 27.7 (12) · projected 16.9
- ESPN: active
- **Role:** started 2 of his last 2 games after 3 of 16 before; 28.6 min in his starts, against 19.6 for the season
- **Minutes:** 25.3 min over his last 3 games against 19.6 for the season (+5.7)
- News (29 Nov): Hield ended Saturday's 108-107 victory over the Pacers with 19 points (7-15 FG, 5-11 3Pt), six rebounds, eight assists, one block and one steal across 32 minutes.
- News (26 Nov): Hield posted nine points (3-7 FG, 3-6 3Pt), four rebounds, four assists and one steal over 27 minutes during Wednesday's 107-105 win over the Hornets.
- **Research:**
  - Role: he started Tue 1 vs NY with Norman Powell still out ([NBC Sports, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/bulls-start-giddey-hield-okoro-buzelis-smith)), but played only 17 min: 6 pts (2-4 FG, 2 3PM), 1 reb, 0 ast, 0 fouls, −19, 9 FP. Jordan Hawkins played 31 min off the bench in the 17-point comeback: 18 pts, 5 3PM, +25 ([ESPN box score, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910071)). He had no foul trouble and no injury, so the cut looks like the coach riding the hot hand. One game, so far a one-off.
  - Powell (mild right hamstring strain; no timetable reported, the Bulls said only "re-evaluated later this week" on 22 Nov ([Bulls, 22 Nov](https://www.nba.com/bulls/news/norman-powell-medical-update)); *ESPN est.* 3 Dec) missed his fifth straight game ([AP via Yahoo, 1 Dec](https://sports.yahoo.com/nba/articles/matas-buzelis-jalen-smith-score-035334064.html)). He had not practised as of Mon 30 ([CBS/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-doesnt-practice-monday/)). CHI's report for Thu 3 vs CLE is not yet submitted ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)). Thu 3 is CHI's only game through Sun 6, and Powell's return ends Hield's start.
  - Form: L7 28.7 (3), L15 30.0 (8), L30 27.7 (12), season 22.3 (18), rate 27.1, role rate 32.5, projected 16.9. L7 is 6.4 over his season average because he is starting (27, 32, then 17 min in his last three).
  - **Verdict:** ESPN confirmed (active). The 1 Dec role row has expired. Powell's Thu status is open and Hield played 17 min last game, so no source supports a minutes figure and there is no new row.

### Aday Mara (OKC, C, free agent)

- Rate **40.6** · season 29.5 (16) · L7 — · L15 50.0 (2) · L30 35.5 (10)
- ESPN: active
- **Minutes:** news on 01 Dec: "The rookie big man figures to resume a starting role and force Micah Peavy to the bench, but Mara could face a minutes restriction in his return to the floor."
- News (01 Dec): Mara (shin) is available for Wednesday's game against Brooklyn, Justin Martinez of The Oklahoman reports.
- News (29 Nov): Mara (shin) has been ruled out for Monday's game against the Nets.
- **Research:**
  - Minutes: he is off OKC's injury report for Wed 2 vs BKN. OKC lists only Holmgren, Sorber, Wallace, Jalen Williams and Jaylin Williams as out ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf); [NBC Sports, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/aday-mara-shin-removed-from-injury-report)). The "minutes restriction" is RotoWire's guess ("could face") and cites no team source. The Oklahoman's report gives only his availability ([CBS/RotoWire, 1 Dec](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-removed-from-injury-report/)), and Daigneault has given no limit ([Yahoo Sports, 24 Nov](https://sports.yahoo.com/articles/mark-daigneault-provides-nba-injury-190008603.html)). He is expected to take the start back from Micah Peavy.
  - Role: unchanged. Holmgren is still out (8–10 weeks from 30 Oct, *ESPN est.* 2 Jan). OKC plays Wed 2 vs BKN and Sun 6 vs LAL this week.
  - **Expected return:** cleared for Wed 2 vs BKN after missing five games with a right shin contusion ([SI/Thunder On SI, 1 Dec](https://www.si.com/nba/thunder/onsi/injury-report-okc-thunder-get-aday-mara-back-versus-nets)). ESPN lists him active.
  - Form: L7 none, L15 50.0 (2, **small sample**), L30 35.5 (10), season 29.5 (16), rate 40.6.
  - **Verdict:** ESPN confirmed (active). The existing role row (27 min to 5 Dec) stands but covers only Wed 2. Check his Wed minutes before extending it to Sun 6. No new row.

### Ousmane Dieng (MIL, SF, free agent)

- Rate **37.3** · role rate 20.7 · season 14.8 (12) · L7 50.0 (2) · L15 50.0 (2) · L30 21.0 (7)
- ESPN: active
- **Minutes:** 21.3 min over his last 3 games against 15.2 for the season (+6.2)
- **Note:** when Jaime Jaquez Jr. is out (now: **day-to-day, ESPN est. 02 Dec**): 57 FP in 28 min (Sat 28 Nov) and 43 FP in 31 min (Mon 30 Nov), the two games Jaquez missed with his right ankle. In his 10 games before that he averaged 7.7 FP in about 12 min. Myles Turner (right MCL) was also out in both, so part of the gain is his absence. *(Recorded 02 Dec; ESPN box scores, 28 and 30 Nov (council/gamelog.py).)*
- News (01 Dec): Dieng closed with 17 points (6-10 FG, 3-6 3Pt, 2-4 FT), seven rebounds, seven assists and one steal in 31 minutes during Monday's 132-125 win over the Spurs.
- News (29 Nov): Dieng had 13 points (5-7 FG, 3-5 3Pt), nine rebounds, nine assists, two blocks and one steal in 28 minutes during Saturday's 119-111 victory over the Thunder.
- **Research:**
  - Minutes: unchanged since 1 Dec (MIL was idle Tue). His extra minutes came with Jaquez and Turner out ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/ousmane-dieng-records-17-7-7-1-line-vs-spurs)). Jaquez (right ankle impingement) is now **questionable** for Wed 2 vs NY ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)). RotoWire says there is "a chance he'll be able to get back out there," which would leave "fewer minutes available for Ousmane Dieng and Nate Ament" ([RotoWire, 1 Dec](https://www.rotowire.com/basketball/headlines/jaime-jaquez-injury-questionable-for-wednesday-541939)). A FanDuel "out" note (1 Dec 3:34 AM UTC) predates the official questionable tag and is stale.
  - Note: the absence it names is in doubt for Wed 2. Jaquez: no timetable reported, *ESPN est.* 2 Dec. Turner (right MCL, re-evaluated in six weeks ([ESPN, 30 Nov](https://www.espn.com/nba/story/_/id/50647144/bucks-myles-turner-6-weeks-sprained-mcl-right-knee)); *ESPN est.* 12 Jan) stays out, so Dieng keeps backup-big minutes either way. MIL plays Wed 2 vs NY and Sun 6 @UTA.
  - Form: L7 50.0 (2) and L15 50.0 (2) are a **small sample**. L30 21.0 (7), season 14.8 (12), rate 37.3, role rate 20.7. L7 is 35 over his season average because he played 28 and 31 min with Jaquez and Turner out.
  - **Verdict:** ESPN confirmed (active). His minutes hinge on Jaquez's Wed status and no source gives a number, so no row.

### Caleb Wilson (CHI, SF, free agent)

- Rate **31.1** · role rate 26.1 · season 34.9 (10) · L7 — · L15 — · L30 27.2 (4) · projected 34.9
- ESPN: out, ESPN est. 13 Dec (Right Hand, updated 2026-11-12)
- **Minutes:** 23.0 min over his last 3 games against 30.7 for the season (−7.7)
- **Gap:** listed out, and no news in 5 days (ESPN est. 13 Dec)
- News (12 Nov): Wilson is undergoing surgery for a fractured right hand and will miss at least four to six weeks, Shams Charania of ESPN reports.
- News (11 Nov): Wilson won't return to Wednesday's game against the Spurs due to a right hand injury. He'll finish with 15 points (5-7 FG, 2-2 3Pt, 3-3 FT), five rebounds and one steal in 15 minutes.
- **Research:**
  - Gap: still **out** Tue 1 vs NY (right metacarpal fracture) ([NBA injury report, 1 Dec 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_05_00PM.pdf)). Unchanged since 1 Dec: he is shooting without a brace but has done no contact work, and he is re-evaluated 3 Dec ([Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/bulls-tiago-splitter-provides-injury-000304171.html)). No result yet, and CHI's Thu report is not yet submitted.
  - Minutes: the drop comes from his 15-min injury exit on 11 Nov. It does not matter while he is out.
  - **Expected return:** 4–6 weeks from his 12 Nov surgery, so 10–24 Dec ([ESPN, 12 Nov](https://www.espn.com/nba/story/_/id/50464091/sources-bulls-wilson-surgery-hand-4-6-weeks)). He will miss Thu 3 vs CLE, CHI's only game this week. *ESPN est.* 13 Dec.
  - Form: L30 27.2 (4), season 34.9 (10), rate 31.1; no games in L7 or L15.
  - **Verdict:** ESPN confirmed. 13 Dec sits inside the reported range. No row.

### Mikal Bridges (NY, SG/SF, free agent)

- Rate **30.2** · role rate 27.2 · season 22.7 (21) · L7 36.5 (4) · L15 28.6 (8) · L30 25.5 (15) · projected 32.8
- ESPN: active
- **Minutes:** 33.3 min over his last 3 games against 27.9 for the season (+5.4)
- News (25 Nov): Bridges posted 19 points (9-15 FG, 1-4 3Pt), eight rebounds, two assists and one block over 37 minutes during Wednesday's 121-102 victory over Cleveland.
- News (21 Nov): Bridges contributed 12 points (5-8 FG, 2-3 3Pt), two rebounds, three assists and one steal across 28 minutes during Saturday's 97-96 victory over the Trail Blazers.
- **Research:**
  - Minutes: 34, 29 and 37 in his last three games. Tue 1 at CHI: 37 min, a season-high 22 pts (10-14 FG, 2 3PM), 4 reb, 7 ast, 46 FP in a close game ([ESPN box score, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910071)). Out for NY: Josh Hart (left calf tightness, no timetable reported, *ESPN est.* 2 Dec), Jordan Clarkson (right plantar fasciitis, no timetable reported, *ESPN est.* 2 Dec) and Andre Drummond (concussion) ([Yahoo Sports, 1 Dec](https://sports.yahoo.com/nba/articles/knicks-blow-17-point-lead-040514512.html); [NBC Sports, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/josh-hart-calf-remains-out-tuesday-vs-bulls)). Anunoby (calf) missed 25 Nov but is back (35 min Tue).
  - Will it last: only while Hart is out. NY's report for Wed 2 @MIL, the second night of a back-to-back, is not yet submitted ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)). ESPN's feed says Hart sat "the front end of this back-to-back," so he may return Wed ([ESPN injuries, 1 Dec](https://www.espn.com/nba/injuries)). NY then plays Sun 6 vs WSH. No coach figure on Bridges' minutes.
  - Form: L7 36.5 (4), L15 28.6 (8), L30 25.5 (15), season 22.7 (21), rate 30.2, role rate 27.2, projected 32.8. L7 is 13.8 over his season average because of the extra minutes with Anunoby and then Hart out, plus hot shooting (10-14 Tue).
  - **Verdict:** ESPN confirmed (active). The gain rests on Hart's absence and no source gives minutes, so no row.

### Zach Edey (MEM, C, free agent)

- Rate **24.3** · role rate 17.9 · season 24.2 (16) · L7 19.5 (2) · L15 26.5 (6) · L30 24.6 (11) · projected 33.2
- ESPN: out, ESPN est. 02 Dec (Left Ankle Soreness, updated 2026-11-30)
- **Minutes:** 14.7 min over his last 3 games against 19.8 for the season (−5.1)
- News (30 Nov): Edey (ankle) has been ruled out for Tuesday's game against the 76ers.
- News (29 Nov): Edey (ankle) has been ruled out for Sunday's game against the Lakers.
- **Research:**
  - Injury: he was Out Tue 1 @PHI with left ankle injury management ([NBA injury report, 1 Dec 8:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_08_00PM.pdf)). Memphis lost 103-97 ([Daily Memphian, 1 Dec](https://dailymemphian.com/article/69093)). As of 2 Dec 2:15 AM ET, MEM's report for Wed 2 @DET (the second night of a back-to-back) is "not yet submitted" ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)). A preview that lists him "out (ankle)" ([Yahoo/AP, 2 Dec](https://sports.yahoo.com/nba/articles/memphis-faces-detroit-non-conference-070249329.html)) repeats a data feed and is not a team ruling. The team's 29 Nov line still holds: he is "not expected to play both legs" of 1–2 Dec ([Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/grizzlies-reveal-zach-edey-isaiah-201410881.html)). He sat the first leg, so Wed 2 is his likely return but is not confirmed.
  - Minutes: unchanged since 1 Dec. The drop came from an injury exit (9 min, 25 Nov) and a foul-out (12 min, 27 Nov). His cap is about 25 min ([Hoops Rumors, 24 Nov](https://www.hoopsrumors.com/2026/11/grizzlies-notes-boozer-edey-lineups-jerome.html)). No role row.
  - **Expected return:** no timetable reported. First chance is Wed 2 @DET (unconfirmed; MEM's report is pending). *ESPN est.* 2 Dec.
  - **Verdict:** ESPN confirmed. Est. 2 Dec matches the team's "not both legs" line. The 1 Dec sit row has expired and should be removed. No new row: nothing rules him out for Wed.

### Jaren Jackson Jr. (UTAH, PF/C, free agent)

- Rate **33.5** · season 27.0 (4) → 32.3 (3) · L7 — · L15 — · L30 — · projected 38.1
- ESPN: out, ESPN est. 14 Dec (Right Knee, updated 2026-10-27)
- **Gap:** listed out, and no news in 5 days (ESPN est. 14 Dec)
- News (27 Oct): Jackson has been diagnosed with a torn MCL in his right knee and will be sidelined for 6-to-8 weeks, per Shams Charania of ESPN.
- News (26 Oct): Jackson has been ruled out for the rest of Monday's game against the Grizzlies due to a right knee injury.
- **Research:**
  - Gap: unchanged since 1 Dec. He was Out Tue 1 @GSW with a right MCL tear ([NBA injury report, 1 Dec 8:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_08_00PM.pdf)). UTA's report for Wed 2 @POR is "not yet submitted" ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)). The Jazz said on 27 Oct that he would be re-evaluated in six weeks, about 8 Dec ([KSL Sports, 27 Oct](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523)). ESPN reported 6 to 8 weeks ([ESPN, 27 Oct](https://www.espn.com/nba/story/_/id/50300264/jazz-jaren-jackson-jr-knee-6-8-weeks-sources-say)). No practice or ramp-up news was found.
  - **Expected return:** re-evaluation about 8 Dec, so a return between 9 and 22 Dec. He will not play this week. *ESPN est.* 14 Dec.
  - **Verdict:** ESPN corrected (unchanged since 1 Dec). The 9 Dec row stays. It is a floor, not a clearance.
  - Override proposed: return 2026-12-09

### Jerami Grant (MEM, PF, free agent)

- Rate **22.6** · season 20.3 (15) → 21.6 (14) · L7 — · L15 14.3 (3) → 20.5 (2) · L30 21.6 (9) → 24.0 (8) · projected 27.0
- ESPN: out, ESPN est. 12 Dec (Left Calf, updated 2026-11-23)
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (22 Nov): Grant was diagnosed with a grade 1 left calf strain and will be re-evaluated in two weeks.
- News (22 Nov): Grant (calf) has been ruled out for Monday's game against the Hornets.
- **Research:**
  - Gap: unchanged since 1 Dec. He was Out Tue 1 @PHI with a left calf strain ([NBA injury report, 1 Dec 8:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_08_00PM.pdf)). MEM has not filed for Wed 2 @DET. The team release reads "grade 1 left calf strain ... will be reevaluated in two weeks" ([Grizzlies medical update, 23 Nov](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49)), and no result of that re-evaluation has been published.
  - **Expected return:** re-evaluation about 7 Dec, so 8 Dec at the earliest (a floor, not a clearance). He is out all this week. *ESPN est.* 12 Dec.
  - **Verdict:** ESPN corrected (unchanged since 1 Dec). The 8 Dec row stays.
  - Override proposed: return 2026-12-08

### Scotty Pippen Jr. (MEM, PG/SG, free agent)

- Rate **18.5** · season 14.2 (5) · L7 — · L15 — · L30 — · projected 30.6
- ESPN: out, ESPN est. 12 Dec (Back Soreness, updated 2026-11-24)
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (24 Nov): Pippen (back) is out for Wednesday's game against the Clippers.
- News (16 Nov): Pippen (back) is progressing in his recovery but is still considered week-to-week.
- **Research:**
  - Gap: still out. He was Out Tue 1 @PHI with a lumbar disc herniation ([NBA injury report, 1 Dec 8:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_08_00PM.pdf)). The team's last word is that he "continues to progress" and "is considered week-to-week" ([Yahoo, 16 Nov](https://sports.yahoo.com/articles/grizzlies-gg-jackson-ii-needs-172020038.html)), and outlets still call him week-to-week ([Heavy, 29 Nov](https://heavy.com/sports/nba/memphis-grizzlies/injury-report-vs-lakers-november-29/)). He has not played since 29 Oct, and no practice news was found.
  - **Expected return:** no timetable reported (week-to-week). The 23 Nov floor from the team's 16 Nov note has passed and he is still out, so the brief's rule gives 7 days after the latest out listing (1 Dec): 8 Dec. That is a floor, not a clearance. *ESPN est.* 12 Dec.
  - **Verdict:** ESPN confirmed for this week: he is out through Sun 6. This is a new floor row under the week-to-week rule. It only affects next week.
  - Override proposed: return 2026-12-08

### Kon Knueppel (CHA, SG/SF, free agent)

- Rate **4.0** (small sample) · season -2.0 (1) · L7 — · L15 — · L30 -2.0 (1) · projected 35.2
- ESPN: out, ESPN est. 12 Dec (Left Hamstring Strain, updated 2026-11-08)
- **Gap:** listed out, and no news in 5 days (ESPN est. 12 Dec)
- News (08 Nov): Knueppel (hamstring) was diagnosed with a left hamstring strain Sunday and will be re-evaluated in four weeks.
- News (05 Nov): Knueppel (hamstring) is out for Friday's game against the Celtics.
- **Research:**
  - Gap: still out. He is Out Wed 2 @BOS with a left hamstring strain ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)). "The team has not given a new timeline" since 8 Nov ([Roundtable, 1 Dec](https://roundtable.io/sports/nba/hornets/news/hornets-rule-out-kon-knueppel-dennis-schroder-vs-celtics)). On 8 Nov the Hornets said he "will be reevaluated in four weeks" ([Yardbarker, 8 Nov](https://www.yardbarker.com/nba/articles/hornets_announce_hamstring_injuries_for_kon_knueppel_dennis_schroder/s1_13132_44534366)).
  - **Expected return:** re-evaluation about 6 Dec, so 7 Dec at the earliest (a floor, not a clearance). He is out the rest of this week. *ESPN est.* 12 Dec.
  - **Verdict:** ESPN corrected (unchanged since 1 Dec). The 7 Dec row stays.
  - Override proposed: return 2026-12-07

## Opponents: this week and next

### Victor Wembanyama (SA, C, Cream Abdul-Yammar)

- Rate **77.7** · season 73.5 (20) · L7 81.3 (3) · L15 80.8 (6) · L30 76.3 (14) · projected 60.5
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 30 Nov: "Wembanyama (back) has been ruled out for Monday's game against Milwaukee."
- News (01 Dec): Wembanyama (back) is not listed on the injury report for Wednesday's game against Toronto.
- News (30 Nov): Wembanyama (back) has been ruled out for Monday's game against Milwaukee.
- **Research:**
  - Injury: he sat Mon 30 @MIL (low back management, second night of a back-to-back). He is off the injury report for Wed 2 vs TOR, and Kornet goes back to the bench ([NBC Sports/Rotoworld, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/victor-wembanyama-back-off-injury-report-vs-tor)). SAS has filed its Wed 2 report and he is not on it ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)).
  - Pattern: this is his second back absence in eight days. The first was Mon 23 @SAC (sore back), which was not a back-to-back ([CBS/RotoWire, 25 Nov](https://www.cbssports.com/fantasy/basketball/news/spurs-victor-wembanyama-available-wednesday/)). SA has no back-to-back this week (Wed 2 vs TOR, Fri 4 @DAL). The next one is Tue 15 @CLE then Wed 16 @TOR ([ESPN schedule](https://www.espn.com/nba/team/schedule/_/name/sa)). No rest night has been announced.
  - **Expected return:** back for Wed 2 vs TOR. He is not in ESPN's injury feed (active), so there is no *ESPN est.*
  - **Verdict:** ESPN confirmed. He is active and has two games this week.

### Paolo Banchero (ORL, SF/PF, Dr White Slong)

- Rate **56.8** (small sample) · season 47.0 (2) → 65.0 (1) · L7 — · L15 — · L30 — · projected 39.0
- ESPN: out, ESPN est. 06 Dec (Right Ankle Sprain, updated 2026-11-29)
- **Injury:** ESPN est. 06 Dec (Out, Right Ankle Sprain, updated 29 Nov), but the news said on 29 Nov: "He was initially expected to miss between four and six weeks, and, barring any setbacks, it appears likely he'll return within that window."
- News (29 Nov): Banchero (ankle) has been participating in on-court work and remains "right on schedule," Jason Beede of the Orlando Sentinel reports.
- News (29 Nov): Banchero (ankle) has been ruled out for Sunday's game against Detroit.
- **Research:**
  - Injury: Out Wed 2 @DAL (right high ankle sprain) on ORL's filed report ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)). The AP preview says all four Magic absentees miss Wednesday too ([Yardbarker/AP, 1 Dec](https://www.yardbarker.com/nba/articles/magic_carry_momentum_into_visit_to_mavericks/s1_17045_44649590)). Nothing is newer than the 29 Nov "right on schedule" update: he is doing on-court work and still building explosiveness ([Orlando Sentinel via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/magic-star-paolo-banchero-schedule-182500068.html)).
  - **Expected return:** no timetable reported. The original 4–6 weeks (Shams Charania, 24 Oct) ends about 5 Dec, so Sun 6 @CLE is the first possible game, likely with a ramp-up. *ESPN est.* 6 Dec.
  - **Verdict:** ESPN confirmed. Unchanged since 1 Dec, and no source gives an earlier or later date.

### Nickeil Alexander-Walker (ATL, PG/SG, Dr White Slong)

- Rate **29.8** · season 33.2 (20) · L7 25.3 (3) · L15 28.5 (6) · L30 34.1 (13) · projected 34.1
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 01 Dec: "Alexander-Walker is questionable for Tuesday's game against Miami due to an illness."
- News (01 Dec): Alexander-Walker (illness) is listed as available for Tuesday's game in Miami.
- News (01 Dec): Alexander-Walker is questionable for Tuesday's game against Miami due to an illness.
- **Research:**
  - Injury: he was questionable for Tue 1 @MIA (illness), then listed as available ([NBC Sports/Rotoworld, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/alexander-walker-illness-available-vs-miami)). He started and played 31 min, with 17 pts, 2 reb and 3 ast in the 105-100 loss ([ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910070); [Atlanta News First, 2 Dec](https://www.atlantanewsfirst.com/2026/12/02/hawks-6-game-winning-streak-snapped-105-100-loss-heat/)).
  - Wed 2 vs IND is the second night of a back-to-back. ATL had not filed its report by 2:15 AM ET ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)). Wednesday previews list no Hawks illness, and no rest night has been reported.
  - **Verdict:** ESPN confirmed (active). He played through the illness at his usual minutes.

### Ja Morant (POR, PG, Dr White Slong)

- Rate **32.0** · season 33.0 (6) · L7 31.5 (2) · L15 31.5 (2) · L30 31.5 (2) · projected 37.5
- ESPN: active
- **Role:** news on 29 Nov: "Morant will start Sunday's game against the Pelicans."
- **Minutes:** news on 29 Nov: "However, it wouldn't be shocking to see the 27-year-old point guard operate under a minutes restriction in his return to action."
- News (29 Nov): Morant recorded 24 points (9-17 FG, 2-6 3Pt, 4-4 FT), 10 assists, three rebounds, one steal and a block in 28 minutes during Sunday's 112-109 win over the Pelicans.
- News (29 Nov): Morant will start Sunday's game against the Pelicans.
- **Research:**
  - Minutes: no limit has been reported. He played 28 min in his return on Sun 29 and 29 min on Tue 1 vs MIN, where he started and had 12 pts (4-14 FG), 4 reb, 3 ast and 2 TO ([ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910074); [NBC Sports/Rotoworld, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/ja-morant-limited-to-12-points-vs-timberwolves)).
  - Role: he is the starting PG, and that is ongoing. Lillard (sore right calf) missed Tue 1, his third straight game (no timetable reported; *ESPN est.* 3 Dec) ([ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910074)). POR plays Thu 3 vs UTAH and Sat 5 vs MEM, and its Thu report is not filed yet ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)).
  - **Verdict:** ESPN confirmed (active). No source states a minutes figure, so there is no role row. He has played 28–29 min in both games since his return.

### Keyonte George (UTAH, PG/SG, Cream Abdul-Yammar)

- Rate **41.2** · role rate 42.1 · season 36.6 (21) · L7 45.7 (3) · L15 41.0 (8) · L30 37.6 (15) · projected 36.8
- ESPN: active
- **Minutes:** 39.0 min over his last 3 games against 33.9 for the season (+5.1)
- News (30 Nov): George racked up 32 points (12-21 FG, 7-12 3Pt, 1-2 FT), three rebounds, five assists, one block and two steals in 39 minutes during Sunday's 112-105 victory over the Suns.
- News (28 Nov): George notched 25 points (9-14 FG, 5-9 3Pt, 2-3 FT), four rebounds, four assists and a steal across 38 minutes in Friday's 120-107 loss to the Nuggets.
- **Research:**
  - Minutes: 38, 39 and 40 min in his last three games, all close. They were the 27 Nov loss to DEN, the 29 Nov win vs PHX and the 1 Dec win @GS, where he had 18 pts, 5 ast, 4 reb and 6 TO ([ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910075)). The cause is Utah's injuries. Markkanen has two right-hand fractures and is re-evaluated four weeks from 11 Nov, about 9 Dec ([Deseret News, 11 Nov](https://www.deseret.com/sports/2026/11/11/lauri-markkanen-diagnosed-with-two-nondisplaced-fractures-in-his-right-hand/); *ESPN est.* 4 Jan). Jackson Jr. (MCL) is re-evaluated about 8 Dec ([KSL, 27 Oct](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523); *ESPN est.* 14 Dec).
  - Josh Green sprained his right ankle three minutes into Tue 1 and did not return (no timetable reported; *ESPN est.* 3 Dec) ([NBC Sports/Rotoworld, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/josh-green-will-not-return-against-the-warriors)). Cam Thomas made his Jazz debut the same night (16 min off the bench), which could trim guard minutes later ([Field Level Media, 1 Dec](https://fieldlevelmedia.com/nba/ace-bailey-helps-jazz-rally-from-down-21-to-end-warriors-home-win-streak/)). No coach comment on George's minutes was found.
  - **Verdict:** nothing new found. The heavy load should hold this week (Thu 3 @POR, Sun 6 vs MIL) while Markkanen is out, but no source gives a minutes figure, so there is no row.

### Ryan Rollins (MIL, PG/SG, Cream Abdul-Yammar)

- Rate **32.0** · role rate 35.1 · season 25.9 (20) · L7 37.5 (4) · L15 30.9 (7) · L30 26.8 (14) · projected 31.9
- ESPN: active
- **Minutes:** 34.0 min over his last 3 games against 25.1 for the season (+8.9)
- News (01 Dec): Rollins had 21 points (8-18 FG, 5-8 3Pt), seven rebounds, eight assists and one steal in 33 minutes during Monday's 132-125 win over the Spurs.
- News (29 Nov): Rollins amassed 28 points (9-17 FG, 7-12 3Pt, 3-4 FT), four rebounds, six assists and one steal over 38 minutes during Saturday's 119-111 win over the Thunder.
- **Research:**
  - Minutes: unchanged since 1 Dec. He started Mon 30 vs SA and played 34 min (21 pts, 8 reb, 8 ast, 5 threes, 49 FP) with Herro and Kuzma back ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910066)). NBC/RotoWire says he "appears locked into the starting lineup" ([NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/ryan-rollins-posts-21-8-8-1-line-five-triples)). MIL was idle Tue 1.
  - New: Jaime Jaquez Jr. (right ankle impingement) is **questionable** for Wed 2 vs NY. Herro is not on the report ([NBA injury report, 2 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_00AM.pdf); [NBC Sports, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/jaime-jaquez-jr-ankle-questionable-vs-new-york)). Nate Ament has started in Jaquez's place, so Jaquez's return would more likely cost Ament and Dieng than Rollins his start. No source gives Rollins a minutes figure, and his starts on 23 and 25 Nov lasted only 22 and 19 min.
  - Form: L7 37.5 (4) is 11.6 over his 25.9 (20) season average. The reason is minutes: 30, 38 and 34 in his last three games against 25.1 for the season. L15 30.9 (7), L30 26.8 (14), rate 32.0, role rate 35.1 (at 34 min).
  - **Verdict:** ESPN confirmed (active). He is starting, but no source puts his minutes at 34 once Jaquez is back, so no role row. MIL plays Wed 2 vs NY and Sun 6 @UTA this week.

## Other rosters: injury flags only

### Stephen Curry (GS, PG, Lauri Birds)

- Rate **49.2** · season 44.4 (10) → 49.2 (9) · L7 — · L15 — · L30 41.0 (5) → 51.0 (4) · projected 43.0
- ESPN: out, ESPN est. 07 Dec (Right Abdomen, updated 2026-11-30)
- **Injury:** ESPN est. 07 Dec (Out, Right Abdomen, updated 30 Nov), but the news said on 30 Nov: "Curry hasn't played since Nov. 11 due to an oblique abdominal tear, though he's progressing in his recovery and may need to miss just one more game."
- News (30 Nov): Curry is expected to join the Warriors in full practices at the end of the week and could return as soon as next Monday against the Pelicans, Nick Friedell of The Athletic reports.
- News (29 Nov): Curry (abdomen) told reporters he expects to return to play next week, Brett Siegel of ClutchPoints.com reports.
- **Research:**
  - New: Kerr said on 2 Dec that Curry (oblique) is expected to practice fully on Fri 4 and Sat 5, and "the hope is that he'll be able to return against the Pelicans if all goes well" ([NBC Sports/Rotoworld via Danny Emerman, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/kerr-curry-oblique-expected-to-practice-friday)). No outcome of the 2 Dec re-evaluation has been reported yet. He missed Tue 1 vs UTA as listed, his ninth straight absence ([NBA injury report, 1 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_00AM.pdf)).
  - Still holds: he is targeting Mon 7 Dec @NO, with Thu 10 Dec vs DEN as the fallback ([ESPN, 29 Nov](https://www.espn.com/nba/story/_/id/50640635/warriors-stephen-curry-targeting-december-7-return-oblique-injury-vs-pelicans)). A minutes restriction is likely at first ([CBS/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/warriors-stephen-curry-inching-closer-to-return/)). GS has no game until 7 Dec, so he has no game left in our week (to 6 Dec).
  - Form: season 44.4 (10) → 49.2 (9), no L7 or L15 games, L30 41.0 (5) → 51.0 (4), rate 49.2.
  - **Expected return:** Mon 7 Dec @NO if his Fri and Sat practices go well (fallback 10 Dec vs DEN). *ESPN est.* 7 Dec.
  - **Verdict:** ESPN confirmed. Kerr's 2 Dec update supports the 7 Dec target, which matches ESPN's estimate, so no row is needed.

### Dylan Harper (SA, PG/SG, Melbourne poopoo)

- Rate **33.0** · season 36.0 (17) · L7 33.0 (2) · L15 31.0 (3) · L30 36.2 (11) · projected 32.3
- ESPN: active
- **Injury:** not in ESPN's injury feed, but the news said on 30 Nov: "Harper has been ruled out for Monday's game against Milwaukee due to left hip external rotator management."
- News (01 Dec): Harper (hip) has been removed from the injury report ahead of Wednesday's game against the Raptors.
- News (30 Nov): Harper has been ruled out for Monday's game against Milwaukee due to left hip external rotator management.
- **Research:**
  - Injury flag: the Mon 30 absence @MIL was the second night of a back-to-back, listed as left hip external rotator management, and the Spurs treated it as rest. He is off the injury report for Wed 2 vs TOR ([NBC Sports, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/dylan-harper-hip-removed-from-injury-report); [NBA injury report, 2 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_00AM.pdf)). Jeff McDonald writes that he is "slated to return" Wed ([San Antonio Express-News via Yahoo, 2 Dec](https://sports.yahoo.com/nba/articles/spurs-face-raptors-key-starter-010915202.html)).
  - Role: Stephon Castle (right hip injury management) is out Wed, "which may allow Dylan Harper to return to the starting unit" ([NBC Sports, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/stephon-castle-hip-ruled-out-vs-toronto)). Julian Champagnie is questionable (left hamstring tightness). No source gives a minutes figure, and he played 24 and 27 min off the bench in his two games back. SA has no back-to-back left this week (Wed 2 vs TOR, Fri 4 @DAL), so the rest pattern should not cost him a game.
  - Form: L7 33.0 (2) is a **small sample**. L15 31.0 (3), L30 36.2 (11), season 36.0 (17), rate 33.0. His L7 is within 5 FP/g of his season average.
  - **Verdict:** ESPN confirmed (active). The Mon absence was a one-night rest of the hip and he is cleared for Wed, so no row.

## Sources

- ESPN fantasy player news (`site.api.espn.com/apis/fantasy/v2/games/fba/news/players`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-12-02 07:16 UTC.
- **What changed for us:** [NBA injury report, 2 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_00AM.pdf) · [2:15 AM ET update](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf) · [ESPN, 30 Nov](https://www.espn.com/nba/story/_/id/50647144/bucks-myles-turner-6-weeks-sprained-mcl-right-knee) · [NBC Sports/Rotoworld, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/bulls-start-giddey-hield-okoro-buzelis-smith) · [Heavy via Yahoo, 2 Dec](https://sports.yahoo.com/nba/articles/jaylen-brown-76ers-return-timeline-010057447.html) · [RotoWire, 1 Dec](https://www.rotowire.com/basketball/headlines/cade-cunningham-injury-questionable-to-suit-up-wednesday-541922) · [NBC Sports, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/aday-mara-shin-removed-from-injury-report) · [Orlando Sentinel via Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/magic-star-paolo-banchero-schedule-182500068.html) · [NBC Sports/Rotoworld, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/ja-morant-limited-to-12-points-vs-timberwolves) · [link](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-records-2216-double-double/) · [link](https://sports.yahoo.com/nba/articles/steve-kerr-addresses-warriors-look-221429191.html) · [link](https://www.yardbarker.com/nba/articles/hornets_announce_hamstring_injuries_for_kon_knueppel_dennis_schroder/s1_13132_44534366) · [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-29_11_45PM.pdf) · [link](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523) · [link](https://www.nba.com/grizzlies/news/memphis-grizzlies-medical-update-49) · [link](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/mil-starts-rollins-herro-ament-kuzma-ware) · [link](https://www.rotowire.com/basketball/headlines/jock-landale-injury-listed-out-for-tuesday-541749) · [link](https://sports.yahoo.com/nba/article/raptors-rj-barrett-out-with-strained-right-hamstring-collin-murray-boyles-placed-in-concussion-protocol-213115733.html) · [link](https://yardbarker.com/nba/articles/struggling_pacers_to_get_tyrese_haliburton_back_for_visit_to_skidding_cavs/s1_17045_44643788) · [link](https://www.rotowire.com/basketball/headlines/norman-powell-injury-ruled-out-for-tuesday-541730) · [link](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-11-30_05_00PM.pdf) · [NBC Sports/Rotoworld, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/jamal-murray-knee-removed-from-injury-report) · [CBS/RotoWire, 1 Dec](https://www.cbssports.com/fantasy/basketball/news/nuggets-jamal-murray-absent-from-injury-report-541914/) · [NBC Sports/Rotoworld, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/paul-george-off-injury-report-vs-charlotte) · [CBS/RotoWire, 1 Dec](https://www.cbssports.com/fantasy/basketball/news/celtics-paul-george-cleared-from-injury-report/) · [Yahoo, 2 Nov](https://sports.yahoo.com/articles/paul-george-rest-191654371.html) · [Lindy's Sports via Yahoo, 1 Dec](https://sports.yahoo.com/nba/articles/bucks-brutal-myles-turner-injury-170900146.html) · [NBA injury report, 1 Dec 11:30 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_11_30PM.pdf) · [NBC Sports/Rotoworld, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/sixers-to-start-maxey-vj-lebron-barlow-embiid) · [Inquirer, 1 Dec](https://www.inquirer.com/sixers/sixers-grizzlies-score-highlights-lebron-james-tyrese-maxey-20261201.html) · [NBC Sports/Rotoworld, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/coby-white-drops-game-high-32-points-vs-wizards) · [NBC Sports player page](https://www.nbcsports.com/nba/coby-white/00000188-9cf1-da6b-abd8-fcfd6bf901ba/news) · [Yahoo Sports, 1 Dec](https://sports.yahoo.com/nba/articles/nba-trade-rumors-2026-27-232039086.html) · [Bleacher Report, 22 Nov](https://bleacherreport.com/articles/25536410-dejounte-murray-hasnt-been-pelicans-arena-trade-request-latest-nba-rumors-suns-talks) · [NBA injury report, 1 Dec 11:45 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_11_45PM.pdf) · [ESPN box score, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910071) · [Bulls, 22 Nov](https://www.nba.com/bulls/news/norman-powell-medical-update) · [AP via Yahoo, 1 Dec](https://sports.yahoo.com/nba/articles/matas-buzelis-jalen-smith-score-035334064.html) · [CBS/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-doesnt-practice-monday/) · [CBS/RotoWire, 1 Dec](https://www.cbssports.com/fantasy/basketball/news/thunders-aday-mara-removed-from-injury-report/) · [Yahoo Sports, 24 Nov](https://sports.yahoo.com/articles/mark-daigneault-provides-nba-injury-190008603.html) · [SI/Thunder On SI, 1 Dec](https://www.si.com/nba/thunder/onsi/injury-report-okc-thunder-get-aday-mara-back-versus-nets) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/ousmane-dieng-records-17-7-7-1-line-vs-spurs) · [RotoWire, 1 Dec](https://www.rotowire.com/basketball/headlines/jaime-jaquez-injury-questionable-for-wednesday-541939) · [NBA injury report, 1 Dec 5:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_05_00PM.pdf) · [Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/bulls-tiago-splitter-provides-injury-000304171.html) · [ESPN, 12 Nov](https://www.espn.com/nba/story/_/id/50464091/sources-bulls-wilson-surgery-hand-4-6-weeks) · [Yahoo Sports, 1 Dec](https://sports.yahoo.com/nba/articles/knicks-blow-17-point-lead-040514512.html) · [NBC Sports, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/josh-hart-calf-remains-out-tuesday-vs-bulls) · [ESPN injuries, 1 Dec](https://www.espn.com/nba/injuries) · [NBA injury report, 1 Dec 8:00 PM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_08_00PM.pdf) · [Daily Memphian, 1 Dec](https://dailymemphian.com/article/69093) · [Yahoo/AP, 2 Dec](https://sports.yahoo.com/nba/articles/memphis-faces-detroit-non-conference-070249329.html) · [Yahoo, 29 Nov](https://sports.yahoo.com/nba/articles/grizzlies-reveal-zach-edey-isaiah-201410881.html) · [Hoops Rumors, 24 Nov](https://www.hoopsrumors.com/2026/11/grizzlies-notes-boozer-edey-lineups-jerome.html) · [ESPN, 27 Oct](https://www.espn.com/nba/story/_/id/50300264/jazz-jaren-jackson-jr-knee-6-8-weeks-sources-say) · [Yahoo, 16 Nov](https://sports.yahoo.com/articles/grizzlies-gg-jackson-ii-needs-172020038.html) · [Heavy, 29 Nov](https://heavy.com/sports/nba/memphis-grizzlies/injury-report-vs-lakers-november-29/) · [Roundtable, 1 Dec](https://roundtable.io/sports/nba/hornets/news/hornets-rule-out-kon-knueppel-dennis-schroder-vs-celtics) · [NBC Sports/Rotoworld, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/victor-wembanyama-back-off-injury-report-vs-tor) · [CBS/RotoWire, 25 Nov](https://www.cbssports.com/fantasy/basketball/news/spurs-victor-wembanyama-available-wednesday/) · [ESPN schedule](https://www.espn.com/nba/team/schedule/_/name/sa) · [Yardbarker/AP, 1 Dec](https://www.yardbarker.com/nba/articles/magic_carry_momentum_into_visit_to_mavericks/s1_17045_44649590) · [NBC Sports/Rotoworld, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/alexander-walker-illness-available-vs-miami) · [ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910070) · [Atlanta News First, 2 Dec](https://www.atlantanewsfirst.com/2026/12/02/hawks-6-game-winning-streak-snapped-105-100-loss-heat/) · [ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910074) · [ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910075) · [Deseret News, 11 Nov](https://www.deseret.com/sports/2026/11/11/lauri-markkanen-diagnosed-with-two-nondisplaced-fractures-in-his-right-hand/) · [NBC Sports/Rotoworld, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/josh-green-will-not-return-against-the-warriors) · [Field Level Media, 1 Dec](https://fieldlevelmedia.com/nba/ace-bailey-helps-jazz-rally-from-down-21-to-end-warriors-home-win-streak/) · [ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910066) · [NBC Sports, 30 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-30/ryan-rollins-posts-21-8-8-1-line-five-triples) · [NBC Sports, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/jaime-jaquez-jr-ankle-questionable-vs-new-york) · [NBC Sports/Rotoworld via Danny Emerman, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/kerr-curry-oblique-expected-to-practice-friday) · [NBA injury report, 1 Dec 2:00 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_00AM.pdf) · [ESPN, 29 Nov](https://www.espn.com/nba/story/_/id/50640635/warriors-stephen-curry-targeting-december-7-return-oblique-injury-vs-pelicans) · [CBS/RotoWire, 30 Nov](https://www.cbssports.com/fantasy/basketball/news/warriors-stephen-curry-inching-closer-to-return/) · [NBC Sports, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/dylan-harper-hip-removed-from-injury-report) · [San Antonio Express-News via Yahoo, 2 Dec](https://sports.yahoo.com/nba/articles/spurs-face-raptors-key-starter-010915202.html) · [NBC Sports, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/stephon-castle-hip-ruled-out-vs-toronto)
