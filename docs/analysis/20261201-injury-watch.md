# Injury Watch: 01 Dec 2026

- Generated 2026-12-01 07:13 UTC by `council/injury_watch.py`. This is **a report, not a council verdict**.
- **Injuries:** 112 players in ESPN's injury feed. 98 of them are projected at 10+ FP/g by ESPN, whatever the expected absence, on 28 teams.
- **Method:** each team's last 10 finished games, re-scored from ESPN's box scores. Each teammate's minutes and FP are split into games without the absentees against games with them, or against ESPN's projection when they have been out all season.
  - *Best placed* means 3+ minutes gained, ordered by FP/g in the games without the absentees.
  - A pickup is a free agent or waiver player getting 18+ minutes in those games.
- **Checks:** no NBA game was in progress. All 1103 pool players' current, projected, L7, L15, L30 and 2026 averages re-score with `scripts/league_scoring.py` to ESPN's totals (0 mismatches).
- **L7 / L15 / L30:** FP/g over the last 7, 15 and 30 days, games in brackets, from ESPN's rolling splits, re-scored with `scripts/league_scoring.py`. **A → B** means `council/gamelog.py` dropped an outlier from that window (a bad game 12+ FP under the next worst, or a short game 10+ minutes under the next fewest); B is the average without it.
- **Games** is games left this week (30 Nov–06 Dec) / next week (07 Dec–13 Dec).
- **ESPN est.** is ESPN's estimated return. The skill adds the reported timeline beside it.

## Pickups for us

Free agents and waiver players getting 18+ minutes and 20+ FP/g since an absence opened their role, best first. Waiver players clear in 24 hours. *Also out* names short-term absences in the same games, which inflate the gain until those players return. **†** marks FP/g without the absentees that rests on 1 or 2 games (small sample).

Our five lowest current FP/g: Coby White 26.2 (L7 43.2), Saddiq Bey 27.5 (L7 19.2), Daniss Jenkins 28.1 (L7 21.8), Kel'el Ware 28.8 (L7 47.2), Jalen Duren 33.5 (L7 —). A pickup at or above **33.5** beats all five.

