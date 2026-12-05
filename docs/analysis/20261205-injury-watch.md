# Injury Watch: 05 Dec 2026

- Generated 2026-12-05 18:39 UTC by `council/injury_watch.py`. This is **a report, not a council verdict**.
- **Injuries:** 96 players in ESPN's injury feed. 83 of them are projected at 10+ FP/g by ESPN, whatever the expected absence, on 28 teams.
- **Method:** each team's last 10 finished games, re-scored from ESPN's box scores. Each teammate's minutes and FP are split into games without the absentees against games with them, or against ESPN's projection when they have been out all season.
  - *Best placed* means 3+ minutes gained, ordered by FP/g in the games without the absentees.
  - A pickup is a free agent or waiver player getting 18+ minutes in those games.
- **Checks:** no NBA game was in progress. All 1104 pool players' current, projected, L7, L15, L30 and 2026 averages re-score with `scripts/league_scoring.py` to ESPN's totals (0 mismatches).
- **L7 / L15 / L30:** FP/g over the last 7, 15 and 30 days, games in brackets, from ESPN's rolling splits, re-scored with `scripts/league_scoring.py`. **A → B** means `council/gamelog.py` dropped an outlier from that window (a bad game 12+ FP under the next worst, or a short game 10+ minutes under the next fewest); B is the average without it.
- **Games** is games left this week (30 Nov–06 Dec) / next week (07 Dec–13 Dec).
- **ESPN est.** is ESPN's estimated return. The skill adds the reported timeline beside it.

## Pickups for us

Free agents and waiver players getting 18+ minutes and 20+ FP/g since an absence opened their role, best first. Waiver players clear in 24 hours. *Also out* names short-term absences in the same games, which inflate the gain until those players return. **†** marks FP/g without the absentees that rests on 1 or 2 games (small sample).

Our five lowest current FP/g: Scoot Henderson 16.7 (L7 34.3), Coby White 27.2 (L7 50.0), Matas Buzelis 27.3 (L7 35.3), Kel'el Ware 30.4 (L7 67.0), Jusuf Nurkic 32.8 (L7 31.7). A pickup at or above **32.8** beats all five.

