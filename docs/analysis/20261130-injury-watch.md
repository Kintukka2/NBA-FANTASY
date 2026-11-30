# Injury Watch: 30 Nov 2026

- Generated 2026-11-30 05:27 UTC by `council/injury_watch.py`. This is **a report, not a council verdict**.
- **Injuries:** 98 players in ESPN's injury feed. 33 are out more than 7 days (ESPN est.) with a role of 15+ minutes, on 18 teams.
- **Method:** each team's last 10 finished games, re-scored from ESPN's box scores. Each teammate's minutes and FP are split into games without the absentees against games with them, or against ESPN's projection when they have been out all season.
  - *Best placed* means 3+ minutes gained, ordered by FP/g in the games without the absentees.
  - A pickup is a free agent or waiver player getting 18+ minutes in those games.
- **Checks:** no NBA game was in progress. All 1103 pool players' current, projected, L7, L15, L30 and 2026 averages re-score with `scripts/league_scoring.py` to ESPN's totals (0 mismatches).
- **L7 / L15 / L30:** FP/g over the last 7, 15 and 30 days, games in brackets, from ESPN's rolling splits, re-scored with `scripts/league_scoring.py`. **A → B** means `council/gamelog.py` dropped an outlier from that window (a bad game 12+ FP under the next worst, or a short game 10+ minutes under the next fewest); B is the average without it.
- **Games** is games left this week (30 Nov–06 Dec) / next week (07 Dec–13 Dec).
- **ESPN est.** is ESPN's estimated return. The skill adds the reported timeline beside it.

## Pickups for us

Free agents and waiver players getting 18+ minutes and 20+ FP/g since an absence opened their role, best first. Waiver players clear in 24 hours. *Also out* names short-term absences in the same games, which inflate the gain until those players return.

Our five lowest current FP/g: Saddiq Bey 28.3 (L7 22.0), Neemias Queta 28.8 (L7 34.0), Daniss Jenkins 29.1 (L7 25.2), Jalen Duren 33.5 (L7 —), Anthony Black 33.9 (L7 16.3). A pickup at or above **33.9** beats all five.