| Player | NBA | Opening | Games without | Min without | Δ min | FP/g without | Season FP/g | L7 | L15 | L30 | League | Owned | Games |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Isaiah Joe** | DET | Paul Reed (02 Dec), Kevin Huerter (02 Dec), Jalen Duren (02 Dec), Cade Cunningham (02 Dec), Taurean Prince (26 Dec) | 1 | 31.0 | +6.0 | **72.0** † | 28.3 | 45.5 (4) | 35.7 (7) | 35.7 (7) | Free agent | 19% | 2 / 1 |
| **Buddy Hield** | CHI | Leonard Miller (01 Dec), Norman Powell (03 Dec), Josh Giddey (01 Dec), Caleb Wilson (13 Dec) | 1 | 32.0 | +7.0 | **53.0** † | 23.1 | 36.3 (3) | 33.0 (7) | 29.4 (11) | Free agent | 10% | 2 / 3 |
| **Ryan Rollins** | MIL | Jaime Jaquez Jr. (02 Dec), Kasparas Jakucionis (02 Dec), Myles Turner (12 Jan) | 1 | 34.0 | +7.3 | **49.0** † | 25.9 | 31.8 (5) | 30.9 (7) | 26.7 (15) | Free agent | 50% | 2 / 2 |
| **John Collins** | DET | Paul Reed (02 Dec), Kevin Huerter (02 Dec), Jalen Duren (02 Dec), Cade Cunningham (02 Dec), Taurean Prince (26 Dec) | 1 | 30.0 | +5.4 | **47.0** † | 24.9 | 26.8 (4) | 27.0 (8) | 25.6 (14) | Free agent | 57% | 2 / 1 |
| **Pelle Larsson** (day to day, ESPN est. back 01 Dec) | MIA | Giannis Antetokounmpo (01 Dec) | 1 | 30.0 | +4.0 | **47.0** † | 24.7 | 21.3 (3) | 23.8 (5) | 22.8 (10) | Free agent | 7% | 2 / 3 |
| **Tre Jones** | CHI | Leonard Miller (01 Dec), Norman Powell (03 Dec), Josh Giddey (01 Dec), Caleb Wilson (13 Dec) | 1 | 36.0 | +14.9 | **45.0** † | 25.5 | 37.3 (3) | 32.4 (7) | 26.2 (13) | Free agent | 12% | 2 / 3 |
| **Julian Champagnie** | SA | Victor Wembanyama (02 Dec), Dylan Harper (02 Dec), Tobias Harris (04 Dec) | 2 | 32.5 | +3.9 | **43.0** † | 25.6 | 32.2 (5) | 27.3 (9) | 24.3 (17) | Free agent | 43% | 2 / 1 |
| **Ousmane Dieng** | MIL | Jaime Jaquez Jr. (02 Dec), Kasparas Jakucionis (02 Dec), Myles Turner (12 Jan) | 1 | 31.0 | +14.5 | **43.0** † | 14.8 | 50.0 (2) | 50.0 (2) | 19.0 (8) | Free agent | 4% | 2 / 2 |
| **Alex Caruso** | OKC | Jaylin Williams (02 Dec), Aday Mara (02 Dec), Nikola Topic (13 Dec), Jalen Williams (02 Mar), Cason Wallace (02 Mar), Chet Holmgren (02 Jan) | 3 | 25.0 | +4.2 | **38.0** | 25.5 | 38.0 (3) | 30.6 (5) | 23.6 (11) | Free agent | 17% | 2 / 2 |
| **Santi Aldama** | DAL | Caleb Martin (02 Dec), Dereck Lively II (02 Dec) | 1 | 22.0 | +9.8 | **37.0** † | 12.7 | 18.3 (3) | 11.0 (6) | 12.7 (11) | Free agent | 4% | 2 / 0 |
| **Nikola Jovic** | MIA | Giannis Antetokounmpo (01 Dec) | 1 | 19.0 | +6.5 | **36.0** † | 12.0 | — | 24.0 (2) | 13.0 (5) | Free agent | 1% | 2 / 3 |
| **Max Christie** | DAL | Caleb Martin (02 Dec), Dereck Lively II (02 Dec) | 1 | 22.0 | +10.0 | **35.0** † | 13.8 | 21.0 (3) | 19.7 (6) | 12.1 (11) | Free agent | 1% | 2 / 0 |
| **Jalen Slawson** | IND | T.J. McConnell (01 Dec), Tyrese Haliburton (01 Dec), Johnny Furphy (13 Dec), Ben Sheppard (02 Jan) | 3 | 18.3 | +5.8 | **34.3** | 17.7 | 27.0 (3) | 25.6 (7) | 20.3 (13) | Free agent | 0% | 2 / 3 |
| **Trevon Brazile** | DEN | Jamal Murray (02 Dec), Aaron Gordon (02 Dec), DeMar DeRozan (02 Dec), Christian Braun (02 Dec), Spencer Jones (02 Dec) | 1 | 28.0 | +15.4 | **34.0** † | 15.6 | 12.0 (4) | 12.8 (8) | 13.4 (14) | Free agent | 2% | 2 / 2 |
| **Kentavious Caldwell-Pope** | PHI | Dean Wade (02 Dec), Dominick Barlow (01 Dec), Jaylen Brown (02 Dec) | 2 | 28.5 | +3.9 | **33.0** † | 17.9 | 19.0 (4) | 18.5 (8) | 17.1 (15) | Free agent | 2% | 3 / 1 |
| **Cameron Johnson** | DEN | Jamal Murray (02 Dec), Aaron Gordon (02 Dec), DeMar DeRozan (02 Dec), Christian Braun (02 Dec), Spencer Jones (02 Dec) | 1 | 36.0 | +6.2 | **32.0** † | 25.1 | 27.2 (4) | 26.4 (8) | 26.0 (14) | Free agent | 15% | 2 / 2 |
| **Luke Kornet** | SA | Victor Wembanyama (02 Dec), Dylan Harper (02 Dec), Tobias Harris (04 Dec) | 2 | 26.0 | +12.9 | **31.5** † | 14.6 | 20.2 (5) | 15.1 (9) | 16.4 (17) | Free agent | 2% | 2 / 1 |
| **Baylor Scheierman** | BOS | Paul George (02 Dec) | 3 | 21.7 | +6.1 | **31.3** | 16.4 | 18.2 (4) | 15.8 (9) | 18.2 (16) | Free agent | 1% | 2 / 1 |
| **Sidy Cissoko** | POR | Deni Avdija (01 Dec) | 2 | 31.5 | +3.2 | **31.0** † | 20.9 | 27.5 (4) | 25.1 (8) | 21.2 (16) | Free agent | 2% | 3 / 1 |
| **Bryce McGowens** | NO | Yves Missi (02 Dec), Trey Murphy III (02 Dec), Herbert Jones (02 Dec), Julian Reese (01 Dec), Dejounte Murray (07 Dec) | 1 | 34.0 | +25.5 | **31.0** † | 12.3 | 17.7 (3) | 17.7 (3) | 13.4 (8) | Free agent | 0% | 1 / 3 |
| **Tolu Smith** | DET | Paul Reed (02 Dec), Kevin Huerter (02 Dec), Jalen Duren (02 Dec), Cade Cunningham (02 Dec), Taurean Prince (26 Dec) | 1 | 18.0 | +14.3 | **31.0** † | 6.5 | 17.0 (2) | 12.3 (3) | 9.7 (6) | Free agent | 0% | 2 / 1 |
| **Terrence Shannon Jr.** | MIN | LaMelo Ball (02 Dec), Donte DiVincenzo (03 Jan), Anthony Edwards (21 Dec) | 2 | 30.0 | +5.9 | **31.0** † | 22.1 | 24.2 (4) | 27.2 (8) | 21.9 (12) | Free agent | 8% | 3 / 2 |
| **AJ Green** | MIL | Jaime Jaquez Jr. (02 Dec), Kasparas Jakucionis (02 Dec), Myles Turner (12 Jan) | 1 | 23.0 | +13.8 | **31.0** † | 10.1 | 6.6 (5) | 7.8 (8) | 8.9 (16) | Free agent | 1% | 2 / 2 |
| **Anthony Black** | ORL | Kevin Porter Jr. (02 Dec), Paolo Banchero (06 Dec), Jonathan Isaac (06 Dec), Noah Penda (06 Dec) | 9 | 33.1 | +4.2 | **30.9** | 33.9 | 10.0 (2) | 27.3 (6) | 33.4 (12) | Waivers | 61% | 2 / 2 |
| **Precious Achiuwa** | SAC | Maxime Raynaud (02 Dec), Zach LaVine (02 Dec), Ben Simmons (01 Oct) | 3 | 24.0 | +10.5 | **30.0** | 25.4 | 27.0 (4) | 20.5 (6) | 21.6 (12) | Free agent | 12% | 2 / 2 |
| **Charles Bassey** | GS | Jimmy Butler III (02 Jan) | 10 | 20.8 | +9.5 | **28.2** | 24.0 | 27.7 (3) | 29.7 (7) | 27.6 (14) | Free agent | 5% | 1 / 3 |
| **Kris Murray** | MEM | Cameron Boozer (21 Dec) | 5 | 27.6 | +20.4 | **28.0** | 13.7 | 31.5 (4) | 19.0 (8) | 14.9 (15) | Free agent | 2% | 3 / 1 |
| **Matas Buzelis** | CHI | Leonard Miller (01 Dec), Norman Powell (03 Dec), Josh Giddey (01 Dec), Caleb Wilson (13 Dec) | 1 | 35.0 | +4.4 | **27.0** † | 26.1 | 28.0 (3) | 32.1 (7) | 28.2 (13) | Free agent | 68% | 2 / 3 |
| **Allen Graves** (day to day, ESPN est. back 01 Dec) | TOR | RJ Barrett (13 Dec) | 5 | 30.2 | +15.6 | **27.0** | 16.7 | 18.3 (3) | 23.0 (7) | 15.6 (14) | Free agent | 1% | 2 / 3 |
| **Jordan Goodwin** | PHX | Mark Williams (03 Feb) | 10 | 21.6 | — | **26.5** | 25.8 | 23.5 (4) | 25.6 (8) | 25.3 (11) | Free agent | 2% | 3 / 2 |
| **Malik Monk** | SAC | Maxime Raynaud (02 Dec), Zach LaVine (02 Dec), Ben Simmons (01 Oct) | 3 | 23.0 | +9.8 | **26.0** | 15.8 | 24.7 (3) | 18.7 (7) | 18.8 (14) | Free agent | 10% | 2 / 2 |
| **Julian Strawther** | DEN | Jamal Murray (02 Dec), Aaron Gordon (02 Dec), DeMar DeRozan (02 Dec), Christian Braun (02 Dec), Spencer Jones (02 Dec) | 1 | 28.0 | +12.0 | **25.0** † | 16.7 | 16.7 (3) | 16.7 (3) | 16.7 (3) | Free agent | 0% | 2 / 2 |
| **Bones Hyland** | MIN | LaMelo Ball (02 Dec), Donte DiVincenzo (03 Jan), Anthony Edwards (21 Dec) | 2 | 26.0 | +8.8 | **25.0** † | 21.1 | 27.8 (4) | 20.8 (8) | 23.1 (15) | Free agent | 5% | 3 / 2 |
| **Bennett Stirtz** | OKC | Jaylin Williams (02 Dec), Aday Mara (02 Dec), Nikola Topic (13 Dec), Jalen Williams (02 Mar), Cason Wallace (02 Mar), Chet Holmgren (02 Jan) | 5 | 23.8 | +4.6 | **24.8** | 17.7 | 21.2 (4) | 22.9 (8) | 21.8 (16) | Free agent | 1% | 2 / 2 |
| **Tristan da Silva** | ORL | Kevin Porter Jr. (02 Dec), Paolo Banchero (06 Dec), Jonathan Isaac (06 Dec), Noah Penda (06 Dec) | 8 | 28.6 | +7.2 | **24.6** | 25.3 | 28.0 (3) | 25.3 (7) | 25.6 (12) | Free agent | 10% | 2 / 2 |
| **Luguentz Dort** | ATL | Jock Landale (04 Dec), Asa Newell (17 Mar), CJ McCollum (19 Dec), Mouhamed Gueye (12 Dec) | 5 | 28.4 | +6.8 | **24.0** | 20.3 | 23.0 (2) | 20.3 (6) | 22.2 (13) | Free agent | 3% | 3 / 1 |
| **Mikel Brown Jr.** | BKN | Moritz Wagner (07 Dec), Nolan Traore (27 Jan) | 3 | 27.3 | +3.8 | **23.3** | 19.1 | 21.8 (5) | 18.6 (8) | 19.7 (12) | Free agent | 7% | 1 / 3 |
| **Christian Anderson** | CHA | Dennis Schroder (12 Dec), Kon Knueppel (12 Dec) | 10 | 20.5 | — | **22.6** | 15.3 | 33.8 (4) | 27.6 (7) | 20.5 (12) | Free agent | 2% | 1 / 3 |
| **Leaky Black** | SAC | Maxime Raynaud (02 Dec), Zach LaVine (02 Dec), Ben Simmons (01 Oct) | 4 | 19.2 | +5.4 | **22.0** | 16.8 | 13.0 (4) | 16.2 (8) | 18.3 (14) | Free agent | 0% | 2 / 2 |
| **DeAndre Jordan** | NO | Yves Missi (02 Dec), Trey Murphy III (02 Dec), Herbert Jones (02 Dec), Julian Reese (01 Dec), Dejounte Murray (07 Dec) | 1 | 26.0 | +12.5 | **21.0** † | 17.2 | 21.0 (1) | 17.0 (2) | 16.0 (4) | Free agent | 0% | 1 / 3 |
| **Josh Green** | UTAH | Svi Mykhailiuk (03 Dec), Lauri Markkanen (04 Jan), Jaren Jackson Jr. (14 Dec) | 1 | 29.0 | +7.8 | **21.0** † | 10.7 | 11.7 (3) | 15.0 (8) | 10.8 (16) | Free agent | 0% | 3 / 2 |
| **Goga Bitadze** | ORL | Kevin Porter Jr. (02 Dec), Paolo Banchero (06 Dec), Jonathan Isaac (06 Dec), Noah Penda (06 Dec) | 10 | 19.4 | +6.1 | **20.8** | 16.3 | 24.3 (3) | 20.6 (7) | 17.8 (13) | Free agent | 0% | 2 / 2 |
| **Chaz Lanier** | DET | Paul Reed (02 Dec), Kevin Huerter (02 Dec), Jalen Duren (02 Dec), Cade Cunningham (02 Dec), Taurean Prince (26 Dec) | 1 | 20.0 | +6.6 | **20.0** † | 7.1 | 11.0 (3) | 8.7 (6) | 7.2 (8) | Free agent | 0% | 2 / 1 |
| **Anfernee Simons** | PHI | Dean Wade (02 Dec), Dominick Barlow (01 Dec), Jaylen Brown (02 Dec) | 2 | 28.0 | +7.2 | **20.0** † | 17.8 | 15.0 (4) | 17.9 (8) | 17.3 (15) | Free agent | 12% | 3 / 1 |
| **Rayan Rupert** | PHI | Dean Wade (02 Dec), Dominick Barlow (01 Dec), Jaylen Brown (02 Dec) | 1 | 27.0 | +24.0 | **20.0** † | 8.0 | 20.0 (1) | 10.0 (2) | 8.0 (4) | Free agent | 0% | 3 / 1 |

## Injured and available, back soon

Free agents and waiver players ESPN expects back within 14 days, worth 25+ FP/g on their current, projected or last-season average.

- **Our IR slot:** taken by Kawhi Leonard. A stash costs a bench spot until it frees up.

