# Injury Watch: 11 Dec 2026

- Generated 2026-12-11 08:19 UTC by `council/injury_watch.py`. This is **a report, not a council verdict**.
- **Injuries:** 87 players in ESPN's injury feed. 75 of them are projected at 10+ FP/g by ESPN, whatever the expected absence, on 27 teams.
- **Method:** each team's last 10 finished games, re-scored from ESPN's box scores. Each teammate's minutes and FP are split into games without the absentees against games with them, or against ESPN's projection when they have been out all season.
  - *Best placed* means 3+ minutes gained, ordered by FP/g in the games without the absentees.
  - A pickup is a free agent or waiver player getting 18+ minutes in those games.
- **Checks:** no NBA game was in progress. All 1114 pool players' current, projected, L7, L15, L30 and 2026 averages re-score with `scripts/league_scoring.py` to ESPN's totals (0 mismatches).
- **L7 / L15 / L30:** FP/g over the last 7, 15 and 30 days, games in brackets, from ESPN's rolling splits, re-scored with `scripts/league_scoring.py`. **A → B** means a game cut short (`council/exits.py`: under 60% of his usual minutes with an ejection, 5+ fouls, or leaving for good before the 4th outside a blowout) is left out of that window; B is the average without it.
- **Games** is games left this week (07 Dec–13 Dec) / next week (14 Dec–20 Dec).
- **ESPN est.** is ESPN's estimated return. The skill adds the reported timeline beside it.

## Shortlist

This is for next week's matchup 9 (Mon 14 to Sun 20 Dec, 7 adds). This week has no adds left. The plan is in [20261211-matchup9.md](20261211-matchup9.md). **Rate** is from `council/form.py`. A figure resting on 2 games or fewer is marked small sample.

