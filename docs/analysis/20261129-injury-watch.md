# Injury Watch: 29 Nov 2026

- Generated 2026-11-29 06:38 UTC by `council/injury_watch.py`. This is **a report, not a council verdict**.
- **Injuries:** 112 players in ESPN's injury feed. 34 are out more than 7 days (ESPN est.) with a role of 15+ minutes, on 18 teams.
- **Method:** each team's last 10 finished games, re-scored from ESPN's box scores. Each teammate's minutes and FP are split into games without the absentees against games with them, or against ESPN's projection when they have been out all season.
  - *Best placed* means 3+ minutes gained, ordered by FP/g in the games without the absentees.
  - A pickup is a free agent or waiver player getting 18+ minutes in those games.
- **Checks:** no NBA game was in progress. All 1103 pool players' current, projected, L7, L15, L30 and 2026 averages re-score with `scripts/league_scoring.py` to ESPN's totals (0 mismatches).
- **L7 / L15 / L30:** FP/g over the last 7, 15 and 30 days, games in brackets, from ESPN's rolling splits, re-scored with `scripts/league_scoring.py`. **A → B** means `council/gamelog.py` dropped an outlier from that window (a bad game 12+ FP under the next worst, or a short game 10+ minutes under the next fewest); B is the average without it.
- **Games** is games left this week (23 Nov–29 Nov) / next week (30 Nov–06 Dec).
- **ESPN est.** is ESPN's estimated return. The skill adds the reported timeline beside it.

## Pickups for us

Free agents and waiver players getting 18+ minutes and 20+ FP/g since an absence opened their role, best first. Waiver players clear in 24 hours. *Also out* names short-term absences in the same games, which inflate the gain until those players return.

Our five lowest current FP/g: Saddiq Bey 28.9 (L7 16.3), Neemias Queta 29.3 (L7 36.2), Daniss Jenkins 29.8 (L7 28.7), Trey Murphy III 33.0 (L7 39.5), Jalen Duren 33.5 (L7 —). A pickup at or above **33.5** beats all five.