| Player | NBA | Opening | Games without | Min without | Δ min | FP/g without | Season FP/g | L7 | L15 | L30 | League | Owned | Games |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Joan Beringer** | MIN | Rudy Gobert (06 Dec), LaMelo Ball (06 Dec), Donte DiVincenzo (03 Jan), Anthony Edwards (21 Dec) | 1 | 40.0 | +22.3 | **64.0** † | 22.7 | 41.7 (3) | 30.3 (7) | 23.4 (14) | Free agent | 3% | 1 / 2 |
| **Bones Hyland** | MIN | Rudy Gobert (06 Dec), LaMelo Ball (06 Dec), Donte DiVincenzo (03 Jan), Anthony Edwards (21 Dec) | 1 | 25.0 | +6.3 | **55.0** † | 23.3 | 39.0 (3) | 31.1 (7) | 25.5 (14) | Free agent | 9% | 1 / 2 |
| **Daniel Gafford** | DAL | Marcus Sasser (14 Dec), Caleb Martin (14 Dec), Dereck Lively II (14 Dec) | 2 | 33.0 | +9.9 | **52.0** † | 29.7 | 36.7 (3) | 35.3 (7) | 28.6 (14) | Free agent | 38% | 0 / 0 |
| **Jakob Poeltl** | TOR | RJ Barrett (13 Dec), Kawhi Leonard (13 Dec), Trayce Jackson-Davis (07 Dec) | 1 | 35.0 | +9.0 | **48.0** † | 29.1 | 31.3 (3) | 36.8 (6) | 34.6 (13) | Free agent | 41% | 0 / 3 |
| **Bryce McGowens** | NO | Herbert Jones (07 Dec), Bennedict Mathurin (07 Dec), Jalen Green (07 Dec), Julian Reese (06 Dec) | 1 | 31.0 | +14.0 | **45.0** † | 15.3 | 31.0 (3) | 24.5 (4) | 19.0 (7) | Free agent | 0% | 0 / 3 |
| **Brook Lopez** | LAC | Brandon Ingram (06 Dec) | 5 | 26.6 | +4.6 | **41.8** | 29.8 | 34.7 (3) | 26.0 (7) | 31.0 (13) | Free agent | 34% | 1 / 2 |
| **Buddy Hield** | CHI | Norman Powell (10 Dec), Caleb Wilson (13 Dec) | 6 | 28.8 | +8.6 | **36.5** | 23.0 | 32.7 (3) | 34.3 (7) | 30.5 (11) | Free agent | 9% | 0 / 3 |
| **Kenrich Williams** | OKC | Ajay Mitchell (06 Dec), Jaylin Williams (10 Dec), Jalen Williams (02 Mar), Cason Wallace (02 Mar), Chet Holmgren (02 Jan) | 1 | 35.0 | +11.3 | **35.0** † | 21.2 | 20.0 (3) | 28.4 (7) | 25.0 (14) | Free agent | 3% | 1 / 2 |
| **Dominick Barlow** | PHI | Dean Wade (12 Dec), Jaylen Brown (12 Dec) | 4 | 21.0 | +5.0 | **34.8** | 31.7 | 36.5 (2) | 31.7 (6) | 31.7 (6) | Free agent | 9% | 0 / 1 |
| **Ryan Rollins** | MIL | Kasparas Jakucionis (06 Dec), Myles Turner (12 Jan) | 2 | 33.5 | +7.2 | **34.0** † | 25.6 | 39.0 (3) | 28.1 (7) | 26.6 (13) | Free agent | 51% | 1 / 2 |
| **Brice Sensabaugh** | UTAH | Josh Green (06 Dec), Svi Mykhailiuk (06 Dec), Lauri Markkanen (04 Jan), Jaren Jackson Jr. (14 Dec) | 1 | 28.0 | +3.7 | **32.0** † | 20.7 | 29.0 (3) | 25.9 (7) | 23.9 (15) | Waivers | 9% | 1 / 2 |
| **Allen Graves** | TOR | RJ Barrett (13 Dec), Kawhi Leonard (13 Dec), Trayce Jackson-Davis (07 Dec) | 1 | 33.0 | +7.9 | **32.0** † | 19.3 | 32.7 (3) | 34.0 (6) | 22.3 (13) | Free agent | 2% | 0 / 3 |
| **Andrew Wiggins** | MIA | Pelle Larsson (07 Dec) | 3 | 29.7 | +7.0 | **29.7** | 19.4 | 15.0 (3) | 17.3 (6) | 19.6 (13) | Free agent | 41% | 0 / 3 |
| **Mikel Brown Jr.** | BKN | Moritz Wagner (07 Dec), Nolan Traore (27 Jan) | 4 | 27.8 | +4.2 | **29.0** | 20.6 | 25.7 (3) | 24.7 (7) | 21.5 (11) | Free agent | 7% | 0 / 3 |
| **AJ Green** | MIL | Kasparas Jakucionis (06 Dec), Myles Turner (12 Jan) | 2 | 21.5 | +12.1 | **28.5** † | 10.9 | 20.7 (3) | 10.6 (7) | 9.1 (14) | Free agent | 1% | 1 / 2 |
| **Tristan da Silva** | ORL | Noah Penda (14 Dec), Jonathan Isaac (14 Dec), Paolo Banchero (14 Dec) | 9 | 28.9 | +7.5 | **28.4** | 27.2 | 40.0 (3) | 30.0 (6) | 28.1 (11) | Free agent | 11% | 1 / 2 |
| **Terrence Shannon Jr.** | MIN | Rudy Gobert (06 Dec), LaMelo Ball (06 Dec), Donte DiVincenzo (03 Jan), Anthony Edwards (21 Dec) | 1 | 30.0 | +3.4 | **28.0** † | 22.4 | 28.0 (3) | 24.9 (7) | 23.7 (13) | Free agent | 8% | 1 / 2 |
| **Charles Bassey** | GS | Stephen Curry (07 Dec), Kristaps Porzingis (02 Jan), Moses Moody (30 Dec), Jimmy Butler III (02 Jan) | 9 | 22.1 | +9.1 | **27.3** | 24.1 | 32.5 (2) | 31.0 (5) | 26.9 (13) | Free agent | 4% | 0 / 3 |
| **John Collins** | DET | Cade Cunningham (13 Dec), Jalen Duren (13 Dec), Taurean Prince (26 Dec) | 6 | 26.3 | +3.6 | **27.0** | 24.5 | 22.7 (3) | 24.3 (7) | 26.2 (13) | Free agent | 58% | 1 / 1 |
| **Anthony Black** | ORL | Noah Penda (14 Dec), Jonathan Isaac (14 Dec), Paolo Banchero (14 Dec) | 9 | 33.0 | +4.1 | **27.0** | 33.3 | 20.5 (2) | 22.4 (5) | 32.3 (12) | Free agent | 59% | 1 / 2 |
| **Kris Murray** | MEM | Scotty Pippen Jr. (12 Dec), Cameron Boozer (21 Dec), Jerami Grant (12 Dec), GG Jackson (18 Jan) | 7 | 28.3 | +23.0 | **26.9** | 14.8 | 28.0 (3) | 26.9 (7) | 16.5 (14) | Free agent | 4% | 1 / 1 |
| **Cam Thomas** | UTAH | Josh Green (06 Dec), Svi Mykhailiuk (06 Dec), Lauri Markkanen (04 Jan), Jaren Jackson Jr. (14 Dec) | 1 | 19.0 | +3.0 | **26.0** † | 18.0 | 18.0 (2) | 18.0 (2) | 18.0 (2) | Free agent | 7% | 1 / 2 |
| **Malik Monk** | SAC | Zach LaVine (16 Dec), Ben Simmons (01 Oct) | 3 | 23.0 | +7.8 | **26.0** | 15.8 | 26.0 (1) | 16.0 (5) | 16.8 (11) | Free agent | 10% | 1 / 2 |
| **Cameron Johnson** | DEN | Spencer Jones (17 Dec) | 2 | 33.5 | +3.8 | **26.0** † | 24.8 | 25.3 (3) | 29.9 (7) | 26.5 (13) | Free agent | 13% | 1 / 2 |
| **Leaky Black** | SAC | Zach LaVine (16 Dec), Ben Simmons (01 Oct) | 5 | 19.8 | +6.8 | **25.4** | 18.1 | 22.7 (3) | 15.6 (7) | 18.6 (13) | Free agent | 0% | 1 / 2 |
| **Javonte Green** | DET | Cade Cunningham (13 Dec), Jalen Duren (13 Dec), Taurean Prince (26 Dec) | 6 | 22.7 | +3.7 | **24.5** | 16.6 | 13.7 (3) | 18.6 (7) | 18.3 (13) | Free agent | 1% | 1 / 1 |
| **Trevon Brazile** | DEN | Spencer Jones (17 Dec) | 2 | 22.0 | +9.5 | **24.5** † | 15.6 | 19.0 (3) | 13.4 (7) | 12.3 (13) | Free agent | 1% | 1 / 2 |
| **Miles McBride** | NY | Andre Drummond (06 Dec), Karl-Anthony Towns (06 Dec), Jordan Clarkson (06 Dec) | 1 | 20.0 | +6.8 | **24.0** † | 14.6 | 15.7 (3) | 13.8 (4) | 13.5 (11) | Free agent | 1% | 1 / 2 |
| **Christian Anderson** | CHA | Dennis Schroder (12 Dec), Kon Knueppel (12 Dec) | 10 | 20.2 | — | **23.8** | 15.4 | 22.3 (3) | 26.5 (6) | 22.1 (11) | Free agent | 1% | 0 / 3 |
| **Ryan Conwell** | MIA | Pelle Larsson (07 Dec) | 3 | 29.7 | +6.0 | **23.7** | 15.7 | 21.7 (3) | 18.3 (6) | 20.4 (13) | Free agent | 0% | 0 / 3 |
| **Quenton Jackson** (out, ESPN est. back 26 Feb) | IND | Tyrese Haliburton (07 Dec) | 8 | 20.5 | +3.5 | **23.4** | 22.9 | 25.5 (2) | 18.7 (6) | 21.6 (12) | Free agent | 2% | 0 / 3 |
| **Keaton Wagler** | LAC | Brandon Ingram (06 Dec) | 5 | 22.2 | +5.0 | **23.2** | 18.3 | 20.0 (3) | 14.1 (7) | 17.2 (13) | Free agent | 7% | 1 / 2 |
| **Precious Achiuwa** | SAC | Zach LaVine (16 Dec), Ben Simmons (01 Oct) | 4 | 19.8 | +6.4 | **22.8** | 24.0 | 22.7 (3) | 21.2 (6) | 18.6 (10) | Free agent | 11% | 1 / 2 |
| **Jordan Goodwin** | PHX | Dejounte Murray (06 Dec), Mark Williams (03 Feb) | 10 | 22.2 | — | **22.6** | 24.0 | 18.0 (3) → 29.5 (2) | 21.1 (7) → 25.5 (6) | 23.8 (12) → 26.5 (11) | Free agent | 2% | 1 / 2 |
| **Mohamed Diawara** | NY | Andre Drummond (06 Dec), Karl-Anthony Towns (06 Dec), Jordan Clarkson (06 Dec) | 1 | 18.0 | +10.6 | **22.0** † | 9.2 | 17.0 (3) | 10.3 (6) | 9.0 (9) | Free agent | 0% | 1 / 2 |
| **Gui Santos** | GS | Stephen Curry (07 Dec), Kristaps Porzingis (02 Jan), Moses Moody (30 Dec), Jimmy Butler III (02 Jan) | 9 | 19.7 | +7.7 | **21.6** | 17.6 | 21.0 (2) | 26.4 (5) | 17.8 (12) | Free agent | 1% | 0 / 3 |
| **Luguentz Dort** (day to day, ESPN est. back 08 Dec) | ATL | CJ McCollum (19 Dec) | 8 | 25.2 | +6.2 | **21.1** | 19.8 | 19.8 (4) → 24.7 (3) | 19.7 (7) → 22.2 (6) | 21.3 (13) → 22.7 (12) | Free agent | 5% | 0 / 1 |
| **Goga Bitadze** | ORL | Noah Penda (14 Dec), Jonathan Isaac (14 Dec), Paolo Banchero (14 Dec) | 10 | 19.7 | +6.4 | **21.0** | 16.2 | 24.7 (3) | 18.2 (6) | 18.8 (13) | Free agent | 0% | 1 / 2 |
| **Jaylon Tyson** | CLE | Norchad Omier (13 Jan), Nae'Qwan Tomlin (15 Dec), Evan Mobley (10 Dec) | 5 | 28.6 | +5.6 | **20.8** | 17.3 | 20.7 (3) | 14.2 (5) | 16.5 (8) | Free agent | 2% | 1 / 2 |
| **Adem Bona** | PHI | Dean Wade (12 Dec), Jaylen Brown (12 Dec) | 5 | 18.2 | +9.2 | **20.6** | 15.1 | 24.5 (4) | 18.9 (7) | 18.9 (7) | Free agent | 1% | 0 / 1 |
| **Emanuel Sharp** | SAC | Zach LaVine (16 Dec), Ben Simmons (01 Oct) | 5 | 23.0 | +11.0 | **20.0** | 11.9 | 22.3 (3) | 13.3 (7) | 13.1 (13) | Free agent | 0% | 1 / 2 |

## Injured and available, back soon

Free agents and waiver players ESPN expects back within 14 days, worth 25+ FP/g on their current, projected or last-season average.