| Player | NBA | Injury | ESPN est. | Days | Current FP/g | L7 | L15 | L30 | Projected | 2026 | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Kevin Porter Jr.** | ORL | Not Injury Related | 02 Dec | 1 | — | — | — | — | 33.1 | 44.1 | Free agent | 38% | 2 / 2 |
| **Zach Edey** | MEM | Left Ankle Soreness | 02 Dec | 1 | 24.2 | 22.0 (3) | 26.5 (6) | 23.3 (12) | 33.2 | 39.5 | Free agent | 38% | 3 / 1 |
| **Dejounte Murray** | NO | Ankle | 07 Dec | 6 | 30.6 | — | — | 20.8 (5) | 39.0 | 36.5 | Free agent | 70% | 1 / 3 |
| **Jaren Jackson Jr.** | UTAH | Right Knee | 14 Dec | 13 | 27.0 | — | — | — | 38.1 | 35.9 | Free agent | 54% | 3 / 2 |
| **Norman Powell** | CHI | Right Hamstring Strain | 03 Dec | 2 | 30.1 | — | 30.3 (3) | 29.7 (7) → 34.0 (6) | 36.0 | 33.0 | Free agent | 74% | 2 / 3 |
| **Kon Knueppel** | CHA | Left Hamstring Strain | 12 Dec | 11 | -2.0 | — | — | -2.0 (1) | 35.2 | 34.1 | Free agent | 76% | 1 / 3 |
| **Caleb Wilson** | CHI | Right Hand | 13 Dec | 12 | 34.9 | — | — | 27.2 (4) | 34.9 | — | Free agent | 77% | 2 / 3 |
| **Julian Reese** | NO | Right Knee | 01 Dec | 0 | 4.3 | — | 0.0 (1) | 4.3 (6) | — | 33.8 | Free agent | 0% | 1 / 3 |
| **DeMar DeRozan** | DEN | Back Spasms | 02 Dec | 1 | 15.3 | 15.0 (3) | 12.4 (7) | 13.3 (12) | 29.8 | 32.7 | Free agent | 49% | 2 / 2 |
| **Zach LaVine** | SAC | Right Knee Soreness | 02 Dec | 1 | 32.6 | 32.0 (1) | 32.2 (4) | 29.4 (11) | 32.0 | 28.3 | Waivers | 78% | 2 / 2 |
| **Jaime Jaquez Jr.** | MIL | Right Ankle | 02 Dec | 1 | 26.8 | 30.7 (3) | 21.6 (7) | 25.3 (15) | 28.2 | 31.3 | Free agent | 54% | 2 / 2 |
| **Aaron Gordon** | DEN | Rest | 02 Dec | 1 | 23.9 | 19.0 (3) | 25.0 (7) | 22.4 (13) | 28.9 | 31.0 | Free agent | 40% | 2 / 2 |
| **Scotty Pippen Jr.** | MEM | Back Soreness | 12 Dec | 11 | 14.2 | — | — | — | 30.6 | 27.1 | Free agent | 7% | 3 / 1 |
| **Tobias Harris** | SA | Left Calf Strain | 04 Dec | 3 | — | — | — | — | 30.1 | 28.0 | Free agent | 39% | 2 / 1 |
| **Aday Mara** | OKC | Right Lower Leg Bruise | 02 Dec | 1 | 29.5 | — | 47.7 (3) | 35.5 (11) | — | — | Free agent | 25% | 2 / 2 |
| **Dominick Barlow** | PHI | Back | 01 Dec | 0 | 29.2 | 31.0 (3) | 29.2 (4) | 29.2 (4) | — | 22.0 | Free agent | 2% | 3 / 1 |
| **Jerami Grant** | MEM | Left Calf | 12 Dec | 11 | 20.3 | — | 14.3 (3) → 20.5 (2) | 21.4 (10) → 23.6 (9) | 27.0 | 28.8 | Free agent | 7% | 3 / 1 |
| **Maxime Raynaud** | SAC | Right Knee Dislocated | 02 Dec | 1 | — | — | — | — | — | 28.1 | Free agent | 2% | 2 / 2 |
| **Dereck Lively II** | DAL | Right Foot Surgery | 02 Dec | 1 | — | — | — | — | 27.4 | 21.3 | Free agent | 4% | 2 / 0 |
| **Robert Williams III** | POR | Illness | 01 Dec | 0 | 24.0 | 24.0 (3) | 22.0 (6) | 22.4 (13) | 26.9 | 26.6 | Free agent | 3% | 3 / 1 |
| **Yves Missi** | NO | Left Knee Soreness | 02 Dec | 1 | 25.8 | 17.7 (3) | 21.4 (7) | 21.9 (8) | 24.7 | 22.5 | Free agent | 13% | 1 / 3 |
| **Jock Landale** | ATL | Right Toe Sprain | 04 Dec | 3 | 16.8 | — | — | 12.0 (3) → 18.0 (2) | — | 25.8 | Free agent | 0% | 3 / 1 |
| **Bradley Beal** | LAC | Right Knee Inflammation | 06 Dec | 5 | — | — | — | — | 25.6 | 10.5 | Free agent | 1% | 3 / 2 |
| **T.J. McConnell** | IND | Left Hamstring | 01 Dec | 0 | 20.0 | 20.0 (1) | 22.5 (4) | 20.0 (8) | 24.4 | 25.5 | Free agent | 7% | 2 / 3 |
| **Isaiah Stewart** | MEM | Right Hip | 01 Dec | 0 | 21.7 | 23.7 (3) | 22.0 (5) | 22.5 (11) | 25.3 | 25.1 | Free agent | 3% | 3 / 1 |
| **De'Anthony Melton** | GS | Right Ankle Soreness | 01 Dec | 0 | 25.0 | 39.7 (3) | 25.7 (7) | 24.8 (14) | 24.0 | 24.7 | Free agent | 9% | 1 / 3 |

## Yet to play this season

Injured players with no game yet this season, worth 25+ FP/g on ESPN's projection or last season, by expected return. None has played this season, so none has an L7, L15 or L30. Their value is last season and the projection. Our five-lowest floor is 33.5.

| Player | NBA | Injury | ESPN est. | Days | Projected FP/g (min) | 2026 FP/g (GP) | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---|---:|---|
| **Dereck Lively II** | DAL | Right Foot Surgery | 02 Dec | 1 | 27.4 (23.6) | 21.3 (7) | Free agent | 4% | 2 / 0 |
| **Kevin Porter Jr.** | ORL | Not Injury Related | 02 Dec | 1 | 33.1 (26.8) | 44.1 (38) | Free agent | 38% | 2 / 2 |
| **Maxime Raynaud** | SAC | Right Knee Dislocated | 02 Dec | 1 | — (—) | 28.1 (74) | Free agent | 2% | 2 / 2 |
| **Tobias Harris** | SA | Left Calf Strain | 04 Dec | 3 | 30.1 (30.5) | 28.0 (63) | Free agent | 39% | 2 / 1 |
| **Bradley Beal** | LAC | Right Knee Inflammation | 06 Dec | 5 | 25.6 (25.3) | 10.5 (6) | Free agent | 1% | 3 / 2 |
| **Jimmy Butler III** | GS | Right Knee Surgery | 02 Jan | 32 | 38.8 (32.4) | 41.6 (38) | Free agent | 27% | 1 / 3 |
| **Kristaps Porzingis** | GS | Illness | 02 Jan | 32 | 36.9 (27.7) | 32.3 (32) | Free agent | 30% | 1 / 3 |
| **Donte DiVincenzo** | MIN | Right Achilles Surgery | 03 Jan | 33 | 23.0 (24.1) | 29.4 (82) | Free agent | 2% | 3 / 2 |
| **Mark Williams** | PHX | Left Shoulder Surgery | 03 Feb | 64 | 31.0 (24.9) | 31.9 (60) | Free agent | 5% | 3 / 2 |
| **Shaedon Sharpe** | POR | Right Knee Surgery | 02 Mar | 91 | 24.8 (25.4) | 31.2 (50) | Free agent | 6% | 3 / 1 |

## Our injured players

- **Paul George** (BOS): Day-To-Day, Rest; ESPN est. back 02 Dec.
- **Jamal Murray** (DEN): Day-To-Day, Knee; ESPN est. back 02 Dec.
- **Jalen Duren** (DET): Out, Right Hamstring Strain; ESPN est. back 02 Dec.
- **Cade Cunningham** (DET): Out, Knee; ESPN est. back 02 Dec.
- **Trey Murphy III** (NO): Day-To-Day, Knee; ESPN est. back 02 Dec.
- **Kawhi Leonard** (TOR): Out, Left Knee Inflammation; ESPN est. back 07 Dec.

## Who takes the minutes, team by team

**†** marks FP/g without the absentees that rests on 1 or 2 games (small sample).

### GS

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Brandin Podziemski | Left Knee Bruise | 01 Dec | 32.6 | 32.1 | Matt Wright's Foxies |
| Jimmy Butler III | Right Knee Surgery | 02 Jan | 32.4 | 41.6 | Free agent |
| Stephen Curry | Right Abdomen | 07 Dec | 32.0 | 44.4 | Lauri Birds |
| Kristaps Porzingis | Illness | 02 Jan | 27.7 | 32.3 | Free agent |
| Moses Moody | Left Knee Surgery | 07 Dec | 25.7 | 24.8 | Free agent |
| Gui Santos | Left Knee Soreness | 01 Dec | 23.9 | 16.5 | Free agent |
| De'Anthony Melton | Right Ankle Soreness | 01 Dec | 23.1 | 25.0 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection. Split on Jimmy Butler III alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Yaxel Lendeborg | SF/PF | 10 | 31.6 | +3.0 | 10 | **34.6** | 33.7 | 39.7 (3) | 36.6 (7) | 38.3 (14) | **us** | 96% |
| Charles Bassey | C | 10 | 20.8 | +9.5 | 6 | **28.2** | 14.5 | 27.7 (3) | 29.7 (7) | 27.6 (14) | Free agent | 5% |
| Will Richard | SG/SF | 9 | 21.2 | — | 1 | **16.7** | — | 8.7 (3) | 17.4 (7) | 15.5 (13) | Free agent | 0% |
| LJ Cryer | PG | 8 | 16.2 | — | 2 | **14.6** | — | 1.0 (1) | 8.2 (5) | 10.5 (11) | Free agent | 0% |
| Gary Payton II | SG | 8 | 15.0 | — | 0 | **13.5** | — | 15.7 (3) | 15.3 (7) | 12.7 (12) | Free agent | 0% |

