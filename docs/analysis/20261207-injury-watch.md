# Injury Watch: 07 Dec 2026

- Generated 2026-12-07 04:22 UTC by `council/injury_watch.py`. This is **a report, not a council verdict**.
- **Injuries:** 91 players in ESPN's injury feed. 79 of them are projected at 10+ FP/g by ESPN, whatever the expected absence, on 27 teams.
- **Method:** each team's last 10 finished games, re-scored from ESPN's box scores. Each teammate's minutes and FP are split into games without the absentees against games with them, or against ESPN's projection when they have been out all season.
  - *Best placed* means 3+ minutes gained, ordered by FP/g in the games without the absentees.
  - A pickup is a free agent or waiver player getting 18+ minutes in those games.
- **Checks:** no NBA game was in progress. All 1104 pool players' current, projected, L7, L15, L30 and 2026 averages re-score with `scripts/league_scoring.py` to ESPN's totals (0 mismatches).
- **L7 / L15 / L30:** FP/g over the last 7, 15 and 30 days, games in brackets, from ESPN's rolling splits, re-scored with `scripts/league_scoring.py`. **A → B** means `council/gamelog.py` dropped an outlier from that window (a bad game 12+ FP under the next worst, or a short game 10+ minutes under the next fewest); B is the average without it.
- **Games** is games left this week (30 Nov–06 Dec) / next week (07 Dec–13 Dec).
- **ESPN est.** is ESPN's estimated return. The skill adds the reported timeline beside it.

## Pickups for us

Free agents and waiver players getting 18+ minutes and 20+ FP/g since an absence opened their role, best first. Waiver players clear in 24 hours. *Also out* names short-term absences in the same games, which inflate the gain until those players return. **†** marks FP/g without the absentees that rests on 1 or 2 games (small sample).

Our five lowest current FP/g: Charles Bassey 24.1 (L7 32.5), Coby White 27.2 (L7 39.0), Matas Buzelis 27.3 (L7 39.5), Kel'el Ware 30.2 (L7 53.0), Jusuf Nurkic 32.6 (L7 31.8). A pickup at or above **32.6** beats all five.