- **Our IR slot:** taken by Jalen Duren. A stash costs a bench spot until it frees up.

| Player | NBA | Injury | ESPN est. | Days | Current FP/g | L7 | L15 | L30 | Projected | 2026 | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Damian Lillard** | POR | Right Calf Soreness | 12 Dec | 7 | 31.4 | — | 34.0 (3) | 30.8 (11) | 38.6 | 0.0 | Free agent | 90% | 1 / 1 |
| **Rudy Gobert** | MIN | Foot | 06 Dec | 1 | 28.0 | 39.0 (2) | 34.3 (6) | 28.8 (13) | 34.3 | 38.2 | Free agent | 70% | 1 / 2 |
| **Jaren Jackson Jr.** | UTAH | Right Knee | 14 Dec | 9 | 27.0 | — | — | — | 38.1 | 35.9 | Free agent | 54% | 1 / 2 |
| **Norman Powell** | CHI | Right Hamstring Strain | 10 Dec | 5 | 30.1 | — | 21.0 (1) | 36.2 (5) | 36.0 | 33.0 | Free agent | 72% | 0 / 3 |
| **Kon Knueppel** | CHA | Left Hamstring Strain | 12 Dec | 7 | -2.0 | — | — | — | 35.2 | 34.1 | Free agent | 76% | 0 / 3 |
| **Caleb Wilson** | CHI | Right Hand | 13 Dec | 8 | 34.9 | — | — | 25.0 (2) | 34.9 | — | Free agent | 77% | 0 / 3 |
| **Julian Reese** | NO | Right Knee | 06 Dec | 1 | 4.3 | — | — | 4.6 (5) | — | 33.8 | Free agent | 0% | 0 / 3 |
| **CJ McCollum** | ATL | Left Calf Strain | 19 Dec | 14 | 28.9 | — | — | 30.0 (5) → 36.2 (4) | 32.4 | 32.7 | Free agent | 58% | 0 / 1 |
| **Zach LaVine** | SAC | Right Knee Soreness | 16 Dec | 11 | 32.6 | — | 31.3 (3) | 32.0 (8) | 32.0 | 28.3 | Free agent | 72% | 1 / 2 |
| **Jalen Green** | NO | Illness | 07 Dec | 2 | 22.2 | 20.0 (2) | 22.8 (6) | 22.1 (14) | 32.4 | 27.3 | Free agent | 58% | 0 / 3 |
| **Scotty Pippen Jr.** | MEM | Back Soreness | 12 Dec | 7 | 14.2 | — | — | — | 30.6 | 27.1 | Free agent | 7% | 1 / 1 |
| **Tobias Harris** | SA | Left Calf Strain | 08 Dec | 3 | — | — | — | — | 30.1 | 28.0 | Free agent | 39% | 0 / 1 |
| **Jerami Grant** | MEM | Left Calf | 12 Dec | 7 | 20.3 | — | — | 21.7 (7) → 25.0 (6) | 27.0 | 28.8 | Free agent | 6% | 1 / 1 |
| **Rui Hachimura** | LAC | Hamstring | 06 Dec | 1 | 27.6 | 37.0 (2) | 35.2 (6) | 29.7 (12) | 24.0 | 21.0 | Free agent | 29% | 1 / 2 |
| **Bennedict Mathurin** | NO | Foot | 07 Dec | 2 | 8.0 | -1.0 (1) | -1.0 (1) | 2.4 (5) | 25.1 | 27.6 | Free agent | 6% | 0 / 3 |
| **Dereck Lively II** | DAL | Right Foot Surgery | 14 Dec | 9 | — | — | — | — | 27.4 | 21.3 | Free agent | 4% | 0 / 0 |
| **Robert Williams III** | POR | Illness | 05 Dec | 0 | 24.0 | — | 22.8 (4) | 22.5 (10) | 26.9 | 26.6 | Free agent | 3% | 1 / 1 |
| **Bradley Beal** | LAC | Right Knee Inflammation | 06 Dec | 1 | — | — | — | — | 25.6 | 10.5 | Free agent | 1% | 1 / 2 |
| **T.J. McConnell** | IND | Hamstring | 07 Dec | 2 | 22.7 | 32.0 (2) | 23.0 (3) | 22.7 (9) | 24.4 | 25.5 | Free agent | 7% | 0 / 3 |

## Yet to play this season

Injured players with no game yet this season, worth 25+ FP/g on ESPN's projection or last season, by expected return. None has played this season, so none has an L7, L15 or L30. Their value is last season and the projection. Our five-lowest floor is 32.8.

| Player | NBA | Injury | ESPN est. | Days | Projected FP/g (min) | 2026 FP/g (GP) | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---|---:|---|
| **Bradley Beal** | LAC | Right Knee Inflammation | 06 Dec | 1 | 25.6 (25.3) | 10.5 (6) | Free agent | 1% | 1 / 2 |
| **Tobias Harris** | SA | Left Calf Strain | 08 Dec | 3 | 30.1 (30.5) | 28.0 (63) | Free agent | 39% | 0 / 1 |
| **Dereck Lively II** | DAL | Right Foot Surgery | 14 Dec | 9 | 27.4 (23.6) | 21.3 (7) | Free agent | 4% | 0 / 0 |
| **Jimmy Butler III** | GS | Right Knee Surgery | 02 Jan | 28 | 38.8 (32.4) | 41.6 (38) | Free agent | 27% | 0 / 3 |
| **Kristaps Porzingis** | GS | Illness | 02 Jan | 28 | 36.9 (27.7) | 32.3 (32) | Free agent | 30% | 0 / 3 |
| **Donte DiVincenzo** | MIN | Right Achilles Surgery | 03 Jan | 29 | 23.0 (24.1) | 29.4 (82) | Free agent | 2% | 1 / 2 |
| **Mark Williams** | PHX | Left Shoulder Surgery | 03 Feb | 60 | 31.0 (24.9) | 31.9 (60) | Free agent | 5% | 1 / 2 |
| **Shaedon Sharpe** | POR | Right Knee Surgery | 02 Mar | 87 | 24.8 (25.4) | 31.2 (50) | Free agent | 6% | 1 / 1 |

## Our injured players

- **Cade Cunningham** (DET): Out, Right Knee; ESPN est. back 13 Dec.
- **Jalen Duren** (DET): Out, Left Ankle Sprain; ESPN est. back 13 Dec.
- **Kawhi Leonard** (TOR): Out, Left Knee Inflammation; ESPN est. back 13 Dec.

## Who takes the minutes, team by team

**†** marks FP/g without the absentees that rests on 1 or 2 games (small sample).

### LAC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Brandon Ingram | Achilles | 06 Dec | 35.3 | 30.2 | Melbourne poopoo |
| Darius Garland | Right Groin Soreness | 06 Dec | 35.2 | 32.9 | Lauri Birds |
| Rui Hachimura | Hamstring | 06 Dec | 30.6 | 27.6 | Free agent |
| Bradley Beal | Right Knee Inflammation | 06 Dec | 25.3 | 10.5 | Free agent |
| Jordan Miller | Left Shoulder Surgery | 02 Mar | 22.0 | 20.4 | Free agent |
| Yanic Konan Niederhauser | Right Toe Soreness | 10 Dec | 12.6 | 9.8 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them. Split on Brandon Ingram alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Brook Lopez | C | 5 | 26.6 | +4.6 | 5 | **41.8** | 19.2 | 34.7 (3) | 26.0 (7) | 31.0 (13) | Free agent | 34% |
| Keaton Wagler | PG/SG | 5 | 22.2 | +5.0 | 0 | **23.2** | 8.0 | 20.0 (3) | 14.1 (7) | 17.2 (13) | Free agent | 7% |
| Kobe Sanders | SG | 5 | 20.2 | +13.7 | 1 | **15.2** | 2.5 | 13.5 (2) | 8.3 (6) | 10.9 (12) | Free agent | 0% |
| Gradey Dick | SG/SF | 5 | 15.2 | +10.2 | 0 | **9.6** | 5.0 | 8.0 (1) | 11.0 (3) | 14.4 (9) | Free agent | 1% |

