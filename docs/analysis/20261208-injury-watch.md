# Injury Watch: 08 Dec 2026

- Generated 2026-12-08 05:57 UTC by `council/injury_watch.py`. This is **a report, not a council verdict**.
- **Injuries:** 93 players in ESPN's injury feed. 81 of them are projected at 10+ FP/g by ESPN, whatever the expected absence, on 27 teams.
- **Method:** each team's last 10 finished games, re-scored from ESPN's box scores. Each teammate's minutes and FP are split into games without the absentees against games with them, or against ESPN's projection when they have been out all season.
  - *Best placed* means 3+ minutes gained, ordered by FP/g in the games without the absentees.
  - A pickup is a free agent or waiver player getting 18+ minutes in those games.
- **Checks:** no NBA game was in progress. All 1114 pool players' current, projected, L7, L15, L30 and 2026 averages re-score with `scripts/league_scoring.py` to ESPN's totals (0 mismatches).
- **L7 / L15 / L30:** FP/g over the last 7, 15 and 30 days, games in brackets, from ESPN's rolling splits, re-scored with `scripts/league_scoring.py`. **A → B** means a game cut short (`council/exits.py`: under 60% of his usual minutes with an ejection, 5+ fouls, or leaving for good before the 4th outside a blowout) is left out of that window; B is the average without it.
- **Games** is games left this week (07 Dec–13 Dec) / next week (14 Dec–20 Dec).
- **ESPN est.** is ESPN's estimated return. The skill adds the reported timeline beside it.

## Shortlist

For this week's matchup 8 (Tue 8 – Sun 13 Dec, 4 game days, 4 adds left). The plan is in [20261208-matchup8.md](20261208-matchup8.md). **Rate** is from `council/form.py`. A figure resting on 2 games or fewer is marked small sample.