| Player | NBA | Opening | Games without | Min without | Δ min | FP/g without | Season FP/g | L7 | L15 | L30 | League | Owned | Games |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Aday Mara** (out, ESPN est. back 02 Dec) | OKC | Nikola Topic (13 Dec), Jalen Williams (02 Mar), Cason Wallace (02 Mar), Chet Holmgren (02 Jan) | 3 | 29.0 | +4.3 | **41.7** | 29.5 | — | 47.7 (3) | 35.5 (11) | Waivers | 26% | 3 / 2 |
| **Buddy Hield** | CHI | Caleb Wilson (13 Dec) | 9 | 25.8 | +7.6 | **32.3** | 23.1 | 43.5 (4) | 32.6 (8) | 28.2 (12) | Free agent | 8% | 2 / 3 |
| **Isaiah Joe** | DET | Taurean Prince (26 Dec); also out: Jalen Duren (30 Nov) | 6 | 25.0 | +3.9 | **29.7** | 23.4 | 37.8 (4) | 29.7 (6) | 29.7 (6) | Free agent | 10% | 3 / 1 |
| **Coby White** | CHA | Dennis Schroder (12 Dec), Kon Knueppel (12 Dec) | 9 | 23.6 | +5.6 | **29.3** | 25.0 | 44.3 (3) | 36.5 (6) | 25.0 (11) | Free agent | 63% | 2 / 3 |
| **Alex Caruso** | OKC | Nikola Topic (13 Dec), Jalen Williams (02 Mar), Cason Wallace (02 Mar), Chet Holmgren (02 Jan) | 4 | 24.5 | +6.5 | **29.2** | 24.5 | 37.0 (2) | 28.2 (4) | 22.0 (10) | Free agent | 16% | 3 / 2 |
| **Charles Bassey** | GS | Kristaps Porzingis (02 Jan), Jimmy Butler III (02 Jan); also out: Moses Moody (01 Dec) | 10 | 20.8 | +9.5 | **28.2** | 24.0 | 32.5 (4) | 29.7 (7) | 26.9 (15) | Free agent | 5% | 1 / 3 |
| **Meleek Thomas** | CLE | Nae'Qwan Tomlin (15 Dec) | 10 | 23.4 | — | **28.1** | 25.3 | 25.7 (3) | 24.9 (7) | 25.5 (15) | Free agent | 7% | 3 / 2 |
| **Kris Murray** | MEM | Scotty Pippen Jr. (12 Dec), Cameron Boozer (21 Dec), Jerami Grant (12 Dec), GG Jackson (18 Jan) | 5 | 27.6 | +20.4 | **28.0** | 13.7 | 31.5 (4) | 19.7 (9) | 14.9 (15) | Free agent | 1% | 3 / 1 |
| **Allen Graves** | TOR | RJ Barrett (13 Dec); also out: Kawhi Leonard (03 Dec) | 5 | 30.2 | +15.6 | **27.0** | 16.7 | 18.3 (3) | 23.0 (7) | 15.7 (15) | Free agent | 2% | 2 / 3 |
| **Mo Bamba** | UTAH | Lauri Markkanen (04 Jan), Jaren Jackson Jr. (14 Dec) | 9 | 22.7 | — | **26.8** | 26.7 | 15.3 (3) | 27.4 (7) | 25.9 (14) | Free agent | 9% | 3 / 2 |
| **Jordan Goodwin** | PHX | Mark Williams (03 Feb) | 10 | 21.6 | — | **26.5** | 25.8 | 23.5 (4) | 25.6 (8) | 26.2 (12) | Free agent | 2% | 3 / 2 |
| **Duncan Robinson** (out, ESPN est. back 30 Nov) | DET | Taurean Prince (26 Dec); also out: Jalen Duren (30 Nov) | 2 | 37.5 | +20.5 | **26.0** | 29.8 | — | 13.0 (1) | 30.9 (7) | Free agent | 34% | 3 / 1 |
| **Terrence Shannon Jr.** | MIN | Donte DiVincenzo (03 Jan), Anthony Edwards (21 Dec) | 10 | 25.3 | +4.6 | **24.9** | 22.1 | 24.2 (4) | 25.9 (9) | 21.7 (13) | Free agent | 8% | 3 / 2 |
| **Bennett Stirtz** | OKC | Nikola Topic (13 Dec), Jalen Williams (02 Mar), Cason Wallace (02 Mar), Chet Holmgren (02 Jan) | 7 | 22.9 | +7.5 | **24.6** | 17.2 | 24.0 (4) | 22.1 (7) | 21.3 (15) | Free agent | 1% | 3 / 2 |
| **Toumani Camara** | POR | Vit Krejci (12 Jan), Shaedon Sharpe (02 Mar) | 10 | 32.9 | +3.5 | **24.3** | 24.0 | 23.0 (4) | 21.4 (8) | 22.0 (16) | Free agent | 29% | 3 / 1 |
| **Isaac Okoro** | CHI | Caleb Wilson (13 Dec) | 9 | 31.3 | +8.3 | **24.2** | 16.8 | 17.8 (4) | 23.8 (8) | 19.3 (14) | Free agent | 1% | 2 / 3 |
| **Luguentz Dort** | ATL | CJ McCollum (19 Dec), Mouhamed Gueye (12 Dec); also out: Jock Landale (01 Dec) | 5 | 28.4 | +6.8 | **24.0** | 20.3 | 28.0 (3) | 20.3 (6) | 22.2 (13) | Free agent | 3% | 3 / 1 |
| **Sidy Cissoko** | POR | Vit Krejci (12 Jan), Shaedon Sharpe (02 Mar) | 10 | 28.9 | +12.7 | **23.2** | 20.9 | 27.5 (4) | 25.1 (8) | 21.2 (16) | Free agent | 1% | 3 / 1 |
| **Mikel Brown Jr.** | BKN | Nolan Traore (27 Jan) | 4 | 25.8 | +3.5 | **23.0** | 19.2 | 23.0 (4) | 18.8 (8) | 19.2 (12) | Free agent | 8% | 2 / 3 |
| **Tyrese Proctor** | CLE | Nae'Qwan Tomlin (15 Dec) | 10 | 24.0 | — | **22.8** | 19.6 | 8.0 (3) | 20.7 (7) | 21.9 (15) | Free agent | 3% | 3 / 2 |
| **Christian Anderson** | CHA | Dennis Schroder (12 Dec), Kon Knueppel (12 Dec) | 9 | 20.2 | — | **22.7** | 14.9 | 37.7 (3) | 28.5 (6) | 19.5 (12) | Free agent | 2% | 2 / 3 |
| **Jaxson Hayes** | UTAH | Lauri Markkanen (04 Jan), Jaren Jackson Jr. (14 Dec) | 7 | 21.4 | +4.6 | **22.4** | 25.4 | 12.0 (3) | 21.0 (5) | 22.7 (13) | Free agent | 9% | 3 / 2 |
| **Quenton Jackson** (day to day, ESPN est. back 01 Dec) | IND | Johnny Furphy (13 Dec), Tyrese Haliburton (13 Dec), Ben Sheppard (02 Jan) | 9 | 21.8 | — | **21.9** | 22.6 | 16.7 (3) | 22.3 (6) | 25.0 (14) | Free agent | 3% | 2 / 3 |
| **Nic Claxton** | CHI | Caleb Wilson (13 Dec) | 7 | 22.9 | +6.9 | **21.6** | 23.2 | 23.0 (3) | 22.7 (6) | 23.2 (9) | Free agent | 37% | 2 / 3 |
| **Svi Mykhailiuk** (out, ESPN est. back 01 Dec) | UTAH | Lauri Markkanen (04 Jan), Jaren Jackson Jr. (14 Dec) | 9 | 25.3 | — | **20.7** | 13.8 | 26.7 (3) | 25.4 (7) | 15.1 (15) | Free agent | 1% | 3 / 2 |
| **Javonte Green** | DET | Taurean Prince (26 Dec); also out: Jalen Duren (30 Nov) | 9 | 22.0 | +10.0 | **20.7** | 17.3 | 22.8 (4) | 20.9 (8) | 18.1 (14) | Free agent | 1% | 3 / 1 |

## Injured and available, back soon

Free agents and waiver players ESPN expects back within 14 days, worth 25+ FP/g on their current, projected or last-season average.

- **Our IR slot:** taken by Kawhi Leonard. A stash costs a bench spot until it frees up.