### OKC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jalen Williams | Left Leg Fracture | 02 Mar | 32.8 | 26.3 | Free agent |
| Ajay Mitchell | Undisclosed | 06 Dec | 30.6 | 31.5 | Lauri Birds |
| Chet Holmgren | Right Knee | 02 Jan | 30.0 | 40.0 | Free agent |
| Cason Wallace | Left Shoulder Surgery | 02 Mar | 26.6 | 18.7 | Free agent |
| Jaylin Williams | Back Spasms | 10 Dec | 19.7 | 8.1 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Shai Gilgeous-Alexander | PG | 1 | 39.0 | +3.4 | 1 | **56.0** † | 53.0 | 51.3 (3) | 53.3 (6) | 49.8 (13) | Matt Wright's Foxies | 100% |
| Kenrich Williams | SF | 1 | 35.0 | +11.3 | 1 | **35.0** † | 28.8 | 20.0 (3) | 28.4 (7) | 25.0 (14) | Free agent | 3% |
| Alex Caruso | PG/SG | 1 | 27.0 | +5.5 | 0 | **14.0** † | 31.0 | 34.7 (3) | 36.8 (4) | 25.2 (11) | Free agent | 17% |
| Nikola Topic | PG | 1 | 16.0 | +7.0 | 0 | **11.0** † | 3.0 | — | — | 5.7 (3) | Free agent | 0% |

### POR

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Damian Lillard | Right Calf Soreness | 12 Dec | 31.4 | 31.4 | Free agent |
| Shaedon Sharpe | Right Knee Surgery | 02 Mar | 29.4 | 31.2 | Free agent |
| Jrue Holiday | Left Shoulder Soreness | 05 Dec | 29.4 | 30.4 | Lauri Birds |
| Vit Krejci | Left Ankle | 12 Jan | 25.7 | 7.0 | Free agent |
| Robert Williams III | Illness | 05 Dec | 20.0 | 24.0 | Free agent |

Last 10 games: 4 game(s) without them, 6 with them. Split on Damian Lillard alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Donovan Clingan | C | 4 | 33.2 | +6.4 | 4 | **47.8** | 45.7 | 51.0 (3) | 48.9 (7) | 43.3 (15) | Snow Time Lakers | 89% |
| Scoot Henderson | PG/SG | 4 | 31.5 | +6.3 | 0 | **36.2** | 18.5 | 34.3 (3) | 26.7 (7) | 19.7 (15) | **us** | 20% |
| Micah Potter | C | 4 | 14.5 | +10.8 | 0 | **15.5** | 2.3 | 12.0 (3) | 12.4 (5) | 10.1 (9) | Free agent | 0% |

### MIN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Anthony Edwards | Right Knee Surgery | 21 Dec | 35.8 | 52.5 | Melbourne poopoo |
| LaMelo Ball | Left Ankle Sprain | 06 Dec | 32.9 | 34.4 | Cream Abdul-Yammar |
| Rudy Gobert | Foot | 06 Dec | 32.5 | 28.0 | Free agent |
| Donte DiVincenzo | Right Achilles Surgery | 03 Jan | 30.5 | 29.4 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Joan Beringer | C | 1 | 40.0 | +22.3 | 1 | **64.0** † | 22.1 | 41.7 (3) | 30.3 (7) | 23.4 (14) | Free agent | 3% |
| Bones Hyland | PG | 1 | 25.0 | +6.3 | 0 | **55.0** † | 22.7 | 39.0 (3) | 31.1 (7) | 25.5 (14) | Free agent | 9% |
| Jaden McDaniels | SF/PF | 1 | 37.0 | +3.4 | 1 | **38.0** † | 45.4 | 29.3 (3) | 45.0 (7) | 43.7 (14) | Melbourne poopoo | 94% |
| Terrence Shannon Jr. | SG | 1 | 30.0 | +3.4 | 1 | **28.0** † | 26.8 | 28.0 (3) | 24.9 (7) | 23.7 (13) | Free agent | 8% |
| 4592979 |  | 1 | 16.0 | +7.4 | 0 | **11.0** † | 7.2 | — | — | — | — | 0% |

### NO

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jalen Green | Illness | 07 Dec | 32.4 | 22.2 | Free agent |
| Julian Reese | Right Knee | 06 Dec | 30.9 | 4.3 | Free agent |
| Bennedict Mathurin | Foot | 07 Dec | 30.0 | 8.0 | Free agent |
| Herbert Jones | Right Knee Tendinitis | 07 Dec | 28.4 | 15.8 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Bryce McGowens | SG | 1 | 31.0 | +14.0 | 1 | **45.0** † | 17.7 | 31.0 (3) | 24.5 (4) | 19.0 (7) | Free agent | 0% |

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
| Charles Bassey | C | 9 | 22.1 | +9.1 | 7 | **27.3** | 21.0 | 32.5 (2) | 31.0 (5) | 26.9 (13) | Free agent | 4% |
| Gui Santos | SF | 9 | 19.7 | +7.7 | 1 | **21.6** | -2.0 | 21.0 (2) | 26.4 (5) | 17.8 (12) | Free agent | 1% |
| Brandon Williams | PG/SG | 4 | 14.5 | — | 0 | **16.8** | — | 19.0 (2) | 16.8 (4) | 16.0 (7) | Free agent | 1% |
| Gary Payton II | SG | 9 | 14.9 | — | 0 | **12.9** | — | 6.5 (2) | 13.8 (5) | 12.7 (11) | Free agent | 0% |

### MEM

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Cameron Boozer | Right Ankle Sprain | 21 Dec | 31.7 | 38.9 | Free agent |
| Jerami Grant | Left Calf | 12 Dec | 29.8 | 20.3 | Free agent |
| Scotty Pippen Jr. | Back Soreness | 12 Dec | 25.1 | 14.2 | Free agent |
| GG Jackson | Left Foot Surgery | 18 Jan | 23.0 | 12.4 | Free agent |

Last 10 games: 7 game(s) without them, 3 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Kris Murray | PF | 7 | 28.3 | +23.0 | 6 | **26.9** | 4.0 | 28.0 (3) | 26.9 (7) | 16.5 (14) | Free agent | 4% |
| Taylor Hendricks | PF | 7 | 23.4 | +3.4 | 0 | **14.4** | 26.7 | 21.7 (3) | 14.4 (7) | 19.7 (15) | Free agent | 2% |
| Lawson Lovering | C | 4 | 12.5 | — | 1 | **4.8** | — | 2.0 (3) | 4.8 (4) | 4.8 (4) | Free agent | 0% |

### UTAH

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Lauri Markkanen | Right Hand Fracture | 04 Jan | 34.4 | 32.5 | Free agent |
| Jaren Jackson Jr. | Right Knee | 14 Dec | 31.4 | 27.0 | Free agent |
| Svi Mykhailiuk | Left Calf Strain | 06 Dec | 23.1 | 13.8 | Free agent |
| Josh Green | Right Ankle Sprain | 06 Dec | 19.9 | 10.4 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Darryn Peterson | PG/SG | 1 | 37.0 | +6.2 | 1 | **51.0** † | 28.9 | 39.7 (3) | 35.3 (7) | 35.5 (15) | Matt Wright's Foxies | 79% |
| Ace Bailey | SF/PF | 1 | 38.0 | +8.9 | 1 | **42.0** † | 28.6 | 40.3 (3) | 31.9 (7) | 30.7 (15) | Dr White Slong | 67% |
| Brice Sensabaugh | SG/SF | 1 | 28.0 | +3.7 | 1 | **32.0** † | 29.2 | 29.0 (3) | 25.9 (7) | 23.9 (15) | Waivers | 9% |
| Cam Thomas | SG/SF | 1 | 19.0 | +3.0 | 0 | **26.0** † | 10.0 | 18.0 (2) | 18.0 (2) | 18.0 (2) | Free agent | 7% |
| Keyonte George | PG/SG | 1 | 40.0 | +4.4 | 1 | **20.0** † | 38.6 | 39.7 (3) | 32.3 (7) | 36.3 (14) | Cream Abdul-Yammar | 90% |