| Player | NBA | Opening | Games without | Min without | Δ min | FP/g without | Season FP/g | L7 | L15 | L30 | League | Owned | Games |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Aday Mara** (out, ESPN est. back 30 Nov) | OKC | Nikola Topic (13 Dec), Jalen Williams (02 Mar), Cason Wallace (02 Mar), Chet Holmgren (02 Jan) | 3 | 29.0 | +4.3 | **41.7** | 29.5 | — | 42.0 (4) | 35.5 (11) | Waivers | 27% | 0 / 3 |
| **Jakob Poeltl** | TOR | RJ Barrett (13 Dec); also out: Kawhi Leonard (03 Dec) | 4 | 31.0 | +5.3 | **41.0** | 28.7 | 44.5 (2) | 33.8 (6) | 34.8 (12) | Free agent | 40% | 1 / 2 |
| **Buddy Hield** | CHI | Caleb Wilson (13 Dec) | 9 | 25.8 | +7.6 | **32.3** | 23.1 | 43.5 (4) | 32.3 (9) | 28.2 (12) | Free agent | 8% | 0 / 2 |
| **Allen Graves** | TOR | RJ Barrett (13 Dec); also out: Kawhi Leonard (03 Dec) | 4 | 32.0 | +17.2 | **31.5** | 17.1 | 23.0 (2) | 25.3 (6) | 16.2 (14) | Free agent | 1% | 1 / 2 |
| **Coby White** | CHA | Dennis Schroder (12 Dec), Kon Knueppel (12 Dec) | 9 | 23.6 | +5.6 | **29.3** | 25.0 | 44.3 (3) | 36.5 (6) | 25.0 (11) | Free agent | 61% | 0 / 2 |
| **Alex Caruso** | OKC | Nikola Topic (13 Dec), Jalen Williams (02 Mar), Cason Wallace (02 Mar), Chet Holmgren (02 Jan) | 4 | 24.5 | +6.5 | **29.2** | 24.5 | 37.0 (2) | 25.4 (5) | 22.0 (10) | Free agent | 16% | 0 / 3 |
| **Mo Bamba** (day to day, ESPN est. back 29 Nov) | UTAH | Lauri Markkanen (04 Jan), Jaren Jackson Jr. (14 Dec) | 9 | 24.1 | — | **29.1** | 27.9 | 19.0 (2) | 31.0 (7) | 27.2 (13) | Free agent | 10% | 1 / 3 |
| **Charles Bassey** | GS | Stephen Curry (12 Dec), Kristaps Porzingis (02 Jan), Jimmy Butler III (02 Jan); also out: Moses Moody (01 Dec) | 7 | 22.0 | +8.0 | **26.4** | 23.1 | 30.0 (3) | 26.4 (7) | 25.9 (14) | Free agent | 5% | 1 / 1 |
| **Kris Murray** | MEM | Scotty Pippen Jr. (12 Dec), Cameron Boozer (21 Dec), Jerami Grant (12 Dec), GG Jackson (18 Jan) | 4 | 26.2 | +19.1 | **26.0** | 12.3 | 26.0 (4) | 15.8 (9) | 12.5 (15) | Free agent | 0% | 1 / 3 |
| **Meleek Thomas** | CLE | Nae'Qwan Tomlin (15 Dec) | 10 | 23.4 | — | **26.0** | 24.9 | 22.5 (2) | 24.0 (7) | 25.1 (14) | Free agent | 7% | 1 / 3 |
| **Jordan Goodwin** | PHX | Mark Williams (03 Feb) | 9 | 21.6 | — | **25.8** | 25.3 | 20.3 (3) | 24.6 (7) | 25.6 (11) | Free agent | 2% | 1 / 3 |
| **Toumani Camara** | POR | Vit Krejci (12 Jan), Shaedon Sharpe (02 Mar); also out: Ja Morant (29 Nov) | 10 | 32.6 | +3.2 | **25.2** | 24.5 | 20.8 (4) | 23.5 (8) | 23.1 (16) | Free agent | 29% | 1 / 3 |
| **Bennett Stirtz** | OKC | Nikola Topic (13 Dec), Jalen Williams (02 Mar), Cason Wallace (02 Mar), Chet Holmgren (02 Jan) | 7 | 22.9 | +7.5 | **24.6** | 17.2 | 24.0 (4) | 20.2 (8) | 21.3 (15) | Free agent | 2% | 0 / 3 |
| **Jaxson Hayes** | UTAH | Lauri Markkanen (04 Jan), Jaren Jackson Jr. (14 Dec) | 7 | 21.0 | +4.2 | **24.4** | 26.8 | 16.0 (2) | 25.4 (5) | 24.2 (12) | Free agent | 9% | 1 / 3 |
| **Isaac Okoro** | CHI | Caleb Wilson (13 Dec) | 9 | 31.3 | +8.3 | **24.2** | 16.8 | 17.8 (4) | 24.2 (9) | 19.3 (14) | Free agent | 2% | 0 / 2 |
| **Mikel Brown Jr.** | BKN | Nolan Traore (27 Jan) | 4 | 25.8 | +3.5 | **23.0** | 19.2 | 23.0 (4) | 18.8 (8) | 19.2 (12) | Free agent | 9% | 0 / 2 |
| **Tyrese Proctor** | CLE | Nae'Qwan Tomlin (15 Dec) | 10 | 24.6 | — | **23.0** | 19.9 | 5.0 (2) | 25.3 (7) | 22.3 (15) | Free agent | 3% | 1 / 3 |
| **Christian Anderson** | CHA | Dennis Schroder (12 Dec), Kon Knueppel (12 Dec) | 9 | 20.2 | — | **22.7** | 14.9 | 37.7 (3) | 28.5 (6) | 19.5 (12) | Free agent | 2% | 0 / 2 |
| **Luguentz Dort** | ATL | CJ McCollum (19 Dec), Mouhamed Gueye (12 Dec); also out: Jock Landale (01 Dec) | 4 | 28.5 | +5.3 | **22.5** | 19.8 | 27.0 (2) | 20.0 (6) | 20.7 (13) | Free agent | 3% | 1 / 3 |
| **Terrence Shannon Jr.** | MIN | Donte DiVincenzo (03 Jan), Anthony Edwards (21 Dec) | 10 | 24.1 | +3.4 | **22.4** | 21.4 | 22.5 (4) | 25.0 (8) | 20.8 (12) | Free agent | 8% | 1 / 3 |
| **Jamison Battle** | TOR | RJ Barrett (13 Dec); also out: Kawhi Leonard (03 Dec) | 4 | 22.2 | +3.1 | **22.2** | 15.8 | 18.5 (2) | 14.8 (6) | 16.4 (14) | Free agent | 0% | 1 / 2 |
| **Duncan Robinson** (out, ESPN est. back 29 Nov) | DET | Taurean Prince (26 Dec); also out: Jalen Duren (30 Nov) | 3 | 34.0 | +17.0 | **22.0** | 29.8 | — | 13.0 (1) | 30.9 (7) | Free agent | 35% | 1 / 3 |
| **Quenton Jackson** (day to day, ESPN est. back 01 Dec) | IND | Johnny Furphy (13 Dec), Tyrese Haliburton (13 Dec), Ben Sheppard (02 Jan) | 9 | 21.8 | — | **21.9** | 22.6 | 16.7 (3) | 21.9 (7) | 25.0 (14) | Free agent | 3% | 0 / 2 |
| **Gui Santos** (day to day, ESPN est. back 29 Nov) | GS | Stephen Curry (12 Dec), Kristaps Porzingis (02 Jan), Jimmy Butler III (02 Jan); also out: Moses Moody (01 Dec) | 7 | 19.3 | +4.3 | **21.7** | 17.1 | 30.0 (3) | 21.7 (7) | 15.7 (12) | Free agent | 1% | 1 / 1 |
| **Nic Claxton** | CHI | Caleb Wilson (13 Dec) | 7 | 22.9 | +6.9 | **21.6** | 23.2 | 23.0 (3) | 21.6 (7) | 23.2 (9) | Free agent | 38% | 0 / 2 |
| **Sidy Cissoko** | POR | Vit Krejci (12 Jan), Shaedon Sharpe (02 Mar); also out: Ja Morant (29 Nov) | 10 | 28.6 | +12.4 | **21.5** | 19.6 | 20.2 (4) | 20.1 (8) | 19.4 (16) | Free agent | 1% | 1 / 3 |
| **Javonte Green** | DET | Taurean Prince (26 Dec); also out: Jalen Duren (30 Nov) | 9 | 21.9 | +9.9 | **21.3** | 17.1 | 23.7 (3) | 21.0 (7) | 18.0 (13) | Free agent | 1% | 1 / 3 |
| **Svi Mykhailiuk** (day to day, ESPN est. back 29 Nov) | UTAH | Lauri Markkanen (04 Jan), Jaren Jackson Jr. (14 Dec) | 10 | 24.9 | — | **20.2** | 13.8 | 26.7 (3) | 22.4 (8) | 15.1 (15) | Free agent | 1% | 1 / 3 |

## Injured and available, back soon

Free agents and waiver players ESPN expects back within 14 days, worth 25+ FP/g on their current, projected or last-season average.

- **Our IR slot:** taken by Kawhi Leonard. A stash costs a bench spot until it frees up.

