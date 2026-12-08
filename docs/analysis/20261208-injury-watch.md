# Injury Watch: 08 Dec 2026

- Generated 2026-12-08 19:55 UTC by `council/injury_watch.py`. This is **a report, not a council verdict**.
- **Injuries:** 94 players in ESPN's injury feed. 82 of them are projected at 10+ FP/g by ESPN, whatever the expected absence, on 27 teams.
- **Method:** each team's last 10 finished games, re-scored from ESPN's box scores. Each teammate's minutes and FP are split into games without the absentees against games with them, or against ESPN's projection when they have been out all season.
  - *Best placed* means 3+ minutes gained, ordered by FP/g in the games without the absentees.
  - A pickup is a free agent or waiver player getting 18+ minutes in those games.
- **Checks:** no NBA game was in progress. All 1114 pool players' current, projected, L7, L15, L30 and 2026 averages re-score with `scripts/league_scoring.py` to ESPN's totals (0 mismatches).
- **L7 / L15 / L30:** FP/g over the last 7, 15 and 30 days, games in brackets, from ESPN's rolling splits, re-scored with `scripts/league_scoring.py`. **A → B** means a game cut short (`council/exits.py`: under 60% of his usual minutes with an ejection, 5+ fouls, or leaving for good before the 4th outside a blowout) is left out of that window; B is the average without it.
- **Games** is games left this week (07 Dec–13 Dec) / next week (14 Dec–20 Dec).
- **ESPN est.** is ESPN's estimated return. The skill adds the reported timeline beside it.

## Shortlist

For this week's matchup 8 (Tue 8 – Sun 13 Dec, 4 game days, 3 adds left). The plan is in [20261208-matchup8.md](20261208-matchup8.md). **Rate** is from `council/form.py`. A figure resting on 2 games or fewer is marked small sample.