| Player | NBA | Opening | Games without | Min without | Δ min | FP/g without | Season FP/g | L7 | L15 | L30 | League | Owned | Games |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Daniel Gafford** | DAL | Marcus Sasser (10 Dec), Caleb Martin (10 Dec), Dereck Lively II (14 Dec) | 2 | 33.0 | +9.9 | **52.0** † | 29.7 | 36.7 (3) | 35.3 (7) | 28.6 (14) | Free agent | 37% | 0 / 1 |
| **Jaxson Hayes** | UTAH | Svi Mykhailiuk (10 Dec), Josh Green (16 Dec), Lauri Markkanen (04 Jan), Jaren Jackson Jr. (14 Dec) | 2 | 25.5 | +3.0 | **50.5** † | 28.2 | 34.0 (4) | 28.0 (6) | 28.4 (13) | Free agent | 10% | 0 / 2 |
| **Jakob Poeltl** | TOR | Trayce Jackson-Davis (10 Dec), RJ Barrett (07 Dec), Kawhi Leonard (13 Dec) | 1 | 35.0 | +9.0 | **48.0** † | 29.1 | 31.3 (3) | 36.6 (5) | 34.6 (13) | Free agent | 42% | 0 / 3 |
| **Pelle Larsson** (day to day, ESPN est. back 07 Dec) | MIA | Giannis Antetokounmpo (07 Dec) | 1 | 30.0 | +5.2 | **47.0** † | 23.0 | 16.7 (3) | 21.7 (6) | 21.6 (9) | Free agent | 6% | 0 / 3 |
| **Bryce McGowens** | NO | Bennedict Mathurin (07 Dec), Karlo Matkovic (07 Dec), Julian Reese (06 Dec) | 1 | 31.0 | +14.0 | **45.0** † | 15.3 | 31.0 (3) | 24.5 (4) | 19.0 (7) | Free agent | 0% | 0 / 3 |
| **Kelly Oubre Jr.** | IND | Johnny Furphy (10 Dec), Quenton Jackson (26 Feb), Ben Sheppard (02 Jan) | 1 | 37.0 | +11.2 | **43.0** † | 25.6 | 36.5 (2) | 32.5 (6) | 29.8 (13) | Free agent | 16% | 0 / 3 |
| **Peyton Watson** | CLE | Meleek Thomas (10 Dec), Norchad Omier (13 Jan), Nae'Qwan Tomlin (15 Dec), Evan Mobley (10 Dec) | 1 | 31.0 | +3.9 | **39.0** † | 27.3 | 30.0 (4) | 32.3 (6) | 27.5 (13) | Free agent | 40% | 0 / 2 |
| **Isaiah Joe** | DET | Cade Cunningham (10 Dec) | 7 | 29.3 | +7.3 | **38.6** | 29.0 | 44.8 (4) | 41.1 (7) | 35.0 (9) | Waivers | 26% | 0 / 2 |
| **Bones Hyland** | MIN | Jaden McDaniels (10 Dec), LaMelo Ball (10 Dec), Donte DiVincenzo (03 Jan), Anthony Edwards (21 Dec) | 1 | 28.0 | +8.0 | **38.0** † | 24.0 | 38.8 (4) | 32.0 (8) | 26.3 (15) | Free agent | 18% | 0 / 2 |
| **Aaron Nesmith** | IND | Johnny Furphy (10 Dec), Quenton Jackson (26 Feb), Ben Sheppard (02 Jan) | 1 | 35.0 | +3.9 | **37.0** † | 19.7 | 20.5 (2) | 20.6 (5) | 19.5 (12) | Free agent | 3% | 0 / 3 |
| **Buddy Hield** | CHI | Norman Powell (07 Dec), Caleb Wilson (13 Dec) | 6 | 28.8 | +8.6 | **36.5** | 23.0 | 22.5 (2) | 36.5 (6) | 30.5 (11) | Free agent | 9% | 0 / 3 |
| **P.J. Washington** | DAL | Marcus Sasser (10 Dec), Caleb Martin (10 Dec), Dereck Lively II (14 Dec) | 2 | 41.5 | +17.0 | **36.5** † | 28.1 | 31.0 (3) | 27.8 (5) | 28.1 (12) | Waivers | 30% | 0 / 1 |
| **Nikola Jovic** | MIA | Giannis Antetokounmpo (07 Dec) | 1 | 19.0 | +8.2 | **36.0** † | 11.0 | 6.0 (2) | 16.0 (3) | 14.6 (5) | Free agent | 1% | 0 / 3 |
| **Dominick Barlow** | PHI | Dean Wade (10 Dec), Jaylen Brown (10 Dec) | 4 | 21.0 | +5.0 | **34.8** | 31.7 | 36.5 (2) | 31.7 (6) | 31.7 (6) | Free agent | 6% | 0 / 2 |
| **Trey Lyles** | MIN | Jaden McDaniels (10 Dec), LaMelo Ball (10 Dec), Donte DiVincenzo (03 Jan), Anthony Edwards (21 Dec) | 1 | 36.0 | +14.4 | **34.0** † | 17.0 | 23.8 (4) | 20.4 (8) | 19.7 (15) | Free agent | 1% | 0 / 2 |
| **Terrence Shannon Jr.** | MIN | Jaden McDaniels (10 Dec), LaMelo Ball (10 Dec), Donte DiVincenzo (03 Jan), Anthony Edwards (21 Dec) | 1 | 36.0 | +10.0 | **33.0** † | 22.9 | 29.2 (4) | 25.9 (8) | 24.4 (14) | Free agent | 9% | 0 / 2 |
| **Alex Caruso** | OKC | Jaylin Williams (10 Dec), Jalen Williams (02 Mar), Cason Wallace (02 Mar), Chet Holmgren (02 Jan) | 6 | 25.0 | +16.0 | **33.0** | 25.5 | 30.0 (3) | 32.8 (5) | 24.5 (12) | Free agent | 20% | 0 / 2 |
| **Allen Graves** | TOR | Trayce Jackson-Davis (10 Dec), RJ Barrett (07 Dec), Kawhi Leonard (13 Dec) | 1 | 33.0 | +7.9 | **32.0** † | 19.3 | 32.7 (3) | 28.8 (5) | 22.3 (13) | Free agent | 3% | 0 / 3 |
| **Derrick Jones Jr.** | LAC | Yanic Konan Niederhauser (10 Dec), Bradley Beal (10 Dec), Jordan Miller (02 Mar) | 5 | 29.0 | +3.4 | **31.6** | 26.0 | 37.5 (4) | 25.8 (8) | 24.3 (14) | Free agent | 10% | 0 / 2 |
| **Brice Sensabaugh** | UTAH | Svi Mykhailiuk (10 Dec), Josh Green (16 Dec), Lauri Markkanen (04 Jan), Jaren Jackson Jr. (14 Dec) | 2 | 31.0 | +7.4 | **31.5** † | 21.1 | 29.5 (4) | 26.6 (7) | 24.3 (16) | Free agent | 9% | 0 / 2 |
| **Isaiah Collier** | UTAH | Svi Mykhailiuk (10 Dec), Josh Green (16 Dec), Lauri Markkanen (04 Jan), Jaren Jackson Jr. (14 Dec) | 1 | 18.0 | +4.3 | **29.0** † | 15.5 | 29.0 (1) | 22.3 (3) | 16.6 (9) | Free agent | 2% | 0 / 2 |
| **Will Riley** | WSH | Deandre Ayton (10 Dec), Tristan Vukcevic (14 Dec), Justin Champagnie (25 Feb), Jamir Watkins (02 Apr) | 1 | 22.0 | +10.7 | **28.0** † | 6.0 | 13.3 (3) | 10.5 (6) | 8.4 (14) | Free agent | 0% | 0 / 2 |
| **Tristan da Silva** | ORL | Noah Penda (14 Dec), Jonathan Isaac (14 Dec), Paolo Banchero (14 Dec) | 10 | 29.0 | +7.6 | **27.9** | 26.9 | 34.3 (3) | 31.8 (6) | 28.5 (11) | Free agent | 15% | 0 / 2 |
| **Kris Murray** | MEM | Scotty Pippen Jr. (08 Dec), Cameron Boozer (21 Dec), Jerami Grant (08 Dec), GG Jackson (18 Jan) | 8 | 28.1 | +23.1 | **27.6** | 15.7 | 29.2 (4) | 27.6 (8) | 17.6 (15) | Free agent | 3% | 0 / 2 |
| **Landry Shamet** | NY | OG Anunoby (10 Dec), Jordan Clarkson (10 Dec) | 5 | 34.0 | +6.4 | **27.4** | 20.6 | 20.5 (4) | 24.8 (8) | 23.0 (15) | Free agent | 4% | 0 / 2 |
| **Anthony Black** | ORL | Noah Penda (14 Dec), Jonathan Isaac (14 Dec), Paolo Banchero (14 Dec) | 9 | 32.0 | +3.1 | **26.2** | 33.4 | 25.3 (3) | 21.6 (5) | 33.2 (12) | Free agent | 60% | 0 / 2 |
| **Malik Monk** | SAC | Zach LaVine (16 Dec), Ben Simmons (01 Oct) | 3 | 23.0 | +8.5 | **26.0** | 15.8 | 26.0 (1) | 20.2 (4) | 16.8 (11) | Free agent | 10% | 0 / 2 |
| **Mikel Brown Jr.** | BKN | Nolan Traore (27 Jan) | 6 | 27.2 | +4.9 | **25.8** | 20.6 | 31.5 (2) | 25.8 (6) | 21.5 (11) | Free agent | 8% | 0 / 3 |
| **AJ Green** | MIL | Myles Turner (12 Jan) | 3 | 20.0 | +10.0 | **25.7** | 11.3 | 25.7 (3) | 11.8 (8) | 9.8 (15) | Free agent | 1% | 0 / 2 |
| **John Collins** | DET | Cade Cunningham (10 Dec) | 7 | 26.6 | +4.9 | **25.4** | 24.1 | 21.0 (4) | 25.3 (7) | 25.4 (14) | Free agent | 56% | 0 / 2 |
| **Christian Anderson** | CHA | Kon Knueppel (12 Dec) | 10 | 20.2 | — | **23.8** | 15.4 | 19.5 (2) | 30.4 (5) | 22.1 (11) | Free agent | 1% | 0 / 3 |
| **Obi Toppin** | IND | Johnny Furphy (10 Dec), Quenton Jackson (26 Feb), Ben Sheppard (02 Jan) | 1 | 22.0 | +3.3 | **23.0** † | 18.8 | 16.0 (2) | 16.2 (6) | 15.4 (13) | Free agent | 5% | 0 / 3 |
| **Precious Achiuwa** | SAC | Zach LaVine (16 Dec), Ben Simmons (01 Oct) | 5 | 21.8 | +8.5 | **22.8** | 23.9 | 22.8 (4) | 21.4 (7) | 19.0 (11) | Free agent | 11% | 0 / 2 |
| **Leaky Black** | SAC | Zach LaVine (16 Dec), Ben Simmons (01 Oct) | 6 | 19.2 | +5.9 | **22.3** | 17.4 | 18.8 (4) | 14.9 (7) | 17.8 (14) | Free agent | 0% | 0 / 2 |
| **Goga Bitadze** | ORL | Noah Penda (14 Dec), Jonathan Isaac (14 Dec), Paolo Banchero (14 Dec) | 10 | 20.6 | +7.3 | **22.1** | 17.1 | 25.3 (3) | 22.0 (6) | 20.8 (13) | Free agent | 1% | 0 / 2 |
| **Gui Santos** | GS | Stephen Curry (07 Dec), Kristaps Porzingis (02 Jan), Moses Moody (30 Dec), Jimmy Butler III (02 Jan) | 9 | 19.7 | +7.7 | **21.6** | 17.6 | 21.0 (2) | 26.4 (5) | 17.8 (12) | Free agent | 1% | 0 / 3 |
| **Trevon Brazile** | DEN | Spencer Jones (17 Dec) | 3 | 20.3 | +8.3 | **21.3** | 15.6 | 18.0 (4) | 13.3 (7) | 12.5 (14) | Free agent | 1% | 0 / 2 |
| **Luguentz Dort** (day to day, ESPN est. back 08 Dec) | ATL | CJ McCollum (19 Dec) | 8 | 25.2 | +6.2 | **21.1** | 19.8 | 19.8 (4) → 24.7 (3) | 22.2 (6) → 25.6 (5) | 21.3 (13) → 22.7 (12) | Free agent | 3% | 0 / 2 |
| **Adem Bona** | PHI | Dean Wade (10 Dec), Jaylen Brown (10 Dec) | 5 | 18.2 | +9.2 | **20.6** | 15.1 | 26.3 (3) | 18.9 (7) | 18.9 (7) | Free agent | 0% | 0 / 2 |
| **Jordan Goodwin** | PHX | Dejounte Murray (10 Dec), Mark Williams (03 Feb) | 10 | 20.7 | — | **20.0** | 22.9 | 14.5 (4) | 17.0 (7) | 22.3 (13) | Free agent | 2% | 0 / 2 |

## Injured and available, back soon

Free agents and waiver players ESPN expects back within 14 days, worth 25+ FP/g on their current, projected or last-season average.

- **Our IR slot:** taken by Jalen Duren. A stash costs a bench spot until it frees up.