| Player | NBA | Injury | ESPN est. | Days | Current FP/g | L7 | L15 | L30 | Projected | 2026 | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Kevin Porter Jr.** | ORL | Not Injury Related | 29 Nov | 0 | — | — | — | — | 33.1 | 44.1 | Free agent | 39% | 1 / 2 |
| **Zach Edey** | MEM | Left Ankle Soreness | 29 Nov | 0 | 24.2 | 21.8 (4) | 26.5 (6) | 23.6 (13) | 33.2 | 39.5 | Free agent | 40% | 1 / 3 |
| **Dejounte Murray** | NO | Ankle | 29 Nov | 0 | 30.6 | — | — | 20.8 (5) | 39.0 | 36.5 | Free agent | 71% | 1 / 2 |
| **Rudy Gobert** | MIN | Right Foot Soreness | 29 Nov | 0 | 26.8 | 32.0 (4) | 26.1 (8) | 28.9 (14) | 34.3 | 38.2 | Free agent | 71% | 1 / 3 |
| **Ja Morant** | POR | Left Hamstring | 29 Nov | 0 | 33.8 | — | — | 21.0 (1) | 37.5 | 36.0 | Free agent | 81% | 1 / 3 |
| **Norman Powell** | CHI | Right Hamstring Strain | 01 Dec | 2 | 30.1 | — | 36.2 (5) | 28.8 (8) → 32.3 (7) | 36.0 | 33.0 | Free agent | 75% | 0 / 2 |
| **Kon Knueppel** | CHA | Left Hamstring Strain | 12 Dec | 13 | -2.0 | — | — | -2.0 (1) | 35.2 | 34.1 | Free agent | 76% | 0 / 2 |
| **Caleb Wilson** | CHI | Right Hand | 13 Dec | 14 | 34.9 | — | — | 31.4 (5) | 34.9 | — | Free agent | 77% | 0 / 2 |
| **Julian Reese** | NO | Right Knee | 01 Dec | 2 | 4.3 | — | 1.0 (2) | 4.3 (6) | — | 33.8 | Free agent | 0% | 1 / 2 |
| **Jaime Jaquez Jr.** | MIL | Right Ankle | 30 Nov | 1 | 26.8 | 26.2 (4) | 23.8 (8) | 25.3 (15) | 28.2 | 31.3 | Free agent | 55% | 0 / 3 |
| **Scotty Pippen Jr.** | MEM | Back Soreness | 12 Dec | 13 | 14.2 | — | — | 3.0 (1) | 30.6 | 27.1 | Free agent | 8% | 1 / 3 |
| **Mitchell Robinson** | BOS | Illness | 29 Nov | 0 | 18.6 | — | 15.7 (3) | 19.2 (10) | 30.3 | 28.2 | Free agent | 9% | 1 / 3 |
| **Tobias Harris** | SA | Left Calf Strain | 03 Dec | 4 | — | — | — | — | 30.1 | 28.0 | Free agent | 39% | 1 / 3 |
| **Duncan Robinson** | DET | Left Quadriceps Strain | 29 Nov | 0 | 29.8 | — | 13.0 (1) | 30.9 (7) | 21.6 | 23.1 | Free agent | 35% | 1 / 3 |
| **Aday Mara** | OKC | Right Lower Leg Bruise | 30 Nov | 1 | 29.5 | — | 42.0 (4) | 35.5 (11) | — | — | Waivers | 27% | 0 / 3 |
| **Dominick Barlow** | PHI | Back | 01 Dec | 2 | 29.2 | 29.2 (4) | 29.2 (4) | 29.2 (4) | — | 22.0 | Free agent | 3% | 0 / 3 |
| **Jerami Grant** | MEM | Left Calf | 12 Dec | 13 | 20.3 | — | 18.2 (4) → 23.7 (3) | 19.6 (11) → 21.4 (10) | 27.0 | 28.8 | Free agent | 7% | 1 / 3 |
| **Myles Turner** | MIL | Leg | 30 Nov | 1 | 28.2 | 32.6 (5) | 32.5 (8) | 30.4 (14) | 28.4 | 28.6 | Waivers | 48% | 0 / 3 |
| **Maxime Raynaud** | SAC | Right Knee Dislocated | 02 Dec | 3 | — | — | — | — | — | 28.1 | Free agent | 2% | 1 / 3 |
| **Mo Bamba** | UTAH | Illness | 29 Nov | 0 | 27.9 | 19.0 (2) | 31.0 (7) | 27.2 (13) | — | 12.8 | Free agent | 10% | 1 / 3 |
| **Bennedict Mathurin** | NO | Left Foot Plantar Fasciitis | 29 Nov | 0 | 8.8 | — | -3.0 (1) | 6.4 (8) | 25.1 | 27.6 | Free agent | 6% | 1 / 2 |
| **Dereck Lively II** | DAL | Right Foot Surgery | 30 Nov | 1 | — | — | — | — | 27.4 | 21.3 | Free agent | 4% | 0 / 3 |
| **Jock Landale** | ATL | Right Toe Sprain | 01 Dec | 2 | 16.8 | — | 19.0 (1) | 14.0 (4) → 18.7 (3) | — | 25.8 | Free agent | 0% | 1 / 3 |
| **Collin Murray-Boyles** | TOR | Left Knee Bruise | 29 Nov | 0 | 24.5 | 28.0 (2) | 23.8 (5) | 26.2 (12) | 24.8 | 25.6 | Free agent | 11% | 1 / 2 |
| **Bradley Beal** | LAC | Right Knee Inflammation | 29 Nov | 0 | — | — | — | — | 25.6 | 10.5 | Free agent | 1% | 1 / 3 |
| **Keldon Johnson** | SA | Left Knee Soreness | 29 Nov | 0 | 20.4 | 16.2 (4) | 21.5 (8) | 20.0 (15) | 24.0 | 25.3 | Free agent | 9% | 1 / 3 |
| **Isaiah Stewart** | MEM | Right Hip Soreness | 29 Nov | 0 | 21.6 | 24.0 (3) | 22.7 (6) | 23.1 (11) | 25.3 | 25.1 | Free agent | 3% | 1 / 3 |
| **Kyle Kuzma** | MIL | Left Foot Soreness | 30 Nov | 1 | 24.4 | 20.8 (4) | 23.3 (7) | 23.6 (14) | 23.3 | 25.0 | Free agent | 13% | 0 / 3 |

## Yet to play this season

Injured players with no game yet this season, worth 25+ FP/g on ESPN's projection or last season, by expected return. None has played this season, so none has an L7, L15 or L30. Their value is last season and the projection. Our five-lowest floor is 33.5.