### MEM

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Cameron Boozer | Right Ankle Sprain | 21 Dec | 31.7 | 38.9 | Free agent |
| Jerami Grant | Left Calf | 12 Dec | 29.8 | 20.3 | Free agent |
| Zach Edey | Left Ankle Soreness | 02 Dec | 26.4 | 24.2 | Free agent |
| Scotty Pippen Jr. | Back Soreness | 12 Dec | 25.1 | 14.2 | Free agent |
| Isaiah Stewart | Right Hip | 01 Dec | 24.7 | 21.7 | Free agent |
| GG Jackson | Left Foot Surgery | 18 Jan | 23.0 | 12.4 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them. Split on Cameron Boozer alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Kris Murray | PF | 5 | 27.6 | +20.4 | 4 | **28.0** | 7.6 | 31.5 (4) | 19.0 (8) | 14.9 (15) | Free agent | 2% |
| Jahmai Mashack | SG | 3 | 15.0 | +4.2 | 1 | **12.3** | 5.5 | 13.0 (2) | 9.8 (6) | 6.9 (10) | Free agent | 0% |
| Lawson Lovering | C | 2 | 16.5 | — | 1 | **8.0** † | — | 8.0 (2) | 8.0 (2) | 5.2 (4) | Free agent | 0% |

### POR

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Deni Avdija | Right Quadriceps Bruise | 01 Dec | 33.7 | 43.3 | Snow Time Lakers |
| Damian Lillard | Right Calf Soreness | 03 Dec | 31.4 | 31.4 | Matt Wright's Foxies |
| Shaedon Sharpe | Right Knee Surgery | 02 Mar | 29.4 | 31.2 | Free agent |
| Vit Krejci | Left Ankle | 12 Jan | 25.7 | 7.0 | Free agent |
| Robert Williams III | Illness | 01 Dec | 20.0 | 24.0 | Free agent |
| Chris Youngblood | Right Heel Bruise | 01 Dec | 13.5 | 10.5 | Free agent |

Last 10 games: 2 game(s) without them, 8 with them. Split on Deni Avdija alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Sidy Cissoko | SG | 2 | 31.5 | +3.2 | 2 | **31.0** † | 21.2 | 27.5 (4) | 25.1 (8) | 21.2 (16) | Free agent | 2% |
| Jayson Kent | PF | 2 | 22.0 | +12.0 | 2 | **13.0** † | 6.0 | 6.3 (3) | 8.0 (7) | 8.2 (9) | Free agent | 0% |
| Branden Carlson | C | 2 | 12.0 | +4.0 | 0 | **3.5** † | 4.1 | -1.3 (3) | 3.3 (7) | 5.0 (13) | Free agent | 0% |
| Yang Hansen (out, ESPN est. back 03 Dec) | C | 1 | 12.0 | +7.0 | 0 | **0.0** † | 6.3 | 5.0 (2) | 4.8 (4) | 6.9 (9) | Free agent | 0% |

### DEN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jamal Murray | Knee | 02 Dec | 36.7 | 48.3 | **us** |
| Christian Braun | Illness | 02 Dec | 33.3 | 33.9 | Team Nic Kerr |
| DeMar DeRozan | Back Spasms | 02 Dec | 31.3 | 15.3 | Free agent |
| Aaron Gordon | Rest | 02 Dec | 29.3 | 23.9 | Free agent |
| Spencer Jones | Left Thumb Sprain | 02 Dec | 22.2 | 9.3 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Trevon Brazile | SF/PF | 1 | 28.0 | +15.4 | 1 | **34.0** † | 10.1 | 12.0 (4) | 12.8 (8) | 13.4 (14) | Free agent | 2% |
| Cameron Johnson | SF/PF | 1 | 36.0 | +6.2 | 1 | **32.0** † | 27.2 | 27.2 (4) | 26.4 (8) | 26.0 (14) | Free agent | 15% |
| Julian Strawther | SF | 1 | 28.0 | +12.0 | 1 | **25.0** † | 12.5 | 16.7 (3) | 16.7 (3) | 16.7 (3) | Free agent | 0% |
| Ryan Nembhard | PG/SG | 1 | 35.0 | +24.5 | 1 | **16.0** † | 7.0 | 10.0 (3) | 10.0 (3) | 6.8 (4) | Free agent | 0% |
| Marvin Bagley III | PF/C | 1 | 27.0 | +16.1 | 0 | **13.0** † | 14.7 | 14.0 (4) | 14.2 (8) | 14.5 (14) | Free agent | 1% |

### NO

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Trey Murphy III | Knee | 02 Dec | 35.5 | 34.5 | **us** |
| Dejounte Murray | Ankle | 07 Dec | 32.4 | 30.6 | Free agent |
| Julian Reese | Right Knee | 01 Dec | 30.9 | 4.3 | Free agent |
| Herbert Jones | Right Knee Tendinitis | 02 Dec | 28.4 | 15.8 | Free agent |
| Yves Missi | Left Knee Soreness | 02 Dec | 25.1 | 25.8 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Zion Williamson | PF/C | 1 | 38.0 | +5.3 | 1 | **70.0** † | 40.1 | 49.0 (3) | 43.8 (6) | 42.2 (14) | Melbourne poopoo | 97% |
| Bryce McGowens | SG | 1 | 34.0 | +25.5 | 1 | **31.0** † | 11.0 | 17.7 (3) | 17.7 (3) | 13.4 (8) | Free agent | 0% |
| Jeremiah Fears | PG/SG | 1 | 37.0 | +3.2 | 1 | **23.0** † | 36.4 | 29.2 (4) | 34.5 (8) | 34.3 (17) | Cream Abdul-Yammar | 75% |
| DeAndre Jordan | C | 1 | 26.0 | +12.5 | 1 | **21.0** † | 16.0 | 21.0 (1) | 17.0 (2) | 16.0 (4) | Free agent | 0% |

### OKC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jalen Williams | Left Leg Fracture | 02 Mar | 32.8 | 26.3 | Free agent |
| Chet Holmgren | Right Knee | 02 Jan | 30.0 | 40.0 | Free agent |
| Cason Wallace | Left Shoulder Surgery | 02 Mar | 26.6 | 18.7 | Free agent |
| Aday Mara | Right Lower Leg Bruise | 02 Dec | 22.4 | 29.5 | Free agent |
| Jaylin Williams | Back Spasms | 02 Dec | 19.7 | 8.1 | Free agent |
| Nikola Topic | Left Hip Strain | 13 Dec | 16.1 | 5.7 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Alex Caruso | PG/SG | 3 | 25.0 | +4.2 | 0 | **38.0** | 22.8 | 38.0 (3) | 30.6 (5) | 23.6 (11) | Free agent | 17% |
| Bennett Stirtz | PG | 5 | 23.8 | +4.6 | 3 | **24.8** | 17.2 | 21.2 (4) | 22.9 (8) | 21.8 (16) | Free agent | 1% |
| Micah Peavy | SF | 5 | 23.8 | +12.5 | 5 | **15.6** | 7.3 | 12.8 (4) | 13.9 (7) | 12.4 (14) | Free agent | 0% |

### DET

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Cade Cunningham | Knee | 02 Dec | 34.9 | 48.8 | **us** |
| Jalen Duren | Right Hamstring Strain | 02 Dec | 31.0 | 33.5 | **us** |
| Kevin Huerter | Left Calf Bruise | 02 Dec | 27.1 | 22.5 | Free agent |
| Paul Reed | Right Wrist Sprain | 02 Dec | 25.9 | 32.5 | Lauri Birds |
| Taurean Prince | Right Knee Surgery | 26 Dec | 23.6 | 5.3 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Isaiah Joe | SG | 1 | 31.0 | +6.0 | 1 | **72.0** † | 29.7 | 45.5 (4) | 35.7 (7) | 35.7 (7) | Free agent | 19% |
| John Collins | PF/C | 1 | 30.0 | +5.4 | 1 | **47.0** † | 21.0 | 26.8 (4) | 27.0 (8) | 25.6 (14) | Free agent | 57% |
| Tolu Smith | PF | 1 | 18.0 | +14.3 | 0 | **31.0** † | 4.0 | 17.0 (2) | 12.3 (3) | 9.7 (6) | Free agent | 0% |
| Elijah Harkless | SG | 1 | 16.0 | +3.8 | 0 | **22.0** † | 14.3 | 21.8 (4) | 18.2 (6) | 15.4 (7) | Free agent | 0% |
| Chaz Lanier | SG | 1 | 20.0 | +6.6 | 0 | **20.0** † | 6.4 | 11.0 (3) | 8.7 (6) | 7.2 (8) | Free agent | 0% |