### IND

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Tyrese Haliburton | Left Hamstring | 07 Dec | 33.1 | 47.8 | Lauri Birds |
| Ben Sheppard | Left Knee | 02 Jan | 21.4 | 5.0 | Free agent |
| Quenton Jackson | Foot Fracture | 26 Feb | 21.0 | 22.9 | Free agent |
| T.J. McConnell | Hamstring | 07 Dec | 17.8 | 22.7 | Free agent |

Last 10 games: 9 game(s) without them, 1 with them. Split on Tyrese Haliburton alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Andrew Nembhard | PG/SG | 7 | 32.7 | +5.7 | 7 | **25.6** | 18.0 | 25.7 (3) | 26.4 (7) | 27.7 (11) | Matt Wright's Foxies | 65% |
| Quenton Jackson (out, ESPN est. back 26 Feb) | PG/SG | 8 | 20.5 | +3.5 | 2 | **23.4** | 17.0 | 25.5 (2) | 18.7 (6) | 21.6 (12) | Free agent | 2% |
| Jalen Slawson | SF | 9 | 14.4 | — | 0 | **21.8** | — | 9.5 (2) | 23.8 (6) | 19.7 (11) | Free agent | 0% |
| Braden Smith | PG | 6 | 19.7 | — | 2 | **19.5** | — | 37.0 (1) | 17.4 (5) | 15.6 (8) | Free agent | 0% |
| Jay Huff | C | 7 | 12.1 | — | 0 | **13.4** | — | 15.0 (1) | 9.8 (4) | 11.7 (9) | Free agent | 0% |

### DET

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Cade Cunningham | Right Knee | 13 Dec | 34.9 | 48.8 | **us** |
| Jalen Duren | Left Ankle Sprain | 13 Dec | 31.0 | 33.5 | **us** |
| Taurean Prince | Right Knee Surgery | 26 Dec | 23.6 | 5.3 | Free agent |

Last 10 games: 6 game(s) without them, 4 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Isaiah Joe | SG | 6 | 28.8 | +6.8 | 3 | **38.8** | 22.5 | 47.3 (3) | 36.4 (7) | 34.8 (8) | Snow Time Lakers | 28% |
| John Collins | PF/C | 6 | 26.3 | +3.6 | 6 | **27.0** | 19.5 | 22.7 (3) | 24.3 (7) | 26.2 (13) | Free agent | 58% |
| Javonte Green | SF | 6 | 22.7 | +3.7 | 3 | **24.5** | 11.2 | 13.7 (3) | 18.6 (7) | 18.3 (13) | Free agent | 1% |
| Elijah Harkless | SG | 6 | 16.2 | +13.2 | 0 | **18.0** | 1.5 | 13.0 (3) | 18.0 (5) | 13.9 (8) | Free agent | 0% |
| Duncan Robinson | SG/SF | 2 | 24.0 | +7.0 | 2 | **14.0** † | 13.0 | 14.0 (2) | 14.0 (2) | 17.8 (6) | Free agent | 35% |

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
| Dyson Daniels | PG/SG | 8 | 35.8 | +4.2 | 8 | **45.9** | 32.5 | 42.8 (4) | 46.1 (7) | 46.5 (13) | Snow Time Lakers | 97% |
| Luguentz Dort (day to day, ESPN est. back 08 Dec) | SG/SF | 8 | 25.2 | +6.2 | 0 | **21.1** | 15.0 | 19.8 (4) → 24.7 (3) | 19.7 (7) → 22.2 (6) | 21.3 (13) → 22.7 (12) | Free agent | 5% |
| Kingston Flemings | PG/SG | 6 | 26.5 | +9.5 | 6 | **17.3** | 0.0 | 18.5 (4) | 17.3 (6) | 16.9 (10) | Free agent | 4% |
| Zuby Ejiofor | PF | 8 | 16.5 | +4.5 | 0 | **15.0** | 12.0 | 22.2 (4) | 17.0 (7) | 16.0 (12) | Free agent | 0% |

### TOR

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| RJ Barrett | Right Hamstring Strain | 13 Dec | 34.1 | 36.4 | Dr White Slong |
| Kawhi Leonard | Left Knee Inflammation | 13 Dec | 32.8 | 40.0 | **us** |
| Trayce Jackson-Davis | Left Ankle Sprain | 07 Dec | 15.9 | 12.9 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Immanuel Quickley | PG/SG | 1 | 38.0 | +4.9 | 1 | **83.0** † | 37.9 | 44.0 (2) | 45.8 (5) | 40.2 (10) | Cream Abdul-Yammar | 81% |
| Jakob Poeltl | C | 1 | 35.0 | +9.0 | 1 | **48.0** † | 30.2 | 31.3 (3) | 36.8 (6) | 34.6 (13) | Free agent | 41% |
| Allen Graves | SF | 1 | 33.0 | +7.9 | 1 | **32.0** † | 24.1 | 32.7 (3) | 34.0 (6) | 22.3 (13) | Free agent | 2% |

### NY

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Karl-Anthony Towns | Right Achilles Soreness | 06 Dec | 32.7 | 52.4 | Melbourne poopoo |
| Andre Drummond | Concussion | 06 Dec | 19.6 | 17.1 | Free agent |
| Jordan Clarkson | Right Foot | 06 Dec | 19.0 | 9.3 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Miles McBride | PG/SG | 1 | 20.0 | +6.8 | 0 | **24.0** † | 7.0 | 15.7 (3) | 13.8 (4) | 13.5 (11) | Free agent | 1% |
| Mohamed Diawara | PF | 1 | 18.0 | +10.6 | 0 | **22.0** † | 8.0 | 17.0 (3) | 10.3 (6) | 9.0 (9) | Free agent | 0% |
| James Wiseman | C | 1 | 19.0 | +6.3 | 1 | **15.0** † | 16.5 | 18.3 (3) | 18.3 (6) | 15.0 (8) | Free agent | 0% |

### CHI

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Norman Powell | Right Hamstring Strain | 10 Dec | 33.8 | 30.1 | Free agent |
| Caleb Wilson | Right Hand | 13 Dec | 32.1 | 34.9 | Free agent |

Last 10 games: 6 game(s) without them, 4 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Josh Giddey | PG/SG | 5 | 30.8 | +5.6 | 5 | **43.2** | 28.5 | 31.5 (2) | 38.7 (6) | 38.9 (12) | Cream Abdul-Yammar | 93% |
| Jalen Smith | PF/C | 5 | 29.2 | +4.7 | 5 | **39.4** | 48.0 | 35.0 (3) | 39.4 (5) | 43.1 (10) | **us** | 56% |
| Buddy Hield | SG/SF | 6 | 28.8 | +8.6 | 6 | **36.5** | 21.8 | 32.7 (3) | 34.3 (7) | 30.5 (11) | Free agent | 9% |
| Matas Buzelis | SF/PF | 6 | 32.7 | +3.7 | 6 | **33.7** | 33.5 | 35.3 (3) | 30.7 (7) | 32.0 (13) | **us** | 70% |
| 4898010 |  | 1 | 22.0 | — | 0 | **31.0** † | — | — | — | — | — | 0% |