| Player | NBA | Injury | ESPN est. | Days | Projected FP/g (min) | 2026 FP/g (GP) | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---|---:|---|
| **Bradley Beal** | LAC | Right Knee Inflammation | 29 Nov | 0 | 25.6 (25.3) | 10.5 (6) | Free agent | 1% | 1 / 3 |
| **Kevin Porter Jr.** | ORL | Not Injury Related | 29 Nov | 0 | 33.1 (26.8) | 44.1 (38) | Free agent | 39% | 1 / 2 |
| **Dereck Lively II** | DAL | Right Foot Surgery | 30 Nov | 1 | 27.4 (23.6) | 21.3 (7) | Free agent | 4% | 0 / 3 |
| **Maxime Raynaud** | SAC | Right Knee Dislocated | 02 Dec | 3 | — (—) | 28.1 (74) | Free agent | 2% | 1 / 3 |
| **Tobias Harris** | SA | Left Calf Strain | 03 Dec | 4 | 30.1 (30.5) | 28.0 (63) | Free agent | 39% | 1 / 3 |
| **Jimmy Butler III** | GS | Right Knee Surgery | 02 Jan | 34 | 38.8 (32.4) | 41.6 (38) | Free agent | 27% | 1 / 1 |
| **Kristaps Porzingis** | GS | Illness | 02 Jan | 34 | 36.9 (27.7) | 32.3 (32) | Free agent | 31% | 1 / 1 |
| **Donte DiVincenzo** | MIN | Right Achilles Surgery | 03 Jan | 35 | 23.0 (24.1) | 29.4 (82) | Free agent | 2% | 1 / 3 |
| **Mark Williams** | PHX | Left Shoulder Surgery | 03 Feb | 66 | 31.0 (24.9) | 31.9 (60) | Free agent | 5% | 1 / 3 |
| **Shaedon Sharpe** | POR | Right Knee Surgery | 02 Mar | 93 | 24.8 (25.4) | 31.2 (50) | Free agent | 6% | 1 / 3 |

## Our injured players

- **Cade Cunningham** (DET): Out, Knee; ESPN est. back 30 Nov.
- **Jalen Duren** (DET): Out, Right Hamstring Strain; ESPN est. back 30 Nov.
- **Anthony Black** (ORL): Day-To-Day, Back; ESPN est. back 29 Nov.
- **Kawhi Leonard** (TOR): Out, Left Knee Inflammation; ESPN est. back 03 Dec.

## Who takes the minutes, team by team

### MEM

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Cameron Boozer | Right Ankle Sprain | 21 Dec | 31.7 | 38.9 | Free agent |
| Jerami Grant | Left Calf | 12 Dec | 29.8 | 20.3 | Free agent |
| Scotty Pippen Jr. | Back Soreness | 12 Dec | 25.1 | 14.2 | Free agent |
| GG Jackson | Left Foot Surgery | 18 Jan | 23.0 | 12.4 | Free agent |

Last 10 games: 4 game(s) without them, 6 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Kris Murray | PF | 4 | 26.2 | +19.1 | 3 | **26.0** | 7.6 | 26.0 (4) | 15.8 (9) | 12.5 (15) | Free agent | 0% |
| Lawson Lovering | C | 1 | 20.0 | — | 0 | **13.0** | — | 13.0 (1) | 13.0 (1) | 6.0 (3) | Free agent | 0% |
| Olivier-Maxence Prosper | PF | 4 | 19.8 | +4.2 | 0 | **11.0** | 16.0 | 11.0 (4) | 13.8 (9) | 10.6 (14) | Free agent | 0% |
| Taylor Hendricks | PF | 4 | 24.0 | +4.2 | 0 | **9.0** | 28.0 | 9.0 (4) | 21.1 (9) | 17.3 (14) | Free agent | 1% |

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
| Aday Mara (out, ESPN est. back 30 Nov) | C | 3 | 29.0 | +4.3 | 2 | **41.7** | 34.3 | — | 42.0 (4) | 35.5 (11) | Waivers | 27% |
| Isaiah Hartenstein | C | 7 | 28.9 | +3.9 | 7 | **32.7** | 40.3 | 30.0 (4) | 33.5 (8) | 33.2 (15) | Melbourne poopoo | 64% |
| Alex Caruso | PG/SG | 4 | 24.5 | +6.5 | 1 | **29.2** | 17.7 | 37.0 (2) | 25.4 (5) | 22.0 (10) | Free agent | 16% |
| Bennett Stirtz | PG | 7 | 22.9 | +7.5 | 2 | **24.6** | 10.0 | 24.0 (4) | 20.2 (8) | 21.3 (15) | Free agent | 2% |
| Micah Peavy | SF | 7 | 20.9 | +7.9 | 4 | **11.7** | 14.0 | 18.2 (4) | 15.3 (6) | 13.0 (13) | Free agent | 0% |

### GS

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jimmy Butler III | Right Knee Surgery | 02 Jan | 32.4 | 41.6 | Free agent |
| Stephen Curry | Right Abdomen | 12 Dec | 32.0 | 44.4 | Lauri Birds |
| Kristaps Porzingis | Illness | 02 Jan | 27.7 | 32.3 | Free agent |

Last 10 games: 7 game(s) without them, 3 with them.

Also out in those games, so part of the gain is theirs: Moses Moody (left knee surgery; ESPN est. 01 Dec).

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Charles Bassey | C | 7 | 22.0 | +8.0 | 5 | **26.4** | 24.7 | 30.0 (3) | 26.4 (7) | 25.9 (14) | Free agent | 5% |
| Gui Santos (day to day, ESPN est. back 29 Nov) | SF | 7 | 19.3 | +4.3 | 1 | **21.7** | 6.7 | 30.0 (3) | 21.7 (7) | 15.7 (12) | Free agent | 1% |
| Will Richard | SG/SF | 7 | 23.3 | +7.8 | 1 | **18.1** | 12.5 | 8.3 (3) | 18.1 (7) | 15.8 (13) | Free agent | 0% |
| Brandon Williams | PG/SG | 2 | 13.0 | +3.5 | 0 | **14.5** | 10.5 | 14.5 (2) | 14.5 (2) | 17.3 (7) | Free agent | 1% |

### IND

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Tyrese Haliburton | Left Hamstring Strain | 13 Dec | 33.1 | 53.2 | Lauri Birds |
| Ben Sheppard | Left Knee | 02 Jan | 21.4 | 5.0 | Free agent |
| Johnny Furphy | Right Knee Surgery | 13 Dec | 18.3 | 14.2 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Quenton Jackson (day to day, ESPN est. back 01 Dec) | PG/SG | 9 | 21.8 | — | 2 | **21.9** | — | 16.7 (3) | 21.9 (7) | 25.0 (14) | Free agent | 3% |
| Jalen Slawson | SF | 9 | 14.4 | — | 0 | **21.7** | — | 28.5 (4) | 23.0 (8) | 19.9 (14) | Free agent | 1% |
| Braden Smith | PG | 6 | 17.0 | — | 2 | **14.0** | — | 9.7 (3) | 16.0 (5) | 16.3 (11) | Free agent | 0% |