| Player | NBA | Injury | ESPN est. | Days | Current FP/g | L7 | L15 | L30 | Projected | 2026 | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Kevin Porter Jr.** | ORL | Not Injury Related | 02 Dec | 2 | — | — | — | — | 33.1 | 44.1 | Free agent | 38% | 2 / 2 |
| **Zach Edey** | MEM | Left Ankle Soreness | 01 Dec | 1 | 24.2 | 22.0 (3) | 26.5 (6) | 23.3 (12) | 33.2 | 39.5 | Free agent | 39% | 3 / 1 |
| **Dejounte Murray** | NO | Ankle | 07 Dec | 7 | 30.6 | — | — | 20.8 (5) | 39.0 | 36.5 | Free agent | 71% | 2 / 3 |
| **Jaren Jackson Jr.** | UTAH | Right Knee | 14 Dec | 14 | 27.0 | — | — | — | 38.1 | 35.9 | Free agent | 55% | 3 / 2 |
| **Norman Powell** | CHI | Right Hamstring Strain | 01 Dec | 1 | 30.1 | — | 33.2 (4) | 28.8 (8) → 32.3 (7) | 36.0 | 33.0 | Free agent | 74% | 2 / 3 |
| **Kon Knueppel** | CHA | Left Hamstring Strain | 12 Dec | 12 | -2.0 | — | — | -2.0 (1) | 35.2 | 34.1 | Free agent | 76% | 2 / 3 |
| **Caleb Wilson** | CHI | Right Hand | 13 Dec | 13 | 34.9 | — | — | 31.4 (5) | 34.9 | — | Free agent | 77% | 2 / 3 |
| **Julian Reese** | NO | Right Knee | 01 Dec | 1 | 4.3 | — | 0.0 (1) | 4.3 (6) | — | 33.8 | Free agent | 0% | 2 / 3 |
| **Zach LaVine** | SAC | Right Knee Soreness | 30 Nov | 0 | 32.6 | 32.0 (1) | 32.2 (4) | 29.4 (11) | 32.0 | 28.3 | Waivers | 79% | 3 / 2 |
| **Scotty Pippen Jr.** | MEM | Back Soreness | 12 Dec | 12 | 14.2 | — | — | — | 30.6 | 27.1 | Free agent | 7% | 3 / 1 |
| **Mitchell Robinson** | BOS | Illness | 30 Nov | 0 | 18.6 | — | 15.7 (3) | 19.2 (10) | 30.3 | 28.2 | Free agent | 9% | 3 / 1 |
| **Tobias Harris** | SA | Left Calf Strain | 03 Dec | 3 | — | — | — | — | 30.1 | 28.0 | Free agent | 39% | 3 / 1 |
| **Duncan Robinson** | DET | Left Quadriceps Strain | 30 Nov | 0 | 29.8 | — | 13.0 (1) | 30.9 (7) | 21.6 | 23.1 | Free agent | 34% | 3 / 1 |
| **Aday Mara** | OKC | Right Lower Leg Bruise | 02 Dec | 2 | 29.5 | — | 47.7 (3) | 35.5 (11) | — | — | Waivers | 26% | 3 / 2 |
| **Daniel Gafford** | DAL | Right Shoulder Stinger | 30 Nov | 0 | 28.6 | 31.0 (3) | 27.7 (7) | 27.4 (14) | 29.3 | 28.2 | Free agent | 37% | 3 / 0 |
| **Dominick Barlow** | PHI | Back | 01 Dec | 1 | 29.2 | 31.0 (3) | 29.2 (4) | 29.2 (4) | — | 22.0 | Free agent | 3% | 3 / 1 |
| **Jerami Grant** | MEM | Left Calf | 12 Dec | 12 | 20.3 | — | 14.3 (3) → 20.5 (2) | 21.4 (10) → 23.6 (9) | 27.0 | 28.8 | Free agent | 7% | 3 / 1 |
| **Myles Turner** | MIL | Right Knee Sprain | 02 Dec | 2 | 28.2 | 32.0 (4) | 31.0 (7) | 30.4 (14) | 28.4 | 28.6 | Free agent | 46% | 3 / 2 |
| **Maxime Raynaud** | SAC | Right Knee Dislocated | 02 Dec | 2 | — | — | — | — | — | 28.1 | Free agent | 2% | 3 / 2 |
| **Bennedict Mathurin** | NO | Left Foot Plantar Fasciitis | 30 Nov | 0 | 8.8 | — | — | 5.0 (7) | 25.1 | 27.6 | Free agent | 6% | 2 / 3 |
| **Dereck Lively II** | DAL | Right Foot Surgery | 02 Dec | 2 | — | — | — | — | 27.4 | 21.3 | Free agent | 4% | 3 / 0 |
| **Robert Williams III** | POR | Illness | 01 Dec | 1 | 24.0 | 24.0 (3) | 22.0 (6) | 22.4 (13) | 26.9 | 26.6 | Free agent | 4% | 3 / 1 |
| **Jock Landale** | ATL | Right Toe Sprain | 01 Dec | 1 | 16.8 | — | — | 12.0 (3) → 18.0 (2) | — | 25.8 | Free agent | 0% | 3 / 1 |
| **Bradley Beal** | LAC | Right Knee Inflammation | 06 Dec | 6 | — | — | — | — | 25.6 | 10.5 | Free agent | 1% | 3 / 2 |

## Yet to play this season

Injured players with no game yet this season, worth 25+ FP/g on ESPN's projection or last season, by expected return. None has played this season, so none has an L7, L15 or L30. Their value is last season and the projection. Our five-lowest floor is 33.9.

| Player | NBA | Injury | ESPN est. | Days | Projected FP/g (min) | 2026 FP/g (GP) | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---|---:|---|
| **Dereck Lively II** | DAL | Right Foot Surgery | 02 Dec | 2 | 27.4 (23.6) | 21.3 (7) | Free agent | 4% | 3 / 0 |
| **Kevin Porter Jr.** | ORL | Not Injury Related | 02 Dec | 2 | 33.1 (26.8) | 44.1 (38) | Free agent | 38% | 2 / 2 |
| **Maxime Raynaud** | SAC | Right Knee Dislocated | 02 Dec | 2 | — (—) | 28.1 (74) | Free agent | 2% | 3 / 2 |
| **Tobias Harris** | SA | Left Calf Strain | 03 Dec | 3 | 30.1 (30.5) | 28.0 (63) | Free agent | 39% | 3 / 1 |
| **Bradley Beal** | LAC | Right Knee Inflammation | 06 Dec | 6 | 25.6 (25.3) | 10.5 (6) | Free agent | 1% | 3 / 2 |
| **Jimmy Butler III** | GS | Right Knee Surgery | 02 Jan | 33 | 38.8 (32.4) | 41.6 (38) | Free agent | 27% | 1 / 3 |
| **Kristaps Porzingis** | GS | Illness | 02 Jan | 33 | 36.9 (27.7) | 32.3 (32) | Free agent | 31% | 1 / 3 |
| **Donte DiVincenzo** | MIN | Right Achilles Surgery | 03 Jan | 34 | 23.0 (24.1) | 29.4 (82) | Free agent | 2% | 3 / 2 |
| **Mark Williams** | PHX | Left Shoulder Surgery | 03 Feb | 65 | 31.0 (24.9) | 31.9 (60) | Free agent | 5% | 3 / 2 |
| **Shaedon Sharpe** | POR | Right Knee Surgery | 02 Mar | 92 | 24.8 (25.4) | 31.2 (50) | Free agent | 6% | 3 / 1 |

## Our injured players