### CHA

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Kon Knueppel | Left Hamstring Strain | 12 Dec | 34.2 | -2.0 | Free agent |
| Dennis Schroder | Left Hamstring Strain | 12 Dec | 30.0 | 19.1 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Moussa Diabate | PF/C | 8 | 32.5 | +7.9 | 8 | **39.9** | 24.0 | 37.0 (2) | 43.6 (5) | 39.9 (8) | Team Nic Kerr | 54% |
| Christian Anderson | PG | 10 | 20.2 | — | 0 | **23.8** | — | 22.3 (3) | 26.5 (6) | 22.1 (11) | Free agent | 1% |
| Sion James | SF | 10 | 26.9 | — | 7 | **14.8** | — | 9.0 (3) | 12.2 (6) | 15.1 (11) | Free agent | 0% |

### CLE

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Evan Mobley | Left Toe Sprain | 10 Dec | 33.3 | 39.9 | Matt Wright's Foxies |
| Nae'Qwan Tomlin | Back | 15 Dec | 15.7 | 15.5 | Free agent |
| Norchad Omier | Foot Surgery | 13 Jan | 12.1 | 16.1 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Jaylon Tyson | SG/SF | 5 | 28.6 | +5.6 | 4 | **20.8** | 11.5 | 20.7 (3) | 14.2 (5) | 16.5 (8) | Free agent | 2% |

### PHI

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jaylen Brown | Left Hamstring | 12 Dec | 34.4 | 38.5 | Snow Time Lakers |
| Dean Wade | Left Hamstring | 12 Dec | 26.7 | 19.5 | Free agent |

Last 10 games: 7 game(s) without them, 3 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Dominick Barlow | PF/C | 4 | 21.0 | +5.0 | 3 | **34.8** | 23.5 | 36.5 (2) | 31.7 (6) | 31.7 (6) | Free agent | 9% |
| Adem Bona | C | 5 | 18.2 | +9.2 | 2 | **20.6** | 14.5 | 24.5 (4) | 18.9 (7) | 18.9 (7) | Free agent | 1% |
| Anfernee Simons | PG/SG | 7 | 24.3 | +4.6 | 1 | **16.3** | 10.7 | 7.0 (4) | 12.5 (8) | 15.7 (15) | Free agent | 12% |
| Rayan Rupert | SG | 2 | 15.5 | +15.5 | 0 | **12.0** † | 0.0 | 12.0 (2) | 12.0 (2) | 7.2 (4) | Free agent | 0% |
| Justin Edwards | SF | 4 | 15.5 | +12.5 | 0 | **9.2** | 9.0 | 16.5 (2) | 11.0 (4) | 5.9 (8) | Free agent | 0% |

### DAL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Dereck Lively II | Right Foot Surgery | 14 Dec | 23.6 | 21.3 | Free agent |
| Caleb Martin | Left Ankle Sprain | 14 Dec | 22.0 | 22.4 | Free agent |
| Marcus Sasser | Left Leg | 14 Dec | 13.8 | 8.6 | Free agent |

Last 10 games: 2 game(s) without them, 8 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Cooper Flagg | SF/PF | 2 | 40.5 | +6.8 | 2 | **70.0** † | 50.0 | 63.3 (3) | 58.1 (7) | 55.4 (14) | Matt Wright's Foxies | 100% |
| Daniel Gafford | C | 2 | 33.0 | +9.9 | 2 | **52.0** † | 25.0 | 36.7 (3) | 35.3 (7) | 28.6 (14) | Free agent | 38% |
| P.J. Washington | SF/PF | 2 | 41.5 | +17.0 | 2 | **36.5** † | 25.7 | 31.0 (3) | 27.8 (5) | 28.1 (12) | Lauri Birds | 32% |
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
| Wendell Carter Jr. | C | 10 | 31.7 | +6.3 | 10 | **29.9** | 23.0 | 35.3 (3) | 33.2 (6) | 33.9 (13) | Team Nic Kerr | 55% |
| Tristan da Silva | SF/PF | 9 | 28.9 | +7.5 | 1 | **28.4** | 17.2 | 40.0 (3) | 30.0 (6) | 28.1 (11) | Free agent | 11% |
| Anthony Black | PG/SG | 9 | 33.0 | +4.1 | 7 | **27.0** | 28.2 | 20.5 (2) | 22.4 (5) | 32.3 (12) | Free agent | 59% |
| Goga Bitadze | C | 10 | 19.7 | +6.4 | 3 | **21.0** | 16.8 | 24.7 (3) | 18.2 (6) | 18.8 (13) | Free agent | 0% |

### PHX

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Dejounte Murray | Ankle | 06 Dec | 32.4 | 30.6 | Cream Abdul-Yammar |
| Mark Williams | Left Shoulder Surgery | 03 Feb | 24.9 | 31.9 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Jordan Goodwin | PG/SG | 10 | 22.2 | — | 0 | **22.6** | — | 18.0 (3) → 29.5 (2) | 21.1 (7) → 25.5 (6) | 23.8 (12) → 26.5 (11) | Free agent | 2% |

### WSH

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jamir Watkins | Left Knee Surgery | 02 Apr | 20.6 | 19.4 | Free agent |
| Justin Champagnie | Right Foot | 25 Feb | 20.0 | 25.0 | Free agent |
| Tristan Vukcevic | Left Hip Pinched Nerve | 14 Dec | 13.8 | 17.3 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Anthony Davis | PF/C | 9 | 35.9 | +3.7 | 9 | **53.2** | 49.6 | 56.0 (2) | 55.8 (5) | 54.7 (11) | Melbourne poopoo | 100% |
| AJ Dybantsa | SF | 10 | 35.9 | +3.7 | 10 | **36.6** | 32.9 | 38.0 (3) | 40.2 (6) | 33.7 (14) | Dr White Slong | 87% |
| Kyshawn George | SG/SF | 10 | 33.6 | +4.2 | 10 | **36.1** | 30.2 | 36.7 (3) | 37.5 (6) | 36.9 (14) | Snow Time Lakers | 83% |

### SAC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Zach LaVine | Right Knee Soreness | 16 Dec | 32.9 | 32.6 | Free agent |
| Ben Simmons | Right Achilles Surgery | 01 Oct | 21.2 | — | Free agent |

Last 10 games: 5 game(s) without them, 5 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Malik Monk | PG/SG | 3 | 23.0 | +7.8 | 1 | **26.0** | 14.2 | 26.0 (1) | 16.0 (5) | 16.8 (11) | Free agent | 10% |
| Leaky Black | SF | 5 | 19.8 | +6.8 | 0 | **25.4** | 9.2 | 22.7 (3) | 15.6 (7) | 18.6 (13) | Free agent | 0% |
| Precious Achiuwa | PF/C | 4 | 19.8 | +6.4 | 1 | **22.8** | 11.0 | 22.7 (3) | 21.2 (6) | 18.6 (10) | Free agent | 11% |
| Emanuel Sharp | SG | 5 | 23.0 | +11.0 | 3 | **20.0** | 7.4 | 22.3 (3) | 13.3 (7) | 13.1 (13) | Free agent | 0% |
| Dylan Cardwell | C | 5 | 16.0 | +5.6 | 1 | **16.0** | 9.6 | 17.0 (3) | 11.0 (7) | 15.1 (13) | Free agent | 0% |

### MIL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Myles Turner | Right Knee Sprain | 12 Jan | 27.4 | 28.2 | Free agent |
| Kasparas Jakucionis | Coach's Decision | 06 Dec | 22.6 | 17.9 | Free agent |

Last 10 games: 2 game(s) without them, 8 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Kel'el Ware | C | 2 | 29.5 | +6.2 | 2 | **67.0** † | 34.4 | 67.0 (3) | 47.4 (7) | 33.1 (15) | **us** | 68% |
| Ryan Rollins | PG/SG | 2 | 33.5 | +7.2 | 2 | **34.0** † | 27.8 | 39.0 (3) | 28.1 (7) | 26.6 (13) | Free agent | 51% |
| AJ Green | SG | 2 | 21.5 | +12.1 | 0 | **28.5** † | 4.4 | 20.7 (3) | 10.6 (7) | 9.1 (14) | Free agent | 1% |
| Caris LeVert | SG/SF | 1 | 16.0 | +7.7 | 0 | **12.0** † | 7.5 | 12.0 (1) | 5.4 (5) | 8.1 (7) | Free agent | 0% |