### CHI

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Josh Giddey | Right Ankle Soreness | 01 Dec | 35.5 | 34.6 | Cream Abdul-Yammar |
| Norman Powell | Right Hamstring Strain | 03 Dec | 33.8 | 30.1 | Free agent |
| Caleb Wilson | Right Hand | 13 Dec | 32.1 | 34.9 | Free agent |
| Leonard Miller | Right Hamstring Soreness | 01 Dec | 15.7 | 13.7 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Buddy Hield | SG/SF | 1 | 32.0 | +7.0 | 1 | **53.0** † | 29.8 | 36.3 (3) | 33.0 (7) | 29.4 (11) | Free agent | 10% |
| Tre Jones | PG | 1 | 36.0 | +14.9 | 1 | **45.0** † | 26.7 | 37.3 (3) | 32.4 (7) | 26.2 (13) | Free agent | 12% |
| Matas Buzelis | SF/PF | 1 | 35.0 | +4.4 | 1 | **27.0** † | 30.3 | 28.0 (3) | 32.1 (7) | 28.2 (13) | Free agent | 68% |
| Patrick Williams | PF | 1 | 24.0 | +4.3 | 0 | **19.0** † | 17.1 | 17.7 (3) | 10.6 (7) | 16.6 (12) | Free agent | 0% |
| Dailyn Swain | SF | 1 | 12.0 | +8.0 | 0 | **10.0** † | 0.5 | 10.0 (1) | 3.7 (3) | 4.5 (4) | Free agent | 0% |

### MIN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Anthony Edwards | Right Knee Surgery | 21 Dec | 35.8 | 52.5 | Melbourne poopoo |
| LaMelo Ball | Left Ankle | 02 Dec | 32.9 | 34.4 | Cream Abdul-Yammar |
| Donte DiVincenzo | Right Achilles Surgery | 03 Jan | 30.5 | 29.4 | Free agent |

Last 10 games: 2 game(s) without them, 8 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Ayo Dosunmu | PG/SG | 2 | 37.5 | +5.0 | 2 | **67.0** † | 30.8 | 50.2 (4) | 38.5 (8) | 40.7 (15) | Cream Abdul-Yammar | 86% |
| Terrence Shannon Jr. | SG | 2 | 30.0 | +5.9 | 2 | **31.0** † | 23.4 | 24.2 (4) | 27.2 (8) | 21.9 (12) | Free agent | 8% |
| Jonathan Kuminga | SF/PF | 2 | 36.0 | +4.9 | 2 | **28.0** † | 25.9 | 24.5 (4) | 26.4 (7) | 26.9 (14) | Dr White Slong | 61% |
| Bones Hyland | PG | 2 | 26.0 | +8.8 | 0 | **25.0** † | 23.6 | 27.8 (4) | 20.8 (8) | 23.1 (15) | Free agent | 5% |
| 4592979 |  | 2 | 12.0 | +9.0 | 0 | **8.5** † | 4.5 | — | — | — | — | 0% |

### SA

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Victor Wembanyama | Back | 02 Dec | 32.5 | 73.5 | Cream Abdul-Yammar |
| Dylan Harper | Left Hip | 02 Dec | 30.9 | 36.0 | Melbourne poopoo |
| Tobias Harris | Left Calf Strain | 04 Dec | 30.5 | 28.0 | Free agent |

Last 10 games: 2 game(s) without them, 8 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Stephon Castle | PG/SG | 2 | 36.5 | +4.8 | 2 | **62.0** † | 45.9 | 52.4 (5) | 47.6 (9) | 39.5 (17) | Melbourne poopoo | 98% |
| Devin Vassell | SG/SF | 2 | 35.0 | +4.4 | 2 | **53.0** † | 24.2 | 35.0 (5) | 32.0 (9) | 29.1 (15) | Team Nic Kerr | 43% |
| Julian Champagnie | SF/PF | 2 | 32.5 | +3.9 | 2 | **43.0** † | 22.9 | 32.2 (5) | 27.3 (9) | 24.3 (17) | Free agent | 43% |
| Luke Kornet | C | 2 | 26.0 | +12.9 | 2 | **31.5** † | 12.9 | 20.2 (5) | 15.1 (9) | 16.4 (17) | Free agent | 2% |
| De'Aaron Fox | PG/SG | 1 | 34.0 | +6.5 | 1 | **26.0** † | 12.2 | 13.7 (3) | 14.7 (6) | 23.1 (14) | Matt Wright's Foxies | 90% |

### ORL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Paolo Banchero | Right Ankle Sprain | 06 Dec | 35.2 | 47.0 | Dr White Slong |
| Kevin Porter Jr. | Not Injury Related | 02 Dec | 33.2 | 44.1 | Free agent |
| Noah Penda | Right Hamstring Strain | 06 Dec | 12.9 | 12.1 | Free agent |
| Jonathan Isaac | Left Knee | 06 Dec | 11.3 | 9.4 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Wendell Carter Jr. | C | 10 | 31.5 | +6.1 | 10 | **30.9** | 23.0 | 37.3 (3) | 31.4 (7) | 32.1 (14) | Team Nic Kerr | 56% |
| Anthony Black | PG/SG | 9 | 33.1 | +4.2 | 8 | **30.9** | 28.2 | 10.0 (2) | 27.3 (6) | 33.4 (12) | Waivers | 61% |
| Tristan da Silva | SF/PF | 8 | 28.6 | +7.2 | 1 | **24.6** | 17.2 | 28.0 (3) | 25.3 (7) | 25.6 (12) | Free agent | 10% |
| Goga Bitadze | C | 10 | 19.4 | +6.1 | 2 | **20.8** | 16.8 | 24.3 (3) | 20.6 (7) | 17.8 (13) | Free agent | 0% |

### IND

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Tyrese Haliburton | Left Hamstring Strain | 01 Dec | 33.1 | 53.2 | Lauri Birds |
| Ben Sheppard | Left Knee | 02 Jan | 21.4 | 5.0 | Free agent |
| Johnny Furphy | Right Knee Surgery | 13 Dec | 18.3 | 14.2 | Free agent |
| T.J. McConnell | Left Hamstring | 01 Dec | 17.8 | 20.0 | Free agent |

Last 10 games: 3 game(s) without them, 7 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Jalen Slawson | SF | 3 | 18.3 | +5.8 | 0 | **34.3** | 15.3 | 27.0 (3) | 25.6 (7) | 20.3 (13) | Free agent | 0% |
| Braden Smith | PG | 3 | 21.0 | +8.0 | 1 | **9.7** | 18.3 | 6.5 (2) | 16.0 (5) | 17.6 (10) | Free agent | 0% |

### UTAH

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Lauri Markkanen | Right Hand Fracture | 04 Jan | 34.4 | 32.5 | Free agent |
| Jaren Jackson Jr. | Right Knee | 14 Dec | 31.4 | 27.0 | Free agent |
| Svi Mykhailiuk | Left Calf Strain | 03 Dec | 23.1 | 13.8 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Keyonte George | PG/SG | 1 | 39.0 | +4.3 | 1 | **62.0** † | 35.1 | 40.7 (3) | 38.8 (8) | 35.9 (15) | Cream Abdul-Yammar | 90% |
| Jusuf Nurkic | C | 1 | 21.0 | +3.0 | 1 | **60.0** † | 36.0 | 48.0 (2) | 48.0 (2) | 48.0 (2) | **us** | 39% |
| Ace Bailey | SF/PF | 1 | 34.0 | +5.1 | 1 | **32.0** † | 28.7 | 28.7 (3) | 26.2 (8) | 27.2 (16) | Dr White Slong | 65% |
| Josh Green | SG | 1 | 29.0 | +7.8 | 1 | **21.0** † | 11.7 | 11.7 (3) | 15.0 (8) | 10.8 (16) | Free agent | 0% |
| Josh Okogie | SF | 1 | 20.0 | +3.0 | 0 | **19.0** † | 11.1 | 6.3 (3) | 11.5 (8) | 11.8 (16) | Free agent | 0% |

### TOR

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| RJ Barrett | Right Hamstring Strain | 13 Dec | 34.1 | 36.4 | Dr White Slong |
| Kawhi Leonard | Left Knee Inflammation | 07 Dec | 32.8 | 40.0 | **us** |
| Allen Graves | Left Hip | 01 Dec | 18.1 | 16.7 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them. Split on RJ Barrett alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Jakob Poeltl | C | 5 | 30.2 | +5.6 | 5 | **38.6** | 26.6 | 39.3 (3) | 33.1 (7) | 33.7 (12) | Snow Time Lakers | 41% |
| Allen Graves (day to day, ESPN est. back 01 Dec) | SF | 5 | 30.2 | +15.6 | 4 | **27.0** | 12.6 | 18.3 (3) | 23.0 (7) | 15.6 (14) | Free agent | 1% |
| Jamison Battle | SF | 5 | 22.0 | +3.2 | 1 | **19.8** | 14.8 | 15.7 (3) | 14.1 (7) | 17.0 (14) | Free agent | 0% |

### PHI

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jaylen Brown | Left Hamstring | 02 Dec | 34.4 | 38.5 | Snow Time Lakers |
| Dean Wade | Left Hamstring | 02 Dec | 26.7 | 19.5 | Free agent |
| Dominick Barlow | Back | 01 Dec | 23.7 | 29.2 | Free agent |