| Player | NBA | Injury | ESPN est. | Days | Current FP/g | L7 | L15 | L30 | Projected | 2026 | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Damian Lillard** | POR | Right Calf Soreness | 10 Dec | 4 | 31.4 | — | 34.0 (3) | 30.8 (11) | 38.6 | 0.0 | Free agent | 90% | 0 / 2 |
| **Jaren Jackson Jr.** | UTAH | Right Knee | 14 Dec | 8 | 27.0 | — | — | — | 38.1 | 35.9 | Free agent | 54% | 0 / 2 |
| **Norman Powell** | CHI | Right Hamstring Strain | 07 Dec | 1 | 30.1 | — | — | 36.2 (5) | 36.0 | 33.0 | Free agent | 72% | 0 / 3 |
| **Kon Knueppel** | CHA | Left Hamstring Strain | 12 Dec | 6 | -2.0 | — | — | — | 35.2 | 34.1 | Free agent | 76% | 0 / 3 |
| **Jrue Holiday** | POR | Left Shoulder Soreness | 10 Dec | 4 | 30.4 | 24.0 (3) | 30.9 (7) | 29.1 (15) | 28.1 | 34.9 | Waivers | 55% | 0 / 2 |
| **Caleb Wilson** | CHI | Right Hand | 13 Dec | 7 | 34.9 | — | — | 25.0 (2) | 34.9 | — | Free agent | 77% | 0 / 3 |
| **OG Anunoby** | NY | Right Hamstring Soreness | 10 Dec | 4 | 32.5 | 45.0 (3) | 45.0 (3) | 34.6 (10) | 33.1 | 34.5 | Waivers | 84% | 0 / 2 |
| **Julian Reese** | NO | Right Knee | 06 Dec | 0 | 4.3 | — | — | 4.6 (5) | — | 33.8 | Free agent | 0% | 0 / 3 |
| **CJ McCollum** | ATL | Left Calf Strain | 19 Dec | 13 | 28.9 | — | — | 30.0 (5) → 36.2 (4) | 32.4 | 32.7 | Free agent | 58% | 0 / 2 |
| **Zach LaVine** | SAC | Right Knee Soreness | 16 Dec | 10 | 32.6 | — | 25.0 (2) | 32.0 (8) | 32.0 | 28.3 | Free agent | 71% | 0 / 2 |
| **Deandre Ayton** | WSH | Illness | 10 Dec | 4 | 11.3 | 5.5 (2) | 5.8 (5) | 8.6 (14) | 25.3 | 31.6 | Free agent | 7% | 0 / 2 |
| **Scotty Pippen Jr.** | MEM | Back Soreness | 08 Dec | 2 | 14.2 | — | — | — | 30.6 | 27.1 | Free agent | 7% | 0 / 2 |
| **Tobias Harris** | SA | Left Calf Strain | 08 Dec | 2 | — | — | — | — | 30.1 | 28.0 | Free agent | 39% | 0 / 2 |
| **Egor Demin** | BKN | Back | 07 Dec | 1 | 18.1 | 16.5 (2) | 18.7 (6) | 19.3 (11) | 30.0 | 22.2 | Free agent | 25% | 0 / 3 |
| **Jerami Grant** | MEM | Left Calf | 08 Dec | 2 | 20.3 | — | — | 21.7 (7) → 25.0 (6) | 27.0 | 28.8 | Free agent | 6% | 0 / 2 |
| **Bennedict Mathurin** | NO | Foot | 07 Dec | 1 | 8.0 | -1.0 (1) | -1.0 (1) | 2.4 (5) | 25.1 | 27.6 | Free agent | 5% | 0 / 3 |
| **Dereck Lively II** | DAL | Right Foot Surgery | 14 Dec | 8 | — | — | — | — | 27.4 | 21.3 | Free agent | 4% | 0 / 1 |
| **Bradley Beal** | LAC | Right Knee Inflammation | 10 Dec | 4 | — | — | — | — | 25.6 | 10.5 | Free agent | 1% | 0 / 2 |

## Yet to play this season

Injured players with no game yet this season, worth 25+ FP/g on ESPN's projection or last season, by expected return. None has played this season, so none has an L7, L15 or L30. Their value is last season and the projection. Our five-lowest floor is 32.6.

| Player | NBA | Injury | ESPN est. | Days | Projected FP/g (min) | 2026 FP/g (GP) | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---|---:|---|
| **Tobias Harris** | SA | Left Calf Strain | 08 Dec | 2 | 30.1 (30.5) | 28.0 (63) | Free agent | 39% | 0 / 2 |
| **Bradley Beal** | LAC | Right Knee Inflammation | 10 Dec | 4 | 25.6 (25.3) | 10.5 (6) | Free agent | 1% | 0 / 2 |
| **Dereck Lively II** | DAL | Right Foot Surgery | 14 Dec | 8 | 27.4 (23.6) | 21.3 (7) | Free agent | 4% | 0 / 1 |
| **Jimmy Butler III** | GS | Right Knee Surgery | 02 Jan | 27 | 38.8 (32.4) | 41.6 (38) | Free agent | 27% | 0 / 3 |
| **Kristaps Porzingis** | GS | Illness | 02 Jan | 27 | 36.9 (27.7) | 32.3 (32) | Free agent | 30% | 0 / 3 |
| **Donte DiVincenzo** | MIN | Right Achilles Surgery | 03 Jan | 28 | 23.0 (24.1) | 29.4 (82) | Free agent | 2% | 0 / 2 |
| **Mark Williams** | PHX | Left Shoulder Surgery | 03 Feb | 59 | 31.0 (24.9) | 31.9 (60) | Free agent | 5% | 0 / 2 |
| **Shaedon Sharpe** | POR | Right Knee Surgery | 02 Mar | 86 | 24.8 (25.4) | 31.2 (50) | Free agent | 6% | 0 / 2 |

## Our injured players

- **Coby White** (CHA): Day-To-Day, Back Soreness; ESPN est. back 07 Dec.
- **Cade Cunningham** (DET): Out, Right Knee; ESPN est. back 10 Dec.
- **Jalen Duren** (DET): Out, Left Ankle Sprain; ESPN est. back 10 Dec.
- **Kawhi Leonard** (TOR): Out, Left Knee Inflammation; ESPN est. back 13 Dec.

## Who takes the minutes, team by team

**†** marks FP/g without the absentees that rests on 1 or 2 games (small sample).

### DET

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Cade Cunningham | Right Knee | 10 Dec | 34.9 | 48.8 | **us** |
| Jalen Duren | Left Ankle Sprain | 10 Dec | 31.0 | 33.5 | **us** |
| Paul Reed | Right Ankle | 10 Dec | 25.2 | 31.9 | Lauri Birds |
| Taurean Prince | Right Knee Surgery | 26 Dec | 23.6 | 5.3 | Free agent |
| Javonte Green | Left Groin | 10 Dec | 18.5 | 15.9 | Free agent |

Last 10 games: 7 game(s) without them, 3 with them. Split on Cade Cunningham alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Isaiah Joe | SG | 7 | 29.3 | +7.3 | 4 | **38.6** | 22.5 | 44.8 (4) | 41.1 (7) | 35.0 (9) | Waivers | 26% |
| John Collins | PF/C | 7 | 26.6 | +4.9 | 7 | **25.4** | 23.3 | 21.0 (4) | 25.3 (7) | 25.4 (14) | Free agent | 56% |
| Ronald Holland II | SF/PF | 6 | 17.7 | +7.7 | 0 | **18.3** | 8.0 | 19.0 (4) | 16.9 (7) | 15.3 (11) | Free agent | 1% |
| Elijah Harkless | SG | 7 | 15.7 | +11.7 | 0 | **16.7** | 4.0 | 12.0 (4) | 16.5 (6) | 13.3 (9) | Free agent | 0% |