- **Jalen Duren** (DET): Out, Right Hamstring Strain; ESPN est. back 30 Nov.
- **Cade Cunningham** (DET): Out, Knee; ESPN est. back 30 Nov.
- **Kawhi Leonard** (TOR): Out, Left Knee Inflammation; ESPN est. back 03 Dec.

## Who takes the minutes, team by team

### MEM

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Cameron Boozer | Right Ankle Sprain | 21 Dec | 31.7 | 38.9 | Free agent |
| Jerami Grant | Left Calf | 12 Dec | 29.8 | 20.3 | Free agent |
| Scotty Pippen Jr. | Back Soreness | 12 Dec | 25.1 | 14.2 | Free agent |
| GG Jackson | Left Foot Surgery | 18 Jan | 23.0 | 12.4 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Kris Murray | PF | 5 | 27.6 | +20.4 | 4 | **28.0** | 7.6 | 31.5 (4) | 19.7 (9) | 14.9 (15) | Free agent | 1% |
| Jahmai Mashack | SG | 3 | 15.0 | +4.2 | 1 | **12.3** | 5.5 | 13.0 (2) | 8.4 (7) | 6.9 (10) | Free agent | 0% |
| Lawson Lovering | C | 2 | 16.5 | — | 1 | **8.0** | — | 8.0 (2) | 8.0 (2) | 5.2 (4) | Free agent | 0% |

### OKC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jalen Williams | Left Leg Fracture | 02 Mar | 32.8 | 26.3 | Free agent |
| Chet Holmgren | Right Knee | 02 Jan | 30.0 | 40.0 | Free agent |
| Cason Wallace | Left Shoulder Surgery | 02 Mar | 26.6 | 18.7 | Free agent |
| Nikola Topic | Left Hip Strain | 13 Dec | 16.1 | 5.7 | Free agent |

Last 10 games: 7 game(s) without them, 3 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Aday Mara (out, ESPN est. back 02 Dec) | C | 3 | 29.0 | +4.3 | 2 | **41.7** | 34.3 | — | 47.7 (3) | 35.5 (11) | Waivers | 26% |
| Isaiah Hartenstein | C | 7 | 28.9 | +3.9 | 7 | **32.7** | 40.3 | 30.0 (4) | 29.3 (7) | 33.2 (15) | Melbourne poopoo | 63% |
| Alex Caruso | PG/SG | 4 | 24.5 | +6.5 | 1 | **29.2** | 17.7 | 37.0 (2) | 28.2 (4) | 22.0 (10) | Free agent | 16% |
| Bennett Stirtz | PG | 7 | 22.9 | +7.5 | 2 | **24.6** | 10.0 | 24.0 (4) | 22.1 (7) | 21.3 (15) | Free agent | 1% |
| Micah Peavy | SF | 7 | 20.9 | +7.9 | 4 | **11.7** | 14.0 | 18.2 (4) | 15.3 (6) | 13.0 (13) | Free agent | 0% |

### IND

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Tyrese Haliburton | Left Hamstring Strain | 13 Dec | 33.1 | 53.2 | Lauri Birds |
| Ben Sheppard | Left Knee | 02 Jan | 21.4 | 5.0 | Free agent |
| Johnny Furphy | Right Knee Surgery | 13 Dec | 18.3 | 14.2 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Quenton Jackson (day to day, ESPN est. back 01 Dec) | PG/SG | 9 | 21.8 | — | 2 | **21.9** | — | 16.7 (3) | 22.3 (6) | 25.0 (14) | Free agent | 3% |
| Jalen Slawson | SF | 9 | 14.4 | — | 0 | **21.7** | — | 28.5 (4) | 26.1 (7) | 19.9 (14) | Free agent | 1% |
| Braden Smith | PG | 6 | 17.0 | — | 2 | **14.0** | — | 9.7 (3) | 16.0 (5) | 16.3 (11) | Free agent | 0% |

### MIN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Anthony Edwards | Right Knee Surgery | 21 Dec | 35.8 | 52.5 | Melbourne poopoo |
| Donte DiVincenzo | Right Achilles Surgery | 03 Jan | 30.5 | 29.4 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Ayo Dosunmu | PG/SG | 10 | 33.5 | +4.1 | 10 | **38.0** | 30.4 | 50.2 (4) | 38.8 (9) | 40.0 (16) | Cream Abdul-Yammar | 85% |
| Jonathan Kuminga | SF/PF | 9 | 32.2 | +4.9 | 9 | **26.3** | 26.3 | 24.5 (4) | 25.2 (8) | 25.5 (15) | Dr White Slong | 61% |
| Terrence Shannon Jr. | SG | 10 | 25.3 | +4.6 | 2 | **24.9** | 14.9 | 24.2 (4) | 25.9 (9) | 21.7 (13) | Free agent | 8% |
| Joan Beringer | C | 10 | 17.6 | — | 0 | **20.4** | — | 22.8 (4) | 19.0 (9) | 19.4 (16) | Free agent | 2% |

### UTAH

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Lauri Markkanen | Right Hand Fracture | 04 Jan | 34.4 | 32.5 | Free agent |
| Jaren Jackson Jr. | Right Knee | 14 Dec | 31.4 | 27.0 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Mo Bamba | C | 9 | 22.7 | — | 4 | **26.8** | — | 15.3 (3) | 27.4 (7) | 25.9 (14) | Free agent | 9% |
| Jaxson Hayes | C | 7 | 21.4 | +4.6 | 4 | **22.4** | 16.5 | 12.0 (3) | 21.0 (5) | 22.7 (13) | Free agent | 9% |
| Svi Mykhailiuk (out, ESPN est. back 01 Dec) | SG | 9 | 25.3 | — | 0 | **20.7** | — | 26.7 (3) | 25.4 (7) | 15.1 (15) | Free agent | 1% |
| Josh Green | SG | 10 | 22.0 | +3.7 | 9 | **12.6** | 11.4 | 9.0 (4) | 15.0 (8) | 10.8 (16) | Free agent | 0% |
| Josh Okogie | SF | 10 | 17.3 | — | 1 | **11.9** | — | 6.2 (4) | 11.5 (8) | 11.8 (16) | Free agent | 0% |