Last 10 games: 2 game(s) without them, 8 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Joel Embiid | C | 1 | 36.0 | +5.4 | 1 | **56.0** † | 41.4 | 41.0 (1) | 54.0 (4) | 39.0 (10) | Dr White Slong | 95% |
| Kentavious Caldwell-Pope | SG/SF | 2 | 28.5 | +3.9 | 2 | **33.0** † | 15.8 | 19.0 (4) | 18.5 (8) | 17.1 (15) | Free agent | 2% |
| Anfernee Simons | PG/SG | 2 | 28.0 | +7.2 | 1 | **20.0** † | 20.0 | 15.0 (4) | 17.9 (8) | 17.3 (15) | Free agent | 12% |
| Rayan Rupert | SG | 1 | 27.0 | +24.0 | 0 | **20.0** † | 2.5 | 20.0 (1) | 10.0 (2) | 8.0 (4) | Free agent | 0% |
| Adem Bona | C | 1 | 27.0 | +16.3 | 1 | **19.0** † | 11.3 | 13.2 (4) | 13.2 (4) | 13.9 (7) | Free agent | 0% |

### ATL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| CJ McCollum | Left Calf Strain | 19 Dec | 30.2 | 28.9 | Free agent |
| Jock Landale | Right Toe Sprain | 04 Dec | 22.2 | 16.8 | Free agent |
| Mouhamed Gueye | Left Foot Fracture | 12 Dec | 15.4 | 15.3 | Free agent |
| Asa Newell | Left Toe | 17 Mar | 14.1 | 8.8 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Dyson Daniels | PG/SG | 5 | 35.4 | +3.4 | 5 | **50.0** | 47.8 | 47.0 (2) | 47.2 (6) | 45.5 (13) | Snow Time Lakers | 97% |
| Luguentz Dort | SG/SF | 5 | 28.4 | +6.8 | 0 | **24.0** | 21.6 | 23.0 (2) | 20.3 (6) | 22.2 (13) | Free agent | 3% |
| Kingston Flemings | PG/SG | 3 | 27.3 | +4.1 | 3 | **16.0** | 16.2 | 12.0 (2) | 16.0 (3) | 19.7 (9) | Free agent | 4% |
| Zuby Ejiofor | PF | 5 | 16.2 | +3.9 | 0 | **13.2** | 17.0 | 19.0 (2) | 13.0 (6) | 15.6 (11) | Free agent | 0% |

### SAC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Zach LaVine | Right Knee Soreness | 02 Dec | 32.9 | 32.6 | Waivers |
| Maxime Raynaud | Right Knee Dislocated | 02 Dec | 26.6 | 28.1 | Free agent |
| Ben Simmons | Right Achilles Surgery | 01 Oct | 21.2 | — | Free agent |

Last 10 games: 4 game(s) without them, 6 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Precious Achiuwa | PF/C | 3 | 24.0 | +10.5 | 1 | **30.0** | 12.8 | 27.0 (4) | 20.5 (6) | 21.6 (12) | Free agent | 12% |
| Malik Monk | PG/SG | 3 | 23.0 | +9.8 | 1 | **26.0** | 11.7 | 24.7 (3) | 18.7 (7) | 18.8 (14) | Free agent | 10% |
| Leaky Black | SF | 4 | 19.2 | +5.4 | 0 | **22.0** | 8.8 | 13.0 (4) | 16.2 (8) | 18.3 (14) | Free agent | 0% |
| Dylan Cardwell | C | 4 | 18.5 | +5.0 | 1 | **19.2** | 11.5 | 15.8 (4) | 13.8 (8) | 16.3 (13) | Free agent | 0% |
| Emanuel Sharp | SG | 4 | 21.5 | +8.3 | 2 | **17.0** | 7.0 | 13.5 (4) | 11.8 (8) | 12.0 (15) | Free agent | 0% |

### MIL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jaime Jaquez Jr. | Right Ankle | 02 Dec | 28.3 | 26.8 | Free agent |
| Myles Turner | Right Knee Sprain | 12 Jan | 27.4 | 28.2 | Free agent |
| Kasparas Jakucionis | Left Ankle | 02 Dec | 22.6 | 17.9 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Kel'el Ware | C | 1 | 29.0 | +6.4 | 1 | **69.0** † | 33.9 | 47.2 (5) | 38.2 (9) | 29.5 (17) | **us** | 60% |
| Ryan Rollins | PG/SG | 1 | 34.0 | +7.3 | 1 | **49.0** † | 26.6 | 31.8 (5) | 30.9 (7) | 26.7 (15) | Free agent | 50% |
| Ousmane Dieng | SF | 1 | 31.0 | +14.5 | 0 | **43.0** † | 28.0 | 50.0 (2) | 50.0 (2) | 19.0 (8) | Free agent | 4% |
| AJ Green | SG | 1 | 23.0 | +13.8 | 0 | **31.0** † | 4.2 | 6.6 (5) | 7.8 (8) | 8.9 (16) | Free agent | 1% |
| Caris LeVert | SG/SF | 1 | 16.0 | +7.7 | 0 | **12.0** † | 7.5 | 5.5 (4) | 8.1 (7) | 8.1 (7) | Free agent | 0% |

### NY

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Josh Hart | Left Calf | 01 Dec | 31.5 | 27.4 | Dr White Slong |
| Andre Drummond | Concussion | 02 Dec | 19.6 | 17.1 | Free agent |
| Jordan Clarkson | Right Foot | 01 Dec | 19.0 | 9.3 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them. Split on Josh Hart alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| James Wiseman | C | 1 | 15.0 | +3.0 | 0 | **24.0** † | 14.8 | 18.0 (3) | 16.6 (5) | 17.4 (7) | Free agent | 0% |
| Pacome Dadiet | SF | 1 | 19.0 | +6.2 | 0 | **14.0** † | 10.6 | 16.0 (3) | 13.4 (5) | 10.5 (8) | Free agent | 0% |

### CHA

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Kon Knueppel | Left Hamstring Strain | 12 Dec | 34.2 | -2.0 | Free agent |
| Dennis Schroder | Left Hamstring Strain | 12 Dec | 30.0 | 19.1 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Moussa Diabate | PF/C | 7 | 32.7 | +8.1 | 7 | **40.1** | 24.0 | 43.0 (3) | 42.5 (6) | 37.6 (10) | Team Nic Kerr | 54% |
| Christian Anderson | PG | 10 | 20.5 | — | 0 | **22.6** | — | 33.8 (4) | 27.6 (7) | 20.5 (12) | Free agent | 2% |
| Sion James | SF | 10 | 27.7 | — | 7 | **15.2** | — | 11.5 (4) | 12.6 (7) | 15.6 (13) | Free agent | 0% |
| Tidjane Salaun | PF | 9 | 12.9 | — | 0 | **10.6** | — | 13.0 (3) | 8.3 (6) | 11.2 (12) | Free agent | 0% |

### MIA

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Giannis Antetokounmpo | Left Lower Leg | 01 Dec | 33.6 | 60.8 | Dr White Slong |
| Pelle Larsson | Left Hip Inflammation | 01 Dec | 28.6 | 24.7 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them. Split on Giannis Antetokounmpo alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Bam Adebayo | PF/C | 1 | 37.0 | +3.6 | 1 | **97.0** † | 42.2 | 40.7 (3) | 44.7 (6) | 48.6 (13) | Lauri Birds | 100% |
| Pelle Larsson (day to day, ESPN est. back 01 Dec) | SG/SF | 1 | 30.0 | +4.0 | 1 | **47.0** † | 21.3 | 21.3 (3) | 23.8 (5) | 22.8 (10) | Free agent | 7% |
| Nikola Jovic | PF | 1 | 19.0 | +6.5 | 0 | **36.0** † | 12.5 | — | 24.0 (2) | 13.0 (5) | Free agent | 1% |
| Ryan Conwell | SG | 1 | 29.0 | +5.0 | 0 | **18.0** † | 18.9 | 16.0 (3) | 19.7 (6) | 18.2 (13) | Free agent | 0% |
| Bobby Portis | PF/C | 1 | 21.0 | +3.4 | 1 | **17.0** † | 15.1 | 16.3 (3) | 17.7 (6) | 14.6 (13) | Free agent | 10% |

### LAC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Bradley Beal | Right Knee Inflammation | 06 Dec | 25.3 | 10.5 | Free agent |
| Jordan Miller | Left Shoulder Surgery | 02 Mar | 22.0 | 20.4 | Free agent |
| Yanic Konan Niederhauser | Right Toe Soreness | 01 Dec | 12.6 | 9.8 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Isaiah Jackson | PF/C | 5 | 16.8 | +7.2 | 0 | **23.2** | 17.4 | 19.2 (4) | 21.6 (8) | 20.3 (13) | Free agent | 3% |
| Keaton Wagler | PG/SG | 5 | 21.2 | +3.6 | 0 | **17.8** | 9.8 | 6.5 (4) | 12.8 (8) | 15.6 (14) | Free agent | 8% |
| Gradey Dick | SG/SF | 4 | 18.5 | +7.2 | 0 | **15.0** | 9.3 | 5.0 (1) | 9.0 (5) | 14.4 (11) | Free agent | 1% |
| Kobe Sanders | SG | 5 | 17.0 | +6.4 | 0 | **13.0** | 5.6 | 2.5 (4) | 7.5 (8) | 12.4 (14) | Free agent | 0% |