### MIN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Anthony Edwards | Right Knee Surgery | 21 Dec | 35.8 | 52.5 | Melbourne poopoo |
| Jaden McDaniels | Illness | 10 Dec | 33.7 | 40.6 | Melbourne poopoo |
| LaMelo Ball | Left Ankle Sprain | 10 Dec | 32.9 | 34.4 | Cream Abdul-Yammar |
| Donte DiVincenzo | Right Achilles Surgery | 03 Jan | 30.5 | 29.4 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Bones Hyland | PG | 1 | 28.0 | +8.0 | 0 | **38.0** † | 27.2 | 38.8 (4) | 32.0 (8) | 26.3 (15) | Free agent | 18% |
| Trey Lyles | PF | 1 | 36.0 | +14.4 | 1 | **34.0** † | 18.9 | 23.8 (4) | 20.4 (8) | 19.7 (15) | Free agent | 1% |
| Jonathan Kuminga | SF/PF | 1 | 38.0 | +4.1 | 1 | **34.0** † | 28.9 | 33.2 (4) | 28.4 (8) | 26.1 (14) | Dr White Slong | 63% |
| Terrence Shannon Jr. | SG | 1 | 36.0 | +10.0 | 1 | **33.0** † | 24.0 | 29.2 (4) | 25.9 (8) | 24.4 (14) | Free agent | 9% |

### GS

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jimmy Butler III | Right Knee Surgery | 02 Jan | 32.4 | 41.6 | Free agent |
| Stephen Curry | Right Abdomen | 07 Dec | 32.0 | 44.4 | Lauri Birds |
| Kristaps Porzingis | Illness | 02 Jan | 27.7 | 32.3 | Free agent |
| Moses Moody | Left Knee Surgery | 30 Dec | 25.7 | 24.8 | Free agent |

Last 10 games: 9 game(s) without them, 1 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Charles Bassey | C | 9 | 22.1 | +9.1 | 7 | **27.3** | 21.0 | 32.5 (2) | 31.0 (5) | 27.0 (12) | **us** | 5% |
| Gui Santos | SF | 9 | 19.7 | +7.7 | 1 | **21.6** | -2.0 | 21.0 (2) | 26.4 (5) | 17.8 (12) | Free agent | 1% |
| Brandon Williams | PG/SG | 4 | 14.5 | — | 0 | **16.8** | — | 19.0 (2) | 16.8 (4) | 14.7 (6) | Free agent | 1% |
| Gary Payton II | SG | 9 | 14.9 | — | 0 | **12.9** | — | 6.5 (2) | 13.8 (5) | 12.5 (10) | Free agent | 0% |

### POR

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Damian Lillard | Right Calf Soreness | 10 Dec | 31.4 | 31.4 | Free agent |
| Shaedon Sharpe | Right Knee Surgery | 02 Mar | 29.4 | 31.2 | Free agent |
| Jrue Holiday | Left Shoulder Soreness | 10 Dec | 29.4 | 30.4 | Waivers |
| Vit Krejci | Left Ankle | 12 Jan | 25.7 | 7.0 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Deni Avdija | SF/PF | 1 | 39.0 | +7.3 | 1 | **41.0** † | 46.0 | 39.0 (4) | 45.4 (8) | 45.4 (14) | Snow Time Lakers | 99% |
| Ja Morant | PG | 1 | 33.0 | +5.3 | 1 | **37.0** † | 26.7 | 29.2 (4) | 29.2 (4) | 29.2 (4) | Dr White Slong | 87% |
| Scoot Henderson | PG/SG | 1 | 34.0 | +5.8 | 0 | **18.0** † | 27.8 | 30.2 (4) | 25.6 (8) | 19.6 (16) | Waivers | 16% |
| Toumani Camara | SF/PF | 1 | 37.0 | +3.6 | 1 | **9.0** † | 29.1 | 29.2 (4) | 25.0 (8) | 25.2 (16) | Free agent | 34% |

### MEM

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Cameron Boozer | Right Ankle Sprain | 21 Dec | 31.7 | 38.9 | Lauri Birds |
| Jerami Grant | Left Calf | 08 Dec | 29.8 | 20.3 | Free agent |
| Scotty Pippen Jr. | Back Soreness | 08 Dec | 25.1 | 14.2 | Free agent |
| GG Jackson | Left Foot Surgery | 18 Jan | 23.0 | 12.4 | Free agent |

Last 10 games: 8 game(s) without them, 2 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Kris Murray | PF | 8 | 28.1 | +23.1 | 7 | **27.6** | 3.0 | 29.2 (4) | 27.6 (8) | 17.6 (15) | Free agent | 3% |

### OKC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jalen Williams | Left Leg Fracture | 02 Mar | 32.8 | 26.3 | Free agent |
| Chet Holmgren | Right Knee | 02 Jan | 30.0 | 40.0 | Free agent |
| Cason Wallace | Left Shoulder Surgery | 02 Mar | 26.6 | 18.7 | Free agent |
| Jaylin Williams | Back Spasms | 10 Dec | 19.7 | 8.1 | Free agent |

Last 10 games: 8 game(s) without them, 2 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Alex Caruso | PG/SG | 6 | 25.0 | +16.0 | 1 | **33.0** | 5.0 | 30.0 (3) | 32.8 (5) | 24.5 (12) | Free agent | 20% |
| 5105800 |  | 3 | 17.7 | — | 0 | **14.3** | — | — | — | — | — | 0% |
| Micah Peavy | SF | 8 | 19.9 | +10.9 | 5 | **13.6** | 5.0 | 7.3 (3) | 13.6 (7) | 12.0 (13) | Free agent | 0% |
| Nikola Topic | PG | 1 | 13.0 | +8.0 | 0 | **6.0** † | 0.0 | — | — | 5.7 (3) | Free agent | 0% |

### UTAH

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Lauri Markkanen | Right Hand Fracture | 04 Jan | 34.4 | 32.5 | Free agent |
| Jaren Jackson Jr. | Right Knee | 14 Dec | 31.4 | 27.0 | Free agent |
| Svi Mykhailiuk | Left Calf Strain | 10 Dec | 23.1 | 13.8 | Free agent |
| Josh Green | Right Ankle Sprain | 16 Dec | 19.9 | 10.4 | Free agent |

Last 10 games: 2 game(s) without them, 8 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Darryn Peterson | PG/SG | 2 | 33.5 | +3.1 | 2 | **50.5** † | 28.5 | 42.2 (4) | 34.4 (7) | 36.4 (16) | Matt Wright's Foxies | 80% |
| Jaxson Hayes | C | 2 | 25.5 | +3.0 | 0 | **50.5** † | 22.7 | 34.0 (4) | 28.0 (6) | 28.4 (13) | Free agent | 10% |
| Ace Bailey | SF/PF | 2 | 35.0 | +6.0 | 2 | **47.5** † | 29.4 | 43.5 (4) | 37.9 (7) | 32.1 (16) | Dr White Slong | 69% |
| Brice Sensabaugh | SG/SF | 2 | 31.0 | +7.4 | 2 | **31.5** † | 29.6 | 29.5 (4) | 26.6 (7) | 24.3 (16) | Free agent | 9% |
| Isaiah Collier | PG | 1 | 18.0 | +4.3 | 0 | **29.0** † | 15.0 | 29.0 (1) | 22.3 (3) | 16.6 (9) | Free agent | 2% |

### ATL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| CJ McCollum | Left Calf Strain | 19 Dec | 30.2 | 28.9 | Free agent |
| Luguentz Dort | Left Shoulder Bruise | 08 Dec | 28.1 | 19.8 | Free agent |
| Mouhamed Gueye | Left Foot Fracture | 19 Dec | 15.4 | 15.3 | Free agent |
| Asa Newell | Left Toe | 17 Mar | 14.1 | 8.8 | Free agent |