### CHA

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Kon Knueppel | Left Hamstring Strain | 12 Dec | 34.2 | -2.0 | Free agent |
| Dennis Schroder | Left Hamstring Strain | 12 Dec | 30.0 | 19.1 | Free agent |

Last 10 games: 9 game(s) without them, 1 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Moussa Diabate | PF/C | 6 | 33.2 | +4.2 | 6 | **40.8** | 15.0 | 46.5 (2) | 43.8 (5) | 37.9 (10) | Team Nic Kerr | 53% |
| Coby White | PG/SG | 9 | 23.6 | +5.6 | 9 | **29.3** | 8.0 | 44.3 (3) | 36.5 (6) | 25.0 (11) | Free agent | 63% |
| Brandon Miller | SG/SF | 7 | 29.3 | +3.3 | 7 | **24.9** | 2.0 | 26.7 (3) | 27.0 (6) | 25.3 (11) | Matt Wright's Foxies | 86% |
| Christian Anderson | PG | 9 | 20.2 | — | 0 | **22.7** | — | 37.7 (3) | 28.5 (6) | 19.5 (12) | Free agent | 2% |
| Tidjane Salaun | PF | 8 | 13.1 | +3.1 | 0 | **9.8** | 13.0 | 11.0 (2) | 6.6 (5) | 10.8 (12) | Free agent | 0% |

### GS

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jimmy Butler III | Right Knee Surgery | 02 Jan | 32.4 | 41.6 | Free agent |
| Kristaps Porzingis | Illness | 02 Jan | 27.7 | 32.3 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

Also out in those games, so part of the gain is theirs: Moses Moody (left knee surgery; ESPN est. 01 Dec).

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Yaxel Lendeborg | SF/PF | 10 | 31.6 | +3.0 | 10 | **34.6** | 33.7 | 35.2 (4) | 36.6 (7) | 35.6 (15) | **us** | 96% |
| Charles Bassey | C | 10 | 20.8 | +9.5 | 6 | **28.2** | 14.5 | 32.5 (4) | 29.7 (7) | 26.9 (15) | Free agent | 5% |
| Will Richard | SG/SF | 9 | 21.2 | — | 1 | **16.7** | — | 8.0 (4) | 17.4 (7) | 15.2 (14) | Free agent | 0% |
| LJ Cryer | PG | 8 | 16.2 | — | 2 | **14.6** | — | 4.0 (2) | 8.2 (5) | 9.8 (12) | Free agent | 0% |
| Gary Payton II | SG | 8 | 15.0 | — | 0 | **13.5** | — | 15.2 (4) | 15.3 (7) | 12.8 (13) | Free agent | 0% |

### POR

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Shaedon Sharpe | Right Knee Surgery | 02 Mar | 29.4 | 31.2 | Free agent |
| Vit Krejci | Left Ankle | 12 Jan | 25.7 | 7.0 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Toumani Camara | SF/PF | 10 | 32.9 | +3.5 | 10 | **24.3** | 23.8 | 23.0 (4) | 21.4 (8) | 22.0 (16) | Free agent | 29% |
| Sidy Cissoko | SG | 10 | 28.9 | +12.7 | 10 | **23.2** | 10.6 | 27.5 (4) | 25.1 (8) | 21.2 (16) | Free agent | 1% |
| Jayson Kent | PF | 8 | 13.0 | — | 2 | **7.8** | — | 6.3 (3) | 8.0 (7) | 8.2 (9) | Free agent | 0% |

### ATL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| CJ McCollum | Left Calf Strain | 19 Dec | 30.2 | 28.9 | Free agent |
| Mouhamed Gueye | Left Foot Fracture | 12 Dec | 15.4 | 15.3 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them.

Also out in those games, so part of the gain is theirs: Jock Landale (right toe sprain; ESPN est. 01 Dec).

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Dyson Daniels | PG/SG | 5 | 35.4 | +3.4 | 5 | **50.0** | 47.8 | 50.7 (3) | 47.2 (6) | 45.5 (13) | Snow Time Lakers | 97% |
| Luguentz Dort | SG/SF | 5 | 28.4 | +6.8 | 0 | **24.0** | 21.6 | 28.0 (3) | 20.3 (6) | 22.2 (13) | Free agent | 3% |
| Kingston Flemings | PG/SG | 3 | 27.3 | +4.1 | 3 | **16.0** | 16.2 | 16.0 (3) | 16.0 (3) | 19.7 (9) | Free agent | 4% |
| Zuby Ejiofor | PF | 5 | 16.2 | +3.9 | 0 | **13.2** | 17.0 | 15.0 (3) | 13.0 (6) | 15.6 (11) | Free agent | 0% |

### WSH

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jamir Watkins | Left Knee Surgery | 02 Apr | 20.6 | 19.4 | Free agent |
| Justin Champagnie | Right Foot | 25 Feb | 20.0 | 25.0 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| AJ Dybantsa | SF | 10 | 36.2 | +4.0 | 10 | **33.3** | 32.9 | 35.7 (3) | 38.4 (7) | 31.5 (15) | Dr White Slong | 87% |
| Kyshawn George | SG/SF | 10 | 34.7 | +5.3 | 10 | **33.2** | 30.2 | 38.7 (3) | 35.9 (7) | 36.9 (15) | Snow Time Lakers | 82% |

### TOR

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| RJ Barrett | Right Hamstring Strain | 13 Dec | 34.1 | 36.4 | Dr White Slong |

Last 10 games: 5 game(s) without them, 5 with them.

Also out in those games, so part of the gain is theirs: Kawhi Leonard (left knee inflammation; ESPN est. 03 Dec).

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Jakob Poeltl | C | 5 | 30.2 | +5.6 | 5 | **38.6** | 26.6 | 39.3 (3) | 33.1 (7) | 34.3 (13) | Snow Time Lakers | 41% |
| Allen Graves | SF | 5 | 30.2 | +15.6 | 4 | **27.0** | 12.6 | 18.3 (3) | 23.0 (7) | 15.7 (15) | Free agent | 2% |
| Jamison Battle | SF | 5 | 22.0 | +3.2 | 1 | **19.8** | 14.8 | 15.7 (3) | 14.1 (7) | 15.9 (15) | Free agent | 0% |