### WSH

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jamir Watkins | Left Knee Surgery | 02 Apr | 20.6 | 19.4 | Free agent |
| Justin Champagnie | Right Foot | 25 Feb | 20.0 | 25.0 | Free agent |
| Tristan Vukcevic | Left Hip Pinched Nerve | 03 Dec | 13.8 | 17.3 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Anthony Davis | PF/C | 9 | 35.6 | +3.4 | 9 | **52.3** | 49.6 | 62.0 (2) | 51.7 (7) | 55.4 (12) | Melbourne poopoo | 100% |
| Kyshawn George | SG/SF | 10 | 34.5 | +5.1 | 10 | **34.6** | 30.2 | 35.3 (3) | 35.2 (8) | 37.4 (15) | Snow Time Lakers | 82% |
| AJ Dybantsa | SF | 10 | 35.8 | +3.6 | 10 | **32.9** | 32.9 | 33.7 (3) | 36.8 (8) | 31.4 (15) | Dr White Slong | 87% |

### CLE

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Evan Mobley | Left Toe Sprain | 10 Dec | 33.3 | 39.9 | Matt Wright's Foxies |
| Nae'Qwan Tomlin | Back | 15 Dec | 15.7 | 15.5 | Free agent |

Last 10 games: 8 game(s) without them, 2 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Donovan Mitchell | PG/SG | 7 | 34.1 | +4.6 | 7 | **48.6** | 36.0 | 54.7 (3) | 50.5 (6) | 44.7 (14) | Dr White Slong | 100% |
| James Harden | PG/SG | 7 | 36.0 | +7.0 | 7 | **41.4** | 36.0 | 29.7 (3) | 39.5 (6) | 36.9 (14) | Team Nic Kerr | 100% |
| Jarrett Allen | C | 7 | 31.0 | +5.5 | 7 | **35.9** | 37.5 | 38.3 (3) | 37.0 (6) | 34.3 (12) → 37.5 (11) | Dr White Slong | 89% |
| Mario Hezonja | SF | 8 | 17.4 | +5.4 | 2 | **19.8** | 12.0 | 5.3 (3) | 18.0 (6) | 19.9 (15) | Free agent | 1% |
| Jaylon Tyson | SG/SF | 5 | 26.0 | +3.0 | 3 | **18.0** | 5.0 | 11.3 (3) | 11.3 (3) | 15.8 (6) | Free agent | 2% |

### DAL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Dereck Lively II | Right Foot Surgery | 02 Dec | 23.6 | 21.3 | Free agent |
| Caleb Martin | Left Ankle Sprain | 02 Dec | 22.0 | 22.4 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Santi Aldama | SF/PF | 1 | 22.0 | +9.8 | 0 | **37.0** † | 8.4 | 18.3 (3) | 11.0 (6) | 12.7 (11) | Free agent | 4% |
| Max Christie | SG | 1 | 22.0 | +10.0 | 1 | **35.0** † | 13.6 | 21.0 (3) | 19.7 (6) | 12.1 (11) | Free agent | 1% |
| Morez Johnson Jr. | PF/C | 1 | 23.0 | +4.1 | 0 | **19.0** † | 14.2 | 20.0 (3) | 18.4 (7) | 18.3 (13) | Free agent | 3% |

### BKN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Nolan Traore | Right Hamstring Strain | 27 Jan | 25.0 | 24.9 | Free agent |
| Moritz Wagner | Left Knee Soreness | 07 Dec | 17.1 | 18.8 | Free agent |

Last 10 games: 3 game(s) without them, 7 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Michael Porter Jr. | SF/PF | 3 | 35.3 | +3.0 | 3 | **36.0** | 28.3 | 30.6 (5) | 29.6 (8) | 31.6 (14) | Team Nic Kerr | 95% |
| Mikel Brown Jr. | PG | 3 | 27.3 | +3.8 | 3 | **23.3** | 16.2 | 21.8 (5) | 18.6 (8) | 19.7 (12) | Free agent | 7% |
| 4702670 |  | 3 | 20.7 | +10.2 | 0 | **16.7** | 11.0 | — | — | — | — | 0% |
| Chaney Johnson | SF | 1 | 12.0 | +3.5 | 0 | **14.0** † | 8.8 | 14.0 (1) | 8.7 (3) | 8.4 (10) | Free agent | 0% |
| Keon Ellis | SG/SF | 3 | 20.7 | +5.5 | 0 | **10.0** | 14.6 | 11.8 (5) | 11.9 (8) | 11.9 (14) | Free agent | 1% |

### BOS

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Paul George | Rest | 02 Dec | 33.2 | 38.5 | **us** |

Last 10 games: 3 game(s) without them, 7 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Baylor Scheierman | SG | 3 | 21.7 | +6.1 | 2 | **31.3** | 12.6 | 18.2 (4) | 15.8 (9) | 18.2 (16) | Free agent | 1% |
| Jordan Walsh | SF | 3 | 14.7 | +3.7 | 1 | **17.7** | 8.0 | 18.5 (2) | 11.4 (7) | 10.1 (14) | Free agent | 1% |
| Hugo Gonzalez | SF | 3 | 20.0 | +6.1 | 1 | **11.7** | 10.4 | 13.8 (4) | 12.2 (9) | 12.2 (16) | Free agent | 0% |

### PHX

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Mark Williams | Left Shoulder Surgery | 03 Feb | 24.9 | 31.9 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Jordan Goodwin | PG/SG | 10 | 21.6 | — | 0 | **26.5** | — | 23.5 (4) | 25.6 (8) | 25.3 (11) | Free agent | 2% |

## Every injury

All 112 players in ESPN's injury feed, longest expected absence first.