### MIN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Anthony Edwards | Right Knee Surgery | 21 Dec | 35.8 | 52.5 | Melbourne poopoo |
| Donte DiVincenzo | Right Achilles Surgery | 03 Jan | 30.5 | 29.4 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Ayo Dosunmu | PG/SG | 10 | 32.7 | +3.3 | 10 | **34.7** | 30.4 | 40.8 (4) | 34.9 (8) | 38.0 (15) | Cream Abdul-Yammar | 85% |
| Jonathan Kuminga | SF/PF | 9 | 31.4 | +4.1 | 9 | **22.7** | 26.3 | 23.5 (4) | 24.6 (7) | 25.2 (14) | Dr White Slong | 61% |
| Terrence Shannon Jr. | SG | 10 | 24.1 | +3.4 | 1 | **22.4** | 14.9 | 22.5 (4) | 25.0 (8) | 20.8 (12) | Free agent | 8% |
| Joan Beringer | C | 10 | 17.0 | — | 0 | **19.2** | — | 21.8 (4) | 18.6 (8) | 19.3 (15) | Free agent | 1% |

### UTAH

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Lauri Markkanen | Right Hand Fracture | 04 Jan | 34.4 | 32.5 | Free agent |
| Jaren Jackson Jr. | Right Knee | 14 Dec | 31.4 | 27.0 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Mo Bamba (day to day, ESPN est. back 29 Nov) | C | 9 | 24.1 | — | 4 | **29.1** | — | 19.0 (2) | 31.0 (7) | 27.2 (13) | Free agent | 10% |
| Jaxson Hayes | C | 7 | 21.0 | +4.2 | 5 | **24.4** | 16.5 | 16.0 (2) | 25.4 (5) | 24.2 (12) | Free agent | 9% |
| Svi Mykhailiuk (day to day, ESPN est. back 29 Nov) | SG | 10 | 24.9 | — | 0 | **20.2** | — | 26.7 (3) | 22.4 (8) | 15.1 (15) | Free agent | 1% |
| Josh Green | SG | 10 | 22.1 | +3.8 | 9 | **11.6** | 11.4 | 5.0 (3) | 12.4 (8) | 10.1 (15) | Free agent | 0% |
| Josh Okogie | SF | 10 | 17.4 | — | 2 | **11.5** | — | 2.0 (3) | 11.4 (8) | 11.3 (15) | Free agent | 0% |

### CHA

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Kon Knueppel | Left Hamstring Strain | 12 Dec | 34.2 | -2.0 | Free agent |
| Dennis Schroder | Left Hamstring Strain | 12 Dec | 30.0 | 19.1 | Free agent |

Last 10 games: 9 game(s) without them, 1 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Moussa Diabate (day to day, ESPN est. back 30 Nov) | PF/C | 6 | 33.2 | +4.2 | 6 | **40.8** | 15.0 | 46.5 (2) | 43.8 (5) | 37.9 (10) | Team Nic Kerr | 54% |
| Coby White | PG/SG | 9 | 23.6 | +5.6 | 9 | **29.3** | 8.0 | 44.3 (3) | 36.5 (6) | 25.0 (11) | Free agent | 61% |
| Brandon Miller | SG/SF | 7 | 29.3 | +3.3 | 7 | **24.9** | 2.0 | 26.7 (3) | 27.0 (6) | 25.3 (11) | Matt Wright's Foxies | 87% |
| Christian Anderson | PG | 9 | 20.2 | — | 0 | **22.7** | — | 37.7 (3) | 28.5 (6) | 19.5 (12) | Free agent | 2% |
| Tidjane Salaun | PF | 8 | 13.1 | +3.1 | 0 | **9.8** | 13.0 | 11.0 (2) | 6.6 (5) | 10.8 (12) | Free agent | 0% |

### POR

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Shaedon Sharpe | Right Knee Surgery | 02 Mar | 29.4 | 31.2 | Free agent |
| Vit Krejci | Left Ankle | 12 Jan | 25.7 | 7.0 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

Also out in those games, so part of the gain is theirs: Ja Morant (left hamstring; ESPN est. 29 Nov).

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Toumani Camara | SF/PF | 10 | 32.6 | +3.2 | 10 | **25.2** | 23.8 | 20.8 (4) | 23.5 (8) | 23.1 (16) | Free agent | 29% |
| Sidy Cissoko | SG | 10 | 28.6 | +12.4 | 10 | **21.5** | 10.6 | 20.2 (4) | 20.1 (8) | 19.4 (16) | Free agent | 1% |
| Chris Youngblood (out, ESPN est. back 29 Nov) | SG | 1 | 14.0 | — | 0 | **14.0** | — | — | — | 10.5 (6) | Free agent | 0% |
| Jayson Kent | PF | 8 | 13.0 | — | 2 | **7.8** | — | 5.0 (4) | 7.8 (8) | 8.2 (9) | Free agent | 0% |

### ATL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| CJ McCollum | Left Calf Strain | 19 Dec | 30.2 | 28.9 | Free agent |
| Mouhamed Gueye | Left Foot Fracture | 12 Dec | 15.4 | 15.3 | Free agent |

Last 10 games: 4 game(s) without them, 6 with them.

Also out in those games, so part of the gain is theirs: Jock Landale (right toe sprain; ESPN est. 01 Dec).

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Dyson Daniels | PG/SG | 4 | 37.0 | +4.7 | 4 | **48.5** | 46.2 | 48.0 (2) | 43.2 (6) | 42.8 (13) | Snow Time Lakers | 97% |
| Luguentz Dort | SG/SF | 4 | 28.5 | +5.3 | 0 | **22.5** | 20.8 | 27.0 (2) | 20.0 (6) | 20.7 (13) | Free agent | 3% |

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

Last 10 games: 4 game(s) without them, 6 with them.

Also out in those games, so part of the gain is theirs: Kawhi Leonard (left knee inflammation; ESPN est. 03 Dec).

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Jakob Poeltl | C | 4 | 31.0 | +5.3 | 4 | **41.0** | 32.0 | 44.5 (2) | 33.8 (6) | 34.8 (12) | Free agent | 40% |
| Allen Graves | SF | 4 | 32.0 | +17.2 | 3 | **31.5** | 11.0 | 23.0 (2) | 25.3 (6) | 16.2 (14) | Free agent | 1% |
| Jamison Battle | SF | 4 | 22.2 | +3.1 | 1 | **22.2** | 13.3 | 18.5 (2) | 14.8 (6) | 16.4 (14) | Free agent | 0% |