1. **Daniel Gafford** (37.6 ‡ (32.9)) (DAL, free agent)
   - Form: season 31.6 (23) · L7 78.0 (2), small sample · L15 41.4 (5) · L30 32.6 (12) · projected 29.3.
   - Role: full-time starting center while Dereck Lively II (21.3) is out. Lively is re-evaluated in two weeks from 7 Dec ([Yahoo, 7 Dec](https://sports.yahoo.com/nba/breaking-news/article/dereck-lively-ii-injury-update-mavericks-to-re-evaluate-center-in-2-weeks-due-to-foot-injury-154109106.html)); *ESPN est.* 22 Dec. Gafford has averaged 27.3 min over his last seven ([CBS, 5 Dec](https://www.cbssports.com/fantasy/basketball/news/mavericks-daniel-gafford-big-double-double-against-spurs/)), and a `role 28` row is added.
   - **In the plan:** Wed 16 to Sat 19.
2. **Isaiah Joe** (37.6 ‡ (30.3)) (DET, free agent)
   - Form: season 29.8 (13) → 32.1 (12) · L7 38.0 (2), small sample · L15 42.5 (6) · L30 35.4 (10) · projected 20.1.
   - Role: starts while Cade Cunningham (49.0) is out at least two more weeks ([NBC Sports, 10 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-10/shams-cade-cunningham-out-at-least-two-more-weeks)), *ESPN est.* 27 Dec. A `role 31` row is added.
   - **In the plan:** Sun 20, then held.
3. **Caleb Wilson** (34.3) (CHI, free agent)
   - Form: season 34.9 (10) → 35.9 (9) · L7 — · L15 — · L30 26.0 (1) → — · projected 34.9.
   - Right hand fracture: "still isn't cleared for contact"; the 18–23 Dec trip is the likeliest re-entry ([Chicago Tribune via Yahoo, 10 Dec](https://sports.yahoo.com/nba/articles/bulls-rookie-caleb-wilson-hits-223300030.html)). *ESPN est.* 21 Dec; the override is now `return 2026-12-18`. A minutes restriction is likely at first.
   - **In the plan:** Fri 18 @SA and Sat 19 @DAL.
4. **Kevin Porter Jr.** (33.6) (ORL, free agent)
   - Form: season 22.3 (3) · L7 30.0 (2), small sample · L15 22.3 (3) · L30 22.3 (3) · projected 33.1.
   - Role: off the bench at 13, 14 and 22 min while Orlando eases him in ([CBS Sports, 10 Dec](https://www.cbssports.com/fantasy/basketball/news/magics-kevin-porter-provides-spark-off-bench/)). His rate leans on last season's 44.1.
   - **In the plan:** Mon 14 only.
5. **Damian Lillard** (32.9) (POR, free agent)
   - Form: season 31.4 (18) · L7 — · L15 49.0 (1), small sample · L30 32.3 (9) · projected 38.6.
   - Right calf: not cleared. Thu 10 was his sixth straight miss, and **no timetable reported** ([Heavy via Yahoo, 10 Dec](https://sports.yahoo.com/nba/articles/portland-trail-blazers-announce-injury-192616039.html)); *ESPN est.* 12 Dec.
   - **In the plan:** Tue 15 and Thu 17, only if Portland clears him.

## Since the last Injury Watch (8 Dec, 19:55 UTC)

- **Our roster** (`espn_sync.py`):
  - Payton Pritchard (28.1) out, Dejounte Murray (30.6) in, by waiver claim (9 Dec).
  - Aaron Wiggins (23.0) out, OG Anunoby (34.0) in (9 Dec).
  - Kawhi Leonard (45.0 †) out, Dominick Barlow (28.1) in (Thu 10).
  - Trey Murphy III (36.3) was traded to Brooklyn ([NBA.com](https://www.nba.com/news/nets-pelicans-michael-porter-jr-trey-murphy-trade)).
- **ESPN estimates moved:**
  - **Cade Cunningham** (49.0), 10 → 27 Dec: to be re-evaluated in two weeks ([NBC Sports, 10 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-10/shams-cade-cunningham-out-at-least-two-more-weeks)).
  - **Kawhi Leonard** (45.0 †), 13 → 22 Dec: he said he doesn't expect to return before 26 Dec ([SI, 9 Dec](https://www.si.com/nba/raptors/onsi/raptors-send-kawhi-leonard-to-g-league-return-still-weeks-away)), and the override is now `return 2026-12-26`.
  - **Jalen Duren** (43.4 †), 10 → 16 Dec: week-to-week, **no timetable reported** ([CBS/RotoWire, 9 Dec](https://www.cbssports.com/fantasy/basketball/news/pistons-jalen-duren-not-ready-to-return-542926/)).
  - **Caleb Wilson** (34.3), 13 → 21 Dec: not cleared for contact; the override moves from 16 to 18 Dec.
  - **Kon Knueppel** (33.5 †), 12 → 18 Dec: individual work only, **no timetable reported** ([Hornets PR, 8 Dec](https://x.com/HornetsPR/status/2130399610267197870)). The unsupported 14 Dec row is removed.
  - **OG Anunoby** (34.0), **Damian Lillard** (32.9) and **Jrue Holiday** (30.5), 10 → 12 Dec: each missed Thu 10.
  - **Jimmy Butler III** (41.6), 2 → 15 Jan.
- **New in the feed:** Keldon Johnson (19.5) (SA, right hamstring strain, out "at least a few weeks" ([SI, 10 Dec](https://si.com/nba/spurs/onsi/keldon-johnson-out-wemby-and-harper-could-miss-spurs-nba-cup-final)), *ESPN est.* 1 Jan); Draymond Green (22.7) and De'Anthony Melton (25.4) (GS, both *ESPN est.* 12 Dec).
- **Back:** Dejounte Murray (30.6) debuted Thu 10. Norman Powell (29.1) returned Thu 10 with 26 min. Jamal Murray (46.7) is active.
- **Overrides:** see the news watch for 11 Dec.
  - Changed: Kawhi Leonard, Anthony Black and Caleb Wilson.
  - Added: Gafford, Isaiah Joe and Coby White.
  - Removed: Dejounte Murray, Norman Powell and Kon Knueppel.

## Notes

Findings recorded in `council/notes.csv` (`python council/notes.py add`). A note is *triggered* when the teammate it names is out (ESPN's injury feed, any status, or a news override).

**About players in this report:**

- **Joan Beringer** (20.3 ‡ (22.5)) (MIN, Free agent), when Rudy Gobert (30.4) is out (Rudy Gobert (30.4) is playing now, so this is not in force): 64 FP in 40 min (Wed 2 Dec, started; Gobert sat with right foot soreness on the second night of a back-to-back) and 30 FP in 34 min (Sat 31 Oct), the two games Gobert missed. In his other 21 games he averaged 20.3 FP in 16.2 min, never above 39 FP or 26 min. Confounds: Anthony Edwards (knee) and Donte DiVincenzo (Achilles) were out in both games, and LaMelo Ball (ankle) was also out on 2 Dec, so part of the 64 is the thin rotation. Two games is a small sample. *(Recorded 05 Dec; ESPN box scores, 31 Oct and 2 Dec (council/gamelog.py); https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-03/joan-beringer-posts-21-12-4-1-2-line-vs-clippers.)*
- **Jusuf Nurkic** (32.7) (UTAH, **us**), Hold: the user won't drop him before 21 Dec, so streaming plans leave his slot alone. He is ramping up from a partial plantar plate tear (right second toe) on a minutes restriction: 5 games since his 27 Nov debut at 18-22 min, 32.6 FP/g, including 60 FP (a triple-double) in 21 min on 29 Nov. The user expects him to be elite once the restriction lifts and doesn't want another team to pick him up. Last season 36.7 FP/g. No date has been reported for lifting the restriction. *(Recorded 07 Dec; user, 7 Dec; ESPN box scores 27 Nov-6 Dec (council/gamelog.py); https://www.nbcsports.com/nba/jusuf-nurkic/10205/news; until 21 Dec.)*

## Pickups for us

Free agents and waiver players getting 18+ minutes and 20+ FP/g since an absence opened their role, best first. Waiver players clear in 24 hours. *Also out* names short-term absences in the same games, which inflate the gain until those players return. **†** marks FP/g without the absentees that rests on 1 or 2 games (small sample).

Our five lowest current FP/g: Coby White (33.9 ‡ (30.0)) 27.8 (L7 32.0), Dejounte Murray (30.6) 30.0 (L7 25.0), Kel'el Ware (42.7 ‡ (34.3)) 30.0 (L7 25.5), Dominick Barlow (28.1) 31.7 (L7 29.0), Jusuf Nurkic (32.7) 32.2 (L7 22.7). A pickup at or above **32.2** beats all five.

| Player | NBA | Opening | Games without | Min without | Δ min | FP/g without | Season FP/g | L7 | L15 | L30 | League | Owned | Games |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Jaxson Hayes** (27.7) | UTAH | Svi Mykhailiuk (16.9) (12 Dec), Jaren Jackson Jr. (33.4) (23 Dec), Josh Green (11.5) (16 Dec) | 3 | 25.7 | +3.2 | **44.7** | 28.4 | 44.7 (3) | 31.8 (6) | 28.3 (12) → 30.4 (10) | Free agent | 12% | 1 / 4 |
| **Dillon Brooks** (27.5) | PHX | Luke Kennard (13.6) (12 Dec), Mark Williams (31.9) (03 Feb) | 1 | 36.0 | +5.9 | **44.0** † | 26.3 | 40.0 (2) | 29.4 (7) | 26.7 (14) | Free agent | 31% | 1 / 4 |
| **Julian Champagnie** (24.7) | SA | Victor Wembanyama (69.6) (11 Dec) | 2 | 32.5 | +3.4 | **43.0** † | 25.0 | 24.5 (2) | 25.7 (7) | 25.8 (14) | Waivers | 44% | 1 / 4 |
| **Isaiah Joe** (37.6 ‡ (30.3)) | DET | Paul Reed (30.6) (13 Dec), Javonte Green (18.2) (13 Dec), Cade Cunningham (49.0) (27 Dec), Jalen Duren (43.4 †) (16 Dec), Taurean Prince (13.9 †) (27 Dec) | 1 | 31.0 | +3.3 | **39.0** † | 29.8 | 38.0 (2) | 42.5 (6) | 35.4 (10) | Free agent | 28% | 1 / 4 |
| **Gui Santos** (22.0) | GS | De'Anthony Melton (25.4) (12 Dec), Draymond Green (22.7) (12 Dec), Moses Moody (24.8) (15 Jan), Jimmy Butler III (41.6) (15 Jan), Kristaps Porzingis (32.3) (02 Jan) | 1 | 24.0 | +4.2 | **38.0** † | 18.7 | 29.0 (2) | 25.8 (6) | 20.8 (12) → 22.9 (11) | Free agent | 1% | 1 / 4 |
| **Tolu Smith** (10.2) | DET | Paul Reed (30.6) (13 Dec), Javonte Green (18.2) (13 Dec), Cade Cunningham (49.0) (27 Dec), Jalen Duren (43.4 †) (16 Dec), Taurean Prince (13.9 †) (27 Dec) | 1 | 24.0 | +16.0 | **36.0** † | 8.2 | 17.5 (2) | 17.2 (4) | 13.0 (6) | Free agent | 0% | 1 / 4 |
| **Daniel Gafford** (37.6 ‡ (32.9)) | DAL | Dereck Lively II (21.3) (22 Dec) | 10 | 26.5 | +4.0 | **36.0** | 31.6 | 78.0 (2) | 41.4 (5) | 32.6 (12) | Free agent | 39% | 0 / 4 |
| **Kelly Oubre Jr.** (28.1) | IND | Quenton Jackson (21.4) (02 Mar), Ben Sheppard (15.7 †) (02 Jan) | 3 | 34.0 | +9.3 | **32.7** | 25.8 | 27.5 (2) | 31.3 (6) | 31.8 (13) | Free agent | 19% | 1 / 3 |
| **Luke Kornet** (16.4) (out, ESPN est. back 13 Dec) | SA | Victor Wembanyama (69.6) (11 Dec) | 2 | 26.0 | +13.6 | **31.5** † | 14.2 | 9.0 (1) | 12.5 (6) | 15.5 (13) | Free agent | 1% | 1 / 4 |
| **Al Horford** (18.8) | GS | De'Anthony Melton (25.4) (12 Dec), Draymond Green (22.7) (12 Dec), Moses Moody (24.8) (15 Jan), Jimmy Butler III (41.6) (15 Jan), Kristaps Porzingis (32.3) (02 Jan) | 1 | 22.0 | +6.9 | **31.0** † | 16.1 | 20.0 (2) → 31.0 (1) | 18.2 (6) → 20.0 (5) | 14.4 (11) → 14.9 (10) | Free agent | 1% | 1 / 4 |
| **Jaylin Sellers** (16.2) | CHI | Caleb Wilson (34.3) (21 Dec) | 2 | 24.0 | — | **31.0** † | 14.2 | 31.0 (1) | 31.0 (1) | 24.3 (3) | Free agent | 0% | 1 / 4 |
| **Buddy Hield** (23.1) | CHI | Caleb Wilson (34.3) (21 Dec) | 10 | 25.3 | +7.1 | **30.7** | 22.9 | 26.7 (3) | 27.7 (6) | 29.2 (13) | Free agent | 9% | 1 / 4 |
| **Mikel Brown Jr.** (23.8) | BKN | Moritz Wagner (17.8) (18 Dec), Nolan Traore (23.2) (27 Jan) | 6 | 29.0 | +3.2 | **30.3** | 21.9 | 33.0 (2) | 27.0 (7) | 23.2 (12) | Free agent | 9% | 1 / 4 |
| **Caleb Martin** (21.4) | DAL | Dereck Lively II (21.3) (22 Dec) | 7 | 23.3 | +6.3 | **29.9** | 21.7 | 11.0 (1) | 15.0 (2) | 30.6 (9) | Free agent | 1% | 0 / 4 |
| **Bryce McGowens** (16.7) | NO | Karlo Matkovic (12.3) (13 Dec), Bennedict Mathurin (13.4) (13 Dec), Julian Reese (15.2) (11 Dec) | 2 | 23.0 | +6.0 | **29.5** † | 15.2 | 14.0 (1) | 26.8 (4) | 22.0 (6) | Free agent | 0% | 1 / 4 |
| **Collin Murray-Boyles** (27.2) | TOR | Kawhi Leonard (45.0 †) (22 Dec), Trayce Jackson-Davis (12.3) (22 Dec) | 4 | 24.2 | +4.0 | **29.5** | 25.8 | 26.0 (2) | 31.4 (5) | 26.8 (11) → 29.3 (10) | Free agent | 13% | 1 / 4 |
| **Alex Caruso** (23.6) | OKC | Jaylin Williams (13.2) (13 Dec), Jalen Williams (31.0) (02 Mar), Cason Wallace (23.4 †) (02 Mar), Chet Holmgren (39.4) (02 Jan) | 6 | 26.7 | +17.7 | **29.3** | 24.7 | 14.5 (2) | 29.3 (6) | 24.7 (11) → 26.7 (10) | Free agent | 17% | 1 / 3 |
| **Brice Sensabaugh** (23.8) | UTAH | Svi Mykhailiuk (16.9) (12 Dec), Jaren Jackson Jr. (33.4) (23 Dec), Josh Green (11.5) (16 Dec) | 3 | 28.7 | +6.7 | **29.0** | 21.2 | 29.0 (3) | 28.5 (6) | 27.1 (15) | Free agent | 8% | 1 / 4 |
| **Isaiah Collier** (19.8) | UTAH | Svi Mykhailiuk (16.9) (12 Dec), Jaren Jackson Jr. (33.4) (23 Dec), Josh Green (11.5) (16 Dec) | 1 | 18.0 | +4.3 | **29.0** † | 15.5 | 29.0 (1) | 29.0 (1) | 18.4 (7) | Free agent | 2% | 1 / 4 |
| **Jordan Goodwin** (22.1) | PHX | Luke Kennard (13.6) (12 Dec), Mark Williams (31.9) (03 Feb) | 1 | 24.0 | +3.2 | **28.0** † | 23.2 | 16.0 (2) | 17.9 (7) | 22.7 (14) | Free agent | 1% | 1 / 4 |
| **Landry Shamet** (21.2) | NY | OG Anunoby (34.0) (12 Dec), Jordan Clarkson (10.6) (12 Dec) | 6 | 34.2 | +5.7 | **27.8** | 21.0 | 25.5 (2) | 23.4 (7) | 24.0 (15) | Free agent | 3% | 1 / 3 |
| **Quentin Grimes** (23.4) | LAL | Luka Doncic (58.8) (14 Dec) | 1 | 39.0 | +9.3 | **27.0** † | 22.7 | 24.5 (2) | 19.0 (6) | 28.7 (11) | Free agent | 33% | 0 / 4 |
| **Tristan da Silva** (24.6) | ORL | Noah Penda (12.1) (14 Dec), Jonathan Isaac (9.4) (14 Dec), Paolo Banchero (41.8 †) (14 Dec) | 10 | 28.7 | +7.3 | **26.8** | 26.1 | 16.0 (2) | 30.4 (5) | 26.2 (11) | Free agent | 13% | 1 / 4 |
| **Corey Kispert** (17.0) | ATL | Luguentz Dort (20.3) (17 Dec), Asa Newell (10.2) (17 Mar), CJ McCollum (30.4) (19 Dec), Mouhamed Gueye (15.3) (19 Dec) | 1 | 24.0 | +7.7 | **23.0** † | 16.9 | 21.0 (2) | 16.3 (6) | 19.8 (10) | Free agent | 1% | 1 / 4 |
| **Precious Achiuwa** (25.8) | SAC | Zach LaVine (30.5) (16 Dec), Ben Simmons (22.0) (01 Oct) | 6 | 21.5 | +8.2 | **22.8** | 23.9 | 23.0 (2) | 22.8 (6) → 27.2 (5) | 18.8 (10) → 24.6 (7) | Free agent | 10% | 1 / 3 |
| **Trevon Brazile** (16.6) | DEN | Spencer Jones (10.5) (17 Dec) | 4 | 20.2 | +10.1 | **22.2** | 16.0 | 20.0 (2) | 16.2 (6) → 22.2 (4) | 13.8 (13) → 15.6 (11) | Free agent | 1% | 1 / 3 |
| **Duncan Robinson** (24.8) | DET | Paul Reed (30.6) (13 Dec), Javonte Green (18.2) (13 Dec), Cade Cunningham (49.0) (27 Dec), Jalen Duren (43.4 †) (16 Dec), Taurean Prince (13.9 †) (27 Dec) | 1 | 30.0 | +4.0 | **22.0** † | 26.9 | 22.5 (2) | 18.2 (4) | 17.5 (6) → 18.4 (5) | Free agent | 31% | 1 / 4 |
| **Aaron Wiggins** (23.0) | ATL | Luguentz Dort (20.3) (17 Dec), Asa Newell (10.2) (17 Mar), CJ McCollum (30.4) (19 Dec), Mouhamed Gueye (15.3) (19 Dec) | 1 | 34.0 | +9.1 | **22.0** † | 25.6 | 28.0 (2) | 24.7 (6) | 22.7 (11) | Free agent | 32% | 1 / 4 |
| **AJ Green** (14.3) | MIL | Gary Trent Jr. (8.9) (12 Dec), Myles Turner (29.0) (12 Jan) | 4 | 18.8 | +9.6 | **21.5** | 11.2 | 14.5 (2) | 12.6 (7) → 15.2 (6) | 9.4 (14) → 11.6 (11) | Free agent | 1% | 1 / 4 |
| **Christian Anderson** (19.4) | CHA | Kon Knueppel (33.5 †) (18 Dec) | 10 | 18.4 | — | **21.2** | 14.0 | 1.0 (2) → — | 16.8 (6) → 24.8 (4) | 20.6 (11) → 25.0 (9) | Free agent | 1% | 1 / 4 |
| **Goga Bitadze** (19.5) | ORL | Noah Penda (12.1) (14 Dec), Jonathan Isaac (9.4) (14 Dec), Paolo Banchero (41.8 †) (14 Dec) | 10 | 21.4 | +8.1 | **21.1** | 17.2 | 26.5 (2) | 25.4 (5) | 21.2 (13) | Free agent | 1% | 1 / 4 |
| **Collin Sexton** (18.3) | LAL | Luka Doncic (58.8) (14 Dec) | 1 | 20.0 | +3.4 | **21.0** † | 16.8 | 15.0 (2) | 14.0 (6) | 16.2 (12) | Free agent | 17% | 0 / 4 |
| **Julian Strawther** (16.0) | DEN | Spencer Jones (10.5) (17 Dec) | 4 | 20.5 | +4.5 | **20.5** | 17.8 | 23.0 (2) | 17.8 (6) | 17.8 (6) | Free agent | 0% | 1 / 3 |
| **Brandon Williams** (20.0) | GS | De'Anthony Melton (25.4) (12 Dec), Draymond Green (22.7) (12 Dec), Moses Moody (24.8) (15 Jan), Jimmy Butler III (41.6) (15 Jan), Kristaps Porzingis (32.3) (02 Jan) | 1 | 18.0 | +3.4 | **20.0** † | 18.4 | 20.0 (2) | 17.8 (6) | 17.8 (6) | Free agent | 1% | 1 / 4 |


### Notes

- **Jaxson Hayes** (27.7): he comes off the bench behind Jusuf Nurkic (32.7) but plays more, 25–26 min ([ESPN box, 10 Dec](https://www.espn.com/nba/boxscore/_/gameId/401937115)). His L7 44.7 (3) comes from 5-of-5 and 8-of-8 shooting nights, not a new role. Jaren Jackson Jr. (33.4) is in partial practice with no date ([Jazz, 8 Dec](https://www.nba.com/jazz/news/utah-jazz-injury-updates-2)); *ESPN est.* 23 Dec.
- **Dillon Brooks** (27.5): the starting SF, with 36 min in both games since the trade and hot shooting ([NBC Sports, 10 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-10/dillon-brooks-has-33-points-in-loss-vs-thunder)). His L7 40.0 (2) is a small sample.
- **Julian Champagnie** (24.7) (waivers): he went back to the bench on 4 Dec ([ESPN box, 4 Dec](https://www.espn.com/nba/boxscore/_/gameId/401909451)) and played 32 min on 8 Dec after Dylan Harper left early. No report ties his role to Wembanyama's knee. Recheck Sun 13 vs LAC.
- **Kelly Oubre Jr.** (28.1): 32–33 min off the bench ([CBS/RotoWire, 10 Dec](https://www.cbssports.com/fantasy/basketball/news/pacers-kelly-oubre-productive-off-bench-thursday/)). Tyrese Haliburton's (48.2) ramp-up could trim it.
- **Isaiah Joe** and **Daniel Gafford**: see the *Shortlist*.

## Injured and available, back soon

Free agents and waiver players ESPN expects back within 14 days, worth 25+ FP/g on their current, projected or last-season average.

- **Our IR slot:** taken by Jalen Duren (43.4 †). A stash costs a bench spot until it frees up.

| Player | NBA | Injury | ESPN est. | Days | Current FP/g | L7 | L15 | L30 | Projected | 2026 | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Kawhi Leonard** (45.0 †) | TOR | Left Knee Inflammation | 22 Dec | 11 | 40.0 | — | — | — | 45.8 | 50.0 | Waivers | 93% | 1 / 4 |
| **Damian Lillard** (32.9) | POR | Right Calf Soreness | 12 Dec | 1 | 31.4 | — | 49.0 (1) | 32.3 (9) | 38.6 | 0.0 | Free agent | 90% | 1 / 3 |
| **Jaren Jackson Jr.** (33.4) | UTAH | Right Knee | 23 Dec | 12 | 27.0 | — | — | — | 38.1 | 35.9 | Free agent | 55% | 1 / 4 |
| **Kon Knueppel** (33.5 †) | CHA | Left Hamstring Strain | 18 Dec | 7 | -2.0 | — | — | — | 35.2 | 34.1 | Free agent | 76% | 1 / 4 |
| **Jrue Holiday** (30.5) | POR | Left Shoulder Soreness | 12 Dec | 1 | 30.4 | 15.0 (1) | 26.8 (5) | 30.5 (13) | 28.1 | 34.9 | Free agent | 51% | 1 / 3 |
| **Caleb Wilson** (34.3) | CHI | Right Hand | 21 Dec | 10 | 34.9 | — | — | 26.0 (1) → — | 34.9 | — | Free agent | 78% | 1 / 4 |
| **Julian Reese** (15.2) | NO | Right Knee | 11 Dec | 0 | 4.3 | — | — | 6.0 (3) | — | 33.8 | Free agent | 0% | 1 / 4 |
| **CJ McCollum** (30.4) | ATL | Left Calf Strain | 19 Dec | 8 | 28.9 | — | — | 44.5 (2) | 32.4 | 32.7 | Free agent | 58% | 1 / 4 |
| **Zach LaVine** (30.5) | SAC | Right Knee Soreness | 16 Dec | 5 | 32.6 | — | — | 34.8 (6) | 32.0 | 28.3 | Free agent | 69% | 1 / 3 |
| **Tobias Harris** (28.0) | SA | Left Calf Strain | 13 Dec | 2 | — | — | — | — | 30.1 | 28.0 | Free agent | 39% | 1 / 4 |
| **Jerami Grant** (23.5) | MEM | Left Calf Strain | 12 Dec | 1 | 20.3 | — | — | 19.4 (5) → 23.8 (4) | 27.0 | 28.8 | Free agent | 6% | 1 / 4 |
| **Draymond Green** (22.7) | GS | Neck | 12 Dec | 1 | 22.5 | 24.0 (1) | 19.6 (5) | 21.1 (10) | 28.5 | 26.5 | Free agent | 21% | 1 / 4 |
| **Bennedict Mathurin** (13.4) | NO | Left Foot | 13 Dec | 2 | 8.0 | — | -1.0 (1) → — | -2.0 (2) → -3.0 (1) | 25.1 | 27.6 | Free agent | 5% | 1 / 4 |
| **Dereck Lively II** (21.3) | DAL | Right Foot Surgery | 22 Dec | 11 | — | — | — | — | 27.4 | 21.3 | Free agent | 4% | 0 / 4 |
| **De'Anthony Melton** (25.4) | GS | Back Spasms | 12 Dec | 1 | 25.1 | 25.0 (1) | 34.4 (5) | 25.6 (11) | 24.0 | 24.7 | Free agent | 8% | 1 / 4 |


### Notes

- **Kawhi Leonard** (45.0 †) went on waivers after we dropped him on 11 Dec. He said he doesn't expect to play before 26 Dec @ORL ([SI, 9 Dec](https://www.si.com/nba/raptors/onsi/raptors-send-kawhi-leonard-to-g-league-return-still-weeks-away)), and Charania said "2-3 weeks" ([NBC Sports, 9 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-09/shams-kawhi-knee-ramping-up-for-return)). Re-adding him would cost an add next week and a bench spot that scores nothing until about 26 Dec, because our IR slot holds Duren. Small sample.
- **Jaren Jackson Jr.** (33.4): in parts of practice, with no date ([Jazz, 8 Dec](https://www.nba.com/jazz/news/utah-jazz-injury-updates-2); [KUTV, 8 Dec](https://kutv.com/sports/utah-jazz/jaren-jackson-jr-lauri-markkanen-inch-closer-to-return-for-utah-jazz)). *ESPN est.* 23 Dec stands.
- **Jrue Holiday** (30.5): questionable for Sat 12. Being ruled out early for Thursday is a worrying sign ([RotoWire, 9 Dec](https://www.rotowire.com/basketball/headlines/jrue-holiday-injury-ruled-out-for-thursday-542928)). No timetable reported; *ESPN est.* 12 Dec. His L7 15.0 is one game (small sample), 27 min off the bench on 3 Dec before the shoulder flared.
- **Tobias Harris** (28.0): in full practice since 3–4 Dec but "not yet" ready for games ([NBC Sports, 7 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-07/tobias-harris-calf-remains-out-tuesday-vs-mem)). A debut is expected "soon" ([SI, 10 Dec](https://si.com/nba/spurs/onsi/keldon-johnson-out-wemby-and-harper-could-miss-spurs-nba-cup-final)); *ESPN est.* 13 Dec.
- **Zach LaVine** (30.5): re-evaluated about 16 Dec; the override (`return 2026-12-17`) makes Fri 18 @NO his first game. *ESPN est.* 16 Dec.
- **CJ McCollum** (30.4): re-evaluated about 15 Dec. Atlanta is idle on 16 Dec, so his first game is Thu 17 @DEN; override 16 Dec, *ESPN est.* 19 Dec.
- **Caleb Wilson**, **Damian Lillard** and **Kon Knueppel**: see the *Shortlist* and *Since the last Injury Watch*.

## Injured and on no roster, by rate

Every injured free agent and waiver player rated 15+, highest rate first: players to watch and stash. **Back** marks an ESPN est. within 14 days. Our five-lowest floor is 32.2. 30 more rated under 15 are in the team sections or *Other injuries*.

| Player | NBA | Status | Injury | ESPN est. | Days | Back | Season FP/g | L7 | L15 | L30 | Projected | 2026 | League | Owned | Games |
|---|---|---|---|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Kawhi Leonard** (45.0 †) | TOR | Out | Left Knee Inflammation | 22 Dec | 11 | **back** | 40.0 | — | — | — | 45.8 | 50.0 | Waivers | 93% | 1 / 4 |
| **Jimmy Butler III** (41.6) | GS | Out | Right Knee Surgery | 15 Jan | 35 | — | — | — | — | — | 38.8 | 41.6 | Free agent | 28% | 1 / 4 |
| **Chet Holmgren** (39.4) | OKC | Out | Right Knee | 02 Jan | 22 | — | 40.0 | — | — | — | 37.9 | 41.0 | Free agent | 74% | 1 / 3 |
| **Caleb Wilson** (34.3) | CHI | Out | Right Hand | 21 Dec | 10 | **back** | 34.9 | — | — | 26.0 (1) → — | 34.9 | — | Free agent | 78% | 1 / 4 |
| **Kon Knueppel** (33.5 †) | CHA | Out | Left Hamstring Strain | 18 Dec | 7 | **back** | -2.0 | — | — | — | 35.2 | 34.1 | Free agent | 76% | 1 / 4 |
| **Jaren Jackson Jr.** (33.4) | UTAH | Out | Right Knee | 23 Dec | 12 | **back** | 27.0 | — | — | — | 38.1 | 35.9 | Free agent | 55% | 1 / 4 |
| **Damian Lillard** (32.9) | POR | Out | Right Calf Soreness | 12 Dec | 1 | **back** | 31.4 | — | 49.0 (1) | 32.3 (9) | 38.6 | 0.0 | Free agent | 90% | 1 / 3 |
| **Kristaps Porzingis** (32.3) | GS | Out | Illness | 02 Jan | 22 | — | — | — | — | — | 36.9 | 32.3 | Free agent | 30% | 1 / 4 |
| **Mark Williams** (31.9) | PHX | Out | Left Shoulder Surgery | 03 Feb | 54 | — | — | — | — | — | 31.0 | 31.9 | Free agent | 5% | 1 / 4 |
| **Shaedon Sharpe** (31.2) | POR | Out | Right Knee Surgery | 02 Mar | 81 | — | — | — | — | — | 24.8 | 31.2 | Free agent | 6% | 1 / 3 |
| **Jalen Williams** (31.0) | OKC | Out | Left Leg Fracture | 02 Mar | 81 | — | 26.3 | — | — | — | 41.0 | 35.2 | Free agent | 35% | 1 / 3 |
| **Zach LaVine** (30.5) | SAC | Out | Right Knee Soreness | 16 Dec | 5 | **back** | 32.6 | — | — | 34.8 (6) | 32.0 | 28.3 | Free agent | 69% | 1 / 3 |
| **Jrue Holiday** (30.5) | POR | Day-To-Day | Left Shoulder Soreness | 12 Dec | 1 | **back** | 30.4 | 15.0 (1) | 26.8 (5) | 30.5 (13) | 28.1 | 34.9 | Free agent | 51% | 1 / 3 |
| **CJ McCollum** (30.4) | ATL | Out | Left Calf Strain | 19 Dec | 8 | **back** | 28.9 | — | — | 44.5 (2) | 32.4 | 32.7 | Free agent | 58% | 1 / 4 |
| **Donte DiVincenzo** (29.4) | MIN | Out | Right Achilles Surgery | 03 Jan | 23 | — | — | — | — | — | 23.0 | 29.4 | Free agent | 3% | 1 / 3 |
| **Myles Turner** (29.0) | MIL | Out | Right Knee Sprain | 12 Jan | 32 | — | 28.2 | — | 24.7 (3) → 26.5 (2) | 29.7 (9) → 30.8 (8) | 28.4 | 28.6 | Free agent | 35% | 1 / 4 |
| **Tobias Harris** (28.0) | SA | Out | Left Calf Strain | 13 Dec | 2 | **back** | — | — | — | — | 30.1 | 28.0 | Free agent | 39% | 1 / 4 |
| **Justin Champagnie** (27.3) | WSH | Out | Right Foot | 25 Feb | 76 | — | 25.0 | — | — | — | — | 24.0 | Free agent | 1% | 1 / 4 |
| **De'Anthony Melton** (25.4) | GS | Day-To-Day | Back Spasms | 12 Dec | 1 | **back** | 25.1 | 25.0 (1) | 34.4 (5) | 25.6 (11) | 24.0 | 24.7 | Free agent | 8% | 1 / 4 |
| **Moses Moody** (24.8) | GS | Out | Left Knee Surgery | 15 Jan | 35 | — | — | — | — | — | 22.4 | 24.8 | Free agent | 0% | 1 / 4 |
| **Meleek Thomas** (23.6) | CLE | Day-To-Day | Illness | 12 Dec | 1 | **back** | 24.6 | 13.0 (1) | 21.5 (4) | 24.5 (11) | — | — | Free agent | 6% | 1 / 4 |
| **Jerami Grant** (23.5) | MEM | Out | Left Calf Strain | 12 Dec | 1 | **back** | 20.3 | — | — | 19.4 (5) → 23.8 (4) | 27.0 | 28.8 | Free agent | 6% | 1 / 4 |
| **Cason Wallace** (23.4 †) | OKC | Out | Left Shoulder Surgery | 02 Mar | 81 | — | 18.7 | — | — | — | 24.0 | 25.2 | Free agent | 6% | 1 / 3 |
| **Nolan Traore** (23.2) | BKN | Out | Right Hamstring Strain | 27 Jan | 47 | — | 24.9 | — | — | 20.5 (4) | 21.6 | 17.5 | Free agent | 3% | 1 / 4 |
| **Draymond Green** (22.7) | GS | Day-To-Day | Neck | 12 Dec | 1 | **back** | 22.5 | 24.0 (1) | 19.6 (5) | 21.1 (10) | 28.5 | 26.5 | Free agent | 21% | 1 / 4 |
| **Ben Simmons** (22.0) | SAC | Out | Right Achilles Surgery | 01 Oct | 294 | — | — | — | — | — | 22.0 | — | Free agent | 1% | 1 / 3 |
| **Quenton Jackson** (21.4) | IND | Out | Foot Fracture | 02 Mar | 81 | — | 22.9 | — | 25.3 (3) | 21.4 (10) | — | 18.3 | Free agent | 1% | 1 / 3 |
| **Dereck Lively II** (21.3) | DAL | Out | Right Foot Surgery | 22 Dec | 11 | **back** | — | — | — | — | 27.4 | 21.3 | Free agent | 4% | 0 / 4 |
| **Jordan Miller** (20.4) | LAC | Out | Left Shoulder Surgery | 02 Mar | 81 | — | — | — | — | — | — | 20.4 | Free agent | 0% | 1 / 3 |
| **Joan Beringer** (20.3 ‡ (22.5)) | MIN | Day-To-Day | Left Knee Soreness | 12 Dec | 1 | **back** | 22.8 | 27.0 (1) | 30.7 (6) | 25.7 (13) | — | 11.3 | Free agent | 3% | 1 / 3 |
| **Luguentz Dort** (20.3) | ATL | Out | Left Shoulder Sprain | 17 Dec | 6 | **back** | 19.8 | 5.0 (1) → — | 19.0 (5) → 22.5 (4) | 19.9 (10) → 21.6 (9) | 21.2 | 18.7 | Free agent | 3% | 1 / 4 |
| **Keldon Johnson** (19.5) | SA | Out | Right Hamstring Strain | 01 Jan | 21 | — | 19.6 | 16.5 (2) | 14.3 (7) | 20.4 (14) | 24.0 | 25.3 | Free agent | 8% | 1 / 4 |
| **Jamir Watkins** (19.4) | WSH | Out | Left Knee Surgery | 02 Apr | 112 | — | — | — | — | — | — | 19.4 | Free agent | 0% | 1 / 4 |
| **Dean Wade** (18.6) | PHI | Out | Hamstring | 12 Dec | 1 | **back** | 19.5 | — | 15.0 (1) | 22.2 (6) | 16.3 | 18.4 | Free agent | 1% | 1 / 2 |
| **GG Jackson** (18.5) | MEM | Out | Left Foot Surgery | 18 Jan | 38 | — | 12.4 | — | — | 17.7 (3) → 24.0 (2) | 23.3 | 23.4 | Free agent | 1% | 1 / 4 |
| **Javonte Green** (18.2) | DET | Day-To-Day | Left Groin Strain | 13 Dec | 2 | **back** | 15.9 | 0.0 (1) → — | 15.0 (5) → 24.3 (3) | 16.9 (12) → 20.1 (10) | — | 17.4 | Free agent | 0% | 1 / 4 |
| **Moritz Wagner** (17.8) | BKN | Out | Left Knee Soreness | 18 Dec | 7 | **back** | 18.8 | — | 1.0 (1) → — | 18.3 (7) → 21.2 (6) | 14.2 | 12.6 | Free agent | 1% | 1 / 4 |
| **Tristan Vukcevic** (17.3) | WSH | Out | Left Hip Pinched Nerve | 14 Dec | 3 | **back** | — | — | — | — | 16.9 | 17.3 | Free agent | 0% | 1 / 4 |
| **Svi Mykhailiuk** (16.9) | UTAH | Out | Left Calf Strain | 12 Dec | 1 | **back** | 13.8 | — | 22.0 (1) | 20.2 (10) | — | 18.5 | Free agent | 0% | 1 / 4 |
| **Luke Kornet** (16.4) | SA | Out | Personal | 13 Dec | 2 | **back** | 14.2 | 9.0 (1) | 12.5 (6) | 15.5 (13) | 17.0 | 24.9 | Free agent | 1% | 1 / 4 |
| **Ben Sheppard** (15.7 †) | IND | Out | Left Knee | 02 Jan | 22 | — | 5.0 | — | — | — | 13.1 | 16.1 | Free agent | 0% | 1 / 3 |
| **Mouhamed Gueye** (15.3) | ATL | Out | Left Foot Fracture | 19 Dec | 8 | **back** | — | — | — | — | 14.2 | 15.3 | Free agent | 0% | 1 / 4 |
| **Julian Reese** (15.2) | NO | Day-To-Day | Right Knee | 11 Dec | 0 | **back** | 4.3 | — | — | 6.0 (3) | — | 33.8 | Free agent | 0% | 1 / 4 |

## Yet to play this season

Injured players with no game yet this season, worth 25+ FP/g on ESPN's projection or last season, by expected return. None has played this season, so none has an L7, L15 or L30. Their value is last season and the projection. Our five-lowest floor is 32.2.

| Player | NBA | Injury | ESPN est. | Days | Projected FP/g (min) | 2026 FP/g (GP) | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---|---:|---|
| **Tobias Harris** (28.0) | SA | Left Calf Strain | 13 Dec | 2 | 30.1 (30.5) | 28.0 (63) | Free agent | 39% | 1 / 4 |
| **Dereck Lively II** (21.3) | DAL | Right Foot Surgery | 22 Dec | 11 | 27.4 (23.6) | 21.3 (7) | Free agent | 4% | 0 / 4 |
| **Bradley Beal** (10.5) | LAC | Right Knee Inflammation | 31 Dec | 20 | 25.6 (25.3) | 10.5 (6) | Free agent | 1% | 1 / 3 |
| **Kristaps Porzingis** (32.3) | GS | Illness | 02 Jan | 22 | 36.9 (27.7) | 32.3 (32) | Free agent | 30% | 1 / 4 |
| **Donte DiVincenzo** (29.4) | MIN | Right Achilles Surgery | 03 Jan | 23 | 23.0 (24.1) | 29.4 (82) | Free agent | 3% | 1 / 3 |
| **Jimmy Butler III** (41.6) | GS | Right Knee Surgery | 15 Jan | 35 | 38.8 (32.4) | 41.6 (38) | Free agent | 28% | 1 / 4 |
| **Mark Williams** (31.9) | PHX | Left Shoulder Surgery | 03 Feb | 54 | 31.0 (24.9) | 31.9 (60) | Free agent | 5% | 1 / 4 |
| **Shaedon Sharpe** (31.2) | POR | Right Knee Surgery | 02 Mar | 81 | 24.8 (25.4) | 31.2 (50) | Free agent | 6% | 1 / 3 |

## Our injured players

- **Cade Cunningham** (49.0) (DET): Out, Right Knee; ESPN est. back 27 Dec.
- **Jalen Duren** (43.4 †) (DET): Out, Left Ankle Sprain; ESPN est. back 16 Dec.
- **OG Anunoby** (34.0) (NY): Day-To-Day, Hamstring; ESPN est. back 12 Dec.


### Notes

- **Cade Cunningham** (49.0) (right knee tendinopathy): out at least two more weeks, re-evaluated about 24 Dec; Detroit's first games after that are Sat 26 @CHI and Sun 27 vs POR ([NBC Sports, 10 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-10/shams-cade-cunningham-out-at-least-two-more-weeks)). *ESPN est.* 27 Dec. He scores nothing next week. When Duren is activated, move Cade into the IR slot.
- **Jalen Duren** (43.4 †) (IR, left ankle): week-to-week since 30 Nov, and ruled out of Thu 10 a day early ([CBS/RotoWire, 9 Dec](https://www.cbssports.com/fantasy/basketball/news/pistons-jalen-duren-not-ready-to-return-542926/)). No timetable reported; *ESPN est.* 16 Dec. Small sample.
- **OG Anunoby** (34.0) (right hamstring): missed Thu 10 @CHA despite full practices Tue and Wed ([CBS/RotoWire, 10 Dec](https://www.cbssports.com/fantasy/basketball/news/knicks-og-anunoby-downgraded-to-out-542977/)). Sat 12 @MIA is undecided; no timetable reported, *ESPN est.* 12 Dec.

## Who takes the minutes, team by team

Each team's **Out** line gives each absentee's injury, ESPN est., minutes a game and league. **†** marks FP/g without the absentees that rests on 1 or 2 games (small sample).

### SA

**Out:** Victor Wembanyama (69.6): left knee, ESPN est. 11 Dec, 32.5 min, Cream Abdul-Yammar; Tobias Harris (28.0): left calf strain, ESPN est. 13 Dec, 30.5 min, Free agent; Dylan Harper (34.1): right ankle, ESPN est. 11 Dec, 30.0 min, Melbourne poopoo; Keldon Johnson (19.5): right hamstring strain, ESPN est. 01 Jan, 25.1 min, Free agent; Luke Kornet (16.4): personal, ESPN est. 13 Dec, 21.0 min, Free agent.

Last 10 games: 2 game(s) without them, 8 with them. Split on Victor Wembanyama (69.6) alone: the others still played in those games.

**Pickups** (full rows in *Pickups for us*): Julian Champagnie (24.7) 43.0 † FP/g without, Luke Kornet (16.4) 31.5 † FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Stephon Castle (40.4) | PG/SG | 2 | 36.5 | +3.8 | 2 | **62.0** † | 44.3 | 38.0 (2) | 46.5 (6) | 45.2 (13) | Melbourne poopoo | 98% |
| Devin Vassell (30.7) | SG/SF | 2 | 35.0 | +3.4 | 2 | **53.0** † | 30.0 | 33.5 (2) | 35.6 (7) | 31.3 (13) | Team Nic Kerr | 53% |
| De'Aaron Fox (29.9) | PG/SG | 1 | 34.0 | +3.6 | 1 | **26.0** † | 26.0 | 47.0 (2) | 28.5 (6) | 25.2 (11) | Matt Wright's Foxies | 91% |

### GS

**Out:** Jimmy Butler III (41.6): right knee surgery, ESPN est. 15 Jan, 32.4 min, Free agent; Draymond Green (22.7): neck, ESPN est. 12 Dec, 27.9 min, Free agent; Kristaps Porzingis (32.3): illness, ESPN est. 02 Jan, 27.7 min, Free agent; Moses Moody (24.8): left knee surgery, ESPN est. 15 Jan, 25.7 min, Free agent; De'Anthony Melton (25.4): back spasms, ESPN est. 12 Dec, 23.1 min, Free agent.

Last 10 games: 1 game(s) without them, 9 with them.

**Pickups** (full rows in *Pickups for us*): Gui Santos (22.0) 38.0 † FP/g without, Al Horford (18.8) 31.0 † FP/g without, Brandon Williams (20.0) 20.0 † FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Georges Niang (11.1) | PF | 1 | 24.0 | +8.1 | 0 | **15.0** † | 7.4 | 9.5 (2) | 11.2 (6) | 8.7 (12) | Free agent | 0% |

### DET

**Out:** Cade Cunningham (49.0): right knee, ESPN est. 27 Dec, 34.9 min, **us**; Jalen Duren (43.4 †): left ankle sprain, ESPN est. 16 Dec, 31.0 min, **us**; Paul Reed (30.6): right ankle sprain, ESPN est. 13 Dec, 25.2 min, Lauri Birds; Taurean Prince (13.9 †): right knee surgery, ESPN est. 27 Dec, 23.6 min, Free agent; Javonte Green (18.2): left groin strain, ESPN est. 13 Dec, 18.5 min, Free agent.

Last 10 games: 1 game(s) without them, 9 with them.

**Pickups** (full rows in *Pickups for us*): Isaiah Joe (37.6 ‡ (30.3)) 39.0 † FP/g without, Tolu Smith (10.2) 36.0 † FP/g without, Duncan Robinson (24.8) 22.0 † FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Ebuka Okorie (3.4) | PG/SG | 1 | 20.0 | — | 0 | **4.0** † | — | 4.0 (1) | 4.0 (1) | 4.0 (1) | Free agent | 0% |

### MIN

**Out:** Anthony Edwards (48.6): right knee surgery, ESPN est. 21 Dec, 35.8 min, Melbourne poopoo; LaMelo Ball (35.2): left ankle sprain, ESPN est. 12 Dec, 32.9 min, Cream Abdul-Yammar; Donte DiVincenzo (29.4): right achilles surgery, ESPN est. 03 Jan, 30.5 min, Free agent; Joan Beringer (20.3 ‡ (22.5)): left knee soreness, ESPN est. 12 Dec, 18.0 min, Free agent.

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Jaden McDaniels (38.6) | SF/PF | 1 | 39.0 | +5.1 | 1 | **42.0** † | 44.2 | 42.0 (1) | 39.5 (6) | 44.0 (13) | Melbourne poopoo | 94% |
| Rudy Gobert (30.4) | C | 1 | 36.0 | +5.0 | 1 | **32.0** † | 31.0 | 26.0 (2) | 30.8 (6) | 28.5 (13) | Team Nic Kerr | 69% |
| Bones Hyland (25.1) | PG | 1 | 25.0 | +3.8 | 0 | **25.0** † | 29.2 | 31.5 (2) | 33.0 (7) | 28.2 (14) | Team Nic Kerr | 22% |
| Zyon Pullin (9.1) | PG/SG | 1 | 17.0 | +6.3 | 0 | **24.0** † | 8.2 | 13.5 (2) | 10.8 (6) | 9.2 (8) | Free agent | 0% |
| Johni Broome (3.9 †) | PF | 1 | 12.0 | +10.0 | 0 | **8.0** † | 2.0 | 8.0 (1) | 8.0 (1) | 5.0 (2) | Free agent | 0% |

### POR

**Out:** Damian Lillard (32.9): right calf soreness, ESPN est. 12 Dec, 31.4 min, Free agent; Shaedon Sharpe (31.2): right knee surgery, ESPN est. 02 Mar, 29.4 min, Free agent; Jrue Holiday (30.5): left shoulder soreness, ESPN est. 12 Dec, 29.4 min, Free agent; Vit Krejci (12.6): left ankle, ESPN est. 12 Jan, 25.7 min, Free agent.

Last 10 games: 2 game(s) without them, 8 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Deni Avdija (44.4) | SF/PF | 2 | 36.0 | +4.3 | 2 | **36.0** † | 46.0 | 42.3 (3) | 43.0 (7) → 48.3 (6) | 46.4 (13) → 49.3 (12) | Snow Time Lakers | 99% |
| Ja Morant (29.6) | PG | 2 | 32.5 | +4.8 | 2 | **23.5** † | 26.7 | 21.3 (3) | 25.4 (5) | 25.4 (5) | Dr White Slong | 87% |

### MEM

**Out:** Cameron Boozer (38.3): right ankle sprain, ESPN est. 21 Dec, 31.7 min, Lauri Birds; Jerami Grant (23.5): left calf strain, ESPN est. 12 Dec, 29.8 min, Free agent; Ty Jerome (33.2): right hamstring strain, ESPN est. 03 Jan, 29.4 min, Melbourne poopoo; GG Jackson (18.5): left foot surgery, ESPN est. 18 Jan, 23.0 min, Free agent.

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Cam Spencer (31.4) | PG/SG | 1 | 37.0 | +10.0 | 1 | **38.0** † | 33.3 | 41.5 (2) | 33.0 (7) | 34.7 (15) | Lauri Birds | 56% |
| Cedric Coward (33.3) | SG/SF | 1 | 34.0 | +5.2 | 1 | **37.0** † | 34.4 | 27.5 (2) | 33.4 (7) | 38.5 (15) | Snow Time Lakers | 81% |
| Taylor Hendricks (18.2) | PF | 1 | 28.0 | +5.6 | 0 | **19.0** † | 16.4 | 19.5 (2) | 18.0 (7) | 20.5 (15) | Free agent | 2% |

### OKC

**Out:** Jalen Williams (31.0): left leg fracture, ESPN est. 02 Mar, 32.8 min, Free agent; Chet Holmgren (39.4): right knee, ESPN est. 02 Jan, 30.0 min, Free agent; Cason Wallace (23.4 †): left shoulder surgery, ESPN est. 02 Mar, 26.6 min, Free agent; Jaylin Williams (13.2): back spasms, ESPN est. 13 Dec, 19.7 min, Free agent.

Last 10 games: 8 game(s) without them, 2 with them.

**Pickups** (full rows in *Pickups for us*): Alex Caruso (23.6) 29.3 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Josh Dix (9.0) | SG | 3 | 17.7 | — | 0 | **14.3** | — | — | 5.0 (1) | 12.5 (4) | Free agent | 0% |
| Micah Peavy (10.4) | SF | 8 | 18.4 | +9.4 | 5 | **11.9** | 5.0 | 5.0 (2) | 8.8 (6) | 9.8 (12) → 10.3 (11) | Free agent | 0% |

### ATL

**Out:** CJ McCollum (30.4): left calf strain, ESPN est. 19 Dec, 30.2 min, Free agent; Luguentz Dort (20.3): left shoulder sprain, ESPN est. 17 Dec, 28.1 min, Free agent; Mouhamed Gueye (15.3): left foot fracture, ESPN est. 19 Dec, 15.4 min, Free agent; Asa Newell (10.2): left toe, ESPN est. 17 Mar, 14.1 min, Free agent.

Last 10 games: 1 game(s) without them, 9 with them.

**Pickups** (full rows in *Pickups for us*): Corey Kispert (17.0) 23.0 † FP/g without, Aaron Wiggins (23.0) 22.0 † FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Onyeka Okongwu (34.6) | C | 1 | 37.0 | +5.0 | 1 | **52.0** † | 30.0 | 36.0 (2) | 31.8 (6) | 33.0 (11) | Cream Abdul-Yammar | 86% |
| Nickeil Alexander-Walker (31.4) | PG/SG | 1 | 36.0 | +5.1 | 1 | **28.0** † | 29.2 | 32.0 (2) | 26.3 (6) | 29.5 (11) | Dr White Slong | 94% |
| Jalen Johnson (44.1) | PF | 1 | 37.0 | +3.1 | 1 | **19.0** † | 45.9 | 30.0 (2) | 43.5 (6) | 44.7 (11) | Snow Time Lakers | 100% |

### NO

**Out:** Julian Reese (15.2): right knee, ESPN est. 11 Dec, 30.9 min, Free agent; Bennedict Mathurin (13.4): left foot, ESPN est. 13 Dec, 30.0 min, Free agent; Karlo Matkovic (12.3): left achilles soreness, ESPN est. 13 Dec, 16.0 min, Free agent.

Last 10 games: 4 game(s) without them, 6 with them.

**Pickups** (full rows in *Pickups for us*): Bryce McGowens (16.7) 29.5 † FP/g without.

### UTAH

**Out:** Jaren Jackson Jr. (33.4): right knee, ESPN est. 23 Dec, 31.4 min, Free agent; Svi Mykhailiuk (16.9): left calf strain, ESPN est. 12 Dec, 23.1 min, Free agent; Josh Green (11.5): right ankle sprain, ESPN est. 16 Dec, 19.9 min, Free agent.

Last 10 games: 3 game(s) without them, 7 with them.

**Pickups** (full rows in *Pickups for us*): Jaxson Hayes (27.7) 44.7 FP/g without, Brice Sensabaugh (23.8) 29.0 FP/g without, Isaiah Collier (19.8) 29.0 † FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Ace Bailey (31.0) | SF/PF | 3 | 35.3 | +5.5 | 3 | **41.0** | 30.6 | 41.0 (3) | 36.8 (6) | 33.2 (15) | Dr White Slong | 71% |
| Darryn Peterson (32.4) | PG/SG | 3 | 33.7 | +3.4 | 3 | **41.0** | 30.0 | 41.0 (3) | 37.5 (6) | 33.9 (15) | Matt Wright's Foxies | 81% |

### CLE

**Out:** Meleek Thomas (23.6): illness, ESPN est. 12 Dec, 22.8 min, Free agent; Craig Porter Jr. (11.6): illness, ESPN est. 12 Dec, 17.9 min, Free agent; Nae'Qwan Tomlin (-0.8 †): back, ESPN est. 15 Dec, 15.7 min, Free agent; Norchad Omier (13.3): foot surgery, ESPN est. 13 Jan, 12.8 min, Free agent.

Last 10 games: 2 game(s) without them, 8 with them. Split on Meleek Thomas (23.6) alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Norchad Omier (13.3) (out, ESPN est. back 13 Jan) | PF | 1 | 17.0 | +6.2 | 0 | **21.0** † | 16.8 | 21.0 (1) | 21.0 (1) | 20.5 (6) | Free agent | 0% |

### PHI

**Out:** Jaylen Brown (41.6): left hamstring, ESPN est. 12 Dec, 34.4 min, Snow Time Lakers; Dean Wade (18.6): hamstring, ESPN est. 12 Dec, 26.7 min, Free agent.

Last 10 games: 8 game(s) without them, 2 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Dominick Barlow (28.1) | PF/C | 5 | 21.4 | +5.4 | 4 | **35.0** | 23.5 | 29.0 (2) | 35.2 (5) | 31.7 (7) | **us** | 6% |
| Adem Bona (16.9) | C | 6 | 17.3 | +8.3 | 2 | **20.7** | 14.5 | 17.5 (2) | 19.6 (7) | 19.1 (8) | Free agent | 0% |
| Anfernee Simons (16.5) | PG/SG | 8 | 24.8 | +8.2 | 1 | **15.6** | 7.5 | 7.5 (2) | 12.4 (7) | 16.3 (14) | Free agent | 11% |
| Kentavious Caldwell-Pope (14.7) | SG/SF | 8 | 27.1 | +4.6 | 4 | **15.4** | 13.5 | -1.5 (2) | 12.7 (7) | 15.4 (14) | Free agent | 2% |
| Justin Edwards (8.0) | SF | 5 | 13.4 | +10.4 | 0 | **8.0** | 9.0 | 3.0 (1) | 9.5 (4) | 5.8 (8) | Free agent | 0% |

### LAC

**Out:** Bradley Beal (10.5): right knee inflammation, ESPN est. 31 Dec, 25.3 min, Free agent; Jordan Miller (20.4): left shoulder surgery, ESPN est. 02 Mar, 22.0 min, Free agent; Yanic Konan Niederhauser (9.9): right toe soreness, ESPN est. 13 Dec, 12.6 min, Free agent.

Last 10 games: 5 game(s) without them, 5 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Brandon Ingram (34.5) | SF/PF | 4 | 34.0 | +5.7 | 4 | **40.2** | 23.7 | 40.5 (2) | 34.8 (6) | 33.1 (7) | Melbourne poopoo | 75% |
| Isaiah Jackson (23.2) | PF/C | 5 | 16.2 | +6.6 | 0 | **26.0** | 17.4 | 23.5 (2) | 23.1 (7) | 22.0 (14) → 23.8 (13) | Free agent | 4% |
| Baba Miller (10.1) | PF | 3 | 14.7 | +12.2 | 0 | **14.0** | 4.0 | 20.0 (1) | 14.5 (4) | 8.4 (10) | Free agent | 0% |
| Kobe Sanders (12.7) | SG | 4 | 14.2 | +3.7 | 1 | **9.8** | 5.6 | 6.0 (2) | 5.8 (6) → 7.4 (5) | 10.1 (13) → 11.1 (12) | Free agent | 0% |

### ORL

**Out:** Paolo Banchero (41.8 †): right ankle sprain, ESPN est. 14 Dec, 35.2 min, Dr White Slong; Noah Penda (12.1): right hamstring strain, ESPN est. 14 Dec, 12.9 min, Free agent; Jonathan Isaac (9.4): left knee, ESPN est. 14 Dec, 11.3 min, Free agent.

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

**Pickups** (full rows in *Pickups for us*): Tristan da Silva (24.6) 26.8 FP/g without, Goga Bitadze (19.5) 21.1 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Wendell Carter Jr. (31.6) | C | 10 | 31.7 | +6.3 | 10 | **32.1** | 23.0 | 36.0 (2) | 35.6 (5) | 31.5 (13) | Team Nic Kerr | 55% |

### WSH

**Out:** Jamir Watkins (19.4): left knee surgery, ESPN est. 02 Apr, 20.6 min, Free agent; Justin Champagnie (27.3): right foot, ESPN est. 25 Feb, 20.0 min, Free agent; Tristan Vukcevic (17.3): left hip pinched nerve, ESPN est. 14 Dec, 13.8 min, Free agent.

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Anthony Davis (53.6) | PF/C | 9 | 35.7 | +3.5 | 9 | **57.8** | 49.6 | 66.0 (3) | 64.0 (4) | 55.8 (12) | Melbourne poopoo | 100% |
| AJ Dybantsa (33.8) | SF | 10 | 35.5 | +3.3 | 10 | **40.0** | 32.9 | 42.3 (3) | 37.2 (5) | 35.1 (13) | Dr White Slong | 88% |
| Kyshawn George (36.8) | SG/SF | 10 | 35.4 | +6.0 | 10 | **39.8** | 30.2 | 49.3 (3) | 42.2 (5) | 38.0 (13) | Snow Time Lakers | 84% |
| Will Riley (10.3) | SF | 10 | 12.3 | — | 0 | **7.3** | — | 15.3 (3) | 11.0 (5) | 8.8 (12) | Free agent | 0% |

### SAC

**Out:** Zach LaVine (30.5): right knee soreness, ESPN est. 16 Dec, 32.9 min, Free agent; Ben Simmons (22.0): right achilles surgery, ESPN est. 01 Oct, 21.2 min, Free agent.

Last 10 games: 6 game(s) without them, 4 with them.

**Pickups** (full rows in *Pickups for us*): Precious Achiuwa (25.8) 22.8 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Leaky Black (17.9) | SF | 6 | 16.8 | +3.6 | 1 | **17.0** | 10.5 | 13.0 (2) | 17.0 (6) → 17.8 (5) | 15.8 (13) → 16.1 (12) | Free agent | 0% |
| Emanuel Sharp (12.2) | SG | 6 | 19.0 | +5.8 | 3 | **16.5** | 6.5 | 7.0 (2) | 16.5 (6) | 12.0 (13) | Free agent | 0% |
| Maxime Raynaud (21.7) | C | 3 | 15.0 | — | 0 | **15.3** | — | 17.5 (2) | 15.3 (3) | 15.3 (3) | Free agent | 2% |
| Dylan Cardwell (16.0) | C | 5 | 12.8 | +3.1 | 0 | **11.6** | 8.2 | 1.0 (1) | 11.6 (5) | 12.5 (12) | Free agent | 0% |

### NY

**Out:** OG Anunoby (34.0): hamstring, ESPN est. 12 Dec, 34.1 min, **us**; Jordan Clarkson (10.6): right foot plantar fasciitis, ESPN est. 12 Dec, 19.0 min, Free agent.

Last 10 games: 6 game(s) without them, 4 with them.

**Pickups** (full rows in *Pickups for us*): Landry Shamet (21.2) 27.8 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Miles McBride (16.6) | PG/SG | 3 | 21.0 | +5.5 | 0 | **12.7** | 12.2 | 15.0 (2) | 15.4 (5) | 14.4 (12) → 15.3 (11) | Free agent | 1% |

### MIL

**Out:** Myles Turner (29.0): right knee sprain, ESPN est. 12 Jan, 27.4 min, Free agent; Gary Trent Jr. (8.9): groin, ESPN est. 12 Dec, 22.3 min, Free agent.

Last 10 games: 4 game(s) without them, 6 with them.

**Pickups** (full rows in *Pickups for us*): AJ Green (14.3) 21.5 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Kel'el Ware (42.7 ‡ (34.3)) | C | 4 | 29.8 | +5.8 | 4 | **46.2** | 36.0 | 25.5 (2) | 46.3 (7) | 35.9 (15) | **us** | 70% |

### TOR

**Out:** Kawhi Leonard (45.0 †): left knee inflammation, ESPN est. 22 Dec, 32.8 min, Waivers; Trayce Jackson-Davis (12.3): left ankle sprain, ESPN est. 22 Dec, 15.9 min, Free agent.

Last 10 games: 4 game(s) without them, 6 with them.

**Pickups** (full rows in *Pickups for us*): Collin Murray-Boyles (27.2) 29.5 FP/g without.

### PHX

**Out:** Mark Williams (31.9): left shoulder surgery, ESPN est. 03 Feb, 24.9 min, Free agent; Luke Kennard (13.6): back, ESPN est. 12 Dec, 21.8 min, Free agent.

Last 10 games: 1 game(s) without them, 9 with them.

**Pickups** (full rows in *Pickups for us*): Dillon Brooks (27.5) 44.0 † FP/g without, Jordan Goodwin (22.1) 28.0 † FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Khaman Maluach (18.3) | C | 1 | 28.0 | +8.0 | 1 | **18.0** † | 21.1 | 23.0 (2) | 21.9 (7) | 20.1 (14) | Free agent | 4% |
| Ryan Dunn (14.9) | SF/PF | 1 | 20.0 | +8.0 | 0 | **16.0** † | 12.0 | 15.0 (2) | 14.9 (7) | 12.5 (14) | Free agent | 0% |

### IND

**Out:** Ben Sheppard (15.7 †): left knee, ESPN est. 02 Jan, 21.4 min, Free agent; Quenton Jackson (21.4): foot fracture, ESPN est. 02 Mar, 21.0 min, Free agent.

Last 10 games: 3 game(s) without them, 7 with them.

**Pickups** (full rows in *Pickups for us*): Kelly Oubre Jr. (28.1) 32.7 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Tyrese Haliburton (48.2) | PG/SG | 2 | 23.5 | +7.5 | 2 | **44.0** † | 26.0 | 44.0 (2) | 38.0 (3) → 44.0 (2) | 38.0 (3) → 44.0 (2) | Lauri Birds | 99% |
| Ivica Zubac (32.0) | C | 3 | 30.0 | +4.1 | 3 | **42.7** | 27.6 | 41.5 (2) | 30.0 (6) | 32.9 (13) | Lauri Birds | 68% |
| Larry Nance Jr. (11.6) | PF | 2 | 14.5 | +5.1 | 0 | **14.5** † | 10.3 | 14.0 (1) | 13.2 (5) | 10.8 (12) | Free agent | 0% |

### BKN

**Out:** Nolan Traore (23.2): right hamstring strain, ESPN est. 27 Jan, 25.0 min, Free agent; Moritz Wagner (17.8): left knee soreness, ESPN est. 18 Dec, 17.1 min, Free agent.

Last 10 games: 6 game(s) without them, 4 with them.

**Pickups** (full rows in *Pickups for us*): Mikel Brown Jr. (23.8) 30.3 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Michael Porter Jr. (36.8) | SF/PF | 6 | 36.8 | +5.3 | 6 | **41.5** | 21.2 | 46.5 (2) | 40.0 (7) | 34.9 (12) | Team Nic Kerr | 96% |
| 4702670 |  | 6 | 17.0 | +6.5 | 0 | **16.8** | 11.0 | — | — | — | — | 0% |
| Chaney Johnson (15.3) | SF | 1 | 12.0 | +6.0 | 0 | **14.0** † | 12.0 | — | 14.0 (1) | 9.8 (5) → 12.2 (4) | Free agent | 0% |
| Keon Ellis (12.8) | SG/SF | 6 | 20.0 | +6.8 | 0 | **8.5** | 10.2 | 4.0 (2) | 10.0 (7) | 11.5 (13) | Free agent | 1% |

### LAL

**Out:** Luka Doncic (58.8): right calf bruise, ESPN est. 14 Dec, 36.7 min, Team Nic Kerr.

Last 10 games: 1 game(s) without them, 9 with them.

**Pickups** (full rows in *Pickups for us*): Quentin Grimes (23.4) 27.0 † FP/g without, Collin Sexton (18.3) 21.0 † FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Carson Cooper (9.1) | C | 1 | 13.0 | +3.0 | 0 | **20.0** † | 6.5 | 20.0 (1) | 20.0 (1) | 11.0 (3) | Free agent | 0% |

### CHA

**Out:** Kon Knueppel (33.5 †): left hamstring strain, ESPN est. 18 Dec, 34.2 min, Free agent.

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

**Pickups** (full rows in *Pickups for us*): Christian Anderson (19.4) 21.2 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Moussa Diabate (36.7) | PF/C | 9 | 32.8 | +8.2 | 9 | **42.7** | 24.0 | 45.5 (2) | 41.8 (5) | 41.0 (10) | Team Nic Kerr | 58% |
| Naz Reid (31.3) | PF/C | 10 | 35.6 | +3.9 | 10 | **32.8** | 35.5 | 40.0 (2) | 31.5 (6) | 32.3 (11) | Matt Wright's Foxies | 90% |
| Sion James (13.4) | SF | 10 | 23.2 | — | 5 | **11.4** | — | 6.0 (2) → 5.0 (1) | 8.3 (6) → 8.6 (5) | 11.5 (11) → 12.0 (10) | Free agent | 0% |

### CHI

**Out:** Caleb Wilson (34.3): right hand, ESPN est. 21 Dec, 32.1 min, Free agent.

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

**Pickups** (full rows in *Pickups for us*): Jaylin Sellers (16.2) 31.0 † FP/g without, Buddy Hield (23.1) 30.7 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Jalen Smith (31.2) | PF/C | 8 | 26.1 | +6.6 | 8 | **32.4** | 22.4 | 23.0 (3) | 26.6 (5) | 37.3 (11) | **us** | 55% |
| Isaac Okoro (18.5) | SG/SF | 10 | 27.6 | +6.0 | 10 | **19.8** | 15.2 | 17.7 (3) | 16.0 (6) | 21.1 (14) | Free agent | 1% |
| Jordan Hawkins (11.7) | SG | 7 | 19.0 | +3.6 | 0 | **16.7** | 10.0 | 4.0 (2) | 15.8 (5) | 15.8 (9) | Free agent | 0% |

### DAL

**Out:** Dereck Lively II (21.3): right foot surgery, ESPN est. 22 Dec, 23.6 min, Free agent.

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

**Pickups** (full rows in *Pickups for us*): Daniel Gafford (37.6 ‡ (32.9)) 36.0 FP/g without, Caleb Martin (21.4) 29.9 FP/g without.

### DEN

**Out:** Spencer Jones (10.5): left thumb sprain, ESPN est. 17 Dec, 22.2 min, Free agent.

Last 10 games: 4 game(s) without them, 6 with them.

**Pickups** (full rows in *Pickups for us*): Trevon Brazile (16.6) 22.2 FP/g without, Julian Strawther (16.0) 20.5 FP/g without.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Marvin Bagley III (16.4) | PF/C | 4 | 15.0 | +4.5 | 0 | **13.2** | 15.5 | 16.5 (2) | 13.2 (6) | 14.2 (13) | Free agent | 0% |
| Ryan Nembhard (11.5) | PG/SG | 4 | 19.5 | +9.0 | 1 | **11.5** | 7.0 | 12.5 (2) | 10.0 (6) | 10.0 (6) | Free agent | 0% |
| Bryce Hopkins (6.4) | SF | 1 | 17.0 | — | 0 | **0.0** † | — | — | 0.0 (1) | 0.0 (2) | Free agent | 0% |

## Other injuries

The 12 players in ESPN's injury feed that no team section lists (ESPN projects them under 10 FP/g), longest expected absence first.

| Player | NBA | Status | Injury | ESPN est. | Days | League |
|---|---|---|---|---|---:|---|
| Ariel Hukporti (8.7) | PHI | Out | Right Achilles Surgery | 01 Oct | 294 | Free agent |
| Henri Veesaar (0.0) | ATL | Out | Right Knee | 01 Jul | 202 | Free agent |
| Thomas Sorber (0.0) | OKC | Out | Knee | 31 Jan | 51 | Free agent |
| Richie Saunders (0.0) | MEM | Out | Right Knee Surgery | 18 Jan | 38 | Free agent |
| Izaiyah Nelson (0.0) | ORL | Out | Left Ankle Surgery | 01 Jan | 21 | Free agent |
| Tarik Biberovic (0.0) | DAL | Out | Right Heel Inflammation | 19 Dec | 8 | Free agent |
| Sergio de Larrea (9.0) | DAL | Out | Right Knee Strain | 14 Dec | 3 | Free agent |
| Jayden Quaintance (0.0) | SA | Out | Right Knee Surgery | 13 Dec | 2 | Free agent |
| Grant Nelson | BKN | Day-To-Day | Right Ankle Sprain | 13 Dec | 2 | — |
| Jaylen Clark (12.6) | MIN | Out | Right Hamstring Strain | 12 Dec | 1 | Free agent |
| Felix Okpara (1.4) | WSH | Suspension | Suspension | 12 Dec | 1 | Free agent |
| Dalton Knecht (6.1) | NY | Day-To-Day | Left Knee | 11 Dec | 0 | Free agent |

## Sources

- ESPN NBA injury feed and box scores (`site.api.espn.com`); ESPN fantasy API, league 423671879 (`kona_player_info`, `mTeam`, `mRoster`, `proTeamSchedules_wl`), read 2026-12-11 08:19 UTC.