1. **Jaren Jackson Jr.** (33.3) (UTAH, free agent): season 27.0 (4) → 32.3 (3) · L7 — · L15 — · L30 — · projected 38.1. Out with a torn right MCL. He is to be re-evaluated this week, by Sun 13, and has done on-court work before games; no practice or contact has been reported ([KSL, 6 Dec](https://sports.ksl.com/nba/utah-jazz/utah-jazz-bucks-young-win/579444)). *ESPN est.* 14 Dec; override 09 Dec (a floor). His rate rests on 3 games plus last season. **In the plan: the Thu 10 add, only if UTA's report clears him for Thu @LAL.**
2. **Damian Lillard** (32.9) (POR, free agent): season 31.4 (18) · L7 — · L15 40.0 (2), small sample · L30 31.2 (10) · projected 38.6. Right calf: no timetable reported. He has missed 5 straight games as "injury management" ([NBC, 4 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-04/damian-lillard-calf-out-again-saturday-vs-mem)). *ESPN est.* 10 Dec. **In the plan: the Thu 10 fallback** (+94.5 against +95.4).
3. **Norman Powell** (30.4) (CHI, free agent): season 30.1 (13) · L7 — · L15 — · L30 36.2 (5) · projected 36.0. Hamstring: Thu 10 @ORL is the target ([ClutchPoints](https://clutchpoints.com/nba/chicago-bulls/bulls-news-tiago-splitter-target-date-norman-powell-return)). *ESPN est.* 10 Dec; override 10 Dec. **In the plan: a Sun 13 add, once he has played Thu.** If he hasn't, add Tre Jones (28.4) instead (+93.4).
4. **Isaiah Joe** (29.7) (DET, free agent): season 29.0 (12) → 31.5 (11) · L7 45.7 (3) · L15 41.1 (7) · L30 35.0 (9) · projected 20.1. He starts while Cade Cunningham (49.0) is out (no timetable reported, *ESPN est.* 10 Dec). His L7 is 16.7 over his season average because of the start (33.0 min against 24.2), and the start ends when Cade returns. **In the plan: a Sun 13 add.**
5. **Daniel Gafford** (29.9) (DAL, free agent): season 29.7 (22) · L7 36.7 (3) · L15 33.8 (6) · L30 29.4 (13) · projected 29.3. He starts at center. Lively moved up to non-contact practice on 7 Dec and will be re-evaluated in about two weeks ([Yahoo, 7 Dec](https://sports.yahoo.com/nba/breaking-news/article/dereck-lively-ii-injury-update-mavericks-to-re-evaluate-center-in-2-weeks-due-to-foot-injury-154109106.html)); *ESPN est.* 22 Dec. His L7 is 7.0 over his season average because of minutes (28.0 against 23.2). DAL plays only Thu 10 this week (a full day for us), then 4 games next week. **Not in this week's plan; a hold candidate for next week.**

## Since the last Injury Watch (7 Dec)

- **Our roster** (`espn_sync.py`, 8 Dec): Charles Bassey (24.8) dropped, Payton Pritchard (27.6) added.
- **New injuries:**
  - **Jamal Murray** (46.9) (ours, left ankle): day-to-day. Details are in *Our injured players*.
  - **Giannis Antetokounmpo** (57.5) (MIA, left toe): scratched Mon 7 @IND. Details are in the Pickups notes.
  - **Josh Giddey** (37.7) (our opponent's, hamstring): day-to-day, *ESPN est.* 10 Dec (news watch).
  - **Ty Jerome** (33.2) and **Cedric Coward** (33.2) (MEM, both rostered elsewhere): listed for Tue 8 vs SA, Jerome as questionable ([Air Alamo, 7 Dec](https://airalamo.com/spurs-grizzlies-injury-report-ty-jerome-questionable-and-memphis-chasing-last-year-s-spurs-story)); *ESPN est.* 08 Dec.
  - **Klay Thompson** (23.4) (MIA, left ankle, rolled Mon 7), **Gary Payton II** (13.7) (GS, left knee) and **Dalton Knecht** (7.1) (NY, knee): no timetable reported; *ESPN est.* 10, 10 and 08 Dec.
- **ESPN estimates moved:**
  - **Tobias Harris** (28.0), 08 → 13 Dec: ruled out Tue 8 @MEM to get into game shape, not after a setback. 13 Dec is simply SA's next game; no timetable reported ([RotoWire, 7 Dec](https://www.rotowire.com/basketball/headlines/tobias-harris-injury-wont-play-tuesday-542694); [Yahoo/Express-News, 6 Dec](https://sports.yahoo.com/nba/articles/san-antonio-injury-tobias-harris-193412455.html)).
  - **Dereck Lively II** (21.3), 14 → 22 Dec: that is the re-evaluation date. He is "multiple weeks" away ([Dallas Sports Journal, 7 Dec](https://dallassportsjournal.com/dereck-lively-return-mavericks-frontcourt/)).
  - Also moved: Trayce Jackson-Davis (12.3) 10 → 22 Dec, Bradley Beal (10.5) 10 → 31 Dec, Luguentz Dort (20.3) 08 → 17 Dec, Norman Powell (30.4) and RJ Barrett (34.8) 07 → 10 Dec, Julian Reese (15.2) 06 → 11 Dec, Mathurin and Matkovic 07 → 10 Dec.
- **Back:** Curry played Mon 7, which sent Bassey (24.8) to the bench. Coby White (28.5) (ours) started Mon 7 after his back soreness. Larsson, Demin and Akins are off the report.
- **Overrides** (news watch): added Powell `return 10 Dec`, Boozer `return 22 Dec` and Black `role 30`. The Mobley, Landale, Grant, Barrett and Reese rows ended.

## Notes

Findings recorded in `council/notes.csv` (`python council/notes.py add`). A note is *triggered* when the teammate it names is out (ESPN's injury feed, any status, or a news override).

**About players in this report:**

- **Jusuf Nurkic** (33.0) (UTAH, **us**), Hold: the user won't drop him before 21 Dec, so streaming plans leave his slot alone. He is ramping up from a partial plantar plate tear (right second toe) on a minutes restriction: 5 games since his 27 Nov debut at 18-22 min, 32.6 FP/g, including 60 FP (a triple-double) in 21 min on 29 Nov. The user expects him to be elite once the restriction lifts and doesn't want another team to pick him up. Last season 36.7 FP/g. No date has been reported for lifting the restriction. *(Recorded 07 Dec; user, 7 Dec; ESPN box scores 27 Nov-6 Dec (council/gamelog.py); https://www.nbcsports.com/nba/jusuf-nurkic/10205/news; until 21 Dec.)*

## Pickups for us

Free agents and waiver players getting 18+ minutes and 20+ FP/g since an absence opened their role, best first. Waiver players clear in 24 hours. *Also out* names short-term absences in the same games, which inflate the gain until those players return. **†** marks FP/g without the absentees that rests on 1 or 2 games (small sample).

Our five lowest current FP/g: Payton Pritchard (27.6) 26.0 (L7 31.0), Coby White (28.5) 26.4 (L7 31.7), Matas Buzelis (28.9) 26.8 (L7 31.3), Kel'el Ware (42.0 ‡ (35.0)) 30.2 (L7 53.0), Jusuf Nurkic (33.0) 32.6 (L7 22.3). A pickup at or above **32.6** beats all five.

| Player | NBA | Opening | Games without | Min without | Δ min | FP/g without | Season FP/g | L7 | L15 | L30 | League | Owned | Games |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Daniel Gafford** (29.9) | DAL | Dereck Lively II (21.3) (22 Dec), Marcus Sasser (9.5) (10 Dec), Caleb Martin (22.6) (10 Dec) | 2 | 33.0 | +9.9 | **52.0** † | 29.7 | 36.7 (3) | 33.8 (6) | 29.4 (13) | Free agent | 37% | 1 / 4 |
| **Jaxson Hayes** (27.5) | UTAH | Svi Mykhailiuk (16.9) (10 Dec), Josh Green (11.5) (16 Dec), Lauri Markkanen (39.4) (04 Jan), Jaren Jackson Jr. (33.3) (14 Dec) | 2 | 25.5 | +3.0 | **50.5** † | 28.2 | 44.0 (3) | 28.0 (6) → 31.6 (5) | 28.3 (12) → 30.4 (10) | Free agent | 10% | 2 / 4 |
| **Pelle Larsson** (24.7) | MIA | Giannis Antetokounmpo (57.5) (10 Dec) | 2 | 29.5 | +4.7 | **40.5** † | 23.6 | 17.7 (3) → 23.5 (2) | 23.4 (7) → 26.3 (6) | 22.8 (10) → 26.8 (8) | Free agent | 6% | 2 / 4 |
| **Tre Jones** (28.4) | CHI | Josh Giddey (37.7) (10 Dec), Norman Powell (30.4) (10 Dec), Caleb Wilson (34.3) (13 Dec) | 2 | 30.0 | +9.8 | **40.0** † | 25.9 | 28.3 (3) | 30.9 (7) | 27.1 (14) | Free agent | 14% | 2 / 4 |
| **Peyton Watson** (28.2) | CLE | Meleek Thomas (23.6) (10 Dec), Norchad Omier (12.6) (13 Jan), Nae'Qwan Tomlin (-0.8 †) (15 Dec), Evan Mobley (39.0) (10 Dec) | 1 | 31.0 | +3.9 | **39.0** † | 27.3 | 34.0 (3) | 32.3 (6) | 27.5 (12) | Free agent | 40% | 2 / 4 |
| **Isaiah Joe** (29.7) | DET | Cade Cunningham (49.0) (10 Dec) | 7 | 29.3 | +7.3 | **38.6** | 29.0 | 45.7 (3) | 41.1 (7) | 35.0 (9) | Free agent | 26% | 2 / 4 |
| **P.J. Washington** (28.4) | DAL | Dereck Lively II (21.3) (22 Dec), Marcus Sasser (9.5) (10 Dec), Caleb Martin (22.6) (10 Dec) | 2 | 41.5 | +17.0 | **36.5** † | 28.1 | 31.0 (3) | 27.8 (5) | 26.3 (11) | Free agent | 30% | 1 / 4 |
| **Nikola Jovic** (14.8) | MIA | Giannis Antetokounmpo (57.5) (10 Dec) | 2 | 23.0 | +12.2 | **36.5** † | 13.0 | 16.3 (3) | 21.2 (4) | 18.3 (6) | Free agent | 1% | 2 / 4 |
| **Dominick Barlow** (27.9) | PHI | Dean Wade (18.6) (10 Dec), Jaylen Brown (41.6) (10 Dec) | 4 | 21.0 | +5.0 | **35.8** | 31.7 | 36.5 (2) | 33.2 (5) | 31.7 (6) | Free agent | 6% | 2 / 2 |
| **Trey Lyles** (18.0) | MIN | Donte DiVincenzo (29.4) (03 Jan), Jaden McDaniels (38.5) (10 Dec), LaMelo Ball (35.2) (10 Dec), Anthony Edwards (48.6) (21 Dec) | 1 | 36.0 | +14.4 | **34.0** † | 17.0 | 23.0 (3) | 22.6 (7) | 18.5 (14) | Free agent | 1% | 2 / 3 |
| **Kelly Oubre Jr.** (28.0) | IND | Johnny Furphy (14.2) (10 Dec), Quenton Jackson (21.4) (26 Feb), Ben Sheppard (15.7 †) (02 Jan) | 2 | 34.5 | +9.2 | **34.0** † | 25.6 | 32.7 (3) | 31.4 (7) | 29.4 (14) | Free agent | 20% | 2 / 3 |
| **Trevon Brazile** (15.8) | DEN | Jamal Murray (46.9) (10 Dec), Spencer Jones (10.5) (17 Dec) | 1 | 28.0 | +15.0 | **34.0** † | 15.6 | 21.3 (3) | 13.3 (7) → 17.0 (5) | 12.5 (14) → 13.9 (12) | Free agent | 1% | 2 / 3 |
| **Terrence Shannon Jr.** (20.6) | MIN | Donte DiVincenzo (29.4) (03 Jan), Jaden McDaniels (38.5) (10 Dec), LaMelo Ball (35.2) (10 Dec), Anthony Edwards (48.6) (21 Dec) | 1 | 36.0 | +10.0 | **33.0** † | 22.9 | 28.0 (3) | 25.9 (7) | 24.4 (14) | Free agent | 9% | 2 / 3 |
| **Alex Caruso** (24.8) | OKC | Jaylin Williams (13.2) (10 Dec), Jalen Williams (31.0) (02 Mar), Cason Wallace (23.4 †) (02 Mar), Chet Holmgren (39.4) (02 Jan) | 6 | 25.0 | +16.0 | **33.0** | 25.5 | 30.0 (3) | 32.8 (5) | 24.6 (11) → 26.6 (10) | Free agent | 18% | 2 / 3 |
| **Cameron Johnson** (24.7) | DEN | Jamal Murray (46.9) (10 Dec), Spencer Jones (10.5) (17 Dec) | 1 | 36.0 | +7.6 | **32.0** † | 24.3 | 22.7 (3) | 26.1 (7) | 25.7 (14) | Free agent | 12% | 2 / 3 |
| **Derrick Jones Jr.** (25.5) | LAC | Yanic Konan Niederhauser (9.9) (10 Dec), Bradley Beal (10.5) (31 Dec), Jordan Miller (20.4) (02 Mar) | 5 | 29.0 | +3.4 | **31.6** | 26.0 | 36.0 (3) | 28.6 (7) | 24.3 (14) | Free agent | 10% | 2 / 3 |
| **Brice Sensabaugh** (23.9) | UTAH | Svi Mykhailiuk (16.9) (10 Dec), Josh Green (11.5) (16 Dec), Lauri Markkanen (39.4) (04 Jan), Jaren Jackson Jr. (33.3) (14 Dec) | 2 | 31.0 | +7.4 | **31.5** † | 21.1 | 31.3 (3) | 26.6 (7) | 25.7 (15) | Free agent | 8% | 2 / 4 |
| **Jaylin Sellers** (16.1) | CHI | Josh Giddey (37.7) (10 Dec), Norman Powell (30.4) (10 Dec), Caleb Wilson (34.3) (13 Dec) | 1 | 26.0 | +4.0 | **31.0** † | 14.2 | 31.0 (1) | 31.0 (2) | 24.3 (3) | Waivers | 0% | 2 / 4 |
| **Bryce McGowens** (16.7) | NO | Karlo Matkovic (12.3) (10 Dec), Bennedict Mathurin (13.4) (10 Dec), Julian Reese (15.2) (11 Dec) | 2 | 23.0 | +6.0 | **29.5** † | 15.2 | 30.0 (3) | 22.4 (5) | 18.4 (8) | Free agent | 1% | 2 / 4 |
| **Isaiah Collier** (19.8) | UTAH | Svi Mykhailiuk (16.9) (10 Dec), Josh Green (11.5) (16 Dec), Lauri Markkanen (39.4) (04 Jan), Jaren Jackson Jr. (33.3) (14 Dec) | 1 | 18.0 | +4.3 | **29.0** † | 15.5 | 29.0 (1) | 22.3 (3) | 17.4 (8) | Free agent | 2% | 2 / 4 |
| **Mikel Brown Jr.** (22.6) | BKN | Moritz Wagner (17.8) (10 Dec), Nolan Traore (23.2) (27 Jan) | 5 | 28.0 | +3.8 | **28.6** | 21.0 | 30.0 (3) | 26.0 (7) | 21.9 (12) | Free agent | 9% | 2 / 4 |
| **Will Riley** (10.5) | WSH | Deandre Ayton (14.2) (10 Dec), Tristan Vukcevic (17.3) (14 Dec), Justin Champagnie (27.3) (25 Feb), Jamir Watkins (19.4) (02 Apr) | 1 | 22.0 | +10.7 | **28.0** † | 6.0 | 13.3 (3) | 10.5 (6) | 8.3 (13) | Free agent | 0% | 2 / 4 |
| **Tristan da Silva** (26.0) | ORL | Noah Penda (12.1) (14 Dec), Jonathan Isaac (9.4) (14 Dec), Paolo Banchero (41.8 †) (14 Dec) | 10 | 29.0 | +7.6 | **27.9** | 26.9 | 41.0 (2) | 31.8 (6) | 28.5 (11) | Free agent | 14% | 2 / 4 |
| **Kris Murray** (18.9) | MEM | Cameron Boozer (38.3) (21 Dec) | 8 | 28.1 | +23.1 | **27.6** | 15.7 | 27.0 (3) | 29.6 (7) | 18.5 (14) | Free agent | 4% | 2 / 4 |
| **Landry Shamet** (20.6) | NY | OG Anunoby (34.0) (10 Dec), Jordan Clarkson (10.6) (10 Dec) | 5 | 34.0 | +6.4 | **27.4** | 20.6 | 23.3 (3) | 23.6 (7) | 23.0 (15) | Free agent | 3% | 2 / 3 |
| **Anthony Black** (31.5 ‡ (30.2)) | ORL | Noah Penda (12.1) (14 Dec), Jonathan Isaac (9.4) (14 Dec), Paolo Banchero (41.8 †) (14 Dec) | 9 | 32.0 | +3.1 | **26.2** | 33.4 | 29.5 (2) | 21.6 (5) | 33.2 (12) | Free agent | 59% | 2 / 4 |
| **Malik Monk** (17.8) | SAC | Zach LaVine (30.5) (16 Dec), Ben Simmons (22.0) (01 Oct) | 3 | 23.0 | +8.5 | **26.0** | 15.8 | — | 24.7 (3) | 16.1 (10) | Free agent | 9% | 2 / 3 |
| **AJ Green** (14.6) | MIL | Myles Turner (29.0) (12 Jan) | 3 | 20.0 | +10.0 | **25.7** | 11.3 | 25.7 (3) | 11.3 (7) → 13.7 (6) | 9.4 (14) → 11.6 (11) | Free agent | 1% | 2 / 4 |
| **John Collins** (24.3) | DET | Cade Cunningham (49.0) (10 Dec) | 7 | 26.6 | +4.9 | **25.4** | 24.1 | 26.3 (3) | 25.3 (7) | 25.4 (14) | Free agent | 55% | 2 / 4 |
| **Obi Toppin** (18.7) | IND | Johnny Furphy (14.2) (10 Dec), Quenton Jackson (21.4) (26 Feb), Ben Sheppard (15.7 †) (02 Jan) | 2 | 23.0 | +4.0 | **25.0** † | 19.2 | 19.7 (3) | 17.7 (7) | 16.2 (14) | Free agent | 5% | 2 / 3 |
| **Julian Strawther** (14.0) | DEN | Jamal Murray (46.9) (10 Dec), Spencer Jones (10.5) (17 Dec) | 1 | 28.0 | +12.2 | **25.0** † | 15.2 | 17.0 (3) | 15.2 (5) | 15.2 (5) | Free agent | 0% | 2 / 3 |
| **Precious Achiuwa** (26.1) | SAC | Zach LaVine (30.5) (16 Dec), Ben Simmons (22.0) (01 Oct) | 5 | 21.8 | +8.5 | **22.8** | 23.9 | 18.0 (3) → 26.5 (2) | 22.0 (6) → 26.2 (5) | 18.7 (10) → 24.4 (7) | Free agent | 11% | 2 / 3 |
| **Danny Wolf** (21.6) | BKN | Moritz Wagner (17.8) (10 Dec), Nolan Traore (23.2) (27 Jan) | 5 | 24.8 | +4.0 | **22.6** | 21.4 | 34.7 (3) | 21.0 (7) | 21.9 (14) | Free agent | 4% | 2 / 4 |
| **Christian Anderson** (19.4) | CHA | Kon Knueppel (33.5 †) (12 Dec) | 10 | 19.5 | — | **22.6** | 14.7 | 13.3 (3) → 19.5 (2) | 25.5 (6) → 30.4 (5) | 21.7 (11) → 23.8 (10) | Free agent | 1% | 2 / 4 |
| **Leaky Black** (17.8) | SAC | Zach LaVine (30.5) (16 Dec), Ben Simmons (22.0) (01 Oct) | 6 | 19.2 | +5.9 | **22.3** | 17.4 | 19.7 (3) → 23.0 (2) | 16.3 (6) → 17.0 (5) | 16.2 (13) → 16.5 (12) | Free agent | 0% | 2 / 3 |
| **Goga Bitadze** (19.5) | ORL | Noah Penda (12.1) (14 Dec), Jonathan Isaac (9.4) (14 Dec), Paolo Banchero (41.8 †) (14 Dec) | 10 | 20.6 | +7.3 | **22.2** | 17.1 | 23.5 (2) | 22.0 (6) | 20.8 (13) | Free agent | 0% | 2 / 4 |
| **Jamison Battle** (14.2) | TOR | RJ Barrett (34.8) (10 Dec), Trayce Jackson-Davis (12.3) (22 Dec), Kawhi Leonard (45.0 †) (13 Dec) | 2 | 24.0 | +4.4 | **21.5** † | 16.0 | 19.3 (3) | 17.5 (6) | 17.8 (13) | Free agent | 0% | 2 / 4 |
| **Luguentz Dort** (20.3) (out, ESPN est. back 17 Dec) | ATL | CJ McCollum (30.4) (19 Dec) | 8 | 25.2 | +6.2 | **21.1** | 19.8 | 16.3 (3) → 22.0 (2) | 22.2 (6) → 25.6 (5) | 18.3 (12) → 19.5 (11) | Free agent | 3% | 2 / 4 |
| **Adem Bona** (16.6) | PHI | Dean Wade (18.6) (10 Dec), Jaylen Brown (41.6) (10 Dec) | 5 | 18.2 | +9.2 | **20.6** | 15.1 | 26.3 (3) | 18.9 (7) | 18.9 (7) | Free agent | 0% | 2 / 2 |
| **Jordan Goodwin** (21.6) | PHX | Dejounte Murray (31.2) (10 Dec), Mark Williams (31.9) (03 Feb) | 10 | 20.7 | — | **20.0** | 22.9 | 8.3 (3) | 17.0 (7) | 22.3 (13) | Free agent | 2% | 2 / 4 |

### Notes

Reported timelines first, *ESPN est.* beside them. Findings from the [7 Dec research](20261207-injury-watch.md) and from this run's news watch carry forward with their links.

- **Daniel Gafford** (29.9) (DAL): starts at center, 27.3 min over his last 7 games, with 32 points and 11 rebounds in 33 min on 4 Dec ([CBS, 5 Dec](https://www.cbssports.com/nba/players/2892001/daniel-gafford/)). Lively is in non-contact practice and will be re-evaluated in about two weeks ([Yahoo, 7 Dec](https://sports.yahoo.com/nba/breaking-news/article/dereck-lively-ii-injury-update-mavericks-to-re-evaluate-center-in-2-weeks-due-to-foot-injury-154109106.html)), *ESPN est.* 22 Dec. Once Lively is back, the plan is to split the center minutes between the two ([Dallas Sports Journal, 7 Dec](https://dallassportsjournal.com/dereck-lively-return-mavericks-frontcourt/)). Caleb Martin (ankle) and Marcus Sasser are game-time decisions for Thu 10 ([CBS, 6 Dec](https://www.cbssports.com/nba/teams/DAL/dallas-mavericks/injuries/)), *ESPN est.* 10 Dec. His "without" figure of 52.0 rests on 2 games, a small sample. DAL plays once this week.
- **P.J. Washington** (28.4) (DAL): starts while Caleb Martin is out. Martin is a game-time decision for Thu 10, DAL's only game this week. His 41.5 min rests on 2 games, a small sample.
- **Jaxson Hayes** (27.5) (UTAH): comes off the bench behind our Nurkic (33.0) at about 24 min ([NBC, 4 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-04/jaxson-hayes-posts-double-double-off-bench)). His L7 44.0 (3) is 15.8 over his season average, on minutes (26.3 against 23.7). A return by Jaren Jackson Jr. (33.3) would cut into them (re-evaluation by Sun 13, [KSL, 6 Dec](https://sports.ksl.com/nba/utah-jazz/utah-jazz-bucks-young-win/579444); *ESPN est.* 14 Dec).
- **Pelle Larsson** (24.7) / **Nikola Jovic** (14.8) (MIA): Giannis was scratched about an hour before Mon 7 @IND because he "just didn't feel good enough to go". No timetable has been reported, and Spoelstra noted "we have a couple extra days" ([Sun Sentinel via Yahoo, 8 Dec](https://sports.yahoo.com/nba/articles/heat-crumble-indiana-absence-giannis-023200241.html)). *ESPN est.* 10 Dec. An "out" listing for Thu 10 vs CLE comes from an automated feed, not a Heat report, so it is unconfirmed. Bobby Portis started in his place. Larsson started and played 29 min (14 points, 6 rebounds); his ankle was no problem. Jovic played 27 min off the bench (12 points, 5 rebounds, 9 assists) in a 138-110 loss ([ESPN box, 7 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937103)). MIA plays next on Thu 10, a full day for us.
- **Tre Jones** (28.4) (CHI): a stand-in start for Josh Giddey (37.7), who is day-to-day and expected to travel for Thu 10. Powell is due back from Thu 10 too, so the role rate does not apply (news watch).
- **Peyton Watson** (28.2) (CLE): starts at forward while Mobley is out (*ESPN est.* 10 Dec). His L7 34.0 (3) is 6.7 over his season average because of the start (news watch).
- **Isaiah Joe** (29.7) (DET): starts while Cade is out (no timetable reported, *ESPN est.* 10 Dec). He is on the Shortlist.
- **Dominick Barlow** (27.9) (PHI): the start probably ends when Jaylen Brown returns (no timetable reported, *ESPN est.* 10 Dec; news watch).
- **Kelly Oubre Jr.** (28.0) (IND): plays 24–31 min off the bench, with thin wing depth. His L7 32.7 (3) is 7.0 over his season average, on minutes (29.0 against 25.6).
- **Kris Murray** (18.9) (MEM): starts while Cameron Boozer (38.3) is out. Boozer will miss at least a month with a sprained right ankle ([NBA.com](https://www.nba.com/news/memphis-cameron-boozer-to-miss-at-least-a-month-with-sprained-right-ankle)); *ESPN est.* 21 Dec, override 22 Dec. Rate 18.9.
- **Trey Lyles** (18.0), **Terrence Shannon Jr.** (20.6), **Trevon Brazile** (15.8) and **Jaylin Sellers** (16.1): their "without" figures rest on 1 game each, small samples. They were not researched.

## Injured and available, back soon

Free agents and waiver players ESPN expects back within 14 days, worth 25+ FP/g on their current, projected or last-season average.

- **Our IR slot:** taken by Jalen Duren (43.4 †). A stash costs a bench spot until it frees up.

| Player | NBA | Injury | ESPN est. | Days | Current FP/g | L7 | L15 | L30 | Projected | 2026 | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Dejounte Murray** (31.2) | PHX | Not Injury Related | 10 Dec | 2 | 30.6 | — | — | 13.7 (3) → 12.0 (2) | 39.0 | 36.5 | Waivers | 74% | 2 / 4 |
| **Damian Lillard** (32.9) | POR | Right Calf Soreness | 10 Dec | 2 | 31.4 | — | 40.0 (2) | 31.2 (10) | 38.6 | 0.0 | Free agent | 90% | 2 / 3 |
| **Jaren Jackson Jr.** (33.3) | UTAH | Right Knee | 14 Dec | 6 | 27.0 | — | — | — | 38.1 | 35.9 | Free agent | 55% | 2 / 4 |
| **Norman Powell** (30.4) | CHI | Right Hamstring Strain | 10 Dec | 2 | 30.1 | — | — | 36.2 (5) | 36.0 | 33.0 | Free agent | 71% | 2 / 4 |
| **Kon Knueppel** (33.5 †) | CHA | Left Hamstring Strain | 12 Dec | 4 | -2.0 | — | — | — | 35.2 | 34.1 | Free agent | 76% | 2 / 4 |
| **Jrue Holiday** (30.5) | POR | Left Shoulder Soreness | 10 Dec | 2 | 30.4 | 18.5 (2) | 28.8 (6) | 28.9 (14) | 28.1 | 34.9 | Free agent | 53% | 2 / 3 |
| **Caleb Wilson** (34.3) | CHI | Right Hand | 13 Dec | 5 | 34.9 | — | — | 25.0 (2) → 24.0 (1) | 34.9 | — | Free agent | 77% | 2 / 4 |
| **OG Anunoby** (34.0) | NY | Right Hamstring Soreness | 10 Dec | 2 | 32.5 | 45.5 (2) | 45.0 (3) | 34.6 (10) | 33.1 | 34.5 | Waivers | 84% | 2 / 3 |
| **Julian Reese** (15.2) | NO | Right Knee | 11 Dec | 3 | 4.3 | — | — | 4.6 (5) | — | 33.8 | Free agent | 0% | 2 / 4 |
| **CJ McCollum** (30.4) | ATL | Left Calf Strain | 19 Dec | 11 | 28.9 | — | — | 36.2 (4) | 32.4 | 32.7 | Free agent | 58% | 2 / 4 |
| **Zach LaVine** (30.5) | SAC | Right Knee Soreness | 16 Dec | 8 | 32.6 | — | 32.0 (1) | 33.0 (7) | 32.0 | 28.3 | Free agent | 70% | 2 / 3 |
| **Deandre Ayton** (14.2) | WSH | Illness | 10 Dec | 2 | 11.3 | 5.5 (2) | 5.8 (5) | 6.2 (13) → 6.7 (12) | 25.3 | 31.6 | Free agent | 7% | 2 / 4 |
| **Scotty Pippen Jr.** (18.7) | MEM | Back Soreness | 08 Dec | 0 | 14.2 | — | — | — | 30.6 | 27.1 | Free agent | 7% | 2 / 4 |
| **Tobias Harris** (28.0) | SA | Left Calf Strain | 13 Dec | 5 | — | — | — | — | 30.1 | 28.0 | Free agent | 39% | 2 / 4 |
| **Jerami Grant** (23.5) | MEM | Left Calf Strain | 08 Dec | 0 | 20.3 | — | — | 22.7 (6) → 26.8 (5) | 27.0 | 28.8 | Free agent | 6% | 2 / 4 |
| **Bennedict Mathurin** (13.4) | NO | Left Foot | 10 Dec | 2 | 8.0 | -1.0 (1) → — | -1.0 (1) → — | 2.5 (4) → 3.7 (3) | 25.1 | 27.6 | Free agent | 5% | 2 / 4 |
| **Dereck Lively II** (21.3) | DAL | Right Foot Surgery | 22 Dec | 14 | — | — | — | — | 27.4 | 21.3 | Free agent | 4% | 1 / 4 |

### Notes

- **Damian Lillard** (32.9) (POR, right calf): no timetable reported; *ESPN est.* 10 Dec. He has missed 5 straight games as "injury management" ([NBC, 4 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-04/damian-lillard-calf-out-again-saturday-vs-mem)), and Nori is "not overly concerned … yet" ([Hoops Rumors, 2 Dec](https://www.hoopsrumors.com/2026/12/trail-blazers-notes-lillard-nori-avdija-morant.html)). POR plays next Thu 10 @DAL.
- **Jaren Jackson Jr.** (33.3) (UTAH, torn right MCL): to be re-evaluated this week, by Sun 13 ([KSL, 6 Dec](https://sports.ksl.com/nba/utah-jazz/utah-jazz-bucks-young-win/579444)). *ESPN est.* 14 Dec; override 09 Dec as a floor.
- **Norman Powell** (30.4) (CHI, hamstring): Thu 10 @ORL is the target ([ClutchPoints](https://clutchpoints.com/nba/chicago-bulls/bulls-news-tiago-splitter-target-date-norman-powell-return)). *ESPN est.* 10 Dec; override 10 Dec.
- **Dejounte Murray** (31.2) (PHX, waivers): counted from Thu 10 (override; trade watch). *ESPN est.* 10 Dec.
- **Kon Knueppel** (33.5 †) (CHA, hamstring): no re-evaluation result reported. *ESPN est.* 12 Dec; override 14 Dec. Small sample.
- **Jrue Holiday** (30.5) (POR, left shoulder): day-to-day, no timetable reported ([HoopsNightly, 6 Dec](https://hoopsnightly.com/injuries/3216-jrue-holiday-day-to-day)). *ESPN est.* 10 Dec.
- **Caleb Wilson** (34.3) (CHI, hand): no full-contact practice as of 5 Dec, and he will likely start on a minutes restriction ([Chicago Sun-Times, 5 Dec](https://chicago.suntimes.com/bulls/2026/12/05/bulls-matas-buzelis-dismisses-team-better-without-caleb-wilson)). *ESPN est.* 13 Dec; override 16 Dec.
- **OG Anunoby** (34.0) (NY, waivers, right hamstring): no timetable reported. His next chance is Thu 10 @CHA ([CBS/RotoWire, 6 Dec](https://www.cbssports.com/fantasy/basketball/news/knicks-og-anunoby-wont-play-sunday-542540/)). *ESPN est.* 10 Dec.
- **CJ McCollum** (30.4) (ATL, calf): re-evaluation about 15 Dec ([Roundtable, 5 Dec](https://roundtable.io/sports/nba/hawks/news/hawks-cj-mccollum-hopes-to-resume-jumping-and-shooting-monday)). *ESPN est.* 19 Dec; override 16 Dec.
- **Zach LaVine** (30.5) (SAC, knee): out at least two more weeks from 2 Dec ([ESPN, 2 Dec](https://espn.com/nba/story/_/id/50668386/kings-zach-lavine-least-2-more-weeks-due-knee)). *ESPN est.* 16 Dec.
- **Tobias Harris** (28.0) (SA, calf): ruled out Tue 8 @MEM to get into game shape. No timetable reported ([FantasyPros, 7 Dec](https://www.fantasypros.com/nba/news/625024/tobias-harris-calf-ruled-out-tuesday.php)). *ESPN est.* 13 Dec, which is SA's next game.
- **Deandre Ayton** (14.2) (WSH, illness): expected back Thu 10 ([RotoWire, 6 Dec](https://www.rotowire.com/basketball/headlines/deandre-ayton-injury-ruled-out-sunday-542509)). *ESPN est.* 10 Dec.
- **Scotty Pippen Jr.** (18.7) (MEM, back): out indefinitely, no timetable reported. *ESPN est.* 08 Dec is a placeholder; override 12 Dec.
- **Jerami Grant** (23.5) (MEM, calf): no result has been reported from the re-evaluation due about 7 Dec. *ESPN est.* 08 Dec; his override has ended.
- **Dereck Lively II** (21.3) (DAL, foot): in non-contact practice, re-evaluated in about two weeks ([Yahoo, 7 Dec](https://sports.yahoo.com/nba/breaking-news/article/dereck-lively-ii-injury-update-mavericks-to-re-evaluate-center-in-2-weeks-due-to-foot-injury-154109106.html)). *ESPN est.* 22 Dec.
- **Julian Reese** (15.2) and **Bennedict Mathurin** (13.4) (NO): neither is in the rotation. *ESPN est.* 11 and 10 Dec.

## Injured and on no roster, by rate

Every injured free agent and waiver player rated 15+, highest rate first: players to watch and stash. **Back** marks an ESPN est. within 14 days. Our five-lowest floor is 32.6. 32 more rated under 15 are in the team sections or *Other injuries*.

| Player | NBA | Status | Injury | ESPN est. | Days | Back | Season FP/g | L7 | L15 | L30 | Projected | 2026 | League | Owned | Games |
|---|---|---|---|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Jimmy Butler III** (41.6) | GS | Out | Right Knee Surgery | 02 Jan | 25 | — | — | — | — | — | 38.8 | 41.6 | Free agent | 27% | 2 / 4 |
| **Lauri Markkanen** (39.4) | UTAH | Out | Right Hand Fracture | 04 Jan | 27 | — | 32.5 | — | — | — | 38.7 | 44.4 | Free agent | 71% | 2 / 4 |
| **Chet Holmgren** (39.4) | OKC | Out | Right Knee | 02 Jan | 25 | — | 40.0 | — | — | — | 37.9 | 41.0 | Free agent | 74% | 2 / 3 |
| **Caleb Wilson** (34.3) | CHI | Out | Right Hand | 13 Dec | 5 | **back** | 34.9 | — | — | 25.0 (2) → 24.0 (1) | 34.9 | — | Free agent | 77% | 2 / 4 |
| **OG Anunoby** (34.0) | NY | Day-To-Day | Right Hamstring Soreness | 10 Dec | 2 | **back** | 32.5 | 45.5 (2) | 45.0 (3) | 34.6 (10) | 33.1 | 34.5 | Waivers | 84% | 2 / 3 |
| **Kon Knueppel** (33.5 †) | CHA | Out | Left Hamstring Strain | 12 Dec | 4 | **back** | -2.0 | — | — | — | 35.2 | 34.1 | Free agent | 76% | 2 / 4 |
| **Jaren Jackson Jr.** (33.3) | UTAH | Out | Right Knee | 14 Dec | 6 | **back** | 27.0 | — | — | — | 38.1 | 35.9 | Free agent | 55% | 2 / 4 |
| **Damian Lillard** (32.9) | POR | Out | Right Calf Soreness | 10 Dec | 2 | **back** | 31.4 | — | 40.0 (2) | 31.2 (10) | 38.6 | 0.0 | Free agent | 90% | 2 / 3 |
| **Kristaps Porzingis** (32.3) | GS | Out | Illness | 02 Jan | 25 | — | — | — | — | — | 36.9 | 32.3 | Free agent | 30% | 2 / 4 |
| **Mark Williams** (31.9) | PHX | Out | Left Shoulder Surgery | 03 Feb | 57 | — | — | — | — | — | 31.0 | 31.9 | Free agent | 5% | 2 / 4 |
| **Shaedon Sharpe** (31.2) | POR | Out | Right Knee Surgery | 02 Mar | 84 | — | — | — | — | — | 24.8 | 31.2 | Free agent | 6% | 2 / 3 |
| **Dejounte Murray** (31.2) | PHX | Out | Not Injury Related | 10 Dec | 2 | **back** | 30.6 | — | — | 13.7 (3) → 12.0 (2) | 39.0 | 36.5 | Waivers | 74% | 2 / 4 |
| **Jalen Williams** (31.0) | OKC | Out | Left Leg Fracture | 02 Mar | 84 | — | 26.3 | — | — | — | 41.0 | 35.2 | Free agent | 36% | 2 / 3 |
| **Zach LaVine** (30.5) | SAC | Out | Right Knee Soreness | 16 Dec | 8 | **back** | 32.6 | — | 32.0 (1) | 33.0 (7) | 32.0 | 28.3 | Free agent | 70% | 2 / 3 |
| **Jrue Holiday** (30.5) | POR | Day-To-Day | Left Shoulder Soreness | 10 Dec | 2 | **back** | 30.4 | 18.5 (2) | 28.8 (6) | 28.9 (14) | 28.1 | 34.9 | Free agent | 53% | 2 / 3 |
| **Norman Powell** (30.4) | CHI | Out | Right Hamstring Strain | 10 Dec | 2 | **back** | 30.1 | — | — | 36.2 (5) | 36.0 | 33.0 | Free agent | 71% | 2 / 4 |
| **CJ McCollum** (30.4) | ATL | Out | Left Calf Strain | 19 Dec | 11 | **back** | 28.9 | — | — | 36.2 (4) | 32.4 | 32.7 | Free agent | 58% | 2 / 4 |
| **Donte DiVincenzo** (29.4) | MIN | Out | Right Achilles Surgery | 03 Jan | 26 | — | — | — | — | — | 23.0 | 29.4 | Free agent | 2% | 2 / 3 |
| **Myles Turner** (29.0) | MIL | Out | Right Knee Sprain | 12 Jan | 35 | — | 28.2 | — | 32.0 (4) → 35.7 (3) | 28.4 (10) → 29.2 (9) | 28.4 | 28.6 | Free agent | 36% | 2 / 4 |
| **Tobias Harris** (28.0) | SA | Out | Left Calf Strain | 13 Dec | 5 | **back** | — | — | — | — | 30.1 | 28.0 | Free agent | 39% | 2 / 4 |
| **Justin Champagnie** (27.3) | WSH | Out | Right Foot | 25 Feb | 79 | — | 25.0 | — | — | — | — | 24.0 | Free agent | 1% | 2 / 4 |
| **Moses Moody** (24.8) | GS | Out | Left Knee Surgery | 30 Dec | 22 | — | — | — | — | — | 22.4 | 24.8 | Free agent | 0% | 2 / 4 |
| **Meleek Thomas** (23.6) | CLE | Day-To-Day | Illness | 10 Dec | 2 | **back** | 24.6 | 18.5 (2) | 22.8 (5) | 25.3 (13) | — | — | Free agent | 7% | 2 / 4 |
| **Jerami Grant** (23.5) | MEM | Out | Left Calf Strain | 08 Dec | 0 | **back** | 20.3 | — | — | 22.7 (6) → 26.8 (5) | 27.0 | 28.8 | Free agent | 6% | 2 / 4 |
| **Cason Wallace** (23.4 †) | OKC | Out | Left Shoulder Surgery | 02 Mar | 84 | — | 18.7 | — | — | — | 24.0 | 25.2 | Free agent | 6% | 2 / 3 |
| **Nolan Traore** (23.2) | BKN | Out | Right Hamstring Strain | 27 Jan | 50 | — | 24.9 | — | — | 24.7 (6) | 21.6 | 17.5 | Free agent | 3% | 2 / 4 |
| **Caleb Martin** (22.6) | DAL | Out | Left Ankle Sprain | 10 Dec | 2 | **back** | 22.4 | — | 42.0 (3) | 28.5 (10) | 12.4 | 11.7 | Free agent | 1% | 1 / 4 |
| **Ben Simmons** (22.0) | SAC | Out | Right Achilles Surgery | 01 Oct | 297 | — | — | — | — | — | 22.0 | — | Free agent | 1% | 2 / 3 |
| **Quenton Jackson** (21.4) | IND | Out | Foot Fracture | 26 Feb | 80 | — | 22.9 | 25.5 (2) | 20.2 (5) | 21.6 (12) | — | 18.3 | Free agent | 2% | 2 / 3 |
| **Dereck Lively II** (21.3) | DAL | Out | Right Foot Surgery | 22 Dec | 14 | **back** | — | — | — | — | 27.4 | 21.3 | Free agent | 4% | 1 / 4 |
| **Jordan Miller** (20.4) | LAC | Out | Left Shoulder Surgery | 02 Mar | 84 | — | — | — | — | — | — | 20.4 | Free agent | 0% | 2 / 3 |
| **Luguentz Dort** (20.3) | ATL | Out | Left Shoulder Sprain | 17 Dec | 9 | **back** | 19.8 | 16.3 (3) → 22.0 (2) | 22.2 (6) → 25.6 (5) | 18.3 (12) → 19.5 (11) | 21.2 | 18.7 | Free agent | 3% | 2 / 4 |
| **Jamir Watkins** (19.4) | WSH | Out | Left Knee Surgery | 02 Apr | 115 | — | — | — | — | — | — | 19.4 | Free agent | 0% | 2 / 4 |
| **Scotty Pippen Jr.** (18.7) | MEM | Out | Back Soreness | 08 Dec | 0 | **back** | 14.2 | — | — | — | 30.6 | 27.1 | Free agent | 7% | 2 / 4 |
| **Dean Wade** (18.6) | PHI | Out | Illness | 10 Dec | 2 | **back** | 19.5 | — | 7.0 (2) | 19.6 (7) | 16.3 | 18.4 | Free agent | 1% | 2 / 2 |
| **GG Jackson** (18.5) | MEM | Out | Left Foot Surgery | 18 Jan | 41 | — | 12.4 | — | — | 14.2 (4) → 17.3 (3) | 23.3 | 23.4 | Free agent | 1% | 2 / 4 |
| **Javonte Green** (18.2) | DET | Day-To-Day | Left Groin | 10 Dec | 2 | **back** | 15.9 | 8.3 (3) → 23.0 (1) | 16.0 (7) → 22.0 (5) | 17.0 (14) → 19.7 (12) | — | 17.4 | Free agent | 1% | 2 / 4 |
| **Moritz Wagner** (17.8) | BKN | Out | Left Knee Soreness | 10 Dec | 2 | **back** | 18.8 | — | 11.0 (2) → 21.0 (1) | 18.4 (9) → 20.6 (8) | 14.2 | 12.6 | Free agent | 1% | 2 / 4 |
| **Tristan Vukcevic** (17.3) | WSH | Out | Left Hip Pinched Nerve | 14 Dec | 6 | **back** | — | — | — | — | 16.9 | 17.3 | Free agent | 0% | 2 / 4 |
| **Svi Mykhailiuk** (16.9) | UTAH | Out | Left Calf Strain | 10 Dec | 2 | **back** | 13.8 | — | 26.7 (3) | 18.2 (11) | — | 18.5 | Free agent | 0% | 2 / 4 |
| **Ben Sheppard** (15.7 †) | IND | Out | Left Knee | 02 Jan | 25 | — | 5.0 | — | — | — | 13.1 | 16.1 | Free agent | 0% | 2 / 3 |
| **Mouhamed Gueye** (15.3) | ATL | Out | Left Foot Fracture | 19 Dec | 11 | **back** | — | — | — | — | 14.2 | 15.3 | Free agent | 0% | 2 / 4 |
| **Julian Reese** (15.2) | NO | Day-To-Day | Right Knee | 11 Dec | 3 | **back** | 4.3 | — | — | 4.6 (5) | — | 33.8 | Free agent | 0% | 2 / 4 |

### Notes

Unchanged since the [7 Dec research](20261207-injury-watch.md) (under 24 hours old); reported timeline first, *ESPN est.* beside it.

- **Jimmy Butler III** (41.6) (GS, ACL): "still a ways away", with reports pointing to mid or late January ([NBC Bay Area, 1 Dec](https://www.nbcbayarea.com/nba/golden-state-warriors/jimmy-butler-rehab-update-steph-curry/4183960/)). *ESPN est.* 02 Jan.
- **Lauri Markkanen** (39.4) (UTAH, right hand fracture): to be re-evaluated this week, by Sun 13 ([KSL, 6 Dec](https://sports.ksl.com/nba/utah-jazz/utah-jazz-bucks-young-win/579444)). *ESPN est.* 04 Jan. If he is cleared, he becomes a stash for next week.
- **Chet Holmgren** (39.4) (OKC, patellar tendon): out 8–10 weeks from 30 Oct, so about 25 Dec to 8 Jan ([NBA.com](https://www.nba.com/news/chet-holmgren-out-8-10-weeks-with-patellar-tendon-tear)). *ESPN est.* 02 Jan.
- **Kristaps Porzingis** (32.3) (GS): stepped away on 6 Nov for his health, no timetable reported, retirement talk ([CBS, 6 Nov](https://www.cbssports.com/nba/news/warriors-kristaps-porzingis-stepping-away-ongoing-health-issues/)). *ESPN est.* 02 Jan. **Not a stash.**
- **Mark Williams** (31.9) (PHX, labrum): mid-February ([SI, 11 Sep](https://www.si.com/nba/suns/onsi/insider-reveals-when-phoenix-suns-center-mark-williams-should-return-from-injury)). *ESPN est.* 03 Feb.
- **Shaedon Sharpe** (31.2) (POR, meniscus): to be re-evaluated about late February ([KATU](https://katu.com/sports/trail-blazers/shaedon-sharpe-has-successful-right-meniscus-surgery-rehab-starts-reevaluation-in-6-months-portland-oregon-ucla-ripcity)). *ESPN est.* 02 Mar.
- **Jalen Williams** (31.0) (OKC, leg fracture): to be re-evaluated before the end of the regular season ([Yahoo, 29 Oct](https://sports.yahoo.com/articles/thunder-star-jalen-williams-undergoes-000104540.html)). *ESPN est.* 02 Mar.
- **Donte DiVincenzo** (29.4) (MIN, Achilles): targeting January ([Basketnews, 24 Nov](https://basketnews.com/news-260150-donte-divincenzo-return-timeline-revealed-in-massive-timberwolves-update.html)). *ESPN est.* 03 Jan.
- **Myles Turner** (29.0) (MIL, MCL): to be re-evaluated about 11 Jan ([Yahoo](https://sports.yahoo.com/nba/articles/bucks-brutal-myles-turner-injury-170900146.html)). *ESPN est.* 12 Jan.
- Players marked **back** have their timelines in the notes above.

## Yet to play this season

Injured players with no game yet this season, worth 25+ FP/g on ESPN's projection or last season, by expected return. None has played this season, so none has an L7, L15 or L30. Their value is last season and the projection. Our five-lowest floor is 32.6.

| Player | NBA | Injury | ESPN est. | Days | Projected FP/g (min) | 2026 FP/g (GP) | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---|---:|---|
| **Tobias Harris** (28.0) | SA | Left Calf Strain | 13 Dec | 5 | 30.1 (30.5) | 28.0 (63) | Free agent | 39% | 2 / 4 |
| **Dereck Lively II** (21.3) | DAL | Right Foot Surgery | 22 Dec | 14 | 27.4 (23.6) | 21.3 (7) | Free agent | 4% | 1 / 4 |
| **Bradley Beal** (10.5) | LAC | Right Knee Inflammation | 31 Dec | 23 | 25.6 (25.3) | 10.5 (6) | Free agent | 1% | 2 / 3 |
| **Jimmy Butler III** (41.6) | GS | Right Knee Surgery | 02 Jan | 25 | 38.8 (32.4) | 41.6 (38) | Free agent | 27% | 2 / 4 |
| **Kristaps Porzingis** (32.3) | GS | Illness | 02 Jan | 25 | 36.9 (27.7) | 32.3 (32) | Free agent | 30% | 2 / 4 |
| **Donte DiVincenzo** (29.4) | MIN | Right Achilles Surgery | 03 Jan | 26 | 23.0 (24.1) | 29.4 (82) | Free agent | 2% | 2 / 3 |
| **Mark Williams** (31.9) | PHX | Left Shoulder Surgery | 03 Feb | 57 | 31.0 (24.9) | 31.9 (60) | Free agent | 5% | 2 / 4 |
| **Shaedon Sharpe** (31.2) | POR | Right Knee Surgery | 02 Mar | 84 | 24.8 (25.4) | 31.2 (50) | Free agent | 6% | 2 / 3 |

## Our injured players

- **Jamal Murray** (46.9) (DEN): Day-To-Day, Left Ankle; ESPN est. back 10 Dec.
- **Cade Cunningham** (49.0) (DET): Out, Right Knee; ESPN est. back 10 Dec.
- **Jalen Duren** (43.4 †) (DET): Out, Left Ankle Sprain; ESPN est. back 10 Dec.
- **Kawhi Leonard** (45.0 †) (TOR): Out, Left Knee Inflammation; ESPN est. back 13 Dec.

- **Research (reported timeline first, *ESPN est.* beside it; form from `council/form.py`):**
  - **Jamal Murray** (46.9) (DEN, left ankle): hurt Sun 6 vs SAC when he stepped on Domantas Sabonis's foot. He left at 5:40 of the 4th and didn't return (31 min, 15 points) ([Basketnews, 7 Dec](https://basketnews.com/news-260835-nuggets-star-jamal-murrays-status-revealed-after-injury-vs-kings.html)). He is day-to-day and "will continue to be further evaluated later this week" ([FantasyPros citing HoopsHype, 7 Dec](https://www.fantasypros.com/nba/news/624980/jamal-murray-ankle-considered-day-to-day.php)). Early X-ray results were described as positive ([Heavy via Yahoo, 7 Dec](https://sports.yahoo.com/nba/articles/denver-nuggets-good-jamal-murray-150233181.html)). **No timetable reported**; *ESPN est.* 10 Dec. DEN plays next on Thu 10 @GS, after three days off. Rate 46.9 · season 48.3 (20) · L7 48.5 (2), a small sample · L15 50.2 (6) · L30 48.8 (13) · projected 43.9.
  - **Cade Cunningham** (49.0) (DET, right knee tendinopathy): **no timetable reported**; *ESPN est.* 10 Dec. Bickerstaff: "We want him to be at his strongest", with no long-term concern ([Hoops Rumors, 5 Dec](https://www.hoopsrumors.com/2026/12/pistons-notes-cunningham-okorie-nba-cup-duren.html); [Heavy via Yahoo, 6 Dec](https://sports.yahoo.com/nba/articles/cade-cunningham-injury-no-concern-054738495.html)). Carried from 7 Dec. DET plays next on Thu 10 @PHI. Rate 49.0 · season 48.8 (15) · L7 — · L15 31.0 (1), a small sample · L30 48.7 (7) · projected 50.4.
  - **Jalen Duren** (43.4 †) (DET, left ankle sprain on top of a right hamstring strain): re-evaluation due about 9 Dec, **no timetable reported** ([NBA.com, 2 Dec](https://www.nba.com/news/jalen-duren-suffers-ankle-sprain)); *ESPN est.* 10 Dec. He is in our IR slot. Rate 43.4, a small sample · season 33.5 (2) → 44.0 (1).
  - **Kawhi Leonard** (45.0 †) (TOR, left knee): no team timetable. TSN names Mon 14 @CHA as realistic ([TSN, 1 Dec](https://www.tsn.ca/nba/article/raptors-leonard-expected-to-be-cleared-for-live-contact-this-week/)). *ESPN est.* 13 Dec; override 14 Dec. Rate 45.0, a small sample · season 40.0 (2).

## Who takes the minutes, team by team

Each team's **Out** line gives each absentee's injury, ESPN est., minutes a game and league. **†** marks FP/g without the absentees that rests on 1 or 2 games (small sample).

### MEM

**Out:** Cameron Boozer (38.3): right ankle sprain, ESPN est. 21 Dec, 31.7 min, Lauri Birds; Jerami Grant (23.5): left calf strain, ESPN est. 08 Dec, 29.8 min, Free agent; Ty Jerome (33.2): hamstring, ESPN est. 08 Dec, 29.4 min, Melbourne poopoo; Cedric Coward (33.2): right calf soreness, ESPN est. 08 Dec, 28.9 min, Snow Time Lakers; Scotty Pippen Jr. (18.7): back soreness, ESPN est. 08 Dec, 25.1 min, Free agent; GG Jackson (18.5): left foot surgery, ESPN est. 18 Jan, 23.0 min, Free agent.

Last 10 games: 8 game(s) without them, 2 with them. Split on Cameron Boozer (38.3) alone: the others still played in those games.

**Pickups** (full rows in *Pickups for us*): Kris Murray (18.9) 27.6 FP/g without.

### DET

**Out:** Cade Cunningham (49.0): right knee, ESPN est. 10 Dec, 34.9 min, **us**; Jalen Duren (43.4 †): left ankle sprain, ESPN est. 10 Dec, 31.0 min, **us**; Paul Reed (30.6): right ankle, ESPN est. 10 Dec, 25.2 min, Lauri Birds; Taurean Prince (13.9 †): right knee surgery, ESPN est. 26 Dec, 23.6 min, Free agent; Javonte Green (18.2): left groin, ESPN est. 10 Dec, 18.5 min, Free agent.

Last 10 games: 7 game(s) without them, 3 with them. Split on Cade Cunningham (49.0) alone: the others still played in those games.

**Pickups** (full rows in *Pickups for us*): Isaiah Joe (29.7) 38.6 FP/g without, John Collins (24.3) 25.4 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Ronald Holland II (16.8) | SF/PF | 6 | 17.7 | +7.7 | 0 | **18.3** | 8.0 | 17.0 (3) | 16.9 (7) | 15.3 (11) | Free agent | 1% |
| Elijah Harkless (14.2) | SG | 7 | 15.7 | +11.7 | 0 | **16.7** | 4.0 | 11.3 (3) | 16.5 (6) | 13.3 (9) → 14.5 (8) | Free agent | 0% |

### MIN

**Out:** Anthony Edwards (48.6): right knee surgery, ESPN est. 21 Dec, 35.8 min, Melbourne poopoo; Jaden McDaniels (38.5): illness, ESPN est. 10 Dec, 33.7 min, Melbourne poopoo; LaMelo Ball (35.2): left ankle sprain, ESPN est. 10 Dec, 32.9 min, Cream Abdul-Yammar; Donte DiVincenzo (29.4): right achilles surgery, ESPN est. 03 Jan, 30.5 min, Free agent.

Last 10 games: 1 game(s) without them, 9 with them.

**Pickups** (full rows in *Pickups for us*): Trey Lyles (18.0) 34.0 † FP/g without, Terrence Shannon Jr. (20.6) 33.0 † FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Bones Hyland (25.3) | PG | 1 | 28.0 | +8.0 | 0 | **38.0** † | 27.2 | 43.7 (3) | 34.6 (7) | 28.2 (14) | Team Nic Kerr | 19% |
| Jonathan Kuminga (26.9) | SF/PF | 1 | 38.0 | +4.1 | 1 | **34.0** † | 28.9 | 34.3 (3) | 28.7 (7) | 25.9 (13) | Dr White Slong | 63% |

### POR

**Out:** Damian Lillard (32.9): right calf soreness, ESPN est. 10 Dec, 31.4 min, Free agent; Shaedon Sharpe (31.2): right knee surgery, ESPN est. 02 Mar, 29.4 min, Free agent; Jrue Holiday (30.5): left shoulder soreness, ESPN est. 10 Dec, 29.4 min, Free agent; Vit Krejci (12.6): left ankle, ESPN est. 12 Jan, 25.7 min, Free agent.

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Deni Avdija (45.6) | SF/PF | 1 | 39.0 | +7.3 | 1 | **41.0** † | 46.0 | 48.3 (3) | 45.6 (7) → 51.3 (6) | 45.3 (13) → 48.2 (12) | Snow Time Lakers | 99% |
| Ja Morant (31.8) | PG | 1 | 33.0 | +5.3 | 1 | **37.0** † | 26.7 | 24.0 (3) | 29.2 (4) | 29.2 (4) | Dr White Slong | 87% |
| Scoot Henderson (21.6) | PG/SG | 1 | 34.0 | +5.8 | 0 | **18.0** † | 27.8 | 29.0 (3) | 29.7 (7) | 21.5 (15) | Waivers | 13% |
| Toumani Camara (26.1) | SF/PF | 1 | 37.0 | +3.6 | 1 | **9.0** † | 29.1 | 34.3 (3) | 27.9 (7) | 24.9 (15) | Free agent | 32% |

### OKC

**Out:** Jalen Williams (31.0): left leg fracture, ESPN est. 02 Mar, 32.8 min, Free agent; Chet Holmgren (39.4): right knee, ESPN est. 02 Jan, 30.0 min, Free agent; Cason Wallace (23.4 †): left shoulder surgery, ESPN est. 02 Mar, 26.6 min, Free agent; Jaylin Williams (13.2): back spasms, ESPN est. 10 Dec, 19.7 min, Free agent.

Last 10 games: 8 game(s) without them, 2 with them.

**Pickups** (full rows in *Pickups for us*): Alex Caruso (24.8) 33.0 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Josh Dix (9.0) | SG | 3 | 17.7 | — | 0 | **14.3** | — | — | 14.3 (3) | 10.8 (5) | Waivers | 0% |
| Micah Peavy (11.4) | SF | 8 | 19.9 | +10.9 | 5 | **13.6** | 5.0 | 7.3 (3) | 13.6 (7) | 11.8 (12) → 12.4 (11) | Free agent | 0% |
| Nikola Topic (11.5 †) | PG | 1 | 13.0 | +8.0 | 0 | **6.0** † | 0.0 | — | — | 5.7 (3) → 8.5 (2) | Free agent | 0% |

### UTAH

**Out:** Lauri Markkanen (39.4): right hand fracture, ESPN est. 04 Jan, 34.4 min, Free agent; Jaren Jackson Jr. (33.3): right knee, ESPN est. 14 Dec, 31.4 min, Free agent; Svi Mykhailiuk (16.9): left calf strain, ESPN est. 10 Dec, 23.1 min, Free agent; Josh Green (11.5): right ankle sprain, ESPN est. 16 Dec, 19.9 min, Free agent.

Last 10 games: 2 game(s) without them, 8 with them.

**Pickups** (full rows in *Pickups for us*): Jaxson Hayes (27.5) 50.5 † FP/g without, Brice Sensabaugh (23.9) 31.5 † FP/g without, Isaiah Collier (19.8) 29.0 † FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Darryn Peterson (33.4) | PG/SG | 2 | 33.5 | +3.1 | 2 | **50.5** † | 28.5 | 49.0 (3) | 34.4 (7) | 35.4 (15) | Matt Wright's Foxies | 80% |
| Ace Bailey (31.4) | SF/PF | 2 | 35.0 | +6.0 | 2 | **47.5** † | 29.4 | 47.3 (3) | 37.9 (7) | 33.1 (15) | Dr White Slong | 69% |

### GS

**Out:** Jimmy Butler III (41.6): right knee surgery, ESPN est. 02 Jan, 32.4 min, Free agent; Kristaps Porzingis (32.3): illness, ESPN est. 02 Jan, 27.7 min, Free agent; Moses Moody (24.8): left knee surgery, ESPN est. 30 Dec, 25.7 min, Free agent; Gary Payton II (13.7): left knee, ESPN est. 10 Dec, 15.6 min, Free agent.

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Brandin Podziemski (30.1) | PG/SG | 1 | 37.0 | +5.0 | 1 | **26.0** † | 26.3 | 33.0 (2) | 31.2 (6) | 30.8 (13) | Matt Wright's Foxies | 78% |
| Georges Niang (10.8) | PF | 1 | 25.0 | +10.2 | 0 | **4.0** † | 8.4 | 5.5 (2) | 8.3 (6) | 10.2 (13) | Free agent | 0% |

### CHI

**Out:** Josh Giddey (37.7): hamstring, ESPN est. 10 Dec, 35.5 min, Cream Abdul-Yammar; Norman Powell (30.4): right hamstring strain, ESPN est. 10 Dec, 33.8 min, Free agent; Caleb Wilson (34.3): right hand, ESPN est. 13 Dec, 32.1 min, Free agent.

Last 10 games: 2 game(s) without them, 8 with them.

**Pickups** (full rows in *Pickups for us*): Tre Jones (28.4) 40.0 † FP/g without, Jaylin Sellers (16.1) 31.0 † FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Dailyn Swain (7.8) | SF | 2 | 18.0 | +14.3 | 0 | **17.0** † | 1.0 | 13.0 (2) | 12.0 (3) | 7.4 (5) | Free agent | 0% |
| Patrick Williams (15.1) | PF | 2 | 21.0 | +4.8 | 0 | **15.5** † | 9.4 | 10.7 (3) | 12.6 (7) | 15.9 (14) → 17.6 (13) | Free agent | 0% |
| Leonard Miller (13.0) | SF | 1 | 12.0 | +6.3 | 0 | **8.0** † | 6.0 | 9.5 (2) | 9.5 (2) | 9.2 (6) | Free agent | 0% |

### ATL

**Out:** CJ McCollum (30.4): left calf strain, ESPN est. 19 Dec, 30.2 min, Free agent; Luguentz Dort (20.3): left shoulder sprain, ESPN est. 17 Dec, 28.1 min, Free agent; Mouhamed Gueye (15.3): left foot fracture, ESPN est. 19 Dec, 15.4 min, Free agent; Asa Newell (10.2): left toe, ESPN est. 17 Mar, 14.1 min, Free agent.

Last 10 games: 8 game(s) without them, 2 with them. Split on CJ McCollum (30.4) alone: the others still played in those games.

**Pickups** (full rows in *Pickups for us*): Luguentz Dort (20.3) 21.1 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Dyson Daniels (41.6) | PG/SG | 8 | 35.8 | +4.2 | 8 | **45.6** | 32.5 | 38.3 (3) | 44.5 (6) | 45.2 (12) | Snow Time Lakers | 97% |
| Kingston Flemings (19.1) | PG/SG | 6 | 26.5 | +9.5 | 6 | **17.3** | 0.0 | 18.7 (3) | 17.3 (6) | 16.2 (9) | Free agent | 5% |
| Zuby Ejiofor (15.9) | PF | 8 | 16.5 | +4.5 | 0 | **15.5** | 12.0 | 19.3 (3) | 17.2 (6) | 14.5 (11) → 15.6 (10) | Free agent | 0% |

### CLE

**Out:** Evan Mobley (39.0): left toe sprain, ESPN est. 10 Dec, 33.3 min, Matt Wright's Foxies; Meleek Thomas (23.6): illness, ESPN est. 10 Dec, 22.8 min, Free agent; Nae'Qwan Tomlin (-0.8 †): back, ESPN est. 15 Dec, 15.7 min, Free agent; Norchad Omier (12.6): foot surgery, ESPN est. 13 Jan, 12.1 min, Free agent.

Last 10 games: 1 game(s) without them, 9 with them.

**Pickups** (full rows in *Pickups for us*): Peyton Watson (28.2) 39.0 † FP/g without.

### TOR

**Out:** RJ Barrett (34.8): hamstring, ESPN est. 10 Dec, 34.1 min, Dr White Slong; Kawhi Leonard (45.0 †): left knee inflammation, ESPN est. 13 Dec, 32.8 min, **us**; Trayce Jackson-Davis (12.3): left ankle sprain, ESPN est. 22 Dec, 15.9 min, Free agent.

Last 10 games: 2 game(s) without them, 8 with them.

**Pickups** (full rows in *Pickups for us*): Jamison Battle (14.2) 21.5 † FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Jakob Poeltl (33.0) | C | 2 | 34.5 | +8.4 | 2 | **51.5** † | 31.1 | 40.0 (3) | 39.7 (6) | 34.3 (13) | Snow Time Lakers | 44% |

### WSH

**Out:** Deandre Ayton (14.2): illness, ESPN est. 10 Dec, 27.3 min, Free agent; Jamir Watkins (19.4): left knee surgery, ESPN est. 02 Apr, 20.6 min, Free agent; Justin Champagnie (27.3): right foot, ESPN est. 25 Feb, 20.0 min, Free agent; Tristan Vukcevic (17.3): left hip pinched nerve, ESPN est. 14 Dec, 13.8 min, Free agent.

Last 10 games: 1 game(s) without them, 9 with them.

**Pickups** (full rows in *Pickups for us*): Will Riley (10.5) 28.0 † FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Anthony Davis (52.9) | PF/C | 1 | 40.0 | +5.1 | 1 | **80.0** † | 52.0 | 64.0 (3) | 60.6 (5) | 56.8 (12) | Melbourne poopoo | 100% |
| Kyshawn George (35.1) | SG/SF | 1 | 38.0 | +3.6 | 1 | **40.0** † | 36.6 | 39.3 (3) | 39.0 (6) | 35.1 (14) | Snow Time Lakers | 84% |
| Trae Young (37.0) | PG | 1 | 35.0 | +3.8 | 1 | **39.0** † | 37.1 | 44.0 (3) | 43.0 (6) | 36.4 (14) | Team Nic Kerr | 99% |

### NO

**Out:** Julian Reese (15.2): right knee, ESPN est. 11 Dec, 30.9 min, Free agent; Bennedict Mathurin (13.4): left foot, ESPN est. 10 Dec, 30.0 min, Free agent; Karlo Matkovic (12.3): left achilles soreness, ESPN est. 10 Dec, 16.0 min, Free agent.

Last 10 games: 3 game(s) without them, 7 with them.

**Pickups** (full rows in *Pickups for us*): Bryce McGowens (16.7) 29.5 † FP/g without.

### PHI

**Out:** Jaylen Brown (41.6): left hamstring, ESPN est. 10 Dec, 34.4 min, Snow Time Lakers; Dean Wade (18.6): illness, ESPN est. 10 Dec, 26.7 min, Free agent.

Last 10 games: 7 game(s) without them, 3 with them.

**Pickups** (full rows in *Pickups for us*): Dominick Barlow (27.9) 35.8 FP/g without, Adem Bona (16.6) 20.6 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Anfernee Simons (16.8) | PG/SG | 7 | 24.3 | +4.6 | 1 | **16.3** | 10.7 | 5.7 (3) | 11.0 (7) | 16.1 (14) | Free agent | 11% |
| Rayan Rupert (9.5) | SG | 2 | 15.5 | +15.5 | 0 | **12.0** † | 0.0 | 4.0 (1) | 12.0 (2) | 7.2 (4) | Free agent | 0% |
| Justin Edwards (8.5) | SF | 4 | 15.5 | +12.5 | 0 | **9.2** | 9.0 | 26.0 (1) | 11.0 (4) | 6.1 (7) | Free agent | 0% |

### IND

**Out:** Ben Sheppard (15.7 †): left knee, ESPN est. 02 Jan, 21.4 min, Free agent; Quenton Jackson (21.4): foot fracture, ESPN est. 26 Feb, 21.0 min, Free agent; Johnny Furphy (14.2): knee, ESPN est. 10 Dec, 18.3 min, Free agent.

Last 10 games: 2 game(s) without them, 8 with them.

**Pickups** (full rows in *Pickups for us*): Kelly Oubre Jr. (28.0) 34.0 † FP/g without, Obi Toppin (18.7) 25.0 † FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Tyrese Haliburton (51.4) | PG/SG | 1 | 21.0 | +5.0 | 1 | **61.0** † | 26.0 | 43.5 (2) → 61.0 (1) | 43.5 (2) → 61.0 (1) | 43.5 (2) → 61.0 (1) | Lauri Birds | 98% |
| Ivica Zubac (31.8) | C | 2 | 29.0 | +3.6 | 2 | **47.0** † | 26.1 | 28.0 (3) | 30.6 (7) | 32.1 (14) | Lauri Birds | 68% |
| Larry Nance Jr. (11.6) | PF | 2 | 14.5 | +5.4 | 0 | **14.5** † | 10.2 | 14.7 (3) | 11.3 (7) | 11.9 (14) | Free agent | 0% |

### LAC

**Out:** Bradley Beal (10.5): right knee inflammation, ESPN est. 31 Dec, 25.3 min, Free agent; Jordan Miller (20.4): left shoulder surgery, ESPN est. 02 Mar, 22.0 min, Free agent; Yanic Konan Niederhauser (9.9): right toe soreness, ESPN est. 10 Dec, 12.6 min, Free agent.

Last 10 games: 5 game(s) without them, 5 with them.

**Pickups** (full rows in *Pickups for us*): Derrick Jones Jr. (25.5) 31.6 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Brandon Ingram (35.1) | SF/PF | 3 | 33.7 | +5.3 | 3 | **43.7** | 23.7 | 54.0 (2) | 33.7 (6) | 33.7 (6) | Melbourne poopoo | 73% |
| Isaiah Jackson (23.9) | PF/C | 5 | 17.8 | +8.2 | 0 | **27.6** | 17.4 | 30.0 (3) | 23.9 (7) | 22.5 (13) → 24.5 (12) | Free agent | 4% |
| Kobe Sanders (12.9) | SG | 4 | 15.2 | +4.7 | 1 | **11.0** | 5.6 | 14.0 (2) | 6.3 (6) → 8.0 (5) | 10.2 (13) → 11.2 (12) | Free agent | 0% |

### DAL

**Out:** Dereck Lively II (21.3): right foot surgery, ESPN est. 22 Dec, 23.6 min, Free agent; Caleb Martin (22.6): left ankle sprain, ESPN est. 10 Dec, 22.0 min, Free agent; Marcus Sasser (9.5): left leg, ESPN est. 10 Dec, 13.8 min, Free agent.

Last 10 games: 2 game(s) without them, 8 with them.

**Pickups** (full rows in *Pickups for us*): Daniel Gafford (29.9) 52.0 † FP/g without, P.J. Washington (28.4) 36.5 † FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Cooper Flagg (51.3) | SF/PF | 2 | 40.5 | +6.8 | 2 | **70.0** † | 50.0 | 63.3 (3) | 61.7 (6) | 55.1 (13) | Matt Wright's Foxies | 100% |
| Santi Aldama (17.9) | SF/PF | 2 | 17.0 | +4.0 | 0 | **13.0** † | 11.0 | 19.7 (3) | 15.2 (6) | 12.0 (12) | Free agent | 4% |

### ORL

**Out:** Paolo Banchero (41.8 †): right ankle sprain, ESPN est. 14 Dec, 35.2 min, Dr White Slong; Noah Penda (12.1): right hamstring strain, ESPN est. 14 Dec, 12.9 min, Free agent; Jonathan Isaac (9.4): left knee, ESPN est. 14 Dec, 11.3 min, Free agent.

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

**Pickups** (full rows in *Pickups for us*): Tristan da Silva (26.0) 27.9 FP/g without, Anthony Black (31.5 ‡ (30.2)) 26.2 FP/g without, Goga Bitadze (19.5) 22.2 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Wendell Carter Jr. (31.0) | C | 10 | 31.6 | +6.2 | 10 | **30.9** | 23.0 | 30.0 (2) | 33.5 (6) | 31.5 (13) | Team Nic Kerr | 55% |

### DEN

**Out:** Jamal Murray (46.9): left ankle, ESPN est. 10 Dec, 36.4 min, **us**; Spencer Jones (10.5): left thumb sprain, ESPN est. 17 Dec, 22.2 min, Free agent.

Last 10 games: 1 game(s) without them, 9 with them.

**Pickups** (full rows in *Pickups for us*): Trevon Brazile (15.8) 34.0 † FP/g without, Cameron Johnson (24.7) 32.0 † FP/g without, Julian Strawther (14.0) 25.0 † FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Ryan Nembhard (12.1) | PG/SG | 1 | 35.0 | +21.8 | 1 | **16.0** † | 9.8 | 13.7 (3) | 11.0 (5) | 11.0 (5) | Free agent | 0% |
| Marvin Bagley III (16.6) | PF/C | 1 | 27.0 | +16.6 | 0 | **13.0** † | 14.3 | 13.7 (3) | 12.4 (7) | 14.4 (14) | Free agent | 0% |

### MIA

**Out:** Giannis Antetokounmpo (57.5): left toe soreness, ESPN est. 10 Dec, 33.6 min, Dr White Slong; Klay Thompson (23.4): left ankle, ESPN est. 10 Dec, 24.7 min, Melbourne poopoo.

Last 10 games: 2 game(s) without them, 8 with them. Split on Giannis Antetokounmpo (57.5) alone: the others still played in those games.

**Pickups** (full rows in *Pickups for us*): Pelle Larsson (24.7) 40.5 † FP/g without, Nikola Jovic (14.8) 36.5 † FP/g without.

### PHX

**Out:** Dejounte Murray (31.2): not injury related, ESPN est. 10 Dec, 32.4 min, Waivers; Mark Williams (31.9): left shoulder surgery, ESPN est. 03 Feb, 24.9 min, Free agent.

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

**Pickups** (full rows in *Pickups for us*): Jordan Goodwin (21.6) 20.0 FP/g without.

### SAC

**Out:** Zach LaVine (30.5): right knee soreness, ESPN est. 16 Dec, 32.9 min, Free agent; Ben Simmons (22.0): right achilles surgery, ESPN est. 01 Oct, 21.2 min, Free agent.

Last 10 games: 6 game(s) without them, 4 with them.

**Pickups** (full rows in *Pickups for us*): Malik Monk (17.8) 26.0 FP/g without, Precious Achiuwa (26.1) 22.8 FP/g without, Leaky Black (17.8) 22.3 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Emanuel Sharp (11.8) | SG | 6 | 20.7 | +7.4 | 3 | **16.3** | 6.5 | 16.3 (3) | 14.0 (6) | 11.8 (13) | Free agent | 0% |
| Gabe Vincent (11.9) | PG | 4 | 14.0 | +11.0 | 0 | **14.0** | -2.0 | 15.0 (3) | 10.8 (5) → 14.0 (4) | 10.8 (5) → 14.0 (4) | Free agent | 0% |

### NY

**Out:** OG Anunoby (34.0): right hamstring soreness, ESPN est. 10 Dec, 34.1 min, Waivers; Jordan Clarkson (10.6): right foot plantar fasciitis, ESPN est. 10 Dec, 19.0 min, Free agent.

Last 10 games: 5 game(s) without them, 5 with them.

**Pickups** (full rows in *Pickups for us*): Landry Shamet (20.6) 27.4 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Josh Hart (29.9) | SG/SF | 5 | 35.2 | +3.9 | 5 | **36.4** | 25.0 | 35.0 (2) | 39.8 (5) | 26.8 (11) | Dr White Slong | 70% |
| Jose Alvarado (13.3) | PG | 5 | 16.0 | +4.6 | 0 | **19.8** | 9.4 | 6.0 (3) | 16.0 (7) | 12.2 (12) | Free agent | 1% |
| Andre Drummond (17.6) | C | 4 | 16.0 | +3.0 | 1 | **17.8** | 10.0 | 13.0 (1) | 11.7 (3) | 15.4 (11) | Free agent | 5% |
| Pacome Dadiet (7.0) | SF | 4 | 15.8 | +3.8 | 0 | **13.2** | 6.5 | -1.0 (1) | 10.2 (5) | 9.9 (8) | Free agent | 0% |

### BKN

**Out:** Nolan Traore (23.2): right hamstring strain, ESPN est. 27 Jan, 25.0 min, Free agent; Moritz Wagner (17.8): left knee soreness, ESPN est. 10 Dec, 17.1 min, Free agent.

Last 10 games: 5 game(s) without them, 5 with them.

**Pickups** (full rows in *Pickups for us*): Mikel Brown Jr. (22.6) 28.6 FP/g without, Danny Wolf (21.6) 22.6 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| 4702670 |  | 5 | 17.2 | +6.7 | 0 | **16.8** | 11.0 | — | — | — | — | 0% |
| Chaney Johnson (15.3) | SF | 1 | 12.0 | +8.5 | 0 | **14.0** † | 6.0 | — | 14.0 (1) | 8.9 (7) → 10.3 (6) | Free agent | 0% |
| Keon Ellis (13.8) | SG/SF | 5 | 20.8 | +6.2 | 0 | **10.2** | 13.0 | 9.3 (3) | 11.4 (7) | 12.5 (13) | Free agent | 1% |

### CHA

**Out:** Kon Knueppel (33.5 †): left hamstring strain, ESPN est. 12 Dec, 34.2 min, Free agent.

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

**Pickups** (full rows in *Pickups for us*): Christian Anderson (19.4) 22.6 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Moussa Diabate (36.5) | PF/C | 9 | 32.3 | +7.7 | 9 | **41.0** | 24.0 | 41.3 (3) | 43.4 (5) | 41.0 (9) | Team Nic Kerr | 56% |
| Naz Reid (31.8) | PF/C | 10 | 35.4 | +3.7 | 10 | **32.8** | 35.5 | 32.7 (3) | 33.0 (6) | 34.3 (11) | Matt Wright's Foxies | 90% |
| Sion James (13.4) | SF | 10 | 24.9 | — | 6 | **12.0** | — | 6.3 (3) | 10.8 (6) | 13.9 (11) | Free agent | 0% |

### SA

**Out:** Tobias Harris (28.0): left calf strain, ESPN est. 13 Dec, 30.5 min, Free agent.

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Devin Vassell (29.1) | SG/SF | 10 | 32.4 | +4.9 | 10 | **32.3** | 26.8 | 42.7 (3) | 32.9 (7) | 29.9 (13) | Team Nic Kerr | 49% |
| Carter Bryant (11.3) | SF | 10 | 16.3 | — | 0 | **13.0** | — | 16.7 (3) | 16.3 (7) | 12.9 (15) | Free agent | 1% |

### MIL

**Out:** Myles Turner (29.0): right knee sprain, ESPN est. 12 Jan, 27.4 min, Free agent.

Last 10 games: 4 game(s) without them, 6 with them.

**Pickups** (full rows in *Pickups for us*): AJ Green (14.6) 25.7 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Kel'el Ware (42.0 ‡ (35.0)) | C | 4 | 29.2 | +6.8 | 4 | **44.2** | 37.3 | 53.0 (3) | 46.6 (7) | 34.3 (15) → 36.6 (14) | **us** | 70% |

## Other injuries

The 12 players in ESPN's injury feed that no team section lists (ESPN projects them under 10 FP/g), longest expected absence first.

| Player | NBA | Status | Injury | ESPN est. | Days | League |
|---|---|---|---|---|---:|---|
| Ariel Hukporti (8.7) | PHI | Out | Right Achilles Surgery | 01 Oct | 297 | Free agent |
| Henri Veesaar (0.0) | ATL | Out | Right Knee | 01 Jul | 205 | Free agent |
| Thomas Sorber (0.0) | OKC | Out | Knee | 31 Jan | 54 | Free agent |
| Richie Saunders (0.0) | MEM | Out | Right Knee Surgery | 18 Jan | 41 | Free agent |
| Tarik Biberovic (0.0) | DAL | Out | Right Heel Inflammation | 19 Dec | 11 | Free agent |
| Sergio de Larrea (9.0) | DAL | Out | Right Knee Strain | 14 Dec | 6 | Free agent |
| Izaiyah Nelson (0.0) | ORL | Out | Left Ankle Surgery | 14 Dec | 6 | Free agent |
| Jayden Quaintance (0.0) | SA | Out | Right Knee Surgery | 13 Dec | 5 | Free agent |
| Felix Okpara (1.4) | WSH | Suspension | Suspension | 12 Dec | 4 | Free agent |
| Yang Hansen (5.9) | POR | Out | Left Ankle Sprain | 10 Dec | 2 | Free agent |
| Jaylen Clark (12.6) | MIN | Out | Right Hamstring Strain | 10 Dec | 2 | Free agent |
| Dalton Knecht (7.1) | NY | Day-To-Day | Left Knee | 08 Dec | 0 | Free agent |

## Sources

- ESPN NBA injury feed and box scores (`site.api.espn.com`); ESPN fantasy API, league 423671879 (`kona_player_info`, `mTeam`, `mRoster`, `proTeamSchedules_wl`), read 2026-12-08 05:57 UTC.
- Research for this run, new: [Basketnews, 7 Dec (Jamal Murray)](https://basketnews.com/news-260835-nuggets-star-jamal-murrays-status-revealed-after-injury-vs-kings.html) · [FantasyPros, 7 Dec (Murray)](https://www.fantasypros.com/nba/news/624980/jamal-murray-ankle-considered-day-to-day.php) · [Heavy via Yahoo, 7 Dec (Murray)](https://sports.yahoo.com/nba/articles/denver-nuggets-good-jamal-murray-150233181.html) · [Sun Sentinel via Yahoo, 8 Dec (Giannis)](https://sports.yahoo.com/nba/articles/heat-crumble-indiana-absence-giannis-023200241.html) · [ESPN box, MIA @IND 7 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937103) · [RotoWire, 7 Dec (Harris)](https://www.rotowire.com/basketball/headlines/tobias-harris-injury-wont-play-tuesday-542694) · [FantasyPros, 7 Dec (Harris)](https://www.fantasypros.com/nba/news/625024/tobias-harris-calf-ruled-out-tuesday.php) · [Yahoo/Express-News, 6 Dec (Harris)](https://sports.yahoo.com/nba/articles/san-antonio-injury-tobias-harris-193412455.html) · [Air Alamo, 7 Dec (SA @MEM report)](https://airalamo.com/spurs-grizzlies-injury-report-ty-jerome-questionable-and-memphis-chasing-last-year-s-spurs-story) · [Yahoo, 7 Dec (Lively)](https://sports.yahoo.com/nba/breaking-news/article/dereck-lively-ii-injury-update-mavericks-to-re-evaluate-center-in-2-weeks-due-to-foot-injury-154109106.html) · [Dallas Sports Journal, 7 Dec (Lively, Gafford)](https://dallassportsjournal.com/dereck-lively-return-mavericks-frontcourt/) · [CBS, DAL injuries](https://www.cbssports.com/nba/teams/DAL/dallas-mavericks/injuries/) · [CBS, Gafford](https://www.cbssports.com/nba/players/2892001/daniel-gafford/).
- Carried forward with their links (under 24 hours old): the [7 Dec injury watch](20261207-injury-watch.md) and this run's [news watch](20261208-news-watch.md) and [trade watch](20261208-trade-watch.md).