### CHI

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Caleb Wilson | Right Hand | 13 Dec | 32.1 | 34.9 | Free agent |

Last 10 games: 9 game(s) without them, 1 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Josh Giddey (day to day, ESPN est. back 01 Dec) | PG/SG | 8 | 29.6 | +4.6 | 8 | **41.9** | 11.0 | 51.0 (3) | 41.9 (8) | 37.3 (13) | Cream Abdul-Yammar | 94% |
| Buddy Hield | SG/SF | 9 | 25.8 | +7.6 | 4 | **32.3** | 16.9 | 43.5 (4) | 32.3 (9) | 28.2 (12) | Free agent | 8% |
| 4898010 |  | 1 | 22.0 | +20.0 | 0 | **31.0** | 11.0 | — | — | — | — | 0% |
| Isaac Okoro | SG/SF | 9 | 31.3 | +8.3 | 9 | **24.2** | 6.0 | 17.8 (4) | 24.2 (9) | 19.3 (14) | Free agent | 2% |
| Nic Claxton | C | 7 | 22.9 | +6.9 | 2 | **21.6** | 34.0 | 23.0 (3) | 21.6 (7) | 23.2 (9) | Free agent | 38% |

### BKN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Nolan Traore | Right Hamstring Strain | 27 Jan | 25.0 | 24.9 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Mikel Brown Jr. | PG | 4 | 25.8 | +3.5 | 4 | **23.0** | 14.5 | 23.0 (4) | 18.8 (8) | 19.2 (12) | Free agent | 9% |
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
| Jordan Goodwin | PG/SG | 9 | 21.6 | — | 0 | **25.8** | — | 20.3 (3) | 24.6 (7) | 25.6 (11) | Free agent | 2% |

### DET

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Taurean Prince | Right Knee Surgery | 26 Dec | 23.6 | 5.3 | Free agent |

Last 10 games: 9 game(s) without them, 1 with them.

Also out in those games, so part of the gain is theirs: Jalen Duren (right hamstring strain; ESPN est. 30 Nov).

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Ausar Thompson | SF/PF | 9 | 31.8 | +13.8 | 9 | **45.0** | 45.0 | 46.3 (3) | 46.0 (7) | 43.1 (13) | Lauri Birds | 85% |
| Duncan Robinson (out, ESPN est. back 29 Nov) | SG/SF | 3 | 34.0 | +17.0 | 3 | **22.0** | 13.0 | — | 13.0 (1) | 30.9 (7) | Free agent | 35% |
| Javonte Green | SF | 9 | 21.9 | +9.9 | 2 | **21.3** | 5.0 | 23.7 (3) | 21.0 (7) | 18.0 (13) | Free agent | 1% |
| Elijah Harkless | SG | 4 | 14.8 | +12.8 | 0 | **18.2** | -1.0 | 25.5 (2) | 14.4 (5) | 14.4 (5) | Free agent | 0% |

### LAC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jordan Miller | Left Shoulder Surgery | 02 Mar | 22.0 | 20.4 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

Also out in those games, so part of the gain is theirs: Bradley Beal (right knee inflammation; ESPN est. 29 Nov).

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Kobe Sanders | SG | 10 | 15.4 | — | 0 | **10.4** | — | 5.8 (4) | 8.5 (8) | 13.6 (14) | Free agent | 0% |
| Yanic Konan Niederhauser (day to day, ESPN est. back 29 Nov) | C | 5 | 12.6 | — | 0 | **9.8** | — | 11.2 (4) | 9.8 (5) | 9.8 (5) | Free agent | 0% |

### SAC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Ben Simmons | Right Achilles Surgery | 01 Oct | 21.2 | — | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

Also out in those games, so part of the gain is theirs: Maxime Raynaud (right knee dislocated; ESPN est. 02 Dec).

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Darius Acuff Jr. | PG | 10 | 36.1 | +5.5 | 10 | **37.0** | 30.4 | 26.3 (3) | 31.3 (7) | 40.7 (14) | Team Nic Kerr | 92% |
| De'Andre Hunter | SF/PF | 8 | 37.1 | +9.5 | 8 | **32.9** | 23.9 | 36.3 (3) | 37.2 (6) | 28.2 (12) | Lauri Birds | 21% |
| Leaky Black | SF | 10 | 19.2 | — | 1 | **17.4** | — | 9.7 (3) | 15.0 (7) | 18.9 (12) | Free agent | 0% |
| Dylan Cardwell | C | 10 | 14.2 | — | 2 | **14.5** | — | 5.3 (3) | 11.0 (7) | 14.9 (11) | Free agent | 0% |
| Emanuel Sharp | SG | 10 | 16.8 | — | 1 | **10.3** | — | 7.7 (3) | 10.0 (7) | 10.6 (14) | Free agent | 0% |

### CLE

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Nae'Qwan Tomlin | Back | 15 Dec | 15.7 | 15.5 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Meleek Thomas | SG | 10 | 23.4 | — | 2 | **26.0** | — | 22.5 (2) | 24.0 (7) | 25.1 (14) | Free agent | 7% |
| Tyrese Proctor | SG | 10 | 24.6 | — | 4 | **23.0** | — | 5.0 (2) | 25.3 (7) | 22.3 (15) | Free agent | 3% |
| Thomas Bryant | C | 9 | 15.9 | +3.3 | 1 | **19.9** | 13.7 | 10.0 (2) | 20.1 (7) | 17.7 (13) | Free agent | 0% |
| Norchad Omier | PF | 6 | 13.7 | — | 0 | **18.2** | — | 14.0 (1) | 20.4 (5) | 16.1 (7) | Free agent | 0% |
| Mario Hezonja | SF | 10 | 17.1 | — | 2 | **18.0** | — | 6.5 (2) | 22.1 (7) | 21.7 (15) | Free agent | 1% |

## Every injury

All 112 players in ESPN's injury feed, longest expected absence first.