### CHI

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Caleb Wilson | Right Hand | 13 Dec | 32.1 | 34.9 | Free agent |

Last 10 games: 9 game(s) without them, 1 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Josh Giddey (day to day, ESPN est. back 01 Dec) | PG/SG | 8 | 29.6 | +4.6 | 8 | **41.9** | 11.0 | 51.0 (3) | 38.1 (7) | 37.3 (13) | Cream Abdul-Yammar | 94% |
| Buddy Hield | SG/SF | 9 | 25.8 | +7.6 | 4 | **32.3** | 16.9 | 43.5 (4) | 32.6 (8) | 28.2 (12) | Free agent | 8% |
| 4898010 |  | 1 | 22.0 | +20.0 | 0 | **31.0** | 11.0 | — | — | — | — | 0% |
| Isaac Okoro | SG/SF | 9 | 31.3 | +8.3 | 9 | **24.2** | 6.0 | 17.8 (4) | 23.8 (8) | 19.3 (14) | Free agent | 1% |
| Nic Claxton | C | 7 | 22.9 | +6.9 | 2 | **21.6** | 34.0 | 23.0 (3) | 22.7 (6) | 23.2 (9) | Free agent | 37% |

### BKN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Nolan Traore | Right Hamstring Strain | 27 Jan | 25.0 | 24.9 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Mikel Brown Jr. | PG | 4 | 25.8 | +3.5 | 4 | **23.0** | 14.5 | 23.0 (4) | 18.8 (8) | 19.2 (12) | Free agent | 8% |
| Keon Ellis | SG/SF | 5 | 21.2 | +8.6 | 0 | **16.6** | 11.2 | 13.0 (4) | 11.8 (8) | 12.6 (14) | Free agent | 1% |
| 4702670 |  | 4 | 15.5 | — | 0 | **14.5** | — | — | — | — | — | 0% |
| Chaney Johnson | SF | 2 | 13.5 | +5.0 | 0 | **14.0** | 5.8 | 14.0 (1) | 8.8 (4) | 8.6 (11) | Free agent | 0% |

### PHX

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Mark Williams | Left Shoulder Surgery | 03 Feb | 24.9 | 31.9 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Jordan Goodwin | PG/SG | 10 | 21.6 | — | 0 | **26.5** | — | 23.5 (4) | 25.6 (8) | 26.2 (12) | Free agent | 2% |

### DET

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Taurean Prince | Right Knee Surgery | 26 Dec | 23.6 | 5.3 | Free agent |

Last 10 games: 9 game(s) without them, 1 with them.

Also out in those games, so part of the gain is theirs: Jalen Duren (right hamstring strain; ESPN est. 30 Nov).

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Ausar Thompson | SF/PF | 9 | 33.1 | +15.1 | 9 | **47.2** | 45.0 | 45.8 (4) | 45.8 (8) | 43.1 (14) | Lauri Birds | 86% |
| Isaiah Joe | SG | 6 | 25.0 | +3.9 | 1 | **29.7** | 20.1 | 37.8 (4) | 29.7 (6) | 29.7 (6) | Free agent | 10% |
| Duncan Robinson (out, ESPN est. back 30 Nov) | SG/SF | 2 | 37.5 | +20.5 | 2 | **26.0** | 13.0 | — | 13.0 (1) | 30.9 (7) | Free agent | 34% |
| Javonte Green | SF | 9 | 22.0 | +10.0 | 3 | **20.7** | 5.0 | 22.8 (4) | 20.9 (8) | 18.1 (14) | Free agent | 1% |
| Elijah Harkless | SG | 5 | 14.2 | +12.2 | 0 | **17.4** | -1.0 | 21.7 (3) | 14.3 (6) | 14.3 (6) | Free agent | 0% |

### LAC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jordan Miller | Left Shoulder Surgery | 02 Mar | 22.0 | 20.4 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

Also out in those games, so part of the gain is theirs: Bradley Beal (right knee inflammation; ESPN est. 06 Dec).

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Yanic Konan Niederhauser (out, ESPN est. back 01 Dec) | C | 5 | 12.6 | — | 0 | **9.8** | — | 5.0 (3) | 9.8 (5) | 9.8 (5) | Free agent | 0% |
| Kobe Sanders | SG | 10 | 13.8 | — | 0 | **9.3** | — | 2.5 (4) | 7.5 (8) | 12.8 (15) | Free agent | 0% |

### SAC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Ben Simmons | Right Achilles Surgery | 01 Oct | 21.2 | — | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

Also out in those games, so part of the gain is theirs: Maxime Raynaud (right knee dislocated; ESPN est. 02 Dec).

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Darius Acuff Jr. | PG | 10 | 36.6 | +6.0 | 10 | **36.5** | 30.4 | 29.3 (3) | 32.9 (7) | 39.1 (14) | Team Nic Kerr | 92% |
| De'Andre Hunter | SF/PF | 9 | 36.3 | +8.7 | 9 | **28.4** | 23.9 | 23.0 (3) → 38.0 (2) | 28.8 (6) → 36.0 (5) | 25.2 (12) → 28.1 (11) | Lauri Birds | 23% |
| Leaky Black | SF | 10 | 17.1 | — | 0 | **15.2** | — | 13.0 (3) | 16.7 (7) | 18.7 (13) | Free agent | 0% |
| Dylan Cardwell | C | 10 | 14.3 | — | 2 | **13.0** | — | 8.0 (3) | 10.1 (7) | 14.4 (12) | Free agent | 0% |
| Emanuel Sharp | SG | 10 | 16.5 | — | 2 | **10.5** | — | 11.7 (3) | 10.7 (7) | 11.5 (14) | Free agent | 0% |