### BKN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Nolan Traore | Right Hamstring Strain | 27 Jan | 25.0 | 24.9 | Free agent |
| Moritz Wagner | Left Knee Soreness | 07 Dec | 17.1 | 18.8 | Free agent |

Last 10 games: 4 game(s) without them, 6 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Michael Porter Jr. | SF/PF | 4 | 36.8 | +3.5 | 4 | **39.2** | 25.8 | 44.7 (3) | 33.3 (7) | 32.2 (12) | Team Nic Kerr | 96% |
| Mikel Brown Jr. | PG | 4 | 27.8 | +4.2 | 4 | **29.0** | 16.2 | 25.7 (3) | 24.7 (7) | 21.5 (11) | Free agent | 7% |
| 4702670 |  | 4 | 17.8 | +7.2 | 0 | **15.0** | 11.0 | — | — | — | — | 0% |
| Chaney Johnson | SF | 1 | 12.0 | +5.7 | 0 | **14.0** † | 7.0 | — | 14.0 (1) | 8.9 (7) | Free agent | 0% |
| Keon Ellis | SG/SF | 4 | 21.5 | +8.2 | 0 | **10.8** | 12.5 | 14.7 (3) | 11.3 (7) | 12.9 (12) | Free agent | 1% |

### SA

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Tobias Harris | Left Calf Strain | 08 Dec | 30.5 | 28.0 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Devin Vassell | SG/SF | 10 | 32.4 | +4.9 | 10 | **32.3** | 26.8 | 36.8 (4) | 31.5 (8) | 30.6 (14) | Team Nic Kerr | 51% |
| Carter Bryant | SF | 10 | 16.3 | — | 0 | **13.0** | — | 20.8 (4) | 15.2 (8) | 12.0 (16) | Free agent | 1% |

### MIA

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Pelle Larsson | Right Ankle Sprain | 07 Dec | 28.0 | 23.0 | Free agent |

Last 10 games: 3 game(s) without them, 7 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Andrew Wiggins | SF/PF | 3 | 29.7 | +7.0 | 0 | **29.7** | 17.6 | 15.0 (3) | 17.3 (6) | 19.6 (13) | Free agent | 41% |
| Ryan Conwell | SG | 3 | 29.7 | +6.0 | 0 | **23.7** | 19.9 | 21.7 (3) | 18.3 (6) | 20.4 (13) | Free agent | 0% |
| Myron Gardner | SF | 3 | 23.0 | +12.7 | 3 | **18.0** | 7.0 | 8.0 (3) | 7.0 (6) | 9.6 (11) | Free agent | 0% |
| Tim Hardaway Jr. | SG/SF | 1 | 20.0 | +13.5 | 1 | **13.0** † | 1.0 | -2.0 (1) | 1.0 (2) | 1.8 (5) | Free agent | 2% |

### LAL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Matisse Thybulle | Right Ribs | 06 Dec | 23.9 | 23.6 | Free agent |

Last 10 games: 0 game(s) without them, 10 with them.

No game yet without them. Same-position teammates by current minutes: Quentin Grimes (SG/SF, 28.5 min, 22.5 FP/g, Free agent), Jake LaRavia (SF/PF, 25.9 min, 21.7 FP/g, Free agent), Ziaire Williams (SG/SF, 22.5 min, 20.6 FP/g, Free agent), Jarred Vanderbilt (SF/PF, 11.0 min, 10.6 FP/g, Free agent).

### DEN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Spencer Jones | Left Thumb Sprain | 17 Dec | 22.2 | 9.3 | Free agent |

Last 10 games: 2 game(s) without them, 8 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Cameron Johnson | SF/PF | 2 | 33.5 | +3.8 | 2 | **26.0** † | 24.9 | 25.3 (3) | 29.9 (7) | 26.5 (13) | Free agent | 13% |
| Trevon Brazile | SF/PF | 2 | 22.0 | +9.5 | 1 | **24.5** † | 9.0 | 19.0 (3) | 13.4 (7) | 12.3 (13) | Free agent | 1% |
| Julian Strawther | SF | 2 | 22.5 | +6.5 | 1 | **18.0** † | 12.5 | 16.3 (3) | 15.2 (4) | 15.2 (4) | Free agent | 0% |
| Ryan Nembhard | PG/SG | 2 | 25.0 | +14.5 | 1 | **10.5** † | 7.0 | 8.3 (3) | 8.8 (4) | 8.8 (4) | Free agent | 0% |
| Marvin Bagley III | PF/C | 2 | 17.5 | +6.8 | 0 | **10.0** † | 15.0 | 11.0 (3) | 14.3 (7) | 13.9 (13) | Free agent | 0% |

## Every injury

All 96 players in ESPN's injury feed, longest expected absence first.