Last 10 games: 8 game(s) without them, 2 with them. Split on CJ McCollum alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Dyson Daniels | PG/SG | 8 | 35.8 | +4.2 | 8 | **45.9** | 32.5 | 42.8 (4) | 44.5 (6) | 46.5 (13) | Snow Time Lakers | 97% |
| Luguentz Dort (day to day, ESPN est. back 08 Dec) | SG/SF | 8 | 25.2 | +6.2 | 0 | **21.1** | 15.0 | 19.8 (4) → 24.7 (3) | 22.2 (6) → 25.6 (5) | 21.3 (13) → 22.7 (12) | Free agent | 3% |
| Kingston Flemings | PG/SG | 6 | 26.5 | +9.5 | 6 | **17.3** | 0.0 | 18.5 (4) | 17.3 (6) | 16.9 (10) | Free agent | 4% |
| Zuby Ejiofor | PF | 8 | 16.5 | +4.5 | 0 | **15.0** | 12.0 | 22.2 (4) | 17.2 (6) | 16.0 (12) | Free agent | 0% |

### CLE

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Evan Mobley | Left Toe Sprain | 10 Dec | 33.3 | 39.9 | Matt Wright's Foxies |
| Meleek Thomas | Illness | 10 Dec | 22.8 | 24.6 | Free agent |
| Nae'Qwan Tomlin | Back | 15 Dec | 15.7 | 15.5 | Free agent |
| Norchad Omier | Foot Surgery | 13 Jan | 12.1 | 16.1 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Peyton Watson | SF/PF | 1 | 31.0 | +3.9 | 1 | **39.0** † | 29.4 | 30.0 (4) | 32.3 (6) | 27.5 (13) | Free agent | 40% |

### TOR

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| RJ Barrett | Right Hamstring Strain | 07 Dec | 34.1 | 36.4 | Dr White Slong |
| Kawhi Leonard | Left Knee Inflammation | 13 Dec | 32.8 | 40.0 | **us** |
| Trayce Jackson-Davis | Left Ankle Sprain | 10 Dec | 15.9 | 12.9 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Immanuel Quickley | PG/SG | 1 | 38.0 | +4.9 | 1 | **83.0** † | 37.9 | 44.0 (2) | 46.8 (4) | 40.2 (10) | Cream Abdul-Yammar | 81% |
| Jakob Poeltl | C | 1 | 35.0 | +9.0 | 1 | **48.0** † | 30.2 | 31.3 (3) | 36.6 (5) | 34.6 (13) | Free agent | 42% |
| Allen Graves | SF | 1 | 33.0 | +7.9 | 1 | **32.0** † | 24.1 | 32.7 (3) | 28.8 (5) | 22.3 (13) | Free agent | 3% |

### WSH

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Deandre Ayton | Illness | 10 Dec | 27.3 | 11.3 | Free agent |
| Jamir Watkins | Left Knee Surgery | 02 Apr | 20.6 | 19.4 | Free agent |
| Justin Champagnie | Right Foot | 25 Feb | 20.0 | 25.0 | Free agent |
| Tristan Vukcevic | Left Hip Pinched Nerve | 14 Dec | 13.8 | 17.3 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Anthony Davis | PF/C | 1 | 40.0 | +5.1 | 1 | **80.0** † | 52.0 | 64.0 (3) | 60.6 (5) | 56.8 (12) | Melbourne poopoo | 100% |
| Kyshawn George | SG/SF | 1 | 38.0 | +3.6 | 1 | **40.0** † | 36.6 | 39.3 (3) | 39.0 (6) | 37.1 (15) | Snow Time Lakers | 84% |
| Trae Young | PG | 1 | 35.0 | +3.8 | 1 | **39.0** † | 37.1 | 44.0 (3) | 43.0 (6) | 36.3 (15) | Team Nic Kerr | 99% |
| Will Riley | SF | 1 | 22.0 | +10.7 | 0 | **28.0** † | 7.2 | 13.3 (3) | 10.5 (6) | 8.4 (14) | Free agent | 0% |

### NO

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Julian Reese | Right Knee | 06 Dec | 30.9 | 4.3 | Free agent |
| Bennedict Mathurin | Foot | 07 Dec | 30.0 | 8.0 | Free agent |
| Karlo Matkovic | Left Achilles Soreness | 07 Dec | 16.0 | 13.8 | Free agent |

Last 10 games: 2 game(s) without them, 8 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Bryce McGowens | SG | 1 | 31.0 | +14.0 | 1 | **45.0** † | 17.7 | 31.0 (3) | 24.5 (4) | 19.0 (7) | Free agent | 0% |
| Herbert Jones | SF/PF | 1 | 34.0 | +6.3 | 1 | **15.0** † | 19.4 | 14.0 (1) | 17.2 (4) | 16.8 (13) | Free agent | 1% |

### BKN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Egor Demin | Back | 07 Dec | 32.3 | 18.1 | Free agent |
| Nolan Traore | Right Hamstring Strain | 27 Jan | 25.0 | 24.9 | Free agent |
| Moritz Wagner | Left Knee Soreness | 10 Dec | 17.1 | 18.8 | Free agent |

Last 10 games: 6 game(s) without them, 4 with them. Split on Nolan Traore alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Mikel Brown Jr. | PG | 6 | 27.2 | +4.9 | 6 | **25.8** | 14.5 | 31.5 (2) | 25.8 (6) | 21.5 (11) | Free agent | 8% |
| Chaney Johnson | SF | 1 | 12.0 | +5.7 | 0 | **14.0** † | 7.0 | — | 14.0 (1) | 8.9 (7) | Free agent | 0% |
| 4702670 |  | 6 | 15.3 | — | 0 | **13.7** | — | — | — | — | — | 0% |
| Keon Ellis | SG/SF | 6 | 20.8 | +10.6 | 0 | **12.7** | 10.5 | 10.0 (2) | 12.0 (6) | 12.9 (12) | Free agent | 1% |

### CHA

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Kon Knueppel | Left Hamstring Strain | 12 Dec | 34.2 | -2.0 | Free agent |
| Coby White | Back Soreness | 07 Dec | 33.5 | 27.2 | **us** |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection. Split on Kon Knueppel alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Moussa Diabate | PF/C | 8 | 32.5 | +7.9 | 8 | **39.9** | 24.0 | 37.0 (2) | 41.8 (4) | 39.9 (8) | Team Nic Kerr | 55% |
| Christian Anderson | PG | 10 | 20.2 | — | 0 | **23.8** | — | 19.5 (2) | 30.4 (5) | 22.1 (11) | Free agent | 1% |
| Sion James | SF | 10 | 26.9 | — | 7 | **14.8** | — | 7.0 (2) | 12.0 (5) | 15.1 (11) | Free agent | 0% |

### CHI

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Norman Powell | Right Hamstring Strain | 07 Dec | 33.8 | 30.1 | Free agent |
| Caleb Wilson | Right Hand | 13 Dec | 32.1 | 34.9 | Free agent |

Last 10 games: 6 game(s) without them, 4 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Josh Giddey | PG/SG | 5 | 30.8 | +5.6 | 5 | **43.2** | 28.5 | 31.5 (2) | 43.2 (5) | 38.9 (12) | Cream Abdul-Yammar | 93% |
| Jalen Smith | PF/C | 5 | 29.2 | +4.7 | 5 | **39.4** | 48.0 | 40.5 (2) | 39.4 (5) | 43.1 (10) | **us** | 56% |
| Buddy Hield | SG/SF | 6 | 28.8 | +8.6 | 6 | **36.5** | 21.8 | 22.5 (2) | 36.5 (6) | 30.5 (11) | Free agent | 9% |
| Matas Buzelis | SF/PF | 6 | 32.7 | +3.7 | 6 | **33.7** | 33.5 | 39.5 (2) | 33.7 (6) | 32.0 (13) | **us** | 70% |
| 4898010 |  | 1 | 22.0 | — | 0 | **31.0** † | — | — | — | — | — | 0% |