### CLE

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Nae'Qwan Tomlin | Back | 15 Dec | 15.7 | 15.5 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Meleek Thomas | SG | 10 | 23.4 | — | 1 | **28.1** | — | 25.7 (3) | 24.9 (7) | 25.5 (15) | Free agent | 7% |
| Tyrese Proctor | SG | 10 | 24.0 | — | 4 | **22.8** | — | 8.0 (3) | 20.7 (7) | 21.9 (15) | Free agent | 3% |
| Craig Porter Jr. | PG/SG | 5 | 16.0 | — | 0 | **19.2** | — | — | 20.3 (3) | 12.7 (10) | Free agent | 0% |
| Mario Hezonja | SF | 10 | 16.3 | — | 2 | **18.2** | — | 5.3 (3) | 21.3 (7) | 19.9 (15) | Free agent | 1% |
| Norchad Omier | PF | 6 | 13.7 | — | 0 | **18.2** | — | 14.0 (1) | 20.4 (5) | 16.1 (7) | Free agent | 0% |

## Every injury

All 98 players in ESPN's injury feed, longest expected absence first.

| Player | NBA | Status | Injury | ESPN est. | Days | League |
|---|---|---|---|---|---:|---|
| Ben Simmons | SAC | Out | Right Achilles Surgery | 01 Oct | 305 | Free agent |
| Ariel Hukporti | PHI | Out | Right Achilles Surgery | 01 Oct | 305 | Free agent |
| Henri Veesaar | ATL | Out | Right Knee | 01 Jul | 213 | Free agent |
| Jamir Watkins | WSH | Out | Left Knee Surgery | 02 Apr | 123 | Free agent |
| Asa Newell | ATL | Out | Left Toe | 17 Mar | 107 | Free agent |
| Shaedon Sharpe | POR | Out | Right Knee Surgery | 02 Mar | 92 | Free agent |
| Jordan Miller | LAC | Out | Left Shoulder Surgery | 02 Mar | 92 | Free agent |
| Jalen Williams | OKC | Out | Left Leg Fracture | 02 Mar | 92 | Free agent |
| Cason Wallace | OKC | Out | Left Shoulder Surgery | 02 Mar | 92 | Free agent |
| Justin Champagnie | WSH | Out | Right Foot | 25 Feb | 87 | Free agent |
| Mark Williams | PHX | Out | Left Shoulder Surgery | 03 Feb | 65 | Free agent |
| Thomas Sorber | OKC | Out | Knee | 31 Jan | 62 | Free agent |
| Nolan Traore | BKN | Out | Right Hamstring Strain | 27 Jan | 58 | Free agent |
| GG Jackson | MEM | Out | Left Foot Surgery | 18 Jan | 49 | Free agent |
| Vit Krejci | POR | Out | Left Ankle | 12 Jan | 43 | Free agent |
| Lauri Markkanen | UTAH | Out | Right Hand Fracture | 04 Jan | 35 | Free agent |
| Donte DiVincenzo | MIN | Out | Right Achilles Surgery | 03 Jan | 34 | Free agent |
| Kristaps Porzingis | GS | Out | Illness | 02 Jan | 33 | Free agent |
| Jimmy Butler III | GS | Out | Right Knee Surgery | 02 Jan | 33 | Free agent |
| Chet Holmgren | OKC | Out | Right Knee | 02 Jan | 33 | Free agent |
| Ben Sheppard | IND | Out | Left Knee | 02 Jan | 33 | Free agent |
| Taurean Prince | DET | Out | Right Knee Surgery | 26 Dec | 26 | Free agent |
| Cameron Boozer | MEM | Out | Right Ankle Sprain | 21 Dec | 21 | Free agent |
| Anthony Edwards | MIN | Out | Right Knee Surgery | 21 Dec | 21 | Melbourne poopoo |
| CJ McCollum | ATL | Out | Left Calf Strain | 19 Dec | 19 | Free agent |
| Nae'Qwan Tomlin | CLE | Out | Back | 15 Dec | 15 | Free agent |
| Felix Okpara | WSH | Suspension | Suspension | 15 Dec | 15 | Free agent |
| Sergio de Larrea | DAL | Out | Right Knee Strain | 14 Dec | 14 | Free agent |
| Jaren Jackson Jr. | UTAH | Out | Right Knee | 14 Dec | 14 | Free agent |
| Tyrese Haliburton | IND | Out | Left Hamstring Strain | 13 Dec | 13 | Lauri Birds |
| RJ Barrett | TOR | Out | Right Hamstring Strain | 13 Dec | 13 | Dr White Slong |
| Nikola Topic | OKC | Out | Left Hip Strain | 13 Dec | 13 | Free agent |
| Johnny Furphy | IND | Out | Right Knee Surgery | 13 Dec | 13 | Free agent |
| Ebuka Okorie | DET | Out | Left Oblique Strain | 13 Dec | 13 | Free agent |
| Caleb Wilson | CHI | Out | Right Hand | 13 Dec | 13 | Free agent |
| Scotty Pippen Jr. | MEM | Out | Back Soreness | 12 Dec | 12 | Free agent |
| Mouhamed Gueye | ATL | Out | Left Foot Fracture | 12 Dec | 12 | Free agent |
| Kon Knueppel | CHA | Out | Left Hamstring Strain | 12 Dec | 12 | Free agent |
| Jerami Grant | MEM | Out | Left Calf | 12 Dec | 12 | Free agent |
| Dennis Schroder | CHA | Out | Left Hamstring Strain | 12 Dec | 12 | Free agent |
| Jaylen Clark | MIN | Out | Right Hamstring Strain | 10 Dec | 10 | Free agent |
| Stephen Curry | GS | Out | Right Abdomen | 07 Dec | 7 | Lauri Birds |
| Dejounte Murray | NO | Out | Ankle | 07 Dec | 7 | Free agent |
| Paolo Banchero | ORL | Out | Right Ankle Sprain | 06 Dec | 6 | Dr White Slong |
| Noah Penda | ORL | Out | Right Hamstring Strain | 06 Dec | 6 | Free agent |
| Jonathan Isaac | ORL | Out | Left Knee | 06 Dec | 6 | Free agent |
| Izaiyah Nelson | ORL | Out | Left Ankle Surgery | 06 Dec | 6 | Free agent |
| Bradley Beal | LAC | Out | Right Knee Inflammation | 06 Dec | 6 | Free agent |
| Chris Youngblood | POR | Out | Right Heel Bruise | 05 Dec | 5 | Free agent |
| Tarik Biberovic | DAL | Out | Right Heel Inflammation | 04 Dec | 4 | Free agent |
| Rocco Zikarsky | MIN | Day-To-Day | Left Ankle Sprain | 04 Dec | 4 | Free agent |
| Tobias Harris | SA | Out | Left Calf Strain | 03 Dec | 3 | Free agent |
| Reece Beekman | WSH | Out | Shoulder | 03 Dec | 3 | Free agent |
| Kawhi Leonard | TOR | Out | Left Knee Inflammation | 03 Dec | 3 | **us** |
| Jayden Quaintance | SA | Out | Right Knee Surgery | 03 Dec | 3 | Free agent |
| Tobi Lawal | DAL | Out | Right Groin Strain | 02 Dec | 2 | Free agent |
| Myles Turner | MIL | Out | Right Knee Sprain | 02 Dec | 2 | Free agent |
| Moritz Wagner | BKN | Out | Left Knee Soreness | 02 Dec | 2 | Free agent |
| Maxime Raynaud | SAC | Out | Right Knee Dislocated | 02 Dec | 2 | Free agent |
| Kevin Porter Jr. | ORL | Out | Not Injury Related | 02 Dec | 2 | Free agent |
| Jaylin Williams | OKC | Out | Back Spasms | 02 Dec | 2 | Free agent |
| Dereck Lively II | DAL | Out | Right Foot Surgery | 02 Dec | 2 | Free agent |
| Aday Mara | OKC | Out | Right Lower Leg Bruise | 02 Dec | 2 | Waivers |
| Zach Edey | MEM | Out | Left Ankle Soreness | 01 Dec | 1 | Free agent |
| Yanic Konan Niederhauser | LAC | Out | Right Toe Soreness | 01 Dec | 1 | Free agent |
| Yang Hansen | POR | Out | Left Ankle Sprain | 01 Dec | 1 | Free agent |
| Svi Mykhailiuk | UTAH | Out | Left Calf Strain | 01 Dec | 1 | Free agent |
| Steven Adams | HOU | Out | Right Knee | 01 Dec | 1 | Free agent |
| Robert Williams III | POR | Out | Illness | 01 Dec | 1 | Free agent |
| Richie Saunders | MEM | Out | Right Knee Surgery | 01 Dec | 1 | Free agent |
| Quenton Jackson | IND | Day-To-Day | Personal | 01 Dec | 1 | Free agent |
| Norman Powell | CHI | Out | Right Hamstring Strain | 01 Dec | 1 | Free agent |
| Moses Moody | GS | Out | Left Knee Surgery | 01 Dec | 1 | Free agent |
| LeBron James | PHI | Day-To-Day | Back | 01 Dec | 1 | Cream Abdul-Yammar |
| LaMelo Ball | MIN | Out | Left Ankle | 01 Dec | 1 | Cream Abdul-Yammar |
| Julian Reese | NO | Day-To-Day | Right Knee | 01 Dec | 1 | Free agent |
| Josh Hart | NY | Out | Left Calf | 01 Dec | 1 | Dr White Slong |
| Josh Giddey | CHI | Day-To-Day | Right Ankle Soreness | 01 Dec | 1 | Cream Abdul-Yammar |
| Joel Embiid | PHI | Day-To-Day | Right Foot Plantar Fasciitis | 01 Dec | 1 | Dr White Slong |
| Jock Landale | ATL | Out | Right Toe Sprain | 01 Dec | 1 | Free agent |
| Jaylen Brown | PHI | Day-To-Day | Left Hamstring | 01 Dec | 1 | Snow Time Lakers |
| Evan Mobley | CLE | Out | Left Toe Sprain | 01 Dec | 1 | Matt Wright's Foxies |
| Dominick Barlow | PHI | Day-To-Day | Back | 01 Dec | 1 | Free agent |
| Deni Avdija | POR | Day-To-Day | Right Leg | 01 Dec | 1 | Snow Time Lakers |
| Dean Wade | PHI | Day-To-Day | Hamstring | 01 Dec | 1 | Free agent |
| Damian Lillard | POR | Out | Right Calf Soreness | 01 Dec | 1 | Matt Wright's Foxies |
| Andre Drummond | NY | Out | Concussion | 01 Dec | 1 | Free agent |
| Zion Williamson | NO | Out | Left Thigh | 30 Nov | 0 | Melbourne poopoo |
| Zach LaVine | SAC | Out | Right Knee Soreness | 30 Nov | 0 | Waivers |
| Tristan Vukcevic | WSH | Out | Left Hip Pinched Nerve | 30 Nov | 0 | Free agent |
| Spencer Jones | DEN | Day-To-Day | Left Thumb Sprain | 30 Nov | 0 | Free agent |
| Mitchell Robinson | BOS | Out | Illness | 30 Nov | 0 | Free agent |
| Jalen Duren | DET | Out | Right Hamstring Strain | 30 Nov | 0 | **us** |
| Duncan Robinson | DET | Out | Left Quadriceps Strain | 30 Nov | 0 | Free agent |
| Daniel Gafford | DAL | Day-To-Day | Right Shoulder Stinger | 30 Nov | 0 | Free agent |
| Caleb Martin | DAL | Day-To-Day | Left Ankle Sprain | 30 Nov | 0 | Free agent |
| Cade Cunningham | DET | Out | Knee | 30 Nov | 0 | **us** |
| Bennedict Mathurin | NO | Out | Left Foot Plantar Fasciitis | 30 Nov | 0 | Free agent |

## Sources

- ESPN NBA injury feed and box scores (`site.api.espn.com`); ESPN fantasy API, league 423671879 (`kona_player_info`, `mTeam`, `mRoster`, `proTeamSchedules_wl`), read 2026-11-30 05:27 UTC.