| Player | NBA | Status | Injury | ESPN est. | Days | League |
|---|---|---|---|---|---:|---|
| Ben Simmons | SAC | Out | Right Achilles Surgery | 01 Oct | 300 | Free agent |
| Ariel Hukporti | PHI | Out | Right Achilles Surgery | 01 Oct | 300 | Free agent |
| Henri Veesaar | ATL | Out | Right Knee | 01 Jul | 208 | Free agent |
| Jamir Watkins | WSH | Out | Left Knee Surgery | 02 Apr | 118 | Free agent |
| Asa Newell | ATL | Out | Left Toe | 17 Mar | 102 | Free agent |
| Shaedon Sharpe | POR | Out | Right Knee Surgery | 02 Mar | 87 | Free agent |
| Jordan Miller | LAC | Out | Left Shoulder Surgery | 02 Mar | 87 | Free agent |
| Jalen Williams | OKC | Out | Left Leg Fracture | 02 Mar | 87 | Free agent |
| Cason Wallace | OKC | Out | Left Shoulder Surgery | 02 Mar | 87 | Free agent |
| Quenton Jackson | IND | Out | Foot Fracture | 26 Feb | 83 | Free agent |
| Justin Champagnie | WSH | Out | Right Foot | 25 Feb | 82 | Free agent |
| Mark Williams | PHX | Out | Left Shoulder Surgery | 03 Feb | 60 | Free agent |
| Thomas Sorber | OKC | Out | Knee | 31 Jan | 57 | Free agent |
| Nolan Traore | BKN | Out | Right Hamstring Strain | 27 Jan | 53 | Free agent |
| Richie Saunders | MEM | Out | Right Knee Surgery | 18 Jan | 44 | Free agent |
| GG Jackson | MEM | Out | Left Foot Surgery | 18 Jan | 44 | Free agent |
| Norchad Omier | CLE | Out | Foot Surgery | 13 Jan | 39 | Free agent |
| Vit Krejci | POR | Out | Left Ankle | 12 Jan | 38 | Free agent |
| Myles Turner | MIL | Out | Right Knee Sprain | 12 Jan | 38 | Free agent |
| Lauri Markkanen | UTAH | Out | Right Hand Fracture | 04 Jan | 30 | Free agent |
| Donte DiVincenzo | MIN | Out | Right Achilles Surgery | 03 Jan | 29 | Free agent |
| Kristaps Porzingis | GS | Out | Illness | 02 Jan | 28 | Free agent |
| Jimmy Butler III | GS | Out | Right Knee Surgery | 02 Jan | 28 | Free agent |
| Chet Holmgren | OKC | Out | Right Knee | 02 Jan | 28 | Free agent |
| Ben Sheppard | IND | Out | Left Knee | 02 Jan | 28 | Free agent |
| Moses Moody | GS | Out | Left Knee Surgery | 30 Dec | 25 | Free agent |
| Taurean Prince | DET | Out | Right Knee Surgery | 26 Dec | 21 | Free agent |
| Cameron Boozer | MEM | Out | Right Ankle Sprain | 21 Dec | 16 | Free agent |
| Anthony Edwards | MIN | Out | Right Knee Surgery | 21 Dec | 16 | Melbourne poopoo |
| Tarik Biberovic | DAL | Out | Right Heel Inflammation | 19 Dec | 14 | Free agent |
| Mouhamed Gueye | ATL | Out | Left Foot Fracture | 19 Dec | 14 | Free agent |
| CJ McCollum | ATL | Out | Left Calf Strain | 19 Dec | 14 | Free agent |
| Spencer Jones | DEN | Out | Left Thumb Sprain | 17 Dec | 12 | Free agent |
| Zach LaVine | SAC | Out | Right Knee Soreness | 16 Dec | 11 | Free agent |
| Nae'Qwan Tomlin | CLE | Out | Back | 15 Dec | 10 | Free agent |
| Tristan Vukcevic | WSH | Out | Left Hip Pinched Nerve | 14 Dec | 9 | Free agent |
| Sergio de Larrea | DAL | Out | Right Knee Strain | 14 Dec | 9 | Free agent |
| Paolo Banchero | ORL | Out | Right Ankle Sprain | 14 Dec | 9 | Dr White Slong |
| Noah Penda | ORL | Out | Right Hamstring Strain | 14 Dec | 9 | Free agent |
| Marcus Sasser | DAL | Out | Left Leg | 14 Dec | 9 | Free agent |
| Jonathan Isaac | ORL | Out | Left Knee | 14 Dec | 9 | Free agent |
| Jaren Jackson Jr. | UTAH | Out | Right Knee | 14 Dec | 9 | Free agent |
| Izaiyah Nelson | ORL | Out | Left Ankle Surgery | 14 Dec | 9 | Free agent |
| Dereck Lively II | DAL | Out | Right Foot Surgery | 14 Dec | 9 | Free agent |
| Caleb Martin | DAL | Out | Left Ankle Sprain | 14 Dec | 9 | Free agent |
| RJ Barrett | TOR | Out | Right Hamstring Strain | 13 Dec | 8 | Dr White Slong |
| Kawhi Leonard | TOR | Out | Left Knee Inflammation | 13 Dec | 8 | **us** |
| Jayden Quaintance | SA | Out | Right Knee Surgery | 13 Dec | 8 | Free agent |
| Jalen Duren | DET | Out | Left Ankle Sprain | 13 Dec | 8 | **us** |
| Caleb Wilson | CHI | Out | Right Hand | 13 Dec | 8 | Free agent |
| Cade Cunningham | DET | Out | Right Knee | 13 Dec | 8 | **us** |
| Yang Hansen | POR | Out | Left Ankle Sprain | 12 Dec | 7 | Free agent |
| Scotty Pippen Jr. | MEM | Out | Back Soreness | 12 Dec | 7 | Free agent |
| Kon Knueppel | CHA | Out | Left Hamstring Strain | 12 Dec | 7 | Free agent |
| Jerami Grant | MEM | Out | Left Calf | 12 Dec | 7 | Free agent |
| Jaylen Brown | PHI | Out | Left Hamstring | 12 Dec | 7 | Snow Time Lakers |
| Felix Okpara | WSH | Suspension | Suspension | 12 Dec | 7 | Free agent |
| Dennis Schroder | CHA | Out | Left Hamstring Strain | 12 Dec | 7 | Free agent |
| Dean Wade | PHI | Out | Left Hamstring | 12 Dec | 7 | Free agent |
| Damian Lillard | POR | Out | Right Calf Soreness | 12 Dec | 7 | Free agent |
| Yanic Konan Niederhauser | LAC | Out | Right Toe Soreness | 10 Dec | 5 | Free agent |
| Norman Powell | CHI | Out | Right Hamstring Strain | 10 Dec | 5 | Free agent |
| Jaylin Williams | OKC | Out | Back Spasms | 10 Dec | 5 | Free agent |
| Jaylen Clark | MIN | Out | Right Hamstring Strain | 10 Dec | 5 | Free agent |
| Evan Mobley | CLE | Out | Left Toe Sprain | 10 Dec | 5 | Matt Wright's Foxies |
| Tobias Harris | SA | Out | Left Calf Strain | 08 Dec | 3 | Free agent |
| Luguentz Dort | ATL | Day-To-Day | Left Shoulder Bruise | 08 Dec | 3 | Free agent |
| Tyrese Haliburton | IND | Out | Left Hamstring | 07 Dec | 2 | Lauri Birds |
| Trayce Jackson-Davis | TOR | Day-To-Day | Left Ankle Sprain | 07 Dec | 2 | Free agent |
| T.J. McConnell | IND | Day-To-Day | Hamstring | 07 Dec | 2 | Free agent |
| Stephen Curry | GS | Out | Right Abdomen | 07 Dec | 2 | Lauri Birds |
| Pelle Larsson | MIA | Day-To-Day | Right Ankle Sprain | 07 Dec | 2 | Free agent |
| Moritz Wagner | BKN | Out | Left Knee Soreness | 07 Dec | 2 | Free agent |
| Jalen Green | NO | Day-To-Day | Illness | 07 Dec | 2 | Free agent |
| Herbert Jones | NO | Day-To-Day | Right Knee Tendinitis | 07 Dec | 2 | Free agent |
| Bennedict Mathurin | NO | Day-To-Day | Foot | 07 Dec | 2 | Free agent |
| Svi Mykhailiuk | UTAH | Out | Left Calf Strain | 06 Dec | 1 | Free agent |
| Rui Hachimura | LAC | Day-To-Day | Hamstring | 06 Dec | 1 | Free agent |
| Rudy Gobert | MIN | Day-To-Day | Foot | 06 Dec | 1 | Free agent |
| Matisse Thybulle | LAL | Day-To-Day | Right Ribs | 06 Dec | 1 | Free agent |
| LaMelo Ball | MIN | Out | Left Ankle Sprain | 06 Dec | 1 | Cream Abdul-Yammar |
| Kasparas Jakucionis | MIL | Out | Coach's Decision | 06 Dec | 1 | Free agent |
| Karl-Anthony Towns | NY | Day-To-Day | Right Achilles Soreness | 06 Dec | 1 | Melbourne poopoo |
| Julian Reese | NO | Day-To-Day | Right Knee | 06 Dec | 1 | Free agent |
| Josh Green | UTAH | Day-To-Day | Right Ankle Sprain | 06 Dec | 1 | Free agent |
| Jordan Clarkson | NY | Day-To-Day | Right Foot | 06 Dec | 1 | Free agent |
| Jaden Akins | NY | Day-To-Day | Right Ankle | 06 Dec | 1 | — |
| Dejounte Murray | PHX | Out | Ankle | 06 Dec | 1 | Cream Abdul-Yammar |
| Darius Garland | LAC | Day-To-Day | Right Groin Soreness | 06 Dec | 1 | Lauri Birds |
| Brandon Ingram | LAC | Day-To-Day | Achilles | 06 Dec | 1 | Melbourne poopoo |
| Bradley Beal | LAC | Out | Right Knee Inflammation | 06 Dec | 1 | Free agent |
| Andre Drummond | NY | Out | Concussion | 06 Dec | 1 | Free agent |
| Ajay Mitchell | OKC | Day-To-Day | Undisclosed | 06 Dec | 1 | Lauri Birds |
| Robert Williams III | POR | Out | Illness | 05 Dec | 0 | Free agent |
| Jrue Holiday | POR | Day-To-Day | Left Shoulder Soreness | 05 Dec | 0 | Lauri Birds |
| Cormac Ryan | MIL | Day-To-Day | Left Ankle Soreness | 05 Dec | 0 | — |

## Sources

- ESPN NBA injury feed and box scores (`site.api.espn.com`); ESPN fantasy API, league 423671879 (`kona_player_info`, `mTeam`, `mRoster`, `proTeamSchedules_wl`), read 2026-12-05 18:39 UTC.