### MIA

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Giannis Antetokounmpo | Left Toe Soreness | 07 Dec | 33.6 | 60.2 | Dr White Slong |
| Pelle Larsson | Right Ankle Sprain | 07 Dec | 28.0 | 23.0 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them. Split on Giannis Antetokounmpo alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Bam Adebayo | PF/C | 1 | 37.0 | +3.6 | 1 | **97.0** † | 41.6 | 38.3 (3) | 49.7 (6) | 46.3 (12) | Lauri Birds | 100% |
| Pelle Larsson (day to day, ESPN est. back 07 Dec) | SG/SF | 1 | 30.0 | +5.2 | 1 | **47.0** † | 15.2 | 16.7 (3) | 21.7 (6) | 21.6 (9) | Free agent | 6% |
| Nikola Jovic | PF | 1 | 19.0 | +8.2 | 0 | **36.0** † | 9.2 | 6.0 (2) | 16.0 (3) | 14.6 (5) | Free agent | 1% |
| Ryan Conwell | SG | 1 | 29.0 | +3.9 | 0 | **18.0** † | 21.3 | 21.7 (3) | 18.3 (6) | 19.3 (12) | Free agent | 0% |
| Bobby Portis | PF/C | 1 | 21.0 | +4.1 | 1 | **17.0** † | 18.0 | 20.3 (3) | 17.7 (6) | 16.1 (12) | Free agent | 9% |

### PHI

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jaylen Brown | Left Hamstring | 10 Dec | 34.4 | 38.5 | Snow Time Lakers |
| Dean Wade | Left Hamstring | 10 Dec | 26.7 | 19.5 | Free agent |

Last 10 games: 7 game(s) without them, 3 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Dominick Barlow | PF/C | 4 | 21.0 | +5.0 | 3 | **34.8** | 23.5 | 36.5 (2) | 31.7 (6) | 31.7 (6) | Free agent | 6% |
| Adem Bona | C | 5 | 18.2 | +9.2 | 2 | **20.6** | 14.5 | 26.3 (3) | 18.9 (7) | 18.9 (7) | Free agent | 0% |
| Anfernee Simons | PG/SG | 7 | 24.3 | +4.6 | 1 | **16.3** | 10.7 | 5.7 (3) | 12.5 (8) | 15.7 (15) | Free agent | 12% |
| Rayan Rupert | SG | 2 | 15.5 | +15.5 | 0 | **12.0** † | 0.0 | 4.0 (1) | 12.0 (2) | 7.2 (4) | Free agent | 0% |
| Justin Edwards | SF | 4 | 15.5 | +12.5 | 0 | **9.2** | 9.0 | 26.0 (1) | 11.0 (4) | 5.9 (8) | Free agent | 0% |

### IND

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Ben Sheppard | Left Knee | 02 Jan | 21.4 | 5.0 | Free agent |
| Quenton Jackson | Foot Fracture | 26 Feb | 21.0 | 22.9 | Free agent |
| Johnny Furphy | Knee | 10 Dec | 18.3 | 14.2 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Ivica Zubac | C | 1 | 34.0 | +8.6 | 1 | **45.0** † | 27.8 | 17.5 (2) | 27.5 (6) | 30.8 (13) | Lauri Birds | 68% |
| Kelly Oubre Jr. | SG/SF | 1 | 37.0 | +11.2 | 1 | **43.0** † | 30.4 | 36.5 (2) | 32.5 (6) | 29.8 (13) | Free agent | 16% |
| Aaron Nesmith | SG/SF | 1 | 35.0 | +3.9 | 1 | **37.0** † | 20.1 | 20.5 (2) | 20.6 (5) | 19.5 (12) | Free agent | 3% |
| Obi Toppin | PF | 1 | 22.0 | +3.3 | 0 | **23.0** † | 14.0 | 16.0 (2) | 16.2 (6) | 15.4 (13) | Free agent | 5% |
| Andrew Nembhard | PG/SG | 1 | 38.0 | +6.9 | 1 | **18.0** † | 25.6 | 29.5 (2) | 26.0 (6) | 27.7 (11) | Matt Wright's Foxies | 65% |

### LAC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Bradley Beal | Right Knee Inflammation | 10 Dec | 25.3 | 10.5 | Free agent |
| Jordan Miller | Left Shoulder Surgery | 02 Mar | 22.0 | 20.4 | Free agent |
| Yanic Konan Niederhauser | Right Toe Soreness | 10 Dec | 12.6 | 9.8 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Brandon Ingram | SF/PF | 3 | 33.7 | +5.3 | 3 | **43.7** | 23.7 | 43.7 (3) | 33.7 (6) | 33.7 (6) | Melbourne poopoo | 72% |
| Derrick Jones Jr. | SF/PF | 5 | 29.0 | +3.4 | 5 | **31.6** | 14.4 | 37.5 (4) | 25.8 (8) | 24.3 (14) | Free agent | 10% |
| Isaiah Jackson | PF/C | 5 | 17.8 | +8.2 | 0 | **27.6** | 17.4 | 28.8 (4) | 20.8 (8) | 22.5 (13) | Free agent | 4% |
| Kobe Sanders | SG | 4 | 15.2 | +4.7 | 1 | **11.0** | 5.6 | 9.7 (3) | 7.4 (7) | 10.2 (13) | Free agent | 0% |

### DAL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Dereck Lively II | Right Foot Surgery | 14 Dec | 23.6 | 21.3 | Free agent |
| Caleb Martin | Left Ankle Sprain | 10 Dec | 22.0 | 22.4 | Free agent |
| Marcus Sasser | Left Leg | 10 Dec | 13.8 | 8.6 | Free agent |

Last 10 games: 2 game(s) without them, 8 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Cooper Flagg | SF/PF | 2 | 40.5 | +6.8 | 2 | **70.0** † | 50.0 | 63.3 (3) | 58.1 (7) | 55.4 (14) | Matt Wright's Foxies | 100% |
| Daniel Gafford | C | 2 | 33.0 | +9.9 | 2 | **52.0** † | 25.0 | 36.7 (3) | 35.3 (7) | 28.6 (14) | Free agent | 37% |
| P.J. Washington | SF/PF | 2 | 41.5 | +17.0 | 2 | **36.5** † | 25.7 | 31.0 (3) | 27.8 (5) | 28.1 (12) | Waivers | 30% |
| Santi Aldama | SF/PF | 2 | 17.0 | +4.0 | 0 | **13.0** † | 11.6 | 19.7 (3) | 12.9 (7) | 12.5 (13) | Free agent | 4% |

### ORL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Paolo Banchero | Right Ankle Sprain | 14 Dec | 35.2 | 47.0 | Dr White Slong |
| Noah Penda | Right Hamstring Strain | 14 Dec | 12.9 | 12.1 | Free agent |
| Jonathan Isaac | Left Knee | 14 Dec | 11.3 | 9.4 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Wendell Carter Jr. | C | 10 | 31.6 | +6.2 | 10 | **30.9** | 23.0 | 32.7 (3) | 33.5 (6) | 31.5 (13) | Team Nic Kerr | 56% |
| Tristan da Silva | SF/PF | 10 | 29.0 | +7.6 | 1 | **27.9** | 17.2 | 34.3 (3) | 31.8 (6) | 28.5 (11) | Free agent | 15% |
| Anthony Black | PG/SG | 9 | 32.0 | +3.1 | 6 | **26.2** | 28.2 | 25.3 (3) | 21.6 (5) | 33.2 (12) | Free agent | 60% |
| Goga Bitadze | C | 10 | 20.6 | +7.3 | 4 | **22.1** | 16.8 | 25.3 (3) | 22.0 (6) | 20.8 (13) | Free agent | 1% |