| Player | NBA | Status | Injury | ESPN est. | Days | League |
|---|---|---|---|---|---:|---|
| Ben Simmons | SAC | Out | Right Achilles Surgery | 01 Oct | 306 | Free agent |
| Ariel Hukporti | PHI | Out | Right Achilles Surgery | 01 Oct | 306 | Free agent |
| Henri Veesaar | ATL | Out | Right Knee | 01 Jul | 214 | Free agent |
| Jamir Watkins | WSH | Out | Left Knee Surgery | 02 Apr | 124 | Free agent |
| Asa Newell | ATL | Out | Left Toe | 17 Mar | 108 | Free agent |
| Shaedon Sharpe | POR | Out | Right Knee Surgery | 02 Mar | 93 | Free agent |
| Jordan Miller | LAC | Out | Left Shoulder Surgery | 02 Mar | 93 | Free agent |
| Jalen Williams | OKC | Out | Left Leg Fracture | 02 Mar | 93 | Free agent |
| Cason Wallace | OKC | Out | Left Shoulder Surgery | 02 Mar | 93 | Free agent |
| Justin Champagnie | WSH | Out | Right Foot | 25 Feb | 88 | Free agent |
| Mark Williams | PHX | Out | Left Shoulder Surgery | 03 Feb | 66 | Free agent |
| Thomas Sorber | OKC | Out | Knee | 31 Jan | 63 | Free agent |
| Nolan Traore | BKN | Out | Right Hamstring Strain | 27 Jan | 59 | Free agent |
| GG Jackson | MEM | Out | Left Foot Surgery | 18 Jan | 50 | Free agent |
| Vit Krejci | POR | Out | Left Ankle | 12 Jan | 44 | Free agent |
| Lauri Markkanen | UTAH | Out | Right Hand Fracture | 04 Jan | 36 | Free agent |
| Donte DiVincenzo | MIN | Out | Right Achilles Surgery | 03 Jan | 35 | Free agent |
| Kristaps Porzingis | GS | Out | Illness | 02 Jan | 34 | Free agent |
| Jimmy Butler III | GS | Out | Right Knee Surgery | 02 Jan | 34 | Free agent |
| Chet Holmgren | OKC | Out | Right Knee | 02 Jan | 34 | Free agent |
| Ben Sheppard | IND | Out | Left Knee | 02 Jan | 34 | Free agent |
| Taurean Prince | DET | Out | Right Knee Surgery | 26 Dec | 27 | Free agent |
| Cameron Boozer | MEM | Out | Right Ankle Sprain | 21 Dec | 22 | Free agent |
| Anthony Edwards | MIN | Out | Right Knee Surgery | 21 Dec | 22 | Melbourne poopoo |
| CJ McCollum | ATL | Out | Left Calf Strain | 19 Dec | 20 | Free agent |
| Nae'Qwan Tomlin | CLE | Out | Back | 15 Dec | 16 | Free agent |
| Sergio de Larrea | DAL | Out | Right Knee Strain | 14 Dec | 15 | Free agent |
| Jaren Jackson Jr. | UTAH | Out | Right Knee | 14 Dec | 15 | Free agent |
| Tyrese Haliburton | IND | Out | Left Hamstring Strain | 13 Dec | 14 | Lauri Birds |
| RJ Barrett | TOR | Out | Right Hamstring Strain | 13 Dec | 14 | Dr White Slong |
| Nikola Topic | OKC | Out | Left Hip Strain | 13 Dec | 14 | Free agent |
| Johnny Furphy | IND | Out | Right Knee Surgery | 13 Dec | 14 | Free agent |
| Ebuka Okorie | DET | Out | Left Oblique Strain | 13 Dec | 14 | Free agent |
| Caleb Wilson | CHI | Out | Right Hand | 13 Dec | 14 | Free agent |
| Stephen Curry | GS | Out | Right Abdomen | 12 Dec | 13 | Lauri Birds |
| Scotty Pippen Jr. | MEM | Out | Back Soreness | 12 Dec | 13 | Free agent |
| Mouhamed Gueye | ATL | Out | Left Foot Fracture | 12 Dec | 13 | Free agent |
| Kon Knueppel | CHA | Out | Left Hamstring Strain | 12 Dec | 13 | Free agent |
| Jerami Grant | MEM | Out | Left Calf | 12 Dec | 13 | Free agent |
| Dennis Schroder | CHA | Out | Left Hamstring Strain | 12 Dec | 13 | Free agent |
| Tarik Biberovic | DAL | Out | Right Heel Inflammation | 04 Dec | 5 | Free agent |
| Tobias Harris | SA | Out | Left Calf Strain | 03 Dec | 4 | Free agent |
| Reece Beekman | WSH | Out | Shoulder | 03 Dec | 4 | Free agent |
| Kawhi Leonard | TOR | Out | Left Knee Inflammation | 03 Dec | 4 | **us** |
| Jayden Quaintance | SA | Out | Right Knee Surgery | 03 Dec | 4 | Free agent |
| Maxime Raynaud | SAC | Out | Right Knee Dislocated | 02 Dec | 3 | Free agent |
| Yang Hansen | POR | Out | Left Ankle Sprain | 01 Dec | 2 | Free agent |
| Richie Saunders | MEM | Out | Right Knee Surgery | 01 Dec | 2 | Free agent |
| Quenton Jackson | IND | Day-To-Day | Personal | 01 Dec | 2 | Free agent |
| Norman Powell | CHI | Out | Right Hamstring Strain | 01 Dec | 2 | Free agent |
| Moses Moody | GS | Out | Left Knee Surgery | 01 Dec | 2 | Free agent |
| LeBron James | PHI | Day-To-Day | Back | 01 Dec | 2 | Cream Abdul-Yammar |
| LaMelo Ball | MIN | Out | Left Ankle | 01 Dec | 2 | Cream Abdul-Yammar |
| Julian Reese | NO | Day-To-Day | Right Knee | 01 Dec | 2 | Free agent |
| Josh Giddey | CHI | Day-To-Day | Right Ankle Soreness | 01 Dec | 2 | Cream Abdul-Yammar |
| Joel Embiid | PHI | Day-To-Day | Right Foot Plantar Fasciitis | 01 Dec | 2 | Dr White Slong |
| Jock Landale | ATL | Out | Right Toe Sprain | 01 Dec | 2 | Free agent |
| Jaylen Brown | PHI | Day-To-Day | Left Hamstring | 01 Dec | 2 | Snow Time Lakers |
| Dominick Barlow | PHI | Day-To-Day | Back | 01 Dec | 2 | Free agent |
| Dean Wade | PHI | Day-To-Day | Hamstring | 01 Dec | 2 | Free agent |
| Damian Lillard | POR | Out | Right Calf Soreness | 01 Dec | 2 | Matt Wright's Foxies |
| Andre Drummond | NY | Out | Concussion | 01 Dec | 2 | Free agent |
| Tyler Herro | MIL | Day-To-Day | Right Foot Soreness | 30 Nov | 1 | Snow Time Lakers |
| Tristan Vukcevic | WSH | Out | Left Hip Pinched Nerve | 30 Nov | 1 | Free agent |
| Tobi Lawal | DAL | Out | Right Groin Strain | 30 Nov | 1 | Free agent |
| Steven Adams | HOU | Day-To-Day | Right Knee | 30 Nov | 1 | Free agent |
| Myles Turner | MIL | Day-To-Day | Leg | 30 Nov | 1 | Waivers |
| Moussa Diabate | CHA | Day-To-Day | Illness | 30 Nov | 1 | Team Nic Kerr |
| Moritz Wagner | BKN | Out | Left Knee Soreness | 30 Nov | 1 | Free agent |
| Kyrie Irving | DAL | Out | Left Knee | 30 Nov | 1 | Snow Time Lakers |
| Kyle Kuzma | MIL | Day-To-Day | Left Foot Soreness | 30 Nov | 1 | Free agent |
| Kasparas Jakucionis | MIL | Day-To-Day | Left Ankle | 30 Nov | 1 | Free agent |
| Jaylin Williams | OKC | Out | Back Spasms | 30 Nov | 1 | Free agent |
| Jalen Duren | DET | Out | Right Hamstring Strain | 30 Nov | 1 | **us** |
| Jaime Jaquez Jr. | MIL | Day-To-Day | Right Ankle | 30 Nov | 1 | Free agent |
| Dereck Lively II | DAL | Out | Right Foot Surgery | 30 Nov | 1 | Free agent |
| Caleb Martin | DAL | Day-To-Day | Left Ankle Sprain | 30 Nov | 1 | Free agent |
| Cade Cunningham | DET | Out | Knee | 30 Nov | 1 | **us** |
| Anthony Davis | WSH | Day-To-Day | Illness | 30 Nov | 1 | Melbourne poopoo |
| Aday Mara | OKC | Out | Right Lower Leg Bruise | 30 Nov | 1 | Waivers |
| Zach LaVine | SAC | Day-To-Day | Right Knee Soreness | 29 Nov | 0 | Dr White Slong |
| Zach Edey | MEM | Day-To-Day | Left Ankle Soreness | 29 Nov | 0 | Free agent |
| Yanic Konan Niederhauser | LAC | Day-To-Day | Right Toe | 29 Nov | 0 | Free agent |
| Svi Mykhailiuk | UTAH | Day-To-Day | Left Calf Strain | 29 Nov | 0 | Free agent |
| Rudy Gobert | MIN | Day-To-Day | Right Foot Soreness | 29 Nov | 0 | Free agent |
| Paolo Banchero | ORL | Out | Right Ankle Sprain | 29 Nov | 0 | Dr White Slong |
| OG Anunoby | NY | Out | Left Calf Soreness | 29 Nov | 0 | Cream Abdul-Yammar |
| Noah Penda | ORL | Out | Right Hamstring Strain | 29 Nov | 0 | Free agent |
| Mo Bamba | UTAH | Day-To-Day | Illness | 29 Nov | 0 | Free agent |
| Mitchell Robinson | BOS | Out | Illness | 29 Nov | 0 | Free agent |
| Miles McBride | NY | Out | Left Groin Soreness | 29 Nov | 0 | Free agent |
| Kevin Porter Jr. | ORL | Day-To-Day | Not Injury Related | 29 Nov | 0 | Free agent |
| Keldon Johnson | SA | Day-To-Day | Left Knee Soreness | 29 Nov | 0 | Free agent |
| Josh Hart | NY | Day-To-Day | Left Calf | 29 Nov | 0 | Dr White Slong |
| Jordan Clarkson | NY | Out | Right Foot Plantar Fasciitis | 29 Nov | 0 | Free agent |
| Jonathan Isaac | ORL | Out | Left Knee | 29 Nov | 0 | Free agent |
| Jaylen Clark | MIN | Out | Right Hamstring | 29 Nov | 0 | Free agent |
| Ja'Kobe Walter | TOR | Day-To-Day | Right Quadriceps Bruise | 29 Nov | 0 | Free agent |
| Ja Morant | POR | Out | Left Hamstring | 29 Nov | 0 | Free agent |
| Izaiyah Nelson | ORL | Out | Left Ankle Surgery | 29 Nov | 0 | Free agent |
| Isaiah Stewart | MEM | Day-To-Day | Right Hip Soreness | 29 Nov | 0 | Free agent |
| Immanuel Quickley | TOR | Day-To-Day | Right Foot Soreness | 29 Nov | 0 | Cream Abdul-Yammar |
| Gui Santos | GS | Day-To-Day | Left Knee Soreness | 29 Nov | 0 | Free agent |
| Evan Mobley | CLE | Out | Left Toe Sprain | 29 Nov | 0 | Matt Wright's Foxies |
| Duncan Robinson | DET | Out | Left Quadriceps Strain | 29 Nov | 0 | Free agent |
| Dejounte Murray | NO | Out | Ankle | 29 Nov | 0 | Free agent |
| Collin Murray-Boyles | TOR | Day-To-Day | Left Knee Bruise | 29 Nov | 0 | Free agent |
| Chris Youngblood | POR | Out | Right Heel Bruise | 29 Nov | 0 | Free agent |
| Bradley Beal | LAC | Out | Right Knee Inflammation | 29 Nov | 0 | Free agent |
| Bennedict Mathurin | NO | Out | Left Foot Plantar Fasciitis | 29 Nov | 0 | Free agent |
| Anthony Black | ORL | Day-To-Day | Back | 29 Nov | 0 | **us** |
| Michael Ajayi | CHA | Day-To-Day | Left Lower Leg | 28 Nov | -1 | — |

## Sources

- ESPN NBA injury feed and box scores (`site.api.espn.com`); ESPN fantasy API, league 423671879 (`kona_player_info`, `mTeam`, `mRoster`, `proTeamSchedules_wl`), read 2026-11-29 06:38 UTC.