1. **OG Anunoby** (34.0) (NY, free agent): season 32.5 (18) · L7 45.5 (2), small sample · L15 45.0 (3) · L30 35.3 (9) · projected 33.1. Right hamstring soreness: day-to-day, **no timetable reported**; the tightness showed up late in Saturday's practice and ESPN moved him to day-to-day on Sun 6 ([HoopsNightly](https://hoopsnightly.com/injuries/3245-og-anunoby-day-to-day); [CBS/RotoWire, 6 Dec](https://www.cbssports.com/fantasy/basketball/news/knicks-og-anunoby-wont-play-sunday-542540/)). *ESPN est.* 10 Dec. His L7 is 13.0 over his season average on 36 min against 34; no other cause found. **In the plan: Thu 10 and Sat 12, if NY clears him.**
2. **Damian Lillard** (32.9) (POR, free agent): season 31.4 (18) · L7 — · L15 40.0 (2), small sample · L30 32.3 (9) · projected 38.6. Right calf: **no timetable reported**; nothing after the 4 Dec report of a fifth straight miss ([NBC, 4 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-04/damian-lillard-calf-out-again-saturday-vs-mem)); CBS lists him as a game-time decision. *ESPN est.* 10 Dec. **The first fallback if Anunoby sits.**
3. **Norman Powell** (30.4) (CHI, free agent): season 30.1 (13) · L7 — · L15 — · L30 36.2 (5) · projected 36.0. Hamstring: Thu 10 @ORL or Sun 13 vs HOU ([On Tap, 8 Dec](https://ontapsportsnet.com/nba/chicago-bulls/bulls-josh-giddey-day-to-day-hamstring-tightness-orlando/)). *ESPN est.* 10 Dec; override 10 Dec. **In the plan: Sun 13, then held (4 games next week).**
4. **Isaiah Joe** (29.7) (DET, free agent): season 29.0 (12) → 31.5 (11) · L7 32.5 (2), small sample · L15 41.2 (6) · L30 35.0 (9) · projected 20.1. He starts while Cade Cunningham (49.0) is out (no timetable reported, *ESPN est.* 10 Dec). **In the plan: Sun 13, then held.** Re-check his role if Cade plays Thu.
5. **Daniel Gafford** (29.9) (DAL, free agent): season 29.7 (22) · L7 52.0 (2), small sample · L15 34.0 (5) · L30 29.4 (13) · projected 29.3. Starting center while Dereck Lively II (21.3) is out (non-contact practice, re-evaluation in about two weeks, [Dallas Sports Journal, 8 Dec](https://dallassportsjournal.com/mavericks-trail-blazers-preview-december-10/); *ESPN est.* 22 Dec). His L7 is 22.3 over his season average: the start and a 32-point game in 33 min on 4 Dec. DAL plays once this week and 4 times next, so he is a next-week add, not a stream now.

## Since the last Injury Watch (8 Dec, 05:57 UTC)

- **Our roster** (`espn_sync.py`): Matas Buzelis (28.9) dropped and Aaron Wiggins (23.2) added on 8 Dec, after the last report. This run's sync changed nothing on our roster (elsewhere: Kingston Flemings to Cream Abdul-Yammar; Saddiq Bey released).
- **ESPN estimates moved:**
  - **Jaren Jackson Jr.** (33.3), 14 → 23 Dec. The Jazz said on 8 Dec he "continues to progress" and is in "portions of practice", with no timetable ([SI, 8 Dec](https://www.si.com/nba/jazz/onsi/utah-jazz-share-latest-on-lauri-markkanen-jaren-jackson-jr-s-injuries)). That was the re-evaluation, so his `return 2026-12-09` row is removed.
  - **Ty Jerome** (33.2) (Melbourne poopoo), 08 → 11 Dec: ruled out of Tue 8 vs SA with a right hamstring strain; **no timetable reported** ([ESPN, 8 Dec](https://www.espn.com/nba/story/_/id/50723633/grizzlies-jerome-hamstring-miss-nba-cup-semi-vs-spurs)).
  - **Dean Wade** (18.6): relabelled from illness to hamstring; missed Tuesday's practice ([RotoWire, 8 Dec](https://www.rotowire.com/basketball/headlines/dean-wade-injury-doesnt-practice-tuesday-542790)); *ESPN est.* 10 Dec.
- **New in the feed:** Luke Kornet (16.4) (SA, personal; *ESPN est.* 13 Dec) and Nae'Qwan Tomlin (15.5) (CLE, lower-back stress reaction, "has not made any progress", [Heavy, 3 Dec](https://heavy.com/sports/nba/cleveland-cavaliers/injury-report-vs-bulls-december-3/); *ESPN est.* 15 Dec looks early).
- **Closer:** Scotty Pippen Jr. (18.7) is questionable for Tue 8 and back in some team activities ([RotoBaller, 8 Dec](https://www.rotoballer.com/player-news/scotty-pippen-jr-iffy-for-tuesday/2015724)), so his `return 2026-12-12` row is removed. Jerami Grant (23.5) is questionable too.
- **Overrides:** removed Jackson Jr. and Pippen; extended Kel'el Ware (43.5 ‡ (35.0)) to `role 30` through 22 Dec; added Zach LaVine (30.5) `return 2026-12-17`.

## Notes

Findings recorded in `council/notes.csv` (`python council/notes.py add`). A note is *triggered* when the teammate it names is out (ESPN's injury feed, any status, or a news override).

**About players in this report:**

- **Jusuf Nurkic** (33.0) (UTAH, **us**), Hold: the user won't drop him before 21 Dec, so streaming plans leave his slot alone. He is ramping up from a partial plantar plate tear (right second toe) on a minutes restriction: 5 games since his 27 Nov debut at 18-22 min, 32.6 FP/g, including 60 FP (a triple-double) in 21 min on 29 Nov. The user expects him to be elite once the restriction lifts and doesn't want another team to pick him up. Last season 36.7 FP/g. No date has been reported for lifting the restriction. *(Recorded 07 Dec; user, 7 Dec; ESPN box scores 27 Nov-6 Dec (council/gamelog.py); https://www.nbcsports.com/nba/jusuf-nurkic/10205/news; until 21 Dec.)*

## Pickups for us

Free agents and waiver players getting 18+ minutes and 20+ FP/g since an absence opened their role, best first. Waiver players clear in 24 hours. *Also out* names short-term absences in the same games, which inflate the gain until those players return. **†** marks FP/g without the absentees that rests on 1 or 2 games (small sample).

Our five lowest current FP/g: Aaron Wiggins (23.2) 25.7 (L7 23.3), Payton Pritchard (27.6) 26.0 (L7 35.0), Coby White (28.5) 26.4 (L7 27.5), Kel'el Ware (43.5 ‡ (35.0)) 30.2 (L7 45.0), Jusuf Nurkic (33.0) 32.6 (L7 22.3). A pickup at or above **32.6** beats all five.

| Player | NBA | Opening | Games without | Min without | Δ min | FP/g without | Season FP/g | L7 | L15 | L30 | League | Owned | Games |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Daniel Gafford** (29.9) | DAL | Dereck Lively II (21.3) (22 Dec), Marcus Sasser (9.5) (10 Dec), Caleb Martin (22.6) (10 Dec) | 2 | 33.0 | +9.9 | **52.0** † | 29.7 | 52.0 (2) | 34.0 (5) | 29.4 (13) | Free agent | 37% | 1 / 4 |
| **Jaxson Hayes** (27.5) | UTAH | Lauri Markkanen (39.4) (04 Jan), Jaren Jackson Jr. (33.3) (23 Dec), Svi Mykhailiuk (16.9) (10 Dec), Josh Green (11.5) (16 Dec) | 2 | 25.5 | +3.0 | **50.5** † | 28.2 | 44.0 (3) | 31.6 (5) | 28.3 (12) → 30.4 (10) | Free agent | 11% | 2 / 4 |
| **Pelle Larsson** (24.7) | MIA | Giannis Antetokounmpo (57.5) (10 Dec) | 2 | 29.5 | +4.7 | **40.5** † | 23.6 | 17.7 (3) → 23.5 (2) | 19.5 (6) → 22.2 (5) | 22.8 (10) → 26.8 (8) | Free agent | 6% | 2 / 4 |
| **Tre Jones** (28.4) | CHI | Josh Giddey (37.7) (10 Dec), Norman Powell (30.4) (10 Dec), Caleb Wilson (34.3) (13 Dec) | 2 | 30.0 | +9.8 | **40.0** † | 25.9 | 28.3 (3) | 32.8 (6) | 27.1 (14) | Free agent | 14% | 2 / 4 |
| **Peyton Watson** (28.2) | CLE | Meleek Thomas (23.6) (10 Dec), Norchad Omier (12.6) (13 Jan), Nae'Qwan Tomlin (15.5) (15 Dec), Evan Mobley (39.0) (10 Dec) | 1 | 31.0 | +3.9 | **39.0** † | 27.3 | 34.0 (3) | 32.3 (6) | 26.6 (11) | Free agent | 40% | 2 / 4 |
| **Isaiah Joe** (29.7) | DET | Cade Cunningham (49.0) (10 Dec) | 7 | 29.3 | +7.3 | **38.6** | 29.0 | 32.5 (2) | 41.2 (6) | 35.0 (9) | Free agent | 26% | 2 / 4 |
| **P.J. Washington** (28.4) | DAL | Dereck Lively II (21.3) (22 Dec), Marcus Sasser (9.5) (10 Dec), Caleb Martin (22.6) (10 Dec) | 2 | 41.5 | +17.0 | **36.5** † | 28.1 | 36.5 (2) | 27.8 (5) | 26.3 (11) | Free agent | 30% | 1 / 4 |
| **Nikola Jovic** (14.8) | MIA | Giannis Antetokounmpo (57.5) (10 Dec) | 2 | 23.0 | +12.2 | **36.5** † | 13.0 | 16.3 (3) | 16.3 (3) | 18.3 (6) | Free agent | 1% | 2 / 4 |
| **Dominick Barlow** (27.9) | PHI | Dean Wade (18.6) (10 Dec), Jaylen Brown (41.6) (10 Dec) | 4 | 21.0 | +5.0 | **35.8** | 31.7 | 36.5 (2) | 33.2 (5) | 31.7 (6) | Free agent | 6% | 2 / 2 |
| **Trey Lyles** (18.0) | MIN | Donte DiVincenzo (29.4) (03 Jan), Jaden McDaniels (38.5) (10 Dec), LaMelo Ball (35.2) (10 Dec), Anthony Edwards (48.6) (21 Dec) | 1 | 36.0 | +14.4 | **34.0** † | 17.0 | 23.0 (3) | 22.6 (7) | 18.5 (14) | Free agent | 1% | 2 / 3 |
| **Kelly Oubre Jr.** (28.0) | IND | Johnny Furphy (14.2) (10 Dec), Quenton Jackson (21.4) (26 Feb), Ben Sheppard (15.7 †) (02 Jan) | 2 | 34.5 | +9.2 | **34.0** † | 25.6 | 32.7 (3) | 33.8 (6) | 31.1 (13) | Free agent | 20% | 2 / 3 |
| **Trevon Brazile** (15.8) | DEN | Jamal Murray (46.9) (10 Dec), Spencer Jones (10.5) (17 Dec) | 1 | 28.0 | +15.0 | **34.0** † | 15.6 | 15.0 (2) | 13.0 (6) → 17.5 (4) | 12.5 (13) → 14.1 (11) | Free agent | 1% | 2 / 3 |
| **Terrence Shannon Jr.** (20.6) | MIN | Donte DiVincenzo (29.4) (03 Jan), Jaden McDaniels (38.5) (10 Dec), LaMelo Ball (35.2) (10 Dec), Anthony Edwards (48.6) (21 Dec) | 1 | 36.0 | +10.0 | **33.0** † | 22.9 | 28.0 (3) | 25.9 (7) | 24.4 (14) | Free agent | 9% | 2 / 3 |
| **Alex Caruso** (24.8) | OKC | Jaylin Williams (13.2) (10 Dec), Jalen Williams (31.0) (02 Mar), Cason Wallace (23.4 †) (02 Mar), Chet Holmgren (39.4) (02 Jan) | 6 | 25.0 | +16.0 | **33.0** | 25.5 | 25.0 (2) | 32.8 (5) | 26.0 (10) → 28.3 (9) | Free agent | 18% | 2 / 3 |
| **Cameron Johnson** (24.7) | DEN | Jamal Murray (46.9) (10 Dec), Spencer Jones (10.5) (17 Dec) | 1 | 36.0 | +7.6 | **32.0** † | 24.3 | 18.0 (2) | 24.2 (6) | 25.2 (13) | Free agent | 12% | 2 / 3 |
| **Derrick Jones Jr.** (25.5) | LAC | Yanic Konan Niederhauser (9.9) (10 Dec), Bradley Beal (10.5) (31 Dec), Jordan Miller (20.4) (02 Mar) | 5 | 29.0 | +3.4 | **31.6** | 26.0 | 36.0 (3) | 28.6 (7) | 24.3 (14) | Free agent | 10% | 2 / 3 |
| **Brice Sensabaugh** (23.9) | UTAH | Lauri Markkanen (39.4) (04 Jan), Jaren Jackson Jr. (33.3) (23 Dec), Svi Mykhailiuk (16.9) (10 Dec), Josh Green (11.5) (16 Dec) | 2 | 31.0 | +7.4 | **31.5** † | 21.1 | 31.3 (3) | 27.8 (6) | 25.7 (15) | Free agent | 8% | 2 / 4 |
| **Jaylin Sellers** (16.1) | CHI | Josh Giddey (37.7) (10 Dec), Norman Powell (30.4) (10 Dec), Caleb Wilson (34.3) (13 Dec) | 1 | 26.0 | +4.0 | **31.0** † | 14.2 | 31.0 (1) | 31.0 (2) | 24.3 (3) | Waivers | 0% | 2 / 4 |
| **Bryce McGowens** (16.7) | NO | Karlo Matkovic (12.3) (10 Dec), Bennedict Mathurin (13.4) (10 Dec), Julian Reese (15.2) (11 Dec) | 2 | 23.0 | +6.0 | **29.5** † | 15.2 | 29.5 (2) | 22.4 (5) | 18.4 (8) | Free agent | 1% | 2 / 4 |
| **Isaiah Collier** (19.8) | UTAH | Lauri Markkanen (39.4) (04 Jan), Jaren Jackson Jr. (33.3) (23 Dec), Svi Mykhailiuk (16.9) (10 Dec), Josh Green (11.5) (16 Dec) | 1 | 18.0 | +4.3 | **29.0** † | 15.5 | 29.0 (1) | 16.5 (2) | 17.4 (8) | Free agent | 2% | 2 / 4 |
| **Mikel Brown Jr.** (22.6) | BKN | Moritz Wagner (17.8) (10 Dec), Nolan Traore (23.2) (27 Jan) | 5 | 28.0 | +3.8 | **28.6** | 21.0 | 36.5 (2) | 26.0 (7) | 21.8 (11) | Free agent | 9% | 2 / 4 |
| **Will Riley** (10.5) | WSH | Deandre Ayton (14.2) (10 Dec), Tristan Vukcevic (17.3) (14 Dec), Justin Champagnie (27.3) (25 Feb), Jamir Watkins (19.4) (02 Apr) | 1 | 22.0 | +10.7 | **28.0** † | 6.0 | 19.5 (2) | 10.8 (5) | 8.3 (12) | Free agent | 0% | 2 / 4 |
| **Tristan da Silva** (26.0) | ORL | Noah Penda (12.1) (14 Dec), Jonathan Isaac (9.4) (14 Dec), Paolo Banchero (41.8 †) (14 Dec) | 10 | 29.0 | +7.6 | **27.9** | 26.9 | 41.0 (2) | 33.2 (5) | 27.9 (10) | Free agent | 13% | 2 / 4 |
| **Kris Murray** (18.9) | MEM | Cameron Boozer (38.3) (21 Dec) | 8 | 28.1 | +23.1 | **27.6** | 15.7 | 27.0 (3) | 29.6 (7) | 18.5 (14) | Free agent | 6% | 2 / 4 |
| **Landry Shamet** (20.6) | NY | OG Anunoby (34.0) (10 Dec), Jordan Clarkson (10.6) (10 Dec) | 5 | 34.0 | +6.4 | **27.4** | 20.6 | 23.3 (3) | 22.3 (6) | 23.6 (14) | Free agent | 3% | 2 / 3 |
| **Anthony Black** (31.5 ‡ (30.2)) | ORL | Noah Penda (12.1) (14 Dec), Jonathan Isaac (9.4) (14 Dec), Paolo Banchero (41.8 †) (14 Dec) | 9 | 32.0 | +3.1 | **26.2** | 33.4 | 29.5 (2) | 19.8 (4) | 30.6 (11) | Free agent | 59% | 2 / 4 |
| **Malik Monk** (17.8) | SAC | Zach LaVine (30.5) (16 Dec), Ben Simmons (22.0) (01 Oct) | 3 | 23.0 | +8.5 | **26.0** | 15.8 | — | 24.7 (3) | 16.1 (10) | Free agent | 9% | 2 / 3 |
| **AJ Green** (14.6) | MIL | Myles Turner (29.0) (12 Jan) | 3 | 20.0 | +10.0 | **25.7** | 11.3 | 23.0 (2) | 11.3 (7) → 13.7 (6) | 9.4 (14) → 11.6 (11) | Free agent | 1% | 2 / 4 |
| **John Collins** (24.3) | DET | Cade Cunningham (49.0) (10 Dec) | 7 | 26.6 | +4.9 | **25.4** | 24.1 | 16.0 (2) | 23.2 (6) | 25.4 (14) | Free agent | 55% | 2 / 4 |
| **Obi Toppin** (18.7) | IND | Johnny Furphy (14.2) (10 Dec), Quenton Jackson (21.4) (26 Feb), Ben Sheppard (15.7 †) (02 Jan) | 2 | 23.0 | +4.0 | **25.0** † | 19.2 | 19.7 (3) | 19.0 (6) | 16.0 (13) | Free agent | 5% | 2 / 3 |
| **Julian Strawther** (14.0) | DEN | Jamal Murray (46.9) (10 Dec), Spencer Jones (10.5) (17 Dec) | 1 | 28.0 | +12.2 | **25.0** † | 15.2 | 13.0 (2) | 15.2 (5) | 15.2 (5) | Free agent | 0% | 2 / 3 |
| **Precious Achiuwa** (26.1) | SAC | Zach LaVine (30.5) (16 Dec), Ben Simmons (22.0) (01 Oct) | 5 | 21.8 | +8.5 | **22.8** | 23.9 | 12.0 (2) → 23.0 (1) | 22.0 (6) → 26.2 (5) | 18.7 (10) → 24.4 (7) | Free agent | 10% | 2 / 3 |
| **Danny Wolf** (21.6) | BKN | Moritz Wagner (17.8) (10 Dec), Nolan Traore (23.2) (27 Jan) | 5 | 24.8 | +4.0 | **22.6** | 21.4 | 45.0 (2) | 21.0 (7) | 22.0 (13) | Free agent | 4% | 2 / 4 |
| **Christian Anderson** (19.4) | CHA | Kon Knueppel (33.5 †) (12 Dec) | 10 | 19.5 | — | **22.6** | 14.7 | 9.0 (2) → 17.0 (1) | 25.5 (6) → 30.4 (5) | 21.7 (11) → 23.8 (10) | Free agent | 1% | 2 / 4 |
| **Leaky Black** (17.8) | SAC | Zach LaVine (30.5) (16 Dec), Ben Simmons (22.0) (01 Oct) | 6 | 19.2 | +5.9 | **22.3** | 17.4 | 23.0 (2) | 16.3 (6) → 17.0 (5) | 16.2 (13) → 16.5 (12) | Free agent | 0% | 2 / 3 |
| **Goga Bitadze** (19.5) | ORL | Noah Penda (12.1) (14 Dec), Jonathan Isaac (9.4) (14 Dec), Paolo Banchero (41.8 †) (14 Dec) | 10 | 20.6 | +7.3 | **22.2** | 17.1 | 23.5 (2) | 24.0 (5) | 21.3 (12) | Free agent | 0% | 2 / 4 |
| **Jamison Battle** (14.2) | TOR | RJ Barrett (34.8) (10 Dec), Trayce Jackson-Davis (12.3) (22 Dec), Kawhi Leonard (45.0 †) (13 Dec) | 2 | 24.0 | +4.4 | **21.5** † | 16.0 | 19.3 (3) | 17.5 (6) | 17.8 (13) | Free agent | 0% | 2 / 4 |
| **Luguentz Dort** (20.3) (out, ESPN est. back 17 Dec) | ATL | CJ McCollum (30.4) (19 Dec) | 8 | 25.2 | +6.2 | **21.1** | 19.8 | 16.3 (3) → 22.0 (2) | 19.0 (5) → 22.5 (4) | 19.4 (11) → 20.8 (10) | Free agent | 3% | 2 / 4 |
| **Adem Bona** (16.6) | PHI | Dean Wade (18.6) (10 Dec), Jaylen Brown (41.6) (10 Dec) | 5 | 18.2 | +9.2 | **20.6** | 15.1 | 26.3 (3) | 18.9 (7) | 18.9 (7) | Free agent | 0% | 2 / 2 |
| **Jordan Goodwin** (21.6) | PHX | Dejounte Murray (31.2) (10 Dec), Mark Williams (31.9) (03 Feb) | 10 | 20.7 | — | **20.0** | 22.9 | 8.3 (3) | 17.0 (7) | 22.3 (13) | Free agent | 2% | 2 / 4 |


### Notes

Reported timelines first, *ESPN est.* beside them. Checked Tue 8 Dec, about 3 PM ET.

- **Daniel Gafford** (29.9) (DAL): starting center; 32 points and 11 rebounds in 33 min on 4 Dec ([Dallas Sports Journal via NewsBreak, 5 Dec](https://www.newsbreak.com/dallas-sports-journal-325793972/5049437070421-mavericks-daniel-gafford-held-back-despite-perfect-3-point-night)). It lasts at least to about 22 Dec: Lively is in non-contact practice, re-evaluated in about two weeks ([Dallas Sports Journal, 8 Dec](https://dallassportsjournal.com/mavericks-trail-blazers-preview-december-10/)); *ESPN est.* 22 Dec. On the Shortlist.
- **Jaxson Hayes** (27.5) (UTAH): bench, about 24–25 min behind our Nurkic (33.0), who has started since 27 Nov on a minutes limit ([Deseret, 6 Dec](https://www.deseret.com/sports/2026/12/06/utah-jazz-beat-milwaukee-bucks-136-109/)). His L7 44.0 (3) is 15.8 over his season average, on minutes. Jackson Jr. (33.3) is in portions of practice (*ESPN est.* 23 Dec), and his return would cut Hayes back.
- **Pelle Larsson** (24.7) / **Nikola Jovic** (14.8) (MIA): their gains rest on the one game Giannis Antetokounmpo (57.5) missed, a small sample. Spoelstra: "We have a couple extra days, so I think that'll help"; Giannis is reassessed before Thu 10 @CLE ([Basketnews, 8 Dec](https://basketnews.com/news-260874-erik-spoelstra-shares-critical-giannis-klay-injury-updates-after-loss-to-pacers.html)). No timetable reported; *ESPN est.* 10 Dec.
- **Tre Jones** (28.4) (CHI): a stand-in start for Josh Giddey (37.7), who is expected back Thu 10 (*ESPN est.* 10 Dec); Powell is due back too. Valued at his rate (news watch).
- **Peyton Watson** (28.2) (CLE): started Sun 6, 31 min, much of it in garbage time ([Yahoo, 6 Dec](https://sports.yahoo.com/nba/articles/cleveland-cavs-score-injury-report-220420433.html)). Evan Mobley (39.0) is cleared for full contact and "nearing his return" ([Heavy, 3 Dec](https://heavy.com/sports/nba/cleveland-cavaliers/injury-report-vs-bulls-december-3/)); no date confirmed, *ESPN est.* 10 Dec. His L7 34.0 (3) is 6.7 over his season average because of the start.
- **Isaiah Joe** (29.7) (DET): starts while Cade is out. On the Shortlist.
- **P.J. Washington** (28.4) (DAL): his start is not tied to Caleb Martin (22.6): he took it back on 2 Dec in place of Max Christie, and Risacher starts for Martin ([NBC, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/dal-starts-irving-flagg-risacher-p-j-gafford); [NBC, 4 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-04/caleb-martin-ankle-out-friday-vs-spurs)). He is "in and out of the starting five" ([CBS, 5 Dec](https://www.cbssports.com/fantasy/basketball/news/mavericks-p-j-washington-drains-four-treys-in-fridays-loss/)). Martin practised Tue: "He should be back this week" ([Dallas Sports Journal, 8 Dec](https://dallassportsjournal.com/caleb-martin-kyrie-irving-mavericks-practice-injury-update/)); *ESPN est.* 10 Dec. His 41.5 min rests on 2 games, a small sample.
- **Dominick Barlow** (27.9) (PHI): starts while Jaylen Brown (41.6) is out; Brown has done no full-court work ("a couple steps to go"), no timetable reported, *ESPN est.* 10 Dec (news watch).
- **Trey Lyles** (18.0) (MIN): first start Sun 6 with Jaden McDaniels (38.5) out ill: 36 min, 17 and 10 ([CBS, 7 Dec](https://www.cbssports.com/fantasy/basketball/news/timberwolves-trey-lyles-double-doubles-in-first-start/)). McDaniels is day-to-day, no timetable reported, *ESPN est.* 10 Dec; Lyles goes back to about 20–25 min when he returns. One game, a small sample.
- **Kelly Oubre Jr.** (28.0) (IND): bench minutes up mainly because Tyrese Haliburton is on a minutes limit after his hamstring (15 and 21 min), with no date to lift it; his role "may shrink" as Haliburton ramps up ([NBC, 7 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-07/tyrese-haliburton-returns-to-starting-lineup-mon)). Johnny Furphy (14.2) (no timetable reported, *ESPN est.* 10 Dec) and Ben Sheppard (15.7 †) (meniscus, no timetable reported, *ESPN est.* 02 Jan) are out.
- **Trevon Brazile** (15.8) (DEN): one start on 30 Nov while Aaron Gordon rested his knee; back to the bench at 16–17 min since Gordon returned ([RotoWire, 2 Dec](https://www.rotowire.com/basketball/headlines/trevon-brazile-news-not-starting-wednesday-542125)). No injury boosts him now. One game, a small sample.
- **Kris Murray** (18.9) (MEM): starting since 23 Nov at about 31 min while Cameron Boozer (38.3) is out ([Wisevoter, 1 Dec](https://wisevoter.com/world/us/tn/memphis/2026/12/01/kris-murray-grizzlies-starting-lineup-boozer-injury)); Boozer: re-evaluation about 21 Dec, *ESPN est.* 21 Dec, override 22 Dec. Jerami Grant (23.5), questionable Tue 8, is the nearer threat. **Cam Spencer** starts at PG for Ty Jerome (33.2) (no timetable reported, *ESPN est.* 11 Dec): 14.8 points and 9.6 assists in five starts ([Yahoo, 8 Dec](https://sports.yahoo.com/nba/articles/grizzlies-leading-scorer-ty-jerome-180111340.html)).
- **Terrence Shannon Jr.** (20.6), **Cameron Johnson** (24.7), **Brice Sensabaugh** (23.9) and **Jaylin Sellers** (16.1): their "without" figures rest on 1 or 2 games each, small samples. Not researched.

## Injured and available, back soon

Free agents and waiver players ESPN expects back within 14 days, worth 25+ FP/g on their current, projected or last-season average.

- **Our IR slot:** taken by Jalen Duren (43.4 †). A stash costs a bench spot until it frees up.

| Player | NBA | Injury | ESPN est. | Days | Current FP/g | L7 | L15 | L30 | Projected | 2026 | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Dejounte Murray** (31.2) | PHX | Not Injury Related | 10 Dec | 2 | 30.6 | — | — | 13.7 (3) → 12.0 (2) | 39.0 | 36.5 | Waivers | 75% | 2 / 4 |
| **Damian Lillard** (32.9) | POR | Right Calf Soreness | 10 Dec | 2 | 31.4 | — | 40.0 (2) | 32.3 (9) | 38.6 | 0.0 | Free agent | 90% | 2 / 3 |
| **Norman Powell** (30.4) | CHI | Right Hamstring Strain | 10 Dec | 2 | 30.1 | — | — | 36.2 (5) | 36.0 | 33.0 | Free agent | 72% | 2 / 4 |
| **Kon Knueppel** (33.5 †) | CHA | Left Hamstring Strain | 12 Dec | 4 | -2.0 | — | — | — | 35.2 | 34.1 | Free agent | 76% | 2 / 4 |
| **Jrue Holiday** (30.5) | POR | Left Shoulder Soreness | 10 Dec | 2 | 30.4 | 18.5 (2) | 28.8 (6) | 30.5 (13) | 28.1 | 34.9 | Free agent | 53% | 2 / 3 |
| **Caleb Wilson** (34.3) | CHI | Right Hand | 13 Dec | 5 | 34.9 | — | — | 25.0 (2) → 24.0 (1) | 34.9 | — | Free agent | 77% | 2 / 4 |
| **OG Anunoby** (34.0) | NY | Right Hamstring Soreness | 10 Dec | 2 | 32.5 | 45.5 (2) | 45.0 (3) | 35.3 (9) | 33.1 | 34.5 | Free agent | 84% | 2 / 3 |
| **Julian Reese** (15.2) | NO | Right Knee | 11 Dec | 3 | 4.3 | — | — | 4.6 (5) | — | 33.8 | Free agent | 0% | 2 / 4 |
| **CJ McCollum** (30.4) | ATL | Left Calf Strain | 19 Dec | 11 | 28.9 | — | — | 40.0 (3) | 32.4 | 32.7 | Free agent | 58% | 2 / 4 |
| **Zach LaVine** (30.5) | SAC | Right Knee Soreness | 16 Dec | 8 | 32.6 | — | 32.0 (1) | 33.0 (7) | 32.0 | 28.3 | Free agent | 70% | 2 / 3 |
| **Deandre Ayton** (14.2) | WSH | Illness | 10 Dec | 2 | 11.3 | 5.0 (1) | 5.5 (4) | 6.7 (12) | 25.3 | 31.6 | Free agent | 7% | 2 / 4 |
| **Scotty Pippen Jr.** (18.7) | MEM | Back Soreness | 08 Dec | 0 | 14.2 | — | — | — | 30.6 | 27.1 | Free agent | 7% | 2 / 4 |
| **Tobias Harris** (28.0) | SA | Left Calf Strain | 13 Dec | 5 | — | — | — | — | 30.1 | 28.0 | Free agent | 39% | 2 / 4 |
| **Jerami Grant** (23.5) | MEM | Left Calf Strain | 08 Dec | 0 | 20.3 | — | — | 22.7 (6) → 26.8 (5) | 27.0 | 28.8 | Free agent | 6% | 2 / 4 |
| **Bennedict Mathurin** (13.4) | NO | Left Foot | 10 Dec | 2 | 8.0 | — | -1.0 (1) → — | 2.5 (4) → 3.7 (3) | 25.1 | 27.6 | Free agent | 5% | 2 / 4 |
| **Dereck Lively II** (21.3) | DAL | Right Foot Surgery | 22 Dec | 14 | — | — | — | — | 27.4 | 21.3 | Free agent | 4% | 1 / 4 |


### Notes

- **Dejounte Murray** (31.2) (PHX, waivers): no debut yet; likeliest Thu 10 vs OKC ([SI, ~7 Dec](https://www.si.com/nba/suns/onsi/phoenix-suns-dejounte-murray-timeline-now-clear)). *ESPN est.* 10 Dec; override 10 Dec (trade watch).
- **Damian Lillard** (32.9) (POR): on the Shortlist. **Jrue Holiday** (30.5) (POR, left shoulder): day-to-day since 6 Dec, nothing newer ([HoopsNightly, 6 Dec](https://hoopsnightly.com/injuries/3216-jrue-holiday-day-to-day)); CBS lists him as a game-time decision. *ESPN est.* 10 Dec.
- **Norman Powell** (30.4) (CHI) and **OG Anunoby** (34.0) (NY): on the Shortlist.
- **Kon Knueppel** (33.5 †) (CHA, hamstring): no re-evaluation result reported; no timetable reported. *ESPN est.* 12 Dec; override 14 Dec (news watch). Small sample.
- **Caleb Wilson** (34.3) (CHI, hand): to be evaluated later this week to set a timeline ([Heavy, 7 Dec](https://heavy.com/sports/nba/chicago-bulls/injury-report-vs-nets-december-7/)). *ESPN est.* 13 Dec; override 16 Dec.
- **CJ McCollum** (30.4) (ATL, calf): "possibly before Christmas" ([Yahoo, 8 Dec](https://sports.yahoo.com/nba/articles/atlanta-hawks-announce-injury-report-161121868.html)). *ESPN est.* 19 Dec; override 16 Dec.
- **Zach LaVine** (30.5) (SAC, knee): re-evaluated about 16 Dec ([Hoops Rumors, 2 Dec](https://www.hoopsrumors.com/2026/12/zach-lavine-to-be-reevaluated-in-two-weeks-for-pain-in-right-knee.html)). *ESPN est.* 16 Dec; override 17 Dec (new).
- **Tobias Harris** (28.0) (SA, calf): ruled out Tue 8 to get into game shape, not a setback; no timetable reported ([RotoWire, 7 Dec](https://www.rotowire.com/basketball/headlines/tobias-harris-injury-wont-play-tuesday-542694)). *ESPN est.* 13 Dec, SA's next game.
- **Scotty Pippen Jr.** (18.7) (MEM, lumbar disc): questionable Tue 8, back in some team activities and expected to be "eased back" ([FantasyPros, 7 Dec](https://www.fantasypros.com/nba/news/625025/scotty-pippen-jr-back-listed-questionable-tuesday.php); [RotoBaller, 8 Dec](https://www.rotoballer.com/player-news/scotty-pippen-jr-iffy-for-tuesday/2015724)). *ESPN est.* 08 Dec; override removed.
- **Jerami Grant** (23.5) (MEM, Grade 1 calf strain): questionable Tue 8 ([wire.report, 8 Dec](https://wire.report/article/spurs-rule-out-luke-kornet-grizzlies-list-coward-grant-and-pippen-2026-12-08)). *ESPN est.* 08 Dec.
- **Deandre Ayton** (14.2) (WSH, illness): expected back Thu 10 ([RotoWire, 6 Dec](https://www.rotowire.com/basketball/headlines/deandre-ayton-injury-ruled-out-sunday-542509)). *ESPN est.* 10 Dec.
- **Julian Reese** (15.2) and **Bennedict Mathurin** (13.4) (NO): neither is in the rotation; Reese is on G League assignment (news watch). *ESPN est.* 11 and 10 Dec.
- **Dereck Lively II** (21.3) (DAL): see Gafford above. *ESPN est.* 22 Dec.

## Injured and on no roster, by rate

Every injured free agent and waiver player rated 15+, highest rate first: players to watch and stash. **Back** marks an ESPN est. within 14 days. Our five-lowest floor is 32.6. 31 more rated under 15 are in the team sections or *Other injuries*.

| Player | NBA | Status | Injury | ESPN est. | Days | Back | Season FP/g | L7 | L15 | L30 | Projected | 2026 | League | Owned | Games |
|---|---|---|---|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Jimmy Butler III** (41.6) | GS | Out | Right Knee Surgery | 02 Jan | 25 | — | — | — | — | — | 38.8 | 41.6 | Free agent | 27% | 2 / 4 |
| **Lauri Markkanen** (39.4) | UTAH | Out | Right Hand Fracture | 04 Jan | 27 | — | 32.5 | — | — | — | 38.7 | 44.4 | Free agent | 71% | 2 / 4 |
| **Chet Holmgren** (39.4) | OKC | Out | Right Knee | 02 Jan | 25 | — | 40.0 | — | — | — | 37.9 | 41.0 | Free agent | 74% | 2 / 3 |
| **Caleb Wilson** (34.3) | CHI | Out | Right Hand | 13 Dec | 5 | **back** | 34.9 | — | — | 25.0 (2) → 24.0 (1) | 34.9 | — | Free agent | 77% | 2 / 4 |
| **OG Anunoby** (34.0) | NY | Day-To-Day | Right Hamstring Soreness | 10 Dec | 2 | **back** | 32.5 | 45.5 (2) | 45.0 (3) | 35.3 (9) | 33.1 | 34.5 | Free agent | 84% | 2 / 3 |
| **Kon Knueppel** (33.5 †) | CHA | Out | Left Hamstring Strain | 12 Dec | 4 | **back** | -2.0 | — | — | — | 35.2 | 34.1 | Free agent | 76% | 2 / 4 |
| **Jaren Jackson Jr.** (33.3) | UTAH | Out | Right Knee | 23 Dec | 15 | — | 27.0 | — | — | — | 38.1 | 35.9 | Free agent | 55% | 2 / 4 |
| **Damian Lillard** (32.9) | POR | Out | Right Calf Soreness | 10 Dec | 2 | **back** | 31.4 | — | 40.0 (2) | 32.3 (9) | 38.6 | 0.0 | Free agent | 90% | 2 / 3 |
| **Kristaps Porzingis** (32.3) | GS | Out | Illness | 02 Jan | 25 | — | — | — | — | — | 36.9 | 32.3 | Free agent | 30% | 2 / 4 |
| **Mark Williams** (31.9) | PHX | Out | Left Shoulder Surgery | 03 Feb | 57 | — | — | — | — | — | 31.0 | 31.9 | Free agent | 5% | 2 / 4 |
| **Shaedon Sharpe** (31.2) | POR | Out | Right Knee Surgery | 02 Mar | 84 | — | — | — | — | — | 24.8 | 31.2 | Free agent | 6% | 2 / 3 |
| **Dejounte Murray** (31.2) | PHX | Out | Not Injury Related | 10 Dec | 2 | **back** | 30.6 | — | — | 13.7 (3) → 12.0 (2) | 39.0 | 36.5 | Waivers | 75% | 2 / 4 |
| **Jalen Williams** (31.0) | OKC | Out | Left Leg Fracture | 02 Mar | 84 | — | 26.3 | — | — | — | 41.0 | 35.2 | Free agent | 36% | 2 / 3 |
| **Zach LaVine** (30.5) | SAC | Out | Right Knee Soreness | 16 Dec | 8 | **back** | 32.6 | — | 32.0 (1) | 33.0 (7) | 32.0 | 28.3 | Free agent | 70% | 2 / 3 |
| **Jrue Holiday** (30.5) | POR | Day-To-Day | Left Shoulder Soreness | 10 Dec | 2 | **back** | 30.4 | 18.5 (2) | 28.8 (6) | 30.5 (13) | 28.1 | 34.9 | Free agent | 53% | 2 / 3 |
| **Norman Powell** (30.4) | CHI | Out | Right Hamstring Strain | 10 Dec | 2 | **back** | 30.1 | — | — | 36.2 (5) | 36.0 | 33.0 | Free agent | 72% | 2 / 4 |
| **CJ McCollum** (30.4) | ATL | Out | Left Calf Strain | 19 Dec | 11 | **back** | 28.9 | — | — | 40.0 (3) | 32.4 | 32.7 | Free agent | 58% | 2 / 4 |
| **Donte DiVincenzo** (29.4) | MIN | Out | Right Achilles Surgery | 03 Jan | 26 | — | — | — | — | — | 23.0 | 29.4 | Free agent | 3% | 2 / 3 |
| **Myles Turner** (29.0) | MIL | Out | Right Knee Sprain | 12 Jan | 35 | — | 28.2 | — | 32.0 (4) → 35.7 (3) | 28.4 (10) → 29.2 (9) | 28.4 | 28.6 | Free agent | 36% | 2 / 4 |
| **Tobias Harris** (28.0) | SA | Out | Left Calf Strain | 13 Dec | 5 | **back** | — | — | — | — | 30.1 | 28.0 | Free agent | 39% | 2 / 4 |
| **Justin Champagnie** (27.3) | WSH | Out | Right Foot | 25 Feb | 79 | — | 25.0 | — | — | — | — | 24.0 | Free agent | 1% | 2 / 4 |
| **Moses Moody** (24.8) | GS | Out | Left Knee Surgery | 30 Dec | 22 | — | — | — | — | — | 22.4 | 24.8 | Free agent | 0% | 2 / 4 |
| **Meleek Thomas** (23.6) | CLE | Day-To-Day | Illness | 10 Dec | 2 | **back** | 24.6 | 18.5 (2) | 22.8 (5) | 26.5 (12) | — | — | Free agent | 7% | 2 / 4 |
| **Jerami Grant** (23.5) | MEM | Out | Left Calf Strain | 08 Dec | 0 | **back** | 20.3 | — | — | 22.7 (6) → 26.8 (5) | 27.0 | 28.8 | Free agent | 6% | 2 / 4 |
| **Cason Wallace** (23.4 †) | OKC | Out | Left Shoulder Surgery | 02 Mar | 84 | — | 18.7 | — | — | — | 24.0 | 25.2 | Free agent | 6% | 2 / 3 |
| **Nolan Traore** (23.2) | BKN | Out | Right Hamstring Strain | 27 Jan | 50 | — | 24.9 | — | — | 19.6 (5) | 21.6 | 17.5 | Free agent | 3% | 2 / 4 |
| **Caleb Martin** (22.6) | DAL | Out | Left Ankle Sprain | 10 Dec | 2 | **back** | 22.4 | — | 38.5 (2) | 28.5 (10) | 12.4 | 11.7 | Free agent | 1% | 1 / 4 |
| **Ben Simmons** (22.0) | SAC | Out | Right Achilles Surgery | 01 Oct | 297 | — | — | — | — | — | 22.0 | — | Free agent | 1% | 2 / 3 |
| **Quenton Jackson** (21.4) | IND | Out | Foot Fracture | 26 Feb | 80 | — | 22.9 | 25.5 (2) | 21.5 (4) | 22.5 (11) | — | 18.3 | Free agent | 2% | 2 / 3 |
| **Dereck Lively II** (21.3) | DAL | Out | Right Foot Surgery | 22 Dec | 14 | **back** | — | — | — | — | 27.4 | 21.3 | Free agent | 4% | 1 / 4 |
| **Jordan Miller** (20.4) | LAC | Out | Left Shoulder Surgery | 02 Mar | 84 | — | — | — | — | — | — | 20.4 | Free agent | 0% | 2 / 3 |
| **Luguentz Dort** (20.3) | ATL | Out | Left Shoulder Sprain | 17 Dec | 9 | **back** | 19.8 | 16.3 (3) → 22.0 (2) | 19.0 (5) → 22.5 (4) | 19.4 (11) → 20.8 (10) | 21.2 | 18.7 | Free agent | 3% | 2 / 4 |
| **Jamir Watkins** (19.4) | WSH | Out | Left Knee Surgery | 02 Apr | 115 | — | — | — | — | — | — | 19.4 | Free agent | 0% | 2 / 4 |
| **Scotty Pippen Jr.** (18.7) | MEM | Out | Back Soreness | 08 Dec | 0 | **back** | 14.2 | — | — | — | 30.6 | 27.1 | Free agent | 7% | 2 / 4 |
| **Dean Wade** (18.6) | PHI | Out | Hamstring | 10 Dec | 2 | **back** | 19.5 | — | 7.0 (2) | 19.6 (7) | 16.3 | 18.4 | Free agent | 1% | 2 / 2 |
| **GG Jackson** (18.5) | MEM | Out | Left Foot Surgery | 18 Jan | 41 | — | 12.4 | — | — | 14.2 (4) → 17.3 (3) | 23.3 | 23.4 | Free agent | 1% | 2 / 4 |
| **Javonte Green** (18.2) | DET | Day-To-Day | Left Groin | 10 Dec | 2 | **back** | 15.9 | 1.0 (2) → — | 16.7 (6) → 24.5 (4) | 17.0 (14) → 19.7 (12) | — | 17.4 | Free agent | 1% | 2 / 4 |
| **Moritz Wagner** (17.8) | BKN | Out | Left Knee Soreness | 10 Dec | 2 | **back** | 18.8 | — | 11.0 (2) → 21.0 (1) | 18.2 (8) → 20.7 (7) | 14.2 | 12.6 | Free agent | 1% | 2 / 4 |
| **Tristan Vukcevic** (17.3) | WSH | Out | Left Hip Pinched Nerve | 14 Dec | 6 | **back** | — | — | — | — | 16.9 | 17.3 | Free agent | 0% | 2 / 4 |
| **Svi Mykhailiuk** (16.9) | UTAH | Out | Left Calf Strain | 10 Dec | 2 | **back** | 13.8 | — | 12.0 (2) | 18.2 (11) | — | 18.5 | Free agent | 0% | 2 / 4 |
| **Luke Kornet** (16.4) | SA | Out | Personal | 13 Dec | 5 | **back** | 14.2 | 9.5 (2) | 17.1 (7) | 15.4 (14) | 17.0 | 24.9 | Free agent | 1% | 2 / 4 |
| **Ben Sheppard** (15.7 †) | IND | Out | Left Knee | 02 Jan | 25 | — | 5.0 | — | — | — | 13.1 | 16.1 | Free agent | 0% | 2 / 3 |
| **Nae'Qwan Tomlin** (15.5) | CLE | Out | Back | 15 Dec | 7 | **back** | — | — | — | — | — | 15.5 | Free agent | 0% | 2 / 4 |
| **Mouhamed Gueye** (15.3) | ATL | Out | Left Foot Fracture | 19 Dec | 11 | **back** | — | — | — | — | 14.2 | 15.3 | Free agent | 0% | 2 / 4 |
| **Julian Reese** (15.2) | NO | Day-To-Day | Right Knee | 11 Dec | 3 | **back** | 4.3 | — | — | 4.6 (5) | — | 33.8 | Free agent | 0% | 2 / 4 |


### Notes

Long injuries, checked Tue 8 Dec; reported timeline first, *ESPN est.* beside it. Players marked **back** are covered above.

- **Jimmy Butler III** (41.6) (GS, ACL): **new:** the Warriors are "confident" he will be back before the 11 Feb trade deadline, no date given (Charania, [Basketnews, 8 Dec](https://basketnews.com/news-260902-warriors-jimmy-butler-major-injury-update.html)). That puts him late January to early February. *ESPN est.* 02 Jan is too early.
- **Lauri Markkanen** (39.4) (UTAH, right hand fractures): in portions of practice, no timetable ([SI, 8 Dec](https://www.si.com/nba/jazz/onsi/utah-jazz-share-latest-on-lauri-markkanen-jaren-jackson-jr-s-injuries)). *ESPN est.* 04 Jan.
- **Chet Holmgren** (39.4) (OKC, patellar tendon): out 8–10 weeks from 30 Oct ([NBA.com](https://www.nba.com/news/chet-holmgren-out-8-10-weeks-with-patellar-tendon-tear)), a re-evaluation window of 25 Dec – 8 Jan; on 22 Nov he could not jump yet ([Hoops Rumors, 22 Nov](https://www.hoopsrumors.com/2026/11/thunder-notes-sga-holmgren-sorber-stirtz.html)). *ESPN est.* 02 Jan.
- **Jaren Jackson Jr.** (33.3) (UTAH, torn right MCL): in portions of practice, no timetable (same source). *ESPN est.* 23 Dec, which matches the far end of the original 6–8 weeks ([ESPN](https://www.espn.com/nba/story/_/id/50300264/jazz-jaren-jackson-jr-knee-6-8-weeks-sources-say)).
- **Kristaps Porzingis** (32.3) (GS): stepped away for his health on 6 Nov; reports say he leans toward ending his career and the Warriors want to trade him ([SI, 4 Nov](https://www.si.com/nba/what-we-know-about-kristaps-porzingis-situation-and-what-warriors-do-next)). No timetable reported; *ESPN est.* 02 Jan has no support. **Not a stash.**
- **Mark Williams** (31.9) (PHX, labrum): at least five months from 10 Sep surgery ([SI, 11 Sep](https://www.si.com/nba/suns/onsi/insider-reveals-when-phoenix-suns-center-mark-williams-should-return-from-injury)). *ESPN est.* 03 Feb is slightly early.
- **Shaedon Sharpe** (31.2) (POR, meniscus): re-evaluation about late February ([KATU](https://katu.com/sports/trail-blazers/shaedon-sharpe-has-successful-right-meniscus-surgery-rehab-starts-reevaluation-in-6-months-portland-oregon-ucla-ripcity)). *ESPN est.* 02 Mar.
- **Jalen Williams** (31.0) (OKC, leg fracture): re-evaluated before the end of the regular season ([Yahoo, 29 Oct](https://sports.yahoo.com/articles/thunder-star-jalen-williams-undergoes-000104540.html)); OKC has not applied for a Disabled Player Exception ([Heavy, 5 Dec](https://heavy.com/sports/nba/oklahoma-city-thunder/jalen-williams-posts-major-update/)). *ESPN est.* 02 Mar may be optimistic.
- **Donte DiVincenzo** (29.4) (MIN, Achilles): targeting "shortly before or after the New Year", cleared for five-on-five ([Charania on X, 24 Nov](https://x.com/ShamsCharania/status/2125281005606973446)). *ESPN est.* 03 Jan.
- **Myles Turner** (29.0) (MIL, MCL): "at least five more weeks" ([Hoops Rumors, 6 Dec](https://hoopsrumors.com/2026/12/fischers-latest-green-mathurin-turner-lopez-love-warriors.html)). *ESPN est.* 12 Jan.

## Yet to play this season

Injured players with no game yet this season, worth 25+ FP/g on ESPN's projection or last season, by expected return. None has played this season, so none has an L7, L15 or L30. Their value is last season and the projection. Our five-lowest floor is 32.6.

| Player | NBA | Injury | ESPN est. | Days | Projected FP/g (min) | 2026 FP/g (GP) | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---|---:|---|
| **Tobias Harris** (28.0) | SA | Left Calf Strain | 13 Dec | 5 | 30.1 (30.5) | 28.0 (63) | Free agent | 39% | 2 / 4 |
| **Dereck Lively II** (21.3) | DAL | Right Foot Surgery | 22 Dec | 14 | 27.4 (23.6) | 21.3 (7) | Free agent | 4% | 1 / 4 |
| **Bradley Beal** (10.5) | LAC | Right Knee Inflammation | 31 Dec | 23 | 25.6 (25.3) | 10.5 (6) | Free agent | 1% | 2 / 3 |
| **Jimmy Butler III** (41.6) | GS | Right Knee Surgery | 02 Jan | 25 | 38.8 (32.4) | 41.6 (38) | Free agent | 27% | 2 / 4 |
| **Kristaps Porzingis** (32.3) | GS | Illness | 02 Jan | 25 | 36.9 (27.7) | 32.3 (32) | Free agent | 30% | 2 / 4 |
| **Donte DiVincenzo** (29.4) | MIN | Right Achilles Surgery | 03 Jan | 26 | 23.0 (24.1) | 29.4 (82) | Free agent | 3% | 2 / 3 |
| **Mark Williams** (31.9) | PHX | Left Shoulder Surgery | 03 Feb | 57 | 31.0 (24.9) | 31.9 (60) | Free agent | 5% | 2 / 4 |
| **Shaedon Sharpe** (31.2) | POR | Right Knee Surgery | 02 Mar | 84 | 24.8 (25.4) | 31.2 (50) | Free agent | 6% | 2 / 3 |


### Notes

- **Bradley Beal** (10.5) (LAC, right knee inflammation): listed every game as "right knee injury management"; Lue: three straight days on court "leads to not good results" ([HoopsHype, 12 Nov](https://www.hoopshype.com/story/sports/nba/rumors/2026/11/12/tyronn-lue-on-bradley-beals-knee-three-straight-days-on-court-leads-to-not-good-results/92749353007/)). No timetable reported; *ESPN est.* 31 Dec has no support. Not a stash.
- The others (Harris, Lively, Butler, Porzingis, DiVincenzo, Williams, Sharpe) are in the notes above.

## Our injured players

- **Jamal Murray** (46.9) (DEN): Day-To-Day, Left Ankle; ESPN est. back 10 Dec.
- **Cade Cunningham** (49.0) (DET): Out, Right Knee; ESPN est. back 10 Dec.
- **Jalen Duren** (43.4 †) (DET): Out, Left Ankle Sprain; ESPN est. back 10 Dec.
- **Kawhi Leonard** (45.0 †) (TOR): Out, Left Knee Inflammation; ESPN est. back 13 Dec.


- **Research (reported timeline first, *ESPN est.* beside it; form from `council/form.py`):**
  - **Jamal Murray** (46.9) (DEN, left ankle): hurt Sun 6 vs SAC stepping on Sabonis's foot; day-to-day and "will continue to be further evaluated later this week" ([FantasyPros citing HoopsHype, 7 Dec](https://www.fantasypros.com/nba/news/624980/jamal-murray-ankle-considered-day-to-day.php)); early X-rays positive ([Heavy via Yahoo, 7 Dec](https://sports.yahoo.com/nba/articles/denver-nuggets-good-jamal-murray-150233181.html)). Carried from the 05:57 UTC run (under 24 hours old; DEN has not played since). **No timetable reported**; *ESPN est.* 10 Dec. DEN plays Thu 10 @GS.
  - **Cade Cunningham** (49.0) (DET, right knee tendinopathy): **no timetable reported**; Bickerstaff's last word was "Nothing yet" ([Heavy, 4 Dec](https://heavy.com/sports/nba/detroit-pistons/pistons-cade-cunningham-injury-update-celtics/)). *ESPN est.* 10 Dec. DET is off until Thu 10 @PHI.
  - **Jalen Duren** (43.4 †) (DET, left ankle sprain): conditioning work Sat 5; Thu 10 @PHI "could mark the potential return" ([Detroit News via Yahoo, 7 Dec](https://sports.yahoo.com/nba/articles/pistons-hope-healthy-soon-following-050134830.html)). **No timetable reported**; *ESPN est.* 10 Dec. In our IR slot. Rate 43.4, a small sample.
  - **Kawhi Leonard** (45.0 †) (TOR, left knee): "return to play protocols", no firm timeline ([TSN, 7 Dec](https://www.tsn.ca/nba/article/raptors-look-to-snap-skid-as-they-return-home-to-face-hornets-on-tsn/)); the beat target is Mon 14 @CHA ([TSN, 1 Dec](https://www.tsn.ca/nba/article/raptors-leonard-expected-to-be-cleared-for-live-contact-this-week/)). *ESPN est.* 13 Dec; override 14 Dec. Rate 45.0, a small sample.

## Who takes the minutes, team by team

Each team's **Out** line gives each absentee's injury, ESPN est., minutes a game and league. **†** marks FP/g without the absentees that rests on 1 or 2 games (small sample).

### MEM

**Out:** Cameron Boozer (38.3): right ankle sprain, ESPN est. 21 Dec, 31.7 min, Lauri Birds; Jerami Grant (23.5): left calf strain, ESPN est. 08 Dec, 29.8 min, Free agent; Ty Jerome (33.2): right hamstring strain, ESPN est. 11 Dec, 29.4 min, Melbourne poopoo; Cedric Coward (33.2): right calf soreness, ESPN est. 08 Dec, 28.9 min, Snow Time Lakers; Scotty Pippen Jr. (18.7): back soreness, ESPN est. 08 Dec, 25.1 min, Free agent; GG Jackson (18.5): left foot surgery, ESPN est. 18 Jan, 23.0 min, Free agent.

Last 10 games: 8 game(s) without them, 2 with them. Split on Cameron Boozer (38.3) alone: the others still played in those games.

**Pickups** (full rows in *Pickups for us*): Kris Murray (18.9) 27.6 FP/g without.

### DET

**Out:** Cade Cunningham (49.0): right knee, ESPN est. 10 Dec, 34.9 min, **us**; Jalen Duren (43.4 †): left ankle sprain, ESPN est. 10 Dec, 31.0 min, **us**; Paul Reed (30.6): right ankle, ESPN est. 10 Dec, 25.2 min, Lauri Birds; Taurean Prince (13.9 †): right knee surgery, ESPN est. 26 Dec, 23.6 min, Free agent; Javonte Green (18.2): left groin, ESPN est. 10 Dec, 18.5 min, Free agent.

Last 10 games: 7 game(s) without them, 3 with them. Split on Cade Cunningham (49.0) alone: the others still played in those games.

**Pickups** (full rows in *Pickups for us*): Isaiah Joe (29.7) 38.6 FP/g without, John Collins (24.3) 25.4 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Ronald Holland II (16.8) | SF/PF | 6 | 17.7 | +7.7 | 0 | **18.3** | 8.0 | 17.5 (2) | 18.3 (6) | 15.3 (11) | Free agent | 1% |
| Elijah Harkless (14.2) | SG | 7 | 15.7 | +11.7 | 0 | **16.7** | 4.0 | 6.0 (2) | 16.5 (6) | 13.3 (9) → 14.5 (8) | Free agent | 0% |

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
| Deni Avdija (45.6) | SF/PF | 1 | 39.0 | +7.3 | 1 | **41.0** † | 46.0 | 48.3 (3) | 45.6 (7) → 51.3 (6) | 47.7 (12) → 51.0 (11) | Snow Time Lakers | 99% |
| Ja Morant (31.8) | PG | 1 | 33.0 | +5.3 | 1 | **37.0** † | 26.7 | 24.0 (3) | 29.2 (4) | 29.2 (4) | Dr White Slong | 87% |
| Scoot Henderson (21.6) | PG/SG | 1 | 34.0 | +5.8 | 0 | **18.0** † | 27.8 | 29.0 (3) | 29.7 (7) | 21.6 (14) | Free agent | 13% |
| Toumani Camara (26.1) | SF/PF | 1 | 37.0 | +3.6 | 1 | **9.0** † | 29.1 | 34.3 (3) | 27.9 (7) | 26.4 (14) | Free agent | 32% |

### OKC

**Out:** Jalen Williams (31.0): left leg fracture, ESPN est. 02 Mar, 32.8 min, Free agent; Chet Holmgren (39.4): right knee, ESPN est. 02 Jan, 30.0 min, Free agent; Cason Wallace (23.4 †): left shoulder surgery, ESPN est. 02 Mar, 26.6 min, Free agent; Jaylin Williams (13.2): back spasms, ESPN est. 10 Dec, 19.7 min, Free agent.

Last 10 games: 8 game(s) without them, 2 with them.

**Pickups** (full rows in *Pickups for us*): Alex Caruso (24.8) 33.0 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Josh Dix (9.0) | SG | 3 | 17.7 | — | 0 | **14.3** | — | — | 5.0 (2) | 12.5 (4) | Waivers | 0% |
| Micah Peavy (11.4) | SF | 8 | 19.9 | +10.9 | 5 | **13.6** | 5.0 | 8.5 (2) | 11.3 (6) | 10.7 (11) → 11.3 (10) | Free agent | 0% |
| Nikola Topic (11.5 †) | PG | 1 | 13.0 | +8.0 | 0 | **6.0** † | 0.0 | — | — | 5.7 (3) → 8.5 (2) | Free agent | 0% |

### UTAH

**Out:** Lauri Markkanen (39.4): right hand fracture, ESPN est. 04 Jan, 34.4 min, Free agent; Jaren Jackson Jr. (33.3): right knee, ESPN est. 23 Dec, 31.4 min, Free agent; Svi Mykhailiuk (16.9): left calf strain, ESPN est. 10 Dec, 23.1 min, Free agent; Josh Green (11.5): right ankle sprain, ESPN est. 16 Dec, 19.9 min, Free agent.

Last 10 games: 2 game(s) without them, 8 with them.

**Pickups** (full rows in *Pickups for us*): Jaxson Hayes (27.5) 50.5 † FP/g without, Brice Sensabaugh (23.9) 31.5 † FP/g without, Isaiah Collier (19.8) 29.0 † FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Darryn Peterson (33.4) | PG/SG | 2 | 33.5 | +3.1 | 2 | **50.5** † | 28.5 | 49.0 (3) | 38.8 (6) | 35.4 (15) | Matt Wright's Foxies | 80% |
| Ace Bailey (31.4) | SF/PF | 2 | 35.0 | +6.0 | 2 | **47.5** † | 29.4 | 47.3 (3) | 38.0 (6) | 33.1 (15) | Dr White Slong | 70% |

### GS

**Out:** Jimmy Butler III (41.6): right knee surgery, ESPN est. 02 Jan, 32.4 min, Free agent; Kristaps Porzingis (32.3): illness, ESPN est. 02 Jan, 27.7 min, Free agent; Moses Moody (24.8): left knee surgery, ESPN est. 30 Dec, 25.7 min, Free agent; Gary Payton II (13.7): left knee, ESPN est. 10 Dec, 15.6 min, Free agent.

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Brandin Podziemski (30.1) | PG/SG | 1 | 37.0 | +5.0 | 1 | **26.0** † | 26.3 | 33.0 (2) | 33.6 (5) | 29.8 (12) | Matt Wright's Foxies | 78% |
| Georges Niang (10.8) | PF | 1 | 25.0 | +10.2 | 0 | **4.0** † | 8.4 | 5.5 (2) | 10.4 (5) | 9.0 (12) | Free agent | 0% |

### CHI

**Out:** Josh Giddey (37.7): hamstring, ESPN est. 10 Dec, 35.5 min, Cream Abdul-Yammar; Norman Powell (30.4): right hamstring strain, ESPN est. 10 Dec, 33.8 min, Free agent; Caleb Wilson (34.3): right hand, ESPN est. 13 Dec, 32.1 min, Free agent.

Last 10 games: 2 game(s) without them, 8 with them.

**Pickups** (full rows in *Pickups for us*): Tre Jones (28.4) 40.0 † FP/g without, Jaylin Sellers (16.1) 31.0 † FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Dailyn Swain (7.8) | SF | 2 | 18.0 | +14.3 | 0 | **17.0** † | 1.0 | 13.0 (2) | 12.0 (3) | 7.4 (5) | Free agent | 0% |
| Patrick Williams (15.1) | PF | 2 | 21.0 | +4.8 | 0 | **15.5** † | 9.4 | 10.7 (3) | 14.2 (6) | 15.9 (14) → 17.6 (13) | Free agent | 0% |
| Leonard Miller (13.0) | SF | 1 | 12.0 | +6.3 | 0 | **8.0** † | 6.0 | 9.5 (2) | 9.5 (2) | 9.2 (6) | Free agent | 0% |

### ATL

**Out:** CJ McCollum (30.4): left calf strain, ESPN est. 19 Dec, 30.2 min, Free agent; Luguentz Dort (20.3): left shoulder sprain, ESPN est. 17 Dec, 28.1 min, Free agent; Mouhamed Gueye (15.3): left foot fracture, ESPN est. 19 Dec, 15.4 min, Free agent; Asa Newell (10.2): left toe, ESPN est. 17 Mar, 14.1 min, Free agent.

Last 10 games: 8 game(s) without them, 2 with them. Split on CJ McCollum (30.4) alone: the others still played in those games.

**Pickups** (full rows in *Pickups for us*): Luguentz Dort (20.3) 21.1 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Dyson Daniels (41.6) | PG/SG | 8 | 35.8 | +4.2 | 8 | **45.6** | 32.5 | 38.3 (3) | 41.8 (5) | 44.0 (11) | Snow Time Lakers | 97% |
| Kingston Flemings (19.1) | PG/SG | 6 | 26.5 | +9.5 | 6 | **17.3** | 0.0 | 18.7 (3) | 16.0 (5) | 15.4 (8) | Cream Abdul-Yammar | 6% |
| Zuby Ejiofor (15.9) | PF | 8 | 16.5 | +4.5 | 0 | **15.5** | 12.0 | 19.3 (3) | 19.2 (5) | 14.0 (10) → 15.1 (9) | Free agent | 0% |

### CLE

**Out:** Evan Mobley (39.0): left toe sprain, ESPN est. 10 Dec, 33.3 min, Matt Wright's Foxies; Meleek Thomas (23.6): illness, ESPN est. 10 Dec, 22.8 min, Free agent; Nae'Qwan Tomlin (15.5): back, ESPN est. 15 Dec, 15.7 min, Free agent; Norchad Omier (12.6): foot surgery, ESPN est. 13 Jan, 12.1 min, Free agent.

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
| Anthony Davis (52.9) | PF/C | 1 | 40.0 | +5.1 | 1 | **80.0** † | 52.0 | 67.0 (2) | 64.5 (4) | 56.8 (12) | Melbourne poopoo | 100% |
| Kyshawn George (35.1) | SG/SF | 1 | 38.0 | +3.6 | 1 | **40.0** † | 36.6 | 43.5 (2) | 38.6 (5) | 34.6 (13) | Snow Time Lakers | 84% |
| Trae Young (37.0) | PG | 1 | 35.0 | +3.8 | 1 | **39.0** † | 37.1 | 38.0 (2) | 44.2 (5) | 38.2 (13) | Team Nic Kerr | 99% |

### NO

**Out:** Julian Reese (15.2): right knee, ESPN est. 11 Dec, 30.9 min, Free agent; Bennedict Mathurin (13.4): left foot, ESPN est. 10 Dec, 30.0 min, Free agent; Karlo Matkovic (12.3): left achilles soreness, ESPN est. 10 Dec, 16.0 min, Free agent.

Last 10 games: 3 game(s) without them, 7 with them.

**Pickups** (full rows in *Pickups for us*): Bryce McGowens (16.7) 29.5 † FP/g without.

### PHI

**Out:** Jaylen Brown (41.6): left hamstring, ESPN est. 10 Dec, 34.4 min, Snow Time Lakers; Dean Wade (18.6): hamstring, ESPN est. 10 Dec, 26.7 min, Free agent.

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
| Ivica Zubac (31.8) | C | 2 | 29.0 | +3.6 | 2 | **47.0** † | 26.1 | 28.0 (3) | 30.8 (6) | 31.7 (13) | Lauri Birds | 68% |
| Larry Nance Jr. (11.6) | PF | 2 | 14.5 | +5.4 | 0 | **14.5** † | 10.2 | 14.7 (3) | 11.0 (6) | 10.8 (13) | Free agent | 0% |

### LAC

**Out:** Bradley Beal (10.5): right knee inflammation, ESPN est. 31 Dec, 25.3 min, Free agent; Jordan Miller (20.4): left shoulder surgery, ESPN est. 02 Mar, 22.0 min, Free agent; Yanic Konan Niederhauser (9.9): right toe soreness, ESPN est. 10 Dec, 12.6 min, Free agent.

Last 10 games: 5 game(s) without them, 5 with them.

**Pickups** (full rows in *Pickups for us*): Derrick Jones Jr. (25.5) 31.6 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Brandon Ingram (35.1) | SF/PF | 3 | 33.7 | +5.3 | 3 | **43.7** | 23.7 | 54.0 (2) | 33.7 (6) | 33.7 (6) | Melbourne poopoo | 74% |
| Isaiah Jackson (23.9) | PF/C | 5 | 17.8 | +8.2 | 0 | **27.6** | 17.4 | 30.0 (3) | 23.9 (7) | 22.5 (13) → 24.5 (12) | Free agent | 4% |
| Kobe Sanders (12.9) | SG | 4 | 15.2 | +4.7 | 1 | **11.0** | 5.6 | 14.0 (2) | 6.3 (6) → 8.0 (5) | 10.2 (13) → 11.2 (12) | Free agent | 0% |

### DAL

**Out:** Dereck Lively II (21.3): right foot surgery, ESPN est. 22 Dec, 23.6 min, Free agent; Caleb Martin (22.6): left ankle sprain, ESPN est. 10 Dec, 22.0 min, Free agent; Marcus Sasser (9.5): left leg, ESPN est. 10 Dec, 13.8 min, Free agent.

Last 10 games: 2 game(s) without them, 8 with them.

**Pickups** (full rows in *Pickups for us*): Daniel Gafford (29.9) 52.0 † FP/g without, P.J. Washington (28.4) 36.5 † FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Cooper Flagg (51.3) | SF/PF | 2 | 40.5 | +6.8 | 2 | **70.0** † | 50.0 | 70.0 (2) | 66.8 (5) | 55.1 (13) | Matt Wright's Foxies | 100% |
| Santi Aldama (17.9) | SF/PF | 2 | 17.0 | +4.0 | 0 | **13.0** † | 11.0 | 13.0 (2) | 15.4 (5) | 12.0 (12) | Free agent | 4% |

### ORL

**Out:** Paolo Banchero (41.8 †): right ankle sprain, ESPN est. 14 Dec, 35.2 min, Dr White Slong; Noah Penda (12.1): right hamstring strain, ESPN est. 14 Dec, 12.9 min, Free agent; Jonathan Isaac (9.4): left knee, ESPN est. 14 Dec, 11.3 min, Free agent.

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

**Pickups** (full rows in *Pickups for us*): Tristan da Silva (26.0) 27.9 FP/g without, Anthony Black (31.5 ‡ (30.2)) 26.2 FP/g without, Goga Bitadze (19.5) 22.2 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Wendell Carter Jr. (31.0) | C | 10 | 31.6 | +6.2 | 10 | **30.9** | 23.0 | 30.0 (2) | 34.4 (5) | 30.8 (12) | Team Nic Kerr | 55% |

### DEN

**Out:** Jamal Murray (46.9): left ankle, ESPN est. 10 Dec, 36.4 min, **us**; Spencer Jones (10.5): left thumb sprain, ESPN est. 17 Dec, 22.2 min, Free agent.

Last 10 games: 1 game(s) without them, 9 with them.

**Pickups** (full rows in *Pickups for us*): Trevon Brazile (15.8) 34.0 † FP/g without, Cameron Johnson (24.7) 32.0 † FP/g without, Julian Strawther (14.0) 25.0 † FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Ryan Nembhard (12.1) | PG/SG | 1 | 35.0 | +21.8 | 1 | **16.0** † | 9.8 | 12.5 (2) | 11.0 (5) | 11.0 (5) | Free agent | 0% |
| Marvin Bagley III (16.6) | PF/C | 1 | 27.0 | +16.6 | 0 | **13.0** † | 14.3 | 14.0 (2) | 14.0 (6) | 14.5 (13) | Free agent | 0% |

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
| Emanuel Sharp (11.8) | SG | 6 | 20.7 | +7.4 | 3 | **16.3** | 6.5 | 15.0 (2) | 14.0 (6) | 11.8 (13) | Free agent | 0% |
| Gabe Vincent (11.9) | PG | 4 | 14.0 | +11.0 | 0 | **14.0** | -2.0 | 15.5 (2) | 10.8 (5) → 14.0 (4) | 10.8 (5) → 14.0 (4) | Free agent | 0% |

### NY

**Out:** OG Anunoby (34.0): right hamstring soreness, ESPN est. 10 Dec, 34.1 min, Free agent; Jordan Clarkson (10.6): right foot plantar fasciitis, ESPN est. 10 Dec, 19.0 min, Free agent.

Last 10 games: 5 game(s) without them, 5 with them.

**Pickups** (full rows in *Pickups for us*): Landry Shamet (20.6) 27.4 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Josh Hart (29.9) | SG/SF | 5 | 35.2 | +3.9 | 5 | **36.4** | 25.0 | 35.0 (2) | 38.0 (4) | 26.8 (11) | Dr White Slong | 71% |
| Jose Alvarado (13.3) | PG | 5 | 16.0 | +4.6 | 0 | **19.8** | 9.4 | 6.0 (3) | 14.5 (6) | 12.2 (12) | Free agent | 1% |
| Andre Drummond (17.6) | C | 4 | 16.0 | +3.0 | 1 | **17.8** | 10.0 | 13.0 (1) | 10.5 (2) | 15.0 (10) | Free agent | 5% |
| Pacome Dadiet (7.0) | SF | 4 | 15.8 | +3.8 | 0 | **13.2** | 6.5 | -1.0 (1) | 11.8 (4) | 9.9 (8) | Free agent | 0% |

### SA

**Out:** Tobias Harris (28.0): left calf strain, ESPN est. 13 Dec, 30.5 min, Free agent; Luke Kornet (16.4): personal, ESPN est. 13 Dec, 21.0 min, Free agent.

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection. Split on Tobias Harris (28.0) alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Devin Vassell (29.1) | SG/SF | 10 | 32.4 | +4.9 | 10 | **32.3** | 26.8 | 27.5 (2) | 32.9 (7) | 29.6 (12) | Team Nic Kerr | 51% |
| Carter Bryant (11.3) | SF | 10 | 16.3 | — | 0 | **13.0** | — | 9.0 (2) | 16.3 (7) | 12.9 (14) | Free agent | 1% |

### BKN

**Out:** Nolan Traore (23.2): right hamstring strain, ESPN est. 27 Jan, 25.0 min, Free agent; Moritz Wagner (17.8): left knee soreness, ESPN est. 10 Dec, 17.1 min, Free agent.

Last 10 games: 5 game(s) without them, 5 with them.

**Pickups** (full rows in *Pickups for us*): Mikel Brown Jr. (22.6) 28.6 FP/g without, Danny Wolf (21.6) 22.6 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| 4702670 |  | 5 | 17.2 | +6.7 | 0 | **16.8** | 11.0 | — | — | — | — | 0% |
| Chaney Johnson (15.3) | SF | 1 | 12.0 | +8.5 | 0 | **14.0** † | 6.0 | — | 14.0 (1) | 8.5 (6) → 10.2 (5) | Free agent | 0% |
| Keon Ellis (13.8) | SG/SF | 5 | 20.8 | +6.2 | 0 | **10.2** | 13.0 | 10.5 (2) | 11.4 (7) | 12.5 (13) | Free agent | 1% |

### CHA

**Out:** Kon Knueppel (33.5 †): left hamstring strain, ESPN est. 12 Dec, 34.2 min, Free agent.

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

**Pickups** (full rows in *Pickups for us*): Christian Anderson (19.4) 22.6 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Moussa Diabate (36.5) | PF/C | 9 | 32.3 | +7.7 | 9 | **41.0** | 24.0 | 44.0 (2) | 43.4 (5) | 41.0 (9) | Team Nic Kerr | 57% |
| Naz Reid (31.8) | PF/C | 10 | 35.4 | +3.7 | 10 | **32.8** | 35.5 | 30.5 (2) | 33.0 (6) | 34.3 (11) | Matt Wright's Foxies | 90% |
| Sion James (13.4) | SF | 10 | 24.9 | — | 6 | **12.0** | — | 9.5 (2) | 10.8 (6) | 13.9 (11) | Free agent | 0% |

### MIL

**Out:** Myles Turner (29.0): right knee sprain, ESPN est. 12 Jan, 27.4 min, Free agent.

Last 10 games: 4 game(s) without them, 6 with them.

**Pickups** (full rows in *Pickups for us*): AJ Green (14.6) 25.7 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Kel'el Ware (43.5 ‡ (35.0)) | C | 4 | 29.2 | +6.8 | 4 | **44.2** | 37.3 | 45.0 (2) | 46.6 (7) | 34.3 (15) → 36.6 (14) | **us** | 70% |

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

- ESPN NBA injury feed and box scores (`site.api.espn.com`); ESPN fantasy API, league 423671879 (`kona_player_info`, `mTeam`, `mRoster`, `proTeamSchedules_wl`), read 2026-12-08 19:55 UTC.