### PHX

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Dejounte Murray | Not Injury Related | 10 Dec | 32.4 | 30.6 | Cream Abdul-Yammar |
| Mark Williams | Left Shoulder Surgery | 03 Feb | 24.9 | 31.9 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Jordan Goodwin | PG/SG | 10 | 20.7 | — | 0 | **20.0** | — | 14.5 (4) | 17.0 (7) | 22.3 (13) | Free agent | 2% |

### SAC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Zach LaVine | Right Knee Soreness | 16 Dec | 32.9 | 32.6 | Free agent |
| Ben Simmons | Right Achilles Surgery | 01 Oct | 21.2 | — | Free agent |

Last 10 games: 6 game(s) without them, 4 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Malik Monk | PG/SG | 3 | 23.0 | +8.5 | 1 | **26.0** | 13.2 | 26.0 (1) | 20.2 (4) | 16.8 (11) | Free agent | 10% |
| Precious Achiuwa | PF/C | 5 | 21.8 | +8.5 | 2 | **22.8** | 11.0 | 22.8 (4) | 21.4 (7) | 19.0 (11) | Free agent | 11% |
| Leaky Black | SF | 6 | 19.2 | +5.9 | 0 | **22.3** | 10.5 | 18.8 (4) | 14.9 (7) | 17.8 (14) | Free agent | 0% |
| Emanuel Sharp | SG | 6 | 20.7 | +7.4 | 3 | **16.3** | 6.5 | 16.2 (4) | 12.6 (7) | 12.0 (14) | Free agent | 0% |
| Gabe Vincent | PG | 4 | 14.0 | +11.0 | 0 | **14.0** | -2.0 | 14.0 (4) | 10.8 (5) | 10.8 (5) | Free agent | 0% |

### NY

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| OG Anunoby | Right Hamstring Soreness | 10 Dec | 34.1 | 32.5 | Waivers |
| Jordan Clarkson | Right Foot Plantar Fasciitis | 10 Dec | 19.0 | 9.3 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Josh Hart | SG/SF | 5 | 35.2 | +3.9 | 5 | **36.4** | 25.0 | 35.0 (2) | 36.5 (6) | 26.8 (11) | Dr White Slong | 71% |
| Landry Shamet | SG | 5 | 34.0 | +6.4 | 4 | **27.4** | 19.6 | 20.5 (4) | 24.8 (8) | 23.0 (15) | Free agent | 4% |
| Jose Alvarado | PG | 5 | 16.0 | +4.6 | 0 | **19.8** | 9.4 | 7.5 (4) | 16.2 (8) | 12.2 (12) | Free agent | 1% |
| Andre Drummond | C | 4 | 16.0 | +3.0 | 1 | **17.8** | 10.0 | 13.0 (1) | 17.8 (4) | 15.4 (11) | Free agent | 5% |
| Pacome Dadiet | SF | 4 | 15.8 | +3.8 | 0 | **13.2** | 6.5 | 6.5 (2) | 11.0 (6) | 9.9 (8) | Free agent | 0% |

### SA

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Tobias Harris | Left Calf Strain | 08 Dec | 30.5 | 28.0 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Devin Vassell | SG/SF | 10 | 32.4 | +4.9 | 10 | **32.3** | 26.8 | 36.8 (4) | 31.5 (8) | 30.6 (14) | Team Nic Kerr | 48% |
| Carter Bryant | SF | 10 | 16.3 | — | 0 | **13.0** | — | 20.8 (4) | 15.2 (8) | 12.0 (16) | Free agent | 1% |

### MIL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Myles Turner | Right Knee Sprain | 12 Jan | 27.4 | 28.2 | Free agent |

Last 10 games: 4 game(s) without them, 6 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Kel'el Ware | C | 4 | 29.2 | +6.8 | 4 | **44.2** | 37.3 | 53.0 (3) | 44.6 (8) | 32.6 (16) | **us** | 70% |
| AJ Green | SG | 3 | 20.0 | +10.0 | 0 | **25.7** | 5.7 | 25.7 (3) | 11.8 (8) | 9.8 (15) | Free agent | 1% |

### DEN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Spencer Jones | Left Thumb Sprain | 17 Dec | 22.2 | 9.3 | Free agent |

Last 10 games: 3 game(s) without them, 7 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Trevon Brazile | SF/PF | 3 | 20.3 | +8.3 | 1 | **21.3** | 9.7 | 18.0 (4) | 13.3 (7) | 12.5 (14) | Free agent | 1% |
| Julian Strawther | SF | 3 | 19.7 | +3.7 | 1 | **17.0** | 12.5 | 16.0 (4) | 15.2 (5) | 15.2 (5) | Free agent | 0% |
| Ryan Nembhard | PG/SG | 3 | 22.3 | +11.8 | 1 | **13.7** | 7.0 | 11.2 (4) | 11.0 (5) | 11.0 (5) | Free agent | 0% |
| Marvin Bagley III | PF/C | 3 | 16.0 | +5.6 | 0 | **13.7** | 14.4 | 13.5 (4) | 12.4 (7) | 14.4 (14) | Free agent | 0% |
| Bryce Hopkins | SF | 1 | 17.0 | +13.0 | 0 | **0.0** † | 0.0 | 0.0 (1) | 0.0 (1) | 1.5 (4) | Free agent | 0% |

## Every injury

All 91 players in ESPN's injury feed, longest expected absence first.