| Player | NBA | Status | Injury | ESPN est. | Days | League |
|---|---|---|---|---|---:|---|
| Ben Simmons | SAC | Out | Right Achilles Surgery | 01 Oct | 304 | Free agent |
| Ariel Hukporti | PHI | Out | Right Achilles Surgery | 01 Oct | 304 | Free agent |
| Henri Veesaar | ATL | Out | Right Knee | 01 Jul | 212 | Free agent |
| Jamir Watkins | WSH | Out | Left Knee Surgery | 02 Apr | 122 | Free agent |
| Asa Newell | ATL | Out | Left Toe | 17 Mar | 106 | Free agent |
| Shaedon Sharpe | POR | Out | Right Knee Surgery | 02 Mar | 91 | Free agent |
| Jordan Miller | LAC | Out | Left Shoulder Surgery | 02 Mar | 91 | Free agent |
| Jalen Williams | OKC | Out | Left Leg Fracture | 02 Mar | 91 | Free agent |
| Cason Wallace | OKC | Out | Left Shoulder Surgery | 02 Mar | 91 | Free agent |
| Justin Champagnie | WSH | Out | Right Foot | 25 Feb | 86 | Free agent |
| Mark Williams | PHX | Out | Left Shoulder Surgery | 03 Feb | 64 | Free agent |
| Thomas Sorber | OKC | Out | Knee | 31 Jan | 61 | Free agent |
| Nolan Traore | BKN | Out | Right Hamstring Strain | 27 Jan | 57 | Free agent |
| Richie Saunders | MEM | Out | Right Knee Surgery | 18 Jan | 48 | Free agent |
| GG Jackson | MEM | Out | Left Foot Surgery | 18 Jan | 48 | Free agent |
| Vit Krejci | POR | Out | Left Ankle | 12 Jan | 42 | Free agent |
| Myles Turner | MIL | Out | Right Knee Sprain | 12 Jan | 42 | Free agent |
| Lauri Markkanen | UTAH | Out | Right Hand Fracture | 04 Jan | 34 | Free agent |
| Donte DiVincenzo | MIN | Out | Right Achilles Surgery | 03 Jan | 33 | Free agent |
| Kristaps Porzingis | GS | Out | Illness | 02 Jan | 32 | Free agent |
| Jimmy Butler III | GS | Out | Right Knee Surgery | 02 Jan | 32 | Free agent |
| Chet Holmgren | OKC | Out | Right Knee | 02 Jan | 32 | Free agent |
| Ben Sheppard | IND | Out | Left Knee | 02 Jan | 32 | Free agent |
| Taurean Prince | DET | Out | Right Knee Surgery | 26 Dec | 25 | Free agent |
| Cameron Boozer | MEM | Out | Right Ankle Sprain | 21 Dec | 20 | Free agent |
| Anthony Edwards | MIN | Out | Right Knee Surgery | 21 Dec | 20 | Melbourne poopoo |
| CJ McCollum | ATL | Out | Left Calf Strain | 19 Dec | 18 | Free agent |
| Nae'Qwan Tomlin | CLE | Out | Back | 15 Dec | 14 | Free agent |
| Sergio de Larrea | DAL | Out | Right Knee Strain | 14 Dec | 13 | Free agent |
| Jaren Jackson Jr. | UTAH | Out | Right Knee | 14 Dec | 13 | Free agent |
| RJ Barrett | TOR | Out | Right Hamstring Strain | 13 Dec | 12 | Dr White Slong |
| Nikola Topic | OKC | Out | Left Hip Strain | 13 Dec | 12 | Free agent |
| Johnny Furphy | IND | Out | Right Knee Surgery | 13 Dec | 12 | Free agent |
| Ebuka Okorie | DET | Out | Left Oblique Strain | 13 Dec | 12 | Free agent |
| Caleb Wilson | CHI | Out | Right Hand | 13 Dec | 12 | Free agent |
| Scotty Pippen Jr. | MEM | Out | Back Soreness | 12 Dec | 11 | Free agent |
| Mouhamed Gueye | ATL | Out | Left Foot Fracture | 12 Dec | 11 | Free agent |
| Kon Knueppel | CHA | Out | Left Hamstring Strain | 12 Dec | 11 | Free agent |
| Jerami Grant | MEM | Out | Left Calf | 12 Dec | 11 | Free agent |
| Felix Okpara | WSH | Suspension | Suspension | 12 Dec | 11 | Free agent |
| Dennis Schroder | CHA | Out | Left Hamstring Strain | 12 Dec | 11 | Free agent |
| Jaylen Clark | MIN | Out | Right Hamstring Strain | 10 Dec | 9 | Free agent |
| Evan Mobley | CLE | Out | Left Toe Sprain | 10 Dec | 9 | Matt Wright's Foxies |
| Stephen Curry | GS | Out | Right Abdomen | 07 Dec | 6 | Lauri Birds |
| Moses Moody | GS | Out | Left Knee Surgery | 07 Dec | 6 | Free agent |
| Moritz Wagner | BKN | Out | Left Knee Soreness | 07 Dec | 6 | Free agent |
| Kawhi Leonard | TOR | Out | Left Knee Inflammation | 07 Dec | 6 | **us** |
| Dejounte Murray | NO | Out | Ankle | 07 Dec | 6 | Free agent |
| Paolo Banchero | ORL | Out | Right Ankle Sprain | 06 Dec | 5 | Dr White Slong |
| Noah Penda | ORL | Out | Right Hamstring Strain | 06 Dec | 5 | Free agent |
| Jonathan Isaac | ORL | Out | Left Knee | 06 Dec | 5 | Free agent |
| Izaiyah Nelson | ORL | Out | Left Ankle Surgery | 06 Dec | 5 | Free agent |
| Bradley Beal | LAC | Out | Right Knee Inflammation | 06 Dec | 5 | Free agent |
| Tobias Harris | SA | Out | Left Calf Strain | 04 Dec | 3 | Free agent |
| Tarik Biberovic | DAL | Out | Right Heel Inflammation | 04 Dec | 3 | Free agent |
| Jock Landale | ATL | Out | Right Toe Sprain | 04 Dec | 3 | Free agent |
| Jayden Quaintance | SA | Out | Right Knee Surgery | 04 Dec | 3 | Free agent |
| Yang Hansen | POR | Out | Left Ankle Sprain | 03 Dec | 2 | Free agent |
| Tristan Vukcevic | WSH | Out | Left Hip Pinched Nerve | 03 Dec | 2 | Free agent |
| Svi Mykhailiuk | UTAH | Out | Left Calf Strain | 03 Dec | 2 | Free agent |
| Norman Powell | CHI | Out | Right Hamstring Strain | 03 Dec | 2 | Free agent |
| Damian Lillard | POR | Out | Right Calf Soreness | 03 Dec | 2 | Matt Wright's Foxies |
| Zach LaVine | SAC | Out | Right Knee Soreness | 02 Dec | 1 | Waivers |
| Zach Edey | MEM | Out | Left Ankle Soreness | 02 Dec | 1 | Free agent |
| Yves Missi | NO | Day-To-Day | Left Knee Soreness | 02 Dec | 1 | Free agent |
| Victor Wembanyama | SA | Day-To-Day | Back | 02 Dec | 1 | Cream Abdul-Yammar |
| Trey Murphy III | NO | Day-To-Day | Knee | 02 Dec | 1 | **us** |
| Tobi Lawal | DAL | Out | Right Groin Strain | 02 Dec | 1 | Free agent |
| Spencer Jones | DEN | Out | Left Thumb Sprain | 02 Dec | 1 | Free agent |
| Paul Reed | DET | Day-To-Day | Right Wrist Sprain | 02 Dec | 1 | Lauri Birds |
| Paul George | BOS | Day-To-Day | Rest | 02 Dec | 1 | **us** |
| Maxime Raynaud | SAC | Out | Right Knee Dislocated | 02 Dec | 1 | Free agent |
| LaMelo Ball | MIN | Out | Left Ankle | 02 Dec | 1 | Cream Abdul-Yammar |
| Kevin Porter Jr. | ORL | Day-To-Day | Not Injury Related | 02 Dec | 1 | Free agent |
| Kevin Huerter | DET | Day-To-Day | Left Calf Bruise | 02 Dec | 1 | Free agent |
| Kasparas Jakucionis | MIL | Out | Left Ankle | 02 Dec | 1 | Free agent |
| Jaylin Williams | OKC | Out | Back Spasms | 02 Dec | 1 | Free agent |
| Jaylen Brown | PHI | Out | Left Hamstring | 02 Dec | 1 | Snow Time Lakers |
| Jamal Murray | DEN | Day-To-Day | Knee | 02 Dec | 1 | **us** |
| Jalen Duren | DET | Out | Right Hamstring Strain | 02 Dec | 1 | **us** |
| Jaime Jaquez Jr. | MIL | Day-To-Day | Right Ankle | 02 Dec | 1 | Free agent |
| Herbert Jones | NO | Day-To-Day | Right Knee Tendinitis | 02 Dec | 1 | Free agent |
| Dylan Harper | SA | Day-To-Day | Left Hip | 02 Dec | 1 | Melbourne poopoo |
| Dereck Lively II | DAL | Out | Right Foot Surgery | 02 Dec | 1 | Free agent |
| Dean Wade | PHI | Out | Left Hamstring | 02 Dec | 1 | Free agent |
| DeMar DeRozan | DEN | Day-To-Day | Back Spasms | 02 Dec | 1 | Free agent |
| Christian Braun | DEN | Day-To-Day | Illness | 02 Dec | 1 | Team Nic Kerr |
| Caleb Martin | DAL | Day-To-Day | Left Ankle Sprain | 02 Dec | 1 | Free agent |
| Cade Cunningham | DET | Out | Knee | 02 Dec | 1 | **us** |
| Andre Drummond | NY | Out | Concussion | 02 Dec | 1 | Free agent |
| Aday Mara | OKC | Out | Right Lower Leg Bruise | 02 Dec | 1 | Free agent |
| Aaron Gordon | DEN | Day-To-Day | Rest | 02 Dec | 1 | Free agent |
| Yanic Konan Niederhauser | LAC | Day-To-Day | Right Toe Soreness | 01 Dec | 0 | Free agent |
| Tyrese Haliburton | IND | Out | Left Hamstring Strain | 01 Dec | 0 | Lauri Birds |
| T.J. McConnell | IND | Day-To-Day | Left Hamstring | 01 Dec | 0 | Free agent |
| Robert Williams III | POR | Day-To-Day | Illness | 01 Dec | 0 | Free agent |
| Pelle Larsson | MIA | Day-To-Day | Left Hip Inflammation | 01 Dec | 0 | Free agent |
| Leonard Miller | CHI | Day-To-Day | Right Hamstring Soreness | 01 Dec | 0 | Free agent |
| Julian Reese | NO | Day-To-Day | Right Knee | 01 Dec | 0 | Free agent |
| Josh Hart | NY | Day-To-Day | Left Calf | 01 Dec | 0 | Dr White Slong |
| Josh Giddey | CHI | Day-To-Day | Right Ankle Soreness | 01 Dec | 0 | Cream Abdul-Yammar |
| Jordan Clarkson | NY | Day-To-Day | Right Foot | 01 Dec | 0 | Free agent |
| Isaiah Stewart | MEM | Day-To-Day | Right Hip | 01 Dec | 0 | Free agent |
| Isaiah Crawford | HOU | Day-To-Day | Left Knee | 01 Dec | 0 | Free agent |
| Gui Santos | GS | Day-To-Day | Left Knee Soreness | 01 Dec | 0 | Free agent |
| Giannis Antetokounmpo | MIA | Day-To-Day | Left Lower Leg | 01 Dec | 0 | Dr White Slong |
| Dominick Barlow | PHI | Day-To-Day | Back | 01 Dec | 0 | Free agent |
| Deni Avdija | POR | Day-To-Day | Right Quadriceps Bruise | 01 Dec | 0 | Snow Time Lakers |
| De'Anthony Melton | GS | Day-To-Day | Right Ankle Soreness | 01 Dec | 0 | Free agent |
| Chris Youngblood | POR | Out | Right Heel Bruise | 01 Dec | 0 | Free agent |
| Brandin Podziemski | GS | Day-To-Day | Left Knee Bruise | 01 Dec | 0 | Matt Wright's Foxies |
| Allen Graves | TOR | Day-To-Day | Left Hip | 01 Dec | 0 | Free agent |

## Sources

- ESPN NBA injury feed and box scores (`site.api.espn.com`); ESPN fantasy API, league 423671879 (`kona_player_info`, `mTeam`, `mRoster`, `proTeamSchedules_wl`), read 2026-12-01 07:13 UTC.