| Player | NBA | Status | Injury | ESPN est. | Days | League |
|---|---|---|---|---|---:|---|
| Ben Simmons | SAC | Out | Right Achilles Surgery | 01 Oct | 299 | Free agent |
| Ariel Hukporti | PHI | Out | Right Achilles Surgery | 01 Oct | 299 | Free agent |
| Henri Veesaar | ATL | Out | Right Knee | 01 Jul | 207 | Free agent |
| Jamir Watkins | WSH | Out | Left Knee Surgery | 02 Apr | 117 | Free agent |
| Asa Newell | ATL | Out | Left Toe | 17 Mar | 101 | Free agent |
| Shaedon Sharpe | POR | Out | Right Knee Surgery | 02 Mar | 86 | Free agent |
| Jordan Miller | LAC | Out | Left Shoulder Surgery | 02 Mar | 86 | Free agent |
| Jalen Williams | OKC | Out | Left Leg Fracture | 02 Mar | 86 | Free agent |
| Cason Wallace | OKC | Out | Left Shoulder Surgery | 02 Mar | 86 | Free agent |
| Quenton Jackson | IND | Out | Foot Fracture | 26 Feb | 82 | Free agent |
| Justin Champagnie | WSH | Out | Right Foot | 25 Feb | 81 | Free agent |
| Mark Williams | PHX | Out | Left Shoulder Surgery | 03 Feb | 59 | Free agent |
| Thomas Sorber | OKC | Out | Knee | 31 Jan | 56 | Free agent |
| Nolan Traore | BKN | Out | Right Hamstring Strain | 27 Jan | 52 | Free agent |
| Richie Saunders | MEM | Out | Right Knee Surgery | 18 Jan | 43 | Free agent |
| GG Jackson | MEM | Out | Left Foot Surgery | 18 Jan | 43 | Free agent |
| Norchad Omier | CLE | Out | Foot Surgery | 13 Jan | 38 | Free agent |
| Vit Krejci | POR | Out | Left Ankle | 12 Jan | 37 | Free agent |
| Myles Turner | MIL | Out | Right Knee Sprain | 12 Jan | 37 | Free agent |
| Lauri Markkanen | UTAH | Out | Right Hand Fracture | 04 Jan | 29 | Free agent |
| Donte DiVincenzo | MIN | Out | Right Achilles Surgery | 03 Jan | 28 | Free agent |
| Kristaps Porzingis | GS | Out | Illness | 02 Jan | 27 | Free agent |
| Jimmy Butler III | GS | Out | Right Knee Surgery | 02 Jan | 27 | Free agent |
| Chet Holmgren | OKC | Out | Right Knee | 02 Jan | 27 | Free agent |
| Ben Sheppard | IND | Out | Left Knee | 02 Jan | 27 | Free agent |
| Moses Moody | GS | Out | Left Knee Surgery | 30 Dec | 24 | Free agent |
| Taurean Prince | DET | Out | Right Knee Surgery | 26 Dec | 20 | Free agent |
| Cameron Boozer | MEM | Out | Right Ankle Sprain | 21 Dec | 15 | Lauri Birds |
| Anthony Edwards | MIN | Out | Right Knee Surgery | 21 Dec | 15 | Melbourne poopoo |
| Tarik Biberovic | DAL | Out | Right Heel Inflammation | 19 Dec | 13 | Free agent |
| Mouhamed Gueye | ATL | Out | Left Foot Fracture | 19 Dec | 13 | Free agent |
| CJ McCollum | ATL | Out | Left Calf Strain | 19 Dec | 13 | Free agent |
| Spencer Jones | DEN | Out | Left Thumb Sprain | 17 Dec | 11 | Free agent |
| Zach LaVine | SAC | Out | Right Knee Soreness | 16 Dec | 10 | Free agent |
| Josh Green | UTAH | Out | Right Ankle Sprain | 16 Dec | 10 | Free agent |
| Nae'Qwan Tomlin | CLE | Out | Back | 15 Dec | 9 | Free agent |
| Tristan Vukcevic | WSH | Out | Left Hip Pinched Nerve | 14 Dec | 8 | Free agent |
| Sergio de Larrea | DAL | Out | Right Knee Strain | 14 Dec | 8 | Free agent |
| Paolo Banchero | ORL | Out | Right Ankle Sprain | 14 Dec | 8 | Dr White Slong |
| Noah Penda | ORL | Out | Right Hamstring Strain | 14 Dec | 8 | Free agent |
| Jonathan Isaac | ORL | Out | Left Knee | 14 Dec | 8 | Free agent |
| Jaren Jackson Jr. | UTAH | Out | Right Knee | 14 Dec | 8 | Free agent |
| Izaiyah Nelson | ORL | Out | Left Ankle Surgery | 14 Dec | 8 | Free agent |
| Dereck Lively II | DAL | Out | Right Foot Surgery | 14 Dec | 8 | Free agent |
| Kawhi Leonard | TOR | Out | Left Knee Inflammation | 13 Dec | 7 | **us** |
| Jayden Quaintance | SA | Out | Right Knee Surgery | 13 Dec | 7 | Free agent |
| Caleb Wilson | CHI | Out | Right Hand | 13 Dec | 7 | Free agent |
| Kon Knueppel | CHA | Out | Left Hamstring Strain | 12 Dec | 6 | Free agent |
| Felix Okpara | WSH | Suspension | Suspension | 12 Dec | 6 | Free agent |
| Yanic Konan Niederhauser | LAC | Out | Right Toe Soreness | 10 Dec | 4 | Free agent |
| Yang Hansen | POR | Out | Left Ankle Sprain | 10 Dec | 4 | Free agent |
| Trayce Jackson-Davis | TOR | Out | Left Ankle Sprain | 10 Dec | 4 | Free agent |
| Svi Mykhailiuk | UTAH | Out | Left Calf Strain | 10 Dec | 4 | Free agent |
| Paul Reed | DET | Day-To-Day | Right Ankle | 10 Dec | 4 | Lauri Birds |
| OG Anunoby | NY | Day-To-Day | Right Hamstring Soreness | 10 Dec | 4 | Waivers |
| Moritz Wagner | BKN | Out | Left Knee Soreness | 10 Dec | 4 | Free agent |
| Meleek Thomas | CLE | Day-To-Day | Illness | 10 Dec | 4 | Free agent |
| Marcus Sasser | DAL | Day-To-Day | Left Leg | 10 Dec | 4 | Free agent |
| LaMelo Ball | MIN | Out | Left Ankle Sprain | 10 Dec | 4 | Cream Abdul-Yammar |
| Jrue Holiday | POR | Day-To-Day | Left Shoulder Soreness | 10 Dec | 4 | Waivers |
| Jordan Clarkson | NY | Out | Right Foot Plantar Fasciitis | 10 Dec | 4 | Free agent |
| Johnny Furphy | IND | Out | Knee | 10 Dec | 4 | Free agent |
| Jaylin Williams | OKC | Out | Back Spasms | 10 Dec | 4 | Free agent |
| Jaylen Clark | MIN | Out | Right Hamstring Strain | 10 Dec | 4 | Free agent |
| Jaylen Brown | PHI | Out | Left Hamstring | 10 Dec | 4 | Snow Time Lakers |
| Javonte Green | DET | Day-To-Day | Left Groin | 10 Dec | 4 | Free agent |
| Jalen Duren | DET | Out | Left Ankle Sprain | 10 Dec | 4 | **us** |
| Jaden McDaniels | MIN | Day-To-Day | Illness | 10 Dec | 4 | Melbourne poopoo |
| Evan Mobley | CLE | Out | Left Toe Sprain | 10 Dec | 4 | Matt Wright's Foxies |
| Dejounte Murray | PHX | Out | Not Injury Related | 10 Dec | 4 | Cream Abdul-Yammar |
| Deandre Ayton | WSH | Day-To-Day | Illness | 10 Dec | 4 | Free agent |
| Dean Wade | PHI | Out | Left Hamstring | 10 Dec | 4 | Free agent |
| Damian Lillard | POR | Out | Right Calf Soreness | 10 Dec | 4 | Free agent |
| Caleb Martin | DAL | Out | Left Ankle Sprain | 10 Dec | 4 | Free agent |
| Cade Cunningham | DET | Out | Right Knee | 10 Dec | 4 | **us** |
| Bradley Beal | LAC | Out | Right Knee Inflammation | 10 Dec | 4 | Free agent |
| Tobias Harris | SA | Out | Left Calf Strain | 08 Dec | 2 | Free agent |
| Scotty Pippen Jr. | MEM | Out | Back Soreness | 08 Dec | 2 | Free agent |
| Luguentz Dort | ATL | Day-To-Day | Left Shoulder Bruise | 08 Dec | 2 | Free agent |
| Jerami Grant | MEM | Out | Left Calf | 08 Dec | 2 | Free agent |
| Stephen Curry | GS | Out | Right Abdomen | 07 Dec | 1 | Lauri Birds |
| RJ Barrett | TOR | Out | Right Hamstring Strain | 07 Dec | 1 | Dr White Slong |
| Pelle Larsson | MIA | Day-To-Day | Right Ankle Sprain | 07 Dec | 1 | Free agent |
| Norman Powell | CHI | Out | Right Hamstring Strain | 07 Dec | 1 | Free agent |
| Karlo Matkovic | NO | Day-To-Day | Left Achilles Soreness | 07 Dec | 1 | Free agent |
| Giannis Antetokounmpo | MIA | Day-To-Day | Left Toe Soreness | 07 Dec | 1 | Dr White Slong |
| Egor Demin | BKN | Day-To-Day | Back | 07 Dec | 1 | Free agent |
| Coby White | CHA | Day-To-Day | Back Soreness | 07 Dec | 1 | **us** |
| Bennedict Mathurin | NO | Day-To-Day | Foot | 07 Dec | 1 | Free agent |
| Julian Reese | NO | Day-To-Day | Right Knee | 06 Dec | 0 | Free agent |
| Jaden Akins | NY | Day-To-Day | Right Ankle | 06 Dec | 0 | — |

## Sources

- ESPN NBA injury feed and box scores (`site.api.espn.com`); ESPN fantasy API, league 423671879 (`kona_player_info`, `mTeam`, `mRoster`, `proTeamSchedules_wl`), read 2026-12-07 04:22 UTC.
