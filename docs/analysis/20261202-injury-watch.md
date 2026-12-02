# Injury Watch: 02 Dec 2026

- Generated 2026-12-02 07:16 UTC by `council/injury_watch.py`. This is **a report, not a council verdict**.
- **Injuries:** 100 players in ESPN's injury feed. 86 of them are projected at 10+ FP/g by ESPN, whatever the expected absence, on 28 teams.
- **Method:** each team's last 10 finished games, re-scored from ESPN's box scores. Each teammate's minutes and FP are split into games without the absentees against games with them, or against ESPN's projection when they have been out all season.
  - *Best placed* means 3+ minutes gained, ordered by FP/g in the games without the absentees.
  - A pickup is a free agent or waiver player getting 18+ minutes in those games.
- **Checks:** no NBA game was in progress. All 1103 pool players' current, projected, L7, L15, L30 and 2026 averages re-score with `scripts/league_scoring.py` to ESPN's totals (0 mismatches).
- **L7 / L15 / L30:** FP/g over the last 7, 15 and 30 days, games in brackets, from ESPN's rolling splits, re-scored with `scripts/league_scoring.py`. **A → B** means `council/gamelog.py` dropped an outlier from that window (a bad game 12+ FP under the next worst, or a short game 10+ minutes under the next fewest); B is the average without it.
- **Games** is games left this week (30 Nov–06 Dec) / next week (07 Dec–13 Dec).
- **ESPN est.** is ESPN's estimated return. The skill adds the reported timeline beside it.

## Notes

Findings recorded in `council/notes.csv` (`python council/notes.py add`). A note is *triggered* when the teammate it names is out (ESPN's injury feed, any status, or a news override).

**Triggered now:**

- **Ousmane Dieng** (MIL, Free agent), when Jaime Jaquez Jr. is out (now: **day-to-day, ESPN est. 02 Dec**): 57 FP in 28 min (Sat 28 Nov) and 43 FP in 31 min (Mon 30 Nov), the two games Jaquez missed with his right ankle. In his 10 games before that he averaged 7.7 FP in about 12 min. Myles Turner (right MCL) was also out in both, so part of the gain is his absence. *(Recorded 02 Dec; ESPN box scores, 28 and 30 Nov (council/gamelog.py).)*

## Pickups for us

Free agents and waiver players getting 18+ minutes and 20+ FP/g since an absence opened their role, best first. Waiver players clear in 24 hours. *Also out* names short-term absences in the same games, which inflate the gain until those players return. **†** marks FP/g without the absentees that rests on 1 or 2 games (small sample).

Our five lowest current FP/g: Coby White 26.2 (L7 48.0), Rui Hachimura 27.6 (L7 36.0), Kel'el Ware 28.8 (L7 52.0), Dominick Barlow 32.0 (L7 38.0), Jalen Duren 33.5 (L7 —). A pickup at or above **33.5** beats all five.

| Player | NBA | Opening | Games without | Min without | Δ min | FP/g without | Season FP/g | L7 | L15 | L30 | League | Owned | Games |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Isaiah Joe** | DET | Jalen Duren (13 Dec), Cade Cunningham (02 Dec), Paul Reed (02 Dec), Kevin Huerter (02 Dec), Taurean Prince (26 Dec) | 1 | 31.0 | +6.0 | **72.0** † | 28.3 | 45.5 (4) | 35.7 (7) | 35.7 (7) | Free agent | 22% | 2 / 1 |
| **John Collins** | DET | Jalen Duren (13 Dec), Cade Cunningham (02 Dec), Paul Reed (02 Dec), Kevin Huerter (02 Dec), Taurean Prince (26 Dec) | 1 | 30.0 | +5.4 | **47.0** † | 24.9 | 26.8 (4) | 27.0 (8) | 25.6 (14) | Free agent | 57% | 2 / 1 |
| **Mikal Bridges** | NY | Josh Hart (02 Dec), Jordan Clarkson (02 Dec), Andre Drummond (02 Dec) | 1 | 37.0 | +5.8 | **46.0** † | 22.7 | 36.5 (4) | 28.6 (8) | 25.5 (15) | Free agent | 76% | 2 / 2 |
| **Sam Merrill** | CLE | James Harden (03 Dec), Norchad Omier (13 Jan), Nae'Qwan Tomlin (15 Dec), Evan Mobley (10 Dec) | 1 | 29.0 | +5.6 | **45.0** † | 19.5 | 17.7 (3) | 19.5 (6) | 18.9 (9) | Free agent | 1% | 2 / 2 |
| **Ousmane Dieng** | MIL | Kasparas Jakucionis (06 Dec), Jaime Jaquez Jr. (02 Dec), Myles Turner (12 Jan) | 1 | 31.0 | +14.5 | **43.0** † | 14.8 | 50.0 (2) | 50.0 (2) | 21.0 (7) | Free agent | 7% | 2 / 2 |
| **Tari Eason** | HOU | Fred VanVleet (06 Dec) | 2 | 28.0 | +5.2 | **42.0** † | 26.1 | 26.8 (4) | 24.2 (8) | 25.4 (15) | Free agent | 17% | 1 / 2 |
| **Buddy Hield** | CHI | Leonard Miller (03 Dec), Norman Powell (03 Dec), Caleb Wilson (13 Dec) | 5 | 28.6 | +7.4 | **36.6** | 22.3 | 28.7 (3) | 30.0 (8) | 27.7 (12) | Free agent | 12% | 1 / 3 |
| **Kris Murray** | MEM | Zach Edey (02 Dec), Scotty Pippen Jr. (12 Dec), Cameron Boozer (21 Dec), Jerami Grant (12 Dec), GG Jackson (18 Jan) | 2 | 31.5 | +14.0 | **35.5** † | 14.9 | 31.0 (4) | 20.8 (9) | 16.4 (15) | Free agent | 3% | 2 / 1 |
| **Matas Buzelis** | CHI | Leonard Miller (03 Dec), Norman Powell (03 Dec), Caleb Wilson (13 Dec) | 5 | 33.2 | +4.2 | **35.0** | 27.4 | 36.7 (3) | 34.6 (8) | 29.9 (14) | Free agent | 69% | 1 / 3 |
| **Trevon Brazile** | DEN | Christian Braun (02 Dec), Spencer Jones (06 Dec) | 1 | 28.0 | +15.4 | **34.0** † | 15.6 | 12.0 (4) | 12.8 (8) | 13.4 (14) | Free agent | 1% | 2 / 2 |
| **Alex Caruso** | OKC | Jaylin Williams (09 Dec), Jalen Williams (02 Mar), Cason Wallace (02 Mar), Chet Holmgren (02 Jan) | 6 | 24.8 | +15.8 | **33.3** | 25.5 | 38.0 (3) | 29.8 (4) | 23.6 (11) | Free agent | 17% | 2 / 2 |
| **Scoot Henderson** | POR | Chris Youngblood (03 Dec), Robert Williams III (03 Dec), Damian Lillard (03 Dec), Vit Krejci (12 Jan), Shaedon Sharpe (02 Mar) | 2 | 31.0 | +5.4 | **32.5** † | 15.7 | 29.8 (4) | 24.2 (9) | 17.6 (16) | Free agent | 10% | 2 / 1 |
| **Cameron Johnson** | DEN | Christian Braun (02 Dec), Spencer Jones (06 Dec) | 1 | 36.0 | +6.2 | **32.0** † | 25.1 | 27.2 (4) | 26.4 (8) | 26.0 (14) | Free agent | 14% | 2 / 2 |
| **Bryce McGowens** | NO | Trey Murphy III (02 Dec) | 1 | 34.0 | +25.5 | **31.0** † | 12.3 | 24.0 (2) | 17.7 (3) | 13.3 (7) | Free agent | 0% | 1 / 3 |
| **Tolu Smith** | DET | Jalen Duren (13 Dec), Cade Cunningham (02 Dec), Paul Reed (02 Dec), Kevin Huerter (02 Dec), Taurean Prince (26 Dec) | 1 | 18.0 | +14.3 | **31.0** † | 6.5 | 17.0 (2) | 12.3 (3) | 9.7 (6) | Free agent | 0% | 2 / 1 |
| **AJ Green** | MIL | Kasparas Jakucionis (06 Dec), Jaime Jaquez Jr. (02 Dec), Myles Turner (12 Jan) | 1 | 23.0 | +13.8 | **31.0** † | 10.1 | 8.2 (4) | 9.3 (7) | 9.3 (15) | Free agent | 1% | 2 / 2 |
| **Caleb Martin** (day to day, ESPN est. back 02 Dec) | DAL | Dereck Lively II (14 Dec) | 9 | 24.4 | +7.4 | **31.0** | 22.4 | 38.5 (2) | 31.8 (5) | 23.5 (13) | Free agent | 2% | 2 / 0 |
| **Anthony Black** | ORL | Paolo Banchero (06 Dec), Jonathan Isaac (06 Dec), Noah Penda (06 Dec) | 9 | 33.1 | +4.2 | **30.9** | 33.9 | 10.0 (2) | 27.3 (6) | 33.4 (12) | Waivers | 60% | 2 / 2 |
| **Precious Achiuwa** | SAC | Zach LaVine (06 Dec), Ben Simmons (01 Oct) | 3 | 24.0 | +10.5 | **30.0** | 25.4 | 30.0 (3) | 20.5 (6) | 22.1 (11) | Free agent | 12% | 2 / 2 |
| **Bones Hyland** | MIN | LaMelo Ball (02 Dec), Donte DiVincenzo (03 Jan), Anthony Edwards (21 Dec) | 3 | 24.7 | +8.2 | **29.3** | 21.9 | 28.2 (4) | 22.7 (9) | 24.3 (15) | Free agent | 5% | 2 / 2 |
| **Toumani Camara** | POR | Chris Youngblood (03 Dec), Robert Williams III (03 Dec), Damian Lillard (03 Dec), Vit Krejci (12 Jan), Shaedon Sharpe (02 Mar) | 2 | 35.5 | +3.2 | **28.5** † | 24.9 | 30.8 (4) | 23.8 (9) | 23.0 (16) | Free agent | 29% | 2 / 1 |
| **Terrence Shannon Jr.** | MIN | LaMelo Ball (02 Dec), Donte DiVincenzo (03 Jan), Anthony Edwards (21 Dec) | 3 | 29.7 | +5.1 | **28.3** | 22.1 | 22.2 (4) | 26.8 (9) | 23.3 (12) | Free agent | 9% | 2 / 2 |
| **Mo Bamba** | UTAH | Lauri Markkanen (04 Jan) | 8 | 23.2 | — | **28.1** | 26.7 | 8.0 (1) | 21.8 (6) | 26.5 (13) | Free agent | 7% | 2 / 2 |
| **Allen Graves** | TOR | Kawhi Leonard (07 Dec), RJ Barrett (13 Dec) | 6 | 30.0 | +15.0 | **27.7** | 17.4 | 24.0 (3) | 25.1 (7) | 16.7 (15) | Free agent | 1% | 1 / 3 |
| **Reed Sheppard** | HOU | Fred VanVleet (06 Dec) | 2 | 23.5 | +5.5 | **27.5** † | 20.3 | 20.5 (4) | 19.4 (8) | 18.5 (15) | Free agent | 49% | 1 / 2 |
| **Charles Bassey** | GS | Stephen Curry (07 Dec), Kristaps Porzingis (02 Jan), Moses Moody (07 Dec), Jimmy Butler III (02 Jan) | 9 | 22.1 | +9.1 | **27.3** | 23.8 | 26.0 (4) | 28.6 (8) | 27.2 (15) | Free agent | 6% | 0 / 3 |
| **Mohamed Diawara** | NY | Josh Hart (02 Dec), Jordan Clarkson (02 Dec), Andre Drummond (02 Dec) | 1 | 18.0 | +13.2 | **27.0** † | 8.1 | 9.8 (4) | 8.0 (5) | 8.9 (10) | Free agent | 0% | 2 / 2 |
| **Brice Sensabaugh** | UTAH | Lauri Markkanen (04 Jan) | 10 | 24.6 | +3.0 | **26.8** | 20.1 | 28.0 (3) | 29.6 (8) | 21.6 (16) | Free agent | 4% | 2 / 2 |
| **Jordan Poole** | NO | Trey Murphy III (02 Dec) | 6 | 26.0 | +4.2 | **26.5** | 23.1 | 23.3 (3) | 28.0 (8) | 25.1 (12) | Free agent | 20% | 1 / 3 |
| **Malik Monk** | SAC | Zach LaVine (06 Dec), Ben Simmons (01 Oct) | 3 | 23.0 | +9.8 | **26.0** | 15.8 | 20.0 (2) | 15.5 (6) | 18.9 (13) | Free agent | 10% | 2 / 2 |
| **Luguentz Dort** | ATL | Jock Landale (04 Dec), Asa Newell (17 Mar), CJ McCollum (19 Dec), Mouhamed Gueye (12 Dec) | 6 | 29.0 | +10.0 | **25.8** | 21.1 | 27.0 (3) | 25.8 (6) | 23.5 (13) | Free agent | 4% | 2 / 1 |
| **Julian Strawther** | DEN | Christian Braun (02 Dec), Spencer Jones (06 Dec) | 1 | 28.0 | +12.0 | **25.0** † | 16.7 | 16.7 (3) | 16.7 (3) | 16.7 (3) | Free agent | 0% | 2 / 2 |
| **Tristan da Silva** | ORL | Paolo Banchero (06 Dec), Jonathan Isaac (06 Dec), Noah Penda (06 Dec) | 8 | 28.6 | +7.2 | **24.6** | 25.3 | 28.0 (3) | 25.3 (7) | 25.6 (12) | Free agent | 10% | 2 / 2 |
| **Jaylon Tyson** | CLE | James Harden (03 Dec), Norchad Omier (13 Jan), Nae'Qwan Tomlin (15 Dec), Evan Mobley (10 Dec) | 1 | 31.0 | +5.5 | **24.0** † | 17.7 | 20.3 (3) | 14.5 (4) | 17.0 (7) | Free agent | 2% | 2 / 2 |
| **Meleek Thomas** | CLE | James Harden (03 Dec), Norchad Omier (13 Jan), Nae'Qwan Tomlin (15 Dec), Evan Mobley (10 Dec) | 1 | 26.0 | +3.0 | **24.0** † | 25.2 | 24.3 (3) | 25.1 (7) | 25.5 (15) | Free agent | 8% | 2 / 2 |
| **Mikel Brown Jr.** | BKN | Moritz Wagner (07 Dec), Nolan Traore (27 Jan) | 3 | 27.3 | +3.8 | **23.3** | 19.1 | 19.2 (4) | 18.6 (8) | 19.7 (12) | Free agent | 7% | 1 / 3 |
| **Jaxson Hayes** | UTAH | Lauri Markkanen (04 Jan) | 7 | 21.1 | +4.3 | **23.1** | 25.7 | 19.0 (3) | 22.7 (6) | 23.2 (13) | Free agent | 8% | 2 / 2 |
| **Christian Anderson** | CHA | Dennis Schroder (12 Dec), Kon Knueppel (12 Dec) | 10 | 20.5 | — | **22.6** | 15.3 | 27.3 (3) | 26.2 (6) | 22.1 (11) | Free agent | 2% | 1 / 3 |
| **Svi Mykhailiuk** (out, ESPN est. back 03 Dec) | UTAH | Lauri Markkanen (04 Jan) | 8 | 26.0 | — | **22.4** | 13.8 | 22.0 (1) | 27.2 (6) | 15.1 (14) | Free agent | 1% | 2 / 2 |
| **Jordan Goodwin** | PHX | Mark Williams (03 Feb) | 10 | 21.9 | — | **22.2** | 23.9 | 16.8 (4) → 24.0 (3) | 21.2 (8) → 25.0 (7) | 22.8 (12) → 25.3 (11) | Free agent | 3% | 2 / 2 |
| **Leaky Black** | SAC | Zach LaVine (06 Dec), Ben Simmons (01 Oct) | 4 | 19.2 | +5.4 | **22.0** | 16.8 | 12.3 (3) | 11.3 (7) | 18.3 (14) | Free agent | 0% | 2 / 2 |
| **Gui Santos** | GS | Stephen Curry (07 Dec), Kristaps Porzingis (02 Jan), Moses Moody (07 Dec), Jimmy Butler III (02 Jan) | 9 | 19.7 | +7.7 | **21.6** | 17.6 | 24.2 (4) | 22.5 (8) | 17.3 (13) | Free agent | 1% | 0 / 3 |
| **Goga Bitadze** | ORL | Paolo Banchero (06 Dec), Jonathan Isaac (06 Dec), Noah Penda (06 Dec) | 10 | 19.4 | +6.1 | **20.8** | 16.3 | 24.3 (3) | 20.6 (7) | 17.8 (13) | Free agent | 0% | 2 / 2 |
| **Quenton Jackson** | IND | Tyrese Haliburton (02 Dec), Johnny Furphy (13 Dec), Ben Sheppard (02 Jan) | 8 | 21.4 | +4.4 | **20.4** | 22.4 | 21.0 (2) | 19.0 (6) | 23.1 (14) | Free agent | 3% | 1 / 3 |
| **Chaz Lanier** | DET | Jalen Duren (13 Dec), Cade Cunningham (02 Dec), Paul Reed (02 Dec), Kevin Huerter (02 Dec), Taurean Prince (26 Dec) | 1 | 20.0 | +6.6 | **20.0** † | 7.1 | 11.0 (3) | 8.7 (6) | 7.2 (8) | Free agent | 0% | 2 / 1 |
| **Rayan Rupert** | PHI | Dean Wade (02 Dec), Jaylen Brown (02 Dec) | 1 | 27.0 | +27.0 | **20.0** † | 8.0 | 20.0 (1) | 10.0 (2) | 8.0 (4) | Free agent | 0% | 2 / 1 |

## Injured and available, back soon

Free agents and waiver players ESPN expects back within 14 days, worth 25+ FP/g on their current, projected or last-season average.

- **Our IR slot:** taken by Kawhi Leonard. A stash costs a bench spot until it frees up.

| Player | NBA | Injury | ESPN est. | Days | Current FP/g | L7 | L15 | L30 | Projected | 2026 | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Zach Edey** | MEM | Left Ankle Soreness | 02 Dec | 0 | 24.2 | 19.5 (2) | 26.5 (6) | 24.6 (11) | 33.2 | 39.5 | Free agent | 37% | 2 / 1 |
| **Dejounte Murray** | NO | Ankle | 07 Dec | 5 | 30.6 | — | — | 20.8 (5) | 39.0 | 36.5 | Free agent | 70% | 1 / 3 |
| **Jaren Jackson Jr.** | UTAH | Right Knee | 14 Dec | 12 | 27.0 | — | — | — | 38.1 | 35.9 | Free agent | 54% | 2 / 2 |
| **Norman Powell** | CHI | Right Hamstring Strain | 03 Dec | 1 | 30.1 | — | 30.3 (3) | 29.7 (7) → 34.0 (6) | 36.0 | 33.0 | Free agent | 73% | 1 / 3 |
| **Kon Knueppel** | CHA | Left Hamstring Strain | 12 Dec | 10 | -2.0 | — | — | -2.0 (1) | 35.2 | 34.1 | Free agent | 76% | 1 / 3 |
| **Caleb Wilson** | CHI | Right Hand | 13 Dec | 11 | 34.9 | — | — | 27.2 (4) | 34.9 | — | Free agent | 77% | 1 / 3 |
| **Julian Reese** | NO | Right Knee | 02 Dec | 0 | 4.3 | — | 0.0 (1) | 4.6 (5) | — | 33.8 | Free agent | 0% | 1 / 3 |
| **Zach LaVine** | SAC | Right Knee Soreness | 06 Dec | 4 | 32.6 | — | 32.2 (4) | 31.5 (10) | 32.0 | 28.3 | Free agent | 77% | 2 / 2 |
| **Jaime Jaquez Jr.** | MIL | Right Ankle | 02 Dec | 0 | 26.8 | 42.0 (2) | 22.3 (6) | 25.7 (14) | 28.2 | 31.3 | Free agent | 53% | 2 / 2 |
| **Scotty Pippen Jr.** | MEM | Back Soreness | 12 Dec | 10 | 14.2 | — | — | — | 30.6 | 27.1 | Free agent | 7% | 2 / 1 |
| **Tobias Harris** | SA | Left Calf Strain | 04 Dec | 2 | — | — | — | — | 30.1 | 28.0 | Free agent | 39% | 2 / 1 |
| **Jerami Grant** | MEM | Left Calf | 12 Dec | 10 | 20.3 | — | 14.3 (3) → 20.5 (2) | 21.6 (9) → 24.0 (8) | 27.0 | 28.8 | Free agent | 7% | 2 / 1 |
| **Bennedict Mathurin** | NO | Foot | 02 Dec | 0 | 8.0 | -1.0 (1) | -1.0 (1) | 3.7 (7) | 25.1 | 27.6 | Free agent | 6% | 1 / 3 |
| **Dereck Lively II** | DAL | Right Foot Surgery | 14 Dec | 12 | — | — | — | — | 27.4 | 21.3 | Free agent | 4% | 2 / 0 |
| **Robert Williams III** | POR | Illness | 03 Dec | 1 | 24.0 | 22.0 (2) | 22.0 (6) | 23.2 (12) | 26.9 | 26.6 | Free agent | 3% | 2 / 1 |
| **Yves Missi** | NO | Left Knee Soreness | 02 Dec | 0 | 25.8 | 15.5 (2) | 21.4 (7) | 21.9 (8) | 24.7 | 22.5 | Free agent | 12% | 1 / 3 |
| **Jock Landale** | ATL | Right Toe Sprain | 04 Dec | 2 | 16.8 | — | — | 18.0 (2) | — | 25.8 | Free agent | 0% | 2 / 1 |
| **Julian Champagnie** | SA | Left Hamstring | 02 Dec | 0 | 25.6 | 30.0 (4) | 30.1 (8) | 24.2 (16) | 23.3 | 25.4 | Free agent | 43% | 2 / 1 |
| **Bradley Beal** | LAC | Right Knee Inflammation | 06 Dec | 4 | — | — | — | — | 25.6 | 10.5 | Free agent | 1% | 2 / 2 |

## Yet to play this season

Injured players with no game yet this season, worth 25+ FP/g on ESPN's projection or last season, by expected return. None has played this season, so none has an L7, L15 or L30. Their value is last season and the projection. Our five-lowest floor is 33.5.

| Player | NBA | Injury | ESPN est. | Days | Projected FP/g (min) | 2026 FP/g (GP) | League | Owned | Games |
|---|---|---|---|---:|---:|---:|---|---:|---|
| **Tobias Harris** | SA | Left Calf Strain | 04 Dec | 2 | 30.1 (30.5) | 28.0 (63) | Free agent | 39% | 2 / 1 |
| **Bradley Beal** | LAC | Right Knee Inflammation | 06 Dec | 4 | 25.6 (25.3) | 10.5 (6) | Free agent | 1% | 2 / 2 |
| **Dereck Lively II** | DAL | Right Foot Surgery | 14 Dec | 12 | 27.4 (23.6) | 21.3 (7) | Free agent | 4% | 2 / 0 |
| **Jimmy Butler III** | GS | Right Knee Surgery | 02 Jan | 31 | 38.8 (32.4) | 41.6 (38) | Free agent | 27% | 0 / 3 |
| **Kristaps Porzingis** | GS | Illness | 02 Jan | 31 | 36.9 (27.7) | 32.3 (32) | Free agent | 30% | 0 / 3 |
| **Donte DiVincenzo** | MIN | Right Achilles Surgery | 03 Jan | 32 | 23.0 (24.1) | 29.4 (82) | Free agent | 2% | 2 / 2 |
| **Mark Williams** | PHX | Left Shoulder Surgery | 03 Feb | 63 | 31.0 (24.9) | 31.9 (60) | Free agent | 5% | 2 / 2 |
| **Shaedon Sharpe** | POR | Right Knee Surgery | 02 Mar | 90 | 24.8 (25.4) | 31.2 (50) | Free agent | 6% | 2 / 1 |

## Our injured players

- **Jalen Duren** (DET): Out, Right Hamstring Strain; ESPN est. back 13 Dec.
- **Cade Cunningham** (DET): Out, Knee; ESPN est. back 02 Dec.
- **Trey Murphy III** (NO): Day-To-Day, Knee; ESPN est. back 02 Dec.
- **Kawhi Leonard** (TOR): Out, Left Knee Inflammation; ESPN est. back 07 Dec.

## Who takes the minutes, team by team

**†** marks FP/g without the absentees that rests on 1 or 2 games (small sample).

### NO

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Trey Murphy III | Knee | 02 Dec | 35.5 | 34.5 | **us** |
| Dejounte Murray | Ankle | 07 Dec | 32.4 | 30.6 | Free agent |
| Julian Reese | Right Knee | 02 Dec | 30.9 | 4.3 | Free agent |
| Bennedict Mathurin | Foot | 02 Dec | 30.0 | 8.0 | Free agent |
| Herbert Jones | Right Knee Tendinitis | 02 Dec | 28.4 | 15.8 | Free agent |
| Yves Missi | Left Knee Soreness | 02 Dec | 25.1 | 25.8 | Free agent |

Last 10 games: 6 game(s) without them, 4 with them. Split on Trey Murphy III alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Bryce McGowens | SG | 1 | 34.0 | +25.5 | 1 | **31.0** † | 11.0 | 24.0 (2) | 17.7 (3) | 13.3 (7) | Free agent | 0% |
| Jordan Poole | PG/SG | 6 | 26.0 | +4.2 | 0 | **26.5** | 28.0 | 23.3 (3) | 28.0 (8) | 25.1 (12) | Free agent | 20% |
| DeAndre Jordan | C | 3 | 17.7 | — | 2 | **17.7** | — | 21.0 (1) | 17.0 (2) | 16.0 (4) | Free agent | 0% |
| Jaron Pierre Jr. | SG | 5 | 17.6 | +13.6 | 0 | **10.8** | 5.0 | — | 9.0 (4) | 9.6 (7) | Free agent | 0% |
| Karlo Matkovic | PF | 6 | 14.7 | +6.3 | 0 | **6.3** | 5.0 | 1.0 (2) | 4.3 (7) | 12.0 (15) | Free agent | 0% |

### DET

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Cade Cunningham | Knee | 02 Dec | 34.9 | 48.8 | **us** |
| Jalen Duren | Right Hamstring Strain | 13 Dec | 31.0 | 33.5 | **us** |
| Kevin Huerter | Left Calf Bruise | 02 Dec | 27.1 | 22.5 | Free agent |
| Paul Reed | Right Wrist Sprain | 02 Dec | 25.9 | 32.5 | Lauri Birds |
| Taurean Prince | Right Knee Surgery | 26 Dec | 23.6 | 5.3 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Isaiah Joe | SG | 1 | 31.0 | +6.0 | 1 | **72.0** † | 29.7 | 45.5 (4) | 35.7 (7) | 35.7 (7) | Free agent | 22% |
| John Collins | PF/C | 1 | 30.0 | +5.4 | 1 | **47.0** † | 21.0 | 26.8 (4) | 27.0 (8) | 25.6 (14) | Free agent | 57% |
| Tolu Smith | PF | 1 | 18.0 | +14.3 | 0 | **31.0** † | 4.0 | 17.0 (2) | 12.3 (3) | 9.7 (6) | Free agent | 0% |
| Elijah Harkless | SG | 1 | 16.0 | +3.8 | 0 | **22.0** † | 14.3 | 21.8 (4) | 18.2 (6) | 15.4 (7) | Free agent | 0% |
| Chaz Lanier | SG | 1 | 20.0 | +6.6 | 0 | **20.0** † | 6.4 | 11.0 (3) | 8.7 (6) | 7.2 (8) | Free agent | 0% |

### MEM

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Cameron Boozer | Right Ankle Sprain | 21 Dec | 31.7 | 38.9 | Free agent |
| Jerami Grant | Left Calf | 12 Dec | 29.8 | 20.3 | Free agent |
| Zach Edey | Left Ankle Soreness | 02 Dec | 26.4 | 24.2 | Free agent |
| Scotty Pippen Jr. | Back Soreness | 12 Dec | 25.1 | 14.2 | Free agent |
| GG Jackson | Left Foot Surgery | 18 Jan | 23.0 | 12.4 | Free agent |

Last 10 games: 2 game(s) without them, 8 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Kris Murray | PF | 2 | 31.5 | +14.0 | 2 | **35.5** † | 17.6 | 31.0 (4) | 20.8 (9) | 16.4 (15) | Free agent | 3% |
| Isaiah Stewart | PF/C | 2 | 21.0 | +3.2 | 1 | **19.0** † | 20.2 | 22.7 (3) | 20.8 (6) | 20.4 (11) | Free agent | 3% |
| Jahmai Mashack | SG | 2 | 15.5 | +4.0 | 0 | **14.5** † | 5.5 | 9.7 (3) | 8.9 (7) | 6.7 (10) | Free agent | 0% |

### POR

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Damian Lillard | Right Calf Soreness | 03 Dec | 31.4 | 31.4 | Matt Wright's Foxies |
| Shaedon Sharpe | Right Knee Surgery | 02 Mar | 29.4 | 31.2 | Free agent |
| Vit Krejci | Left Ankle | 12 Jan | 25.7 | 7.0 | Free agent |
| Robert Williams III | Illness | 03 Dec | 20.0 | 24.0 | Free agent |
| Chris Youngblood | Right Heel Bruise | 03 Dec | 13.5 | 10.5 | Free agent |

Last 10 games: 2 game(s) without them, 8 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Donovan Clingan | C | 2 | 35.5 | +8.1 | 2 | **54.0** † | 45.4 | 42.2 (4) | 46.7 (9) | 45.6 (16) | Snow Time Lakers | 88% |
| Scoot Henderson | PG/SG | 2 | 31.0 | +5.4 | 0 | **32.5** † | 20.2 | 29.8 (4) | 24.2 (9) | 17.6 (16) | Free agent | 10% |
| Toumani Camara | SF/PF | 2 | 35.5 | +3.2 | 2 | **28.5** † | 23.5 | 30.8 (4) | 23.8 (9) | 23.0 (16) | Free agent | 29% |
| Micah Potter | C | 2 | 14.5 | +8.5 | 0 | **10.5** † | 8.2 | 15.7 (3) | 9.0 (6) | 9.1 (9) | Free agent | 0% |

### GS

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jimmy Butler III | Right Knee Surgery | 02 Jan | 32.4 | 41.6 | Free agent |
| Stephen Curry | Right Abdomen | 07 Dec | 32.0 | 44.4 | Lauri Birds |
| Kristaps Porzingis | Illness | 02 Jan | 27.7 | 32.3 | Free agent |
| Moses Moody | Left Knee Surgery | 07 Dec | 25.7 | 24.8 | Free agent |

Last 10 games: 9 game(s) without them, 1 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Charles Bassey | C | 9 | 22.1 | +9.1 | 7 | **27.3** | 21.0 | 26.0 (4) | 28.6 (8) | 27.2 (15) | Free agent | 6% |
| Gui Santos | SF | 9 | 19.7 | +7.7 | 1 | **21.6** | -2.0 | 24.2 (4) | 22.5 (8) | 17.3 (13) | Free agent | 1% |
| Brandon Williams | PG/SG | 4 | 14.5 | — | 0 | **16.8** | — | 16.8 (4) | 16.8 (4) | 18.1 (8) | Free agent | 1% |
| Gary Payton II | SG | 9 | 14.9 | — | 0 | **12.9** | — | 13.8 (4) | 14.4 (8) | 12.3 (13) | Free agent | 0% |

### OKC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jalen Williams | Left Leg Fracture | 02 Mar | 32.8 | 26.3 | Free agent |
| Chet Holmgren | Right Knee | 02 Jan | 30.0 | 40.0 | Free agent |
| Cason Wallace | Left Shoulder Surgery | 02 Mar | 26.6 | 18.7 | Free agent |
| Jaylin Williams | Back Spasms | 09 Dec | 19.7 | 8.1 | Free agent |

Last 10 games: 8 game(s) without them, 2 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Alex Caruso | PG/SG | 6 | 24.8 | +15.8 | 1 | **33.3** | 5.0 | 38.0 (3) | 29.8 (4) | 23.6 (11) | Free agent | 17% |
| Micah Peavy | SF | 7 | 20.6 | +11.6 | 5 | **13.6** | 5.0 | 12.0 (3) | 13.8 (6) | 13.2 (13) | Free agent | 0% |
| 5105800 |  | 4 | 17.5 | — | 0 | **12.5** | — | — | — | — | — | 0% |
| Nikola Topic | PG | 2 | 14.5 | +9.5 | 0 | **8.5** † | 0.0 | — | 0.0 (1) | 5.7 (3) | Free agent | 0% |

### UTAH

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Lauri Markkanen | Right Hand Fracture | 04 Jan | 34.4 | 32.5 | Free agent |
| Jaren Jackson Jr. | Right Knee | 14 Dec | 31.4 | 27.0 | Free agent |
| Svi Mykhailiuk | Left Calf Strain | 03 Dec | 23.1 | 13.8 | Free agent |
| Josh Green | Right Ankle Sprain | 03 Dec | 19.9 | 10.4 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection. Split on Lauri Markkanen alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Mo Bamba | C | 8 | 23.2 | — | 4 | **28.1** | — | 8.0 (1) | 21.8 (6) | 26.5 (13) | Free agent | 7% |
| Brice Sensabaugh | SG/SF | 10 | 24.6 | +3.0 | 0 | **26.8** | 20.6 | 28.0 (3) | 29.6 (8) | 21.6 (16) | Free agent | 4% |
| Jaxson Hayes | C | 7 | 21.1 | +4.3 | 3 | **23.1** | 16.5 | 19.0 (3) | 22.7 (6) | 23.2 (13) | Free agent | 8% |
| Svi Mykhailiuk (out, ESPN est. back 03 Dec) | SG | 8 | 26.0 | — | 0 | **22.4** | — | 22.0 (1) | 27.2 (6) | 15.1 (14) | Free agent | 1% |
| Josh Okogie | SF | 10 | 17.4 | — | 1 | **11.3** | — | 8.0 (3) | 8.8 (8) | 12.1 (16) | Free agent | 0% |

### MIN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Anthony Edwards | Right Knee Surgery | 21 Dec | 35.8 | 52.5 | Melbourne poopoo |
| LaMelo Ball | Left Ankle | 02 Dec | 32.9 | 34.4 | Cream Abdul-Yammar |
| Donte DiVincenzo | Right Achilles Surgery | 03 Jan | 30.5 | 29.4 | Free agent |

Last 10 games: 3 game(s) without them, 7 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Ayo Dosunmu | PG/SG | 3 | 37.3 | +4.0 | 3 | **46.7** | 30.7 | 42.0 (4) | 34.9 (9) | 37.3 (15) | Cream Abdul-Yammar | 87% |
| Jonathan Kuminga | SF/PF | 3 | 35.7 | +3.3 | 3 | **31.7** | 24.3 | 27.2 (4) | 28.0 (8) | 27.1 (14) | Dr White Slong | 62% |
| Bones Hyland | PG | 3 | 24.7 | +8.2 | 0 | **29.3** | 18.9 | 28.2 (4) | 22.7 (9) | 24.3 (15) | Free agent | 5% |
| Terrence Shannon Jr. | SG | 3 | 29.7 | +5.1 | 3 | **28.3** | 24.4 | 22.2 (4) | 26.8 (9) | 23.3 (12) | Free agent | 9% |
| 4592979 |  | 3 | 12.3 | +9.3 | 0 | **9.0** | 4.5 | — | — | — | — | 0% |

### CLE

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| James Harden | Illness | 03 Dec | 34.9 | 35.1 | Team Nic Kerr |
| Evan Mobley | Left Toe Sprain | 10 Dec | 33.3 | 39.9 | Matt Wright's Foxies |
| Nae'Qwan Tomlin | Back | 15 Dec | 15.7 | -2.0 | Free agent |
| Norchad Omier | Foot Surgery | 13 Jan | 12.1 | 16.1 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Sam Merrill | SG | 1 | 29.0 | +5.6 | 1 | **45.0** † | 14.4 | 17.7 (3) | 19.5 (6) | 18.9 (9) | Free agent | 1% |
| Jaylon Tyson | SG/SF | 1 | 31.0 | +5.5 | 1 | **24.0** † | 15.8 | 20.3 (3) | 14.5 (4) | 17.0 (7) | Free agent | 2% |
| Meleek Thomas | SG | 1 | 26.0 | +3.0 | 0 | **24.0** † | 25.8 | 24.3 (3) | 25.1 (7) | 25.5 (15) | Free agent | 8% |

### SA

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Stephon Castle | Right Hip | 04 Dec | 32.7 | 38.9 | Melbourne poopoo |
| Tobias Harris | Left Calf Strain | 04 Dec | 30.5 | 28.0 | Free agent |
| Julian Champagnie | Left Hamstring | 02 Dec | 27.8 | 25.6 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection. Split on Tobias Harris alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Devin Vassell | SG/SF | 10 | 31.5 | +4.0 | 10 | **30.0** | 26.8 | 35.5 (4) | 33.5 (8) | 29.5 (14) | Team Nic Kerr | 44% |
| Carter Bryant | SF | 10 | 14.7 | — | 0 | **12.6** | — | 22.5 (4) | 14.0 (8) | 12.1 (15) | Free agent | 1% |

### ATL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| CJ McCollum | Left Calf Strain | 19 Dec | 30.2 | 28.9 | Free agent |
| Jock Landale | Right Toe Sprain | 04 Dec | 22.2 | 16.8 | Free agent |
| Mouhamed Gueye | Left Foot Fracture | 12 Dec | 15.4 | 15.3 | Free agent |
| Asa Newell | Left Toe | 17 Mar | 14.1 | 8.8 | Free agent |

Last 10 games: 6 game(s) without them, 4 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Dyson Daniels | PG/SG | 6 | 35.3 | +4.1 | 6 | **47.0** | 44.5 | 42.0 (3) | 47.0 (6) | 45.8 (13) | Snow Time Lakers | 97% |
| Luguentz Dort | SG/SF | 6 | 29.0 | +10.0 | 0 | **25.8** | 12.8 | 27.0 (3) | 25.8 (6) | 23.5 (13) | Free agent | 4% |
| Zuby Ejiofor | PF | 6 | 15.8 | +4.5 | 0 | **13.8** | 12.0 | 18.3 (3) | 13.8 (6) | 15.8 (12) | Free agent | 0% |
| Kingston Flemings | PG/SG | 4 | 25.8 | +3.1 | 4 | **13.2** | 14.0 | 9.7 (3) | 13.2 (4) | 16.0 (9) | Free agent | 4% |

### CHI

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Norman Powell | Right Hamstring Strain | 03 Dec | 33.8 | 30.1 | Free agent |
| Caleb Wilson | Right Hand | 13 Dec | 32.1 | 34.9 | Free agent |
| Leonard Miller | Right Hamstring Soreness | 03 Dec | 15.7 | 13.7 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Josh Giddey | PG/SG | 4 | 32.0 | +4.0 | 4 | **46.0** | 36.4 | 35.5 (2) | 38.7 (7) | 38.1 (13) | Cream Abdul-Yammar | 93% |
| Jalen Smith | PF/C | 4 | 30.0 | +3.0 | 4 | **39.0** | 45.7 | 32.0 (2) | 42.0 (6) | 39.2 (11) → 42.1 (10) | **us** | 52% |
| Buddy Hield | SG/SF | 5 | 28.6 | +7.4 | 5 | **36.6** | 23.4 | 28.7 (3) | 30.0 (8) | 27.7 (12) | Free agent | 12% |
| Matas Buzelis | SF/PF | 5 | 33.2 | +4.2 | 5 | **35.0** | 33.6 | 36.7 (3) | 34.6 (8) | 29.9 (14) | Free agent | 69% |
| 4898010 |  | 1 | 22.0 | — | 0 | **31.0** † | — | — | — | — | — | 0% |

### MIL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jaime Jaquez Jr. | Right Ankle | 02 Dec | 28.3 | 26.8 | Free agent |
| Myles Turner | Right Knee Sprain | 12 Jan | 27.4 | 28.2 | Free agent |
| Kasparas Jakucionis | Left Ankle | 06 Dec | 22.6 | 17.9 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

Notes (`council/notes.csv`), triggered by these absences:

- **Ousmane Dieng**, when Jaime Jaquez Jr. is out (now: **day-to-day, ESPN est. 02 Dec**): 57 FP in 28 min (Sat 28 Nov) and 43 FP in 31 min (Mon 30 Nov), the two games Jaquez missed with his right ankle. In his 10 games before that he averaged 7.7 FP in about 12 min. Myles Turner (right MCL) was also out in both, so part of the gain is his absence. *(Recorded 02 Dec; ESPN box scores, 28 and 30 Nov (council/gamelog.py).)*

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Kel'el Ware | C | 1 | 29.0 | +6.4 | 1 | **69.0** † | 33.9 | 52.0 (4) | 38.9 (8) | 28.6 (16) | **us** | 63% |
| Ryan Rollins | PG/SG | 1 | 34.0 | +7.3 | 1 | **49.0** † | 26.6 | 37.5 (4) | 30.9 (7) | 26.8 (14) | Cream Abdul-Yammar | 52% |
| Ousmane Dieng | SF | 1 | 31.0 | +14.5 | 0 | **43.0** † | 28.0 | 50.0 (2) | 50.0 (2) | 21.0 (7) | Free agent | 7% |
| AJ Green | SG | 1 | 23.0 | +13.8 | 0 | **31.0** † | 4.2 | 8.2 (4) | 9.3 (7) | 9.3 (15) | Free agent | 1% |
| Caris LeVert | SG/SF | 1 | 16.0 | +7.7 | 0 | **12.0** † | 7.5 | 8.3 (3) | 8.1 (7) | 8.1 (7) | Free agent | 0% |

### IND

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Tyrese Haliburton | Rest | 02 Dec | 33.1 | 47.8 | Lauri Birds |
| Ben Sheppard | Left Knee | 02 Jan | 21.4 | 5.0 | Free agent |
| Johnny Furphy | Right Knee Surgery | 13 Dec | 18.3 | 14.2 | Free agent |

Last 10 games: 9 game(s) without them, 1 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Andrew Nembhard | PG/SG | 7 | 32.6 | +5.6 | 7 | **26.0** | 18.0 | 21.3 (3) | 24.0 (6) | 27.8 (12) | Matt Wright's Foxies | 67% |
| Jalen Slawson | SF | 9 | 14.4 | — | 0 | **21.7** | — | 11.5 (2) | 24.8 (6) | 20.3 (13) | Free agent | 0% |
| Quenton Jackson | PG/SG | 8 | 21.4 | +4.4 | 2 | **20.4** | 17.0 | 21.0 (2) | 19.0 (6) | 23.1 (14) | Free agent | 3% |
| Braden Smith | PG | 5 | 18.4 | — | 1 | **16.0** | — | -4.0 (1) | 16.0 (5) | 17.6 (10) | Free agent | 0% |

### NY

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Josh Hart | Left Calf | 02 Dec | 31.5 | 27.4 | Dr White Slong |
| Andre Drummond | Concussion | 02 Dec | 19.6 | 17.1 | Free agent |
| Jordan Clarkson | Right Foot | 02 Dec | 19.0 | 9.3 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Mikal Bridges | SG/SF | 1 | 37.0 | +5.8 | 1 | **46.0** † | 27.2 | 36.5 (4) | 28.6 (8) | 25.5 (15) | Free agent | 76% |
| Mohamed Diawara | PF | 1 | 18.0 | +13.2 | 0 | **27.0** † | 3.2 | 9.8 (4) | 8.0 (5) | 8.9 (10) | Free agent | 0% |

### TOR

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| RJ Barrett | Right Hamstring Strain | 13 Dec | 34.1 | 36.4 | Dr White Slong |
| Kawhi Leonard | Left Knee Inflammation | 07 Dec | 32.8 | 40.0 | **us** |

Last 10 games: 6 game(s) without them, 4 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Jakob Poeltl | C | 6 | 29.8 | +6.8 | 6 | **36.0** | 19.8 | 33.3 (3) | 32.9 (7) | 32.8 (13) | Snow Time Lakers | 42% |
| Allen Graves | SF | 6 | 30.0 | +15.0 | 5 | **27.7** | 13.0 | 24.0 (3) | 25.1 (7) | 16.7 (15) | Free agent | 1% |
| Jamison Battle | SF | 6 | 22.3 | +6.1 | 1 | **18.2** | 12.0 | 11.3 (3) | 15.4 (7) | 16.5 (15) | Free agent | 0% |

### CHA

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Kon Knueppel | Left Hamstring Strain | 12 Dec | 34.2 | -2.0 | Free agent |
| Dennis Schroder | Left Hamstring Strain | 12 Dec | 30.0 | 19.1 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Moussa Diabate | PF/C | 7 | 32.7 | +8.1 | 7 | **40.1** | 24.0 | 40.0 (2) | 42.0 (5) | 37.6 (9) | Team Nic Kerr | 54% |
| Christian Anderson | PG | 10 | 20.5 | — | 0 | **22.6** | — | 27.3 (3) | 26.2 (6) | 22.1 (11) | Free agent | 2% |
| Sion James | SF | 10 | 27.7 | — | 7 | **15.2** | — | 8.0 (3) | 11.8 (6) | 16.4 (12) | Free agent | 0% |
| Tidjane Salaun | PF | 9 | 12.9 | — | 0 | **10.6** | — | 10.0 (2) | 9.4 (5) | 11.4 (11) | Free agent | 0% |

### PHI

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jaylen Brown | Left Hamstring | 02 Dec | 34.4 | 38.5 | Snow Time Lakers |
| Dean Wade | Left Hamstring | 02 Dec | 26.7 | 19.5 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Joel Embiid | C | 4 | 33.2 | +3.2 | 4 | **52.0** | 43.5 | 44.5 (2) | 52.8 (5) | 39.8 (11) | Dr White Slong | 95% |
| Dominick Barlow | PF/C | 3 | 19.7 | +3.7 | 2 | **37.7** | 23.5 | 38.0 (3) | 32.0 (5) | 32.0 (5) | **us** | 4% |
| Rayan Rupert | SG | 1 | 27.0 | +27.0 | 0 | **20.0** † | 0.0 | 20.0 (1) | 10.0 (2) | 8.0 (4) | Free agent | 0% |
| Anfernee Simons | PG/SG | 5 | 25.4 | +6.0 | 1 | **19.2** | 15.6 | 14.5 (4) | 16.0 (8) | 14.6 (15) | Free agent | 12% |
| Adem Bona | C | 3 | 17.0 | +8.0 | 1 | **10.7** | 14.5 | 11.2 (4) | 12.2 (5) | 11.9 (7) | Free agent | 0% |

### LAC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Bradley Beal | Right Knee Inflammation | 06 Dec | 25.3 | 10.5 | Free agent |
| Jordan Miller | Left Shoulder Surgery | 02 Mar | 22.0 | 20.4 | Free agent |
| Yanic Konan Niederhauser | Right Toe Soreness | 02 Dec | 12.6 | 9.8 | Free agent |

Last 10 games: 5 game(s) without them, 5 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Brandon Ingram | SF/PF | 2 | 32.0 | +3.7 | 2 | **40.0** † | 23.7 | 32.0 (4) | 30.2 (5) | 30.2 (5) | Melbourne poopoo | 71% |
| Isaiah Jackson | PF/C | 5 | 17.0 | +7.4 | 0 | **25.2** | 17.4 | 20.5 (4) | 20.0 (8) | 20.6 (14) | Free agent | 3% |
| Gradey Dick | SG/SF | 3 | 18.3 | +7.0 | 0 | **12.3** | 9.3 | 5.0 (1) | 7.0 (4) | 14.4 (11) | Free agent | 1% |
| Kobe Sanders | SG | 4 | 14.8 | +4.2 | 0 | **10.2** | 5.6 | -1.0 (3) | 6.3 (7) | 12.4 (14) | Free agent | 0% |

### DAL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Dereck Lively II | Right Foot Surgery | 14 Dec | 23.6 | 21.3 | Free agent |
| Caleb Martin | Left Ankle Sprain | 02 Dec | 22.0 | 22.4 | Free agent |
| Marcus Sasser | Left Leg | 04 Dec | 13.8 | 8.6 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection. Split on Dereck Lively II alone: the others still played in those games.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Caleb Martin (day to day, ESPN est. back 02 Dec) | SG | 9 | 24.4 | +7.4 | 9 | **31.0** | 12.4 | 38.5 (2) | 31.8 (5) | 23.5 (13) | Free agent | 2% |

### ORL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Paolo Banchero | Right Ankle Sprain | 06 Dec | 35.2 | 47.0 | Dr White Slong |
| Noah Penda | Right Hamstring Strain | 06 Dec | 12.9 | 12.1 | Free agent |
| Jonathan Isaac | Left Knee | 06 Dec | 11.3 | 9.4 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Wendell Carter Jr. | C | 10 | 31.5 | +6.1 | 10 | **30.9** | 23.0 | 37.3 (3) | 31.4 (7) | 32.1 (14) | Team Nic Kerr | 55% |
| Anthony Black | PG/SG | 9 | 33.1 | +4.2 | 8 | **30.9** | 28.2 | 10.0 (2) | 27.3 (6) | 33.4 (12) | Waivers | 60% |
| Tristan da Silva | SF/PF | 8 | 28.6 | +7.2 | 1 | **24.6** | 17.2 | 28.0 (3) | 25.3 (7) | 25.6 (12) | Free agent | 10% |
| Goga Bitadze | C | 10 | 19.4 | +6.1 | 2 | **20.8** | 16.8 | 24.3 (3) | 20.6 (7) | 17.8 (13) | Free agent | 0% |

### DEN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Christian Braun | Illness | 02 Dec | 33.3 | 33.9 | Team Nic Kerr |
| Spencer Jones | Left Thumb Sprain | 06 Dec | 22.2 | 9.3 | Free agent |

Last 10 games: 1 game(s) without them, 9 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Trevon Brazile | SF/PF | 1 | 28.0 | +15.4 | 1 | **34.0** † | 10.1 | 12.0 (4) | 12.8 (8) | 13.4 (14) | Free agent | 1% |
| Cameron Johnson | SF/PF | 1 | 36.0 | +6.2 | 1 | **32.0** † | 27.2 | 27.2 (4) | 26.4 (8) | 26.0 (14) | Free agent | 14% |
| Julian Strawther | SF | 1 | 28.0 | +12.0 | 1 | **25.0** † | 12.5 | 16.7 (3) | 16.7 (3) | 16.7 (3) | Free agent | 0% |
| Ryan Nembhard | PG/SG | 1 | 35.0 | +24.5 | 1 | **16.0** † | 7.0 | 10.0 (3) | 10.0 (3) | 6.8 (4) | Free agent | 0% |
| Marvin Bagley III | PF/C | 1 | 27.0 | +16.1 | 0 | **13.0** † | 14.7 | 14.0 (4) | 14.2 (8) | 14.5 (14) | Free agent | 1% |

### WSH

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Jamir Watkins | Left Knee Surgery | 02 Apr | 20.6 | 19.4 | Free agent |
| Justin Champagnie | Right Foot | 25 Feb | 20.0 | 25.0 | Free agent |
| Tristan Vukcevic | Left Hip Pinched Nerve | 03 Dec | 13.8 | 17.3 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Anthony Davis | PF/C | 9 | 35.6 | +3.4 | 9 | **52.3** | 49.6 | 62.0 (2) | 53.7 (6) | 55.4 (12) | Melbourne poopoo | 100% |
| Kyshawn George | SG/SF | 10 | 34.5 | +5.1 | 10 | **34.6** | 30.2 | 35.3 (3) | 35.7 (7) | 37.4 (15) | Snow Time Lakers | 82% |
| AJ Dybantsa | SF | 10 | 35.8 | +3.6 | 10 | **32.9** | 32.9 | 33.7 (3) | 39.0 (7) | 31.4 (15) | Dr White Slong | 87% |

### SAC

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Zach LaVine | Right Knee Soreness | 06 Dec | 32.9 | 32.6 | Free agent |
| Ben Simmons | Right Achilles Surgery | 01 Oct | 21.2 | — | Free agent |

Last 10 games: 4 game(s) without them, 6 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Precious Achiuwa | PF/C | 3 | 24.0 | +10.5 | 1 | **30.0** | 12.8 | 30.0 (3) | 20.5 (6) | 22.1 (11) | Free agent | 12% |
| Malik Monk | PG/SG | 3 | 23.0 | +9.8 | 1 | **26.0** | 11.7 | 20.0 (2) | 15.5 (6) | 18.9 (13) | Free agent | 10% |
| Leaky Black | SF | 4 | 19.2 | +5.4 | 0 | **22.0** | 8.8 | 12.3 (3) | 11.3 (7) | 18.3 (14) | Free agent | 0% |
| Dylan Cardwell | C | 4 | 18.5 | +5.0 | 1 | **19.2** | 11.5 | 18.0 (3) | 12.4 (7) | 16.3 (13) | Free agent | 0% |
| Emanuel Sharp | SG | 4 | 21.5 | +8.3 | 2 | **17.0** | 7.0 | 17.7 (3) | 11.3 (7) | 12.6 (14) | Free agent | 0% |

### BKN

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Nolan Traore | Right Hamstring Strain | 27 Jan | 25.0 | 24.9 | Free agent |
| Moritz Wagner | Left Knee Soreness | 07 Dec | 17.1 | 18.8 | Free agent |

Last 10 games: 3 game(s) without them, 7 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Michael Porter Jr. | SF/PF | 3 | 35.3 | +3.0 | 3 | **36.0** | 28.3 | 34.8 (4) | 29.6 (8) | 31.6 (14) | Team Nic Kerr | 95% |
| Mikel Brown Jr. | PG | 3 | 27.3 | +3.8 | 3 | **23.3** | 16.2 | 19.2 (4) | 18.6 (8) | 19.7 (12) | Free agent | 7% |
| 4702670 |  | 3 | 20.7 | +10.2 | 0 | **16.7** | 11.0 | — | — | — | — | 0% |
| Chaney Johnson | SF | 1 | 12.0 | +3.5 | 0 | **14.0** † | 8.8 | 14.0 (1) | 8.7 (3) | 8.4 (10) | Free agent | 0% |
| Keon Ellis | SG/SF | 3 | 20.7 | +5.5 | 0 | **10.0** | 14.6 | 12.2 (4) | 11.9 (8) | 11.9 (14) | Free agent | 1% |

### HOU

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Fred VanVleet | Rest | 06 Dec | 32.2 | 33.0 | Snow Time Lakers |

Last 10 games: 2 game(s) without them, 8 with them.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Kevin Durant | SF/PF | 2 | 34.5 | +3.0 | 2 | **46.0** † | 32.8 | 33.2 (4) | 34.9 (8) | 34.9 (15) | Lauri Birds | 100% |
| Tari Eason | SF/PF | 2 | 28.0 | +5.2 | 0 | **42.0** † | 23.4 | 26.8 (4) | 24.2 (8) | 25.4 (15) | Free agent | 17% |
| Oscar Tshiebwe | C | 1 | 12.0 | +4.5 | 0 | **28.0** † | 11.5 | 4.0 (1) | 12.3 (3) | 9.7 (9) | Free agent | 0% |
| Reed Sheppard | PG/SG | 2 | 23.5 | +5.5 | 0 | **27.5** † | 18.0 | 20.5 (4) | 19.4 (8) | 18.5 (15) | Free agent | 49% |
| Bogdan Bogdanovic | SG/SF | 2 | 17.0 | +4.7 | 0 | **19.5** † | 8.4 | 12.7 (3) | 7.1 (7) | 8.3 (14) | Free agent | 0% |

### PHX

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Mark Williams | Left Shoulder Surgery | 03 Feb | 24.9 | 31.9 | Free agent |

Last 10 games: 10 game(s) this season, all without them; compared with ESPN's projection.

| Replacement | Pos | Games | Min without | Δ min | Starts | FP/g without | Baseline FP/g | L7 | L15 | L30 | League | Owned |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Jordan Goodwin | PG/SG | 10 | 21.9 | — | 0 | **22.2** | — | 16.8 (4) → 24.0 (3) | 21.2 (8) → 25.0 (7) | 22.8 (12) → 25.3 (11) | Free agent | 3% |

### LAL

| Out | Injury | ESPN est. | Min left | Season FP/g | League |
|---|---|---|---:|---:|---|
| Matisse Thybulle | Back Spasms | 02 Dec | 24.5 | 24.2 | Free agent |

Last 10 games: 0 game(s) without them, 10 with them.

No game yet without them. Same-position teammates by current minutes: Quentin Grimes (SG/SF, 28.3 min, 22.2 FP/g, Free agent), Jake LaRavia (SF/PF, 26.2 min, 22.0 FP/g, Free agent), Ziaire Williams (SG/SF, 22.3 min, 19.9 FP/g, Free agent), Jarred Vanderbilt (SF/PF, 11.1 min, 10.9 FP/g, Free agent).

## Every injury

All 100 players in ESPN's injury feed, longest expected absence first.

| Player | NBA | Status | Injury | ESPN est. | Days | League |
|---|---|---|---|---|---:|---|
| Ben Simmons | SAC | Out | Right Achilles Surgery | 01 Oct | 303 | Free agent |
| Ariel Hukporti | PHI | Out | Right Achilles Surgery | 01 Oct | 303 | Free agent |
| Henri Veesaar | ATL | Out | Right Knee | 01 Jul | 211 | Free agent |
| Jamir Watkins | WSH | Out | Left Knee Surgery | 02 Apr | 121 | Free agent |
| Asa Newell | ATL | Out | Left Toe | 17 Mar | 105 | Free agent |
| Shaedon Sharpe | POR | Out | Right Knee Surgery | 02 Mar | 90 | Free agent |
| Jordan Miller | LAC | Out | Left Shoulder Surgery | 02 Mar | 90 | Free agent |
| Jalen Williams | OKC | Out | Left Leg Fracture | 02 Mar | 90 | Free agent |
| Cason Wallace | OKC | Out | Left Shoulder Surgery | 02 Mar | 90 | Free agent |
| Justin Champagnie | WSH | Out | Right Foot | 25 Feb | 85 | Free agent |
| Mark Williams | PHX | Out | Left Shoulder Surgery | 03 Feb | 63 | Free agent |
| Thomas Sorber | OKC | Out | Knee | 31 Jan | 60 | Free agent |
| Nolan Traore | BKN | Out | Right Hamstring Strain | 27 Jan | 56 | Free agent |
| Richie Saunders | MEM | Out | Right Knee Surgery | 18 Jan | 47 | Free agent |
| GG Jackson | MEM | Out | Left Foot Surgery | 18 Jan | 47 | Free agent |
| Norchad Omier | CLE | Out | Foot Surgery | 13 Jan | 42 | Free agent |
| Vit Krejci | POR | Out | Left Ankle | 12 Jan | 41 | Free agent |
| Myles Turner | MIL | Out | Right Knee Sprain | 12 Jan | 41 | Free agent |
| Lauri Markkanen | UTAH | Out | Right Hand Fracture | 04 Jan | 33 | Free agent |
| Donte DiVincenzo | MIN | Out | Right Achilles Surgery | 03 Jan | 32 | Free agent |
| Kristaps Porzingis | GS | Out | Illness | 02 Jan | 31 | Free agent |
| Jimmy Butler III | GS | Out | Right Knee Surgery | 02 Jan | 31 | Free agent |
| Chet Holmgren | OKC | Out | Right Knee | 02 Jan | 31 | Free agent |
| Ben Sheppard | IND | Out | Left Knee | 02 Jan | 31 | Free agent |
| Taurean Prince | DET | Out | Right Knee Surgery | 26 Dec | 24 | Free agent |
| Cameron Boozer | MEM | Out | Right Ankle Sprain | 21 Dec | 19 | Free agent |
| Anthony Edwards | MIN | Out | Right Knee Surgery | 21 Dec | 19 | Melbourne poopoo |
| Tarik Biberovic | DAL | Out | Right Heel Inflammation | 19 Dec | 17 | Free agent |
| CJ McCollum | ATL | Out | Left Calf Strain | 19 Dec | 17 | Free agent |
| Nae'Qwan Tomlin | CLE | Out | Back | 15 Dec | 13 | Free agent |
| Tobi Lawal | DAL | Out | Right Groin Strain | 14 Dec | 12 | Free agent |
| Sergio de Larrea | DAL | Out | Right Knee Strain | 14 Dec | 12 | Free agent |
| Jaren Jackson Jr. | UTAH | Out | Right Knee | 14 Dec | 12 | Free agent |
| Dereck Lively II | DAL | Out | Right Foot Surgery | 14 Dec | 12 | Free agent |
| RJ Barrett | TOR | Out | Right Hamstring Strain | 13 Dec | 11 | Dr White Slong |
| Johnny Furphy | IND | Out | Right Knee Surgery | 13 Dec | 11 | Free agent |
| Jalen Duren | DET | Out | Right Hamstring Strain | 13 Dec | 11 | **us** |
| Ebuka Okorie | DET | Out | Left Oblique Strain | 13 Dec | 11 | Free agent |
| Caleb Wilson | CHI | Out | Right Hand | 13 Dec | 11 | Free agent |
| Scotty Pippen Jr. | MEM | Out | Back Soreness | 12 Dec | 10 | Free agent |
| Mouhamed Gueye | ATL | Out | Left Foot Fracture | 12 Dec | 10 | Free agent |
| Kon Knueppel | CHA | Out | Left Hamstring Strain | 12 Dec | 10 | Free agent |
| Jerami Grant | MEM | Out | Left Calf | 12 Dec | 10 | Free agent |
| Felix Okpara | WSH | Suspension | Suspension | 12 Dec | 10 | Free agent |
| Dennis Schroder | CHA | Out | Left Hamstring Strain | 12 Dec | 10 | Free agent |
| Jaylen Clark | MIN | Out | Right Hamstring Strain | 10 Dec | 8 | Free agent |
| Evan Mobley | CLE | Out | Left Toe Sprain | 10 Dec | 8 | Matt Wright's Foxies |
| Jaylin Williams | OKC | Out | Back Spasms | 09 Dec | 7 | Free agent |
| Stephen Curry | GS | Out | Right Abdomen | 07 Dec | 5 | Lauri Birds |
| Moses Moody | GS | Out | Left Knee Surgery | 07 Dec | 5 | Free agent |
| Moritz Wagner | BKN | Out | Left Knee Soreness | 07 Dec | 5 | Free agent |
| Kawhi Leonard | TOR | Out | Left Knee Inflammation | 07 Dec | 5 | **us** |
| Dejounte Murray | NO | Out | Ankle | 07 Dec | 5 | Free agent |
| Zach LaVine | SAC | Out | Right Knee Soreness | 06 Dec | 4 | Free agent |
| Spencer Jones | DEN | Out | Left Thumb Sprain | 06 Dec | 4 | Free agent |
| Paolo Banchero | ORL | Out | Right Ankle Sprain | 06 Dec | 4 | Dr White Slong |
| Noah Penda | ORL | Out | Right Hamstring Strain | 06 Dec | 4 | Free agent |
| Kasparas Jakucionis | MIL | Out | Left Ankle | 06 Dec | 4 | Free agent |
| Jonathan Isaac | ORL | Out | Left Knee | 06 Dec | 4 | Free agent |
| Izaiyah Nelson | ORL | Out | Left Ankle Surgery | 06 Dec | 4 | Free agent |
| Isaiah Crawford | HOU | Out | Left Knee | 06 Dec | 4 | Free agent |
| Fred VanVleet | HOU | Out | Rest | 06 Dec | 4 | Snow Time Lakers |
| Bradley Beal | LAC | Out | Right Knee Inflammation | 06 Dec | 4 | Free agent |
| Tobias Harris | SA | Out | Left Calf Strain | 04 Dec | 2 | Free agent |
| Stephon Castle | SA | Out | Right Hip | 04 Dec | 2 | Melbourne poopoo |
| Marcus Sasser | DAL | Out | Left Leg | 04 Dec | 2 | Free agent |
| Jock Landale | ATL | Out | Right Toe Sprain | 04 Dec | 2 | Free agent |
| Jayden Quaintance | SA | Out | Right Knee Surgery | 04 Dec | 2 | Free agent |
| Yang Hansen | POR | Out | Left Ankle Sprain | 03 Dec | 1 | Free agent |
| Tristan Vukcevic | WSH | Out | Left Hip Pinched Nerve | 03 Dec | 1 | Free agent |
| Svi Mykhailiuk | UTAH | Out | Left Calf Strain | 03 Dec | 1 | Free agent |
| Robert Williams III | POR | Out | Illness | 03 Dec | 1 | Free agent |
| Norman Powell | CHI | Out | Right Hamstring Strain | 03 Dec | 1 | Free agent |
| Leonard Miller | CHI | Out | Right Hamstring Soreness | 03 Dec | 1 | Free agent |
| Josh Green | UTAH | Out | Right Ankle Sprain | 03 Dec | 1 | Free agent |
| James Harden | CLE | Out | Illness | 03 Dec | 1 | Team Nic Kerr |
| Damian Lillard | POR | Out | Right Calf Soreness | 03 Dec | 1 | Matt Wright's Foxies |
| Chris Youngblood | POR | Out | Right Heel Bruise | 03 Dec | 1 | Free agent |
| Zach Edey | MEM | Out | Left Ankle Soreness | 02 Dec | 0 | Free agent |
| Yves Missi | NO | Day-To-Day | Left Knee Soreness | 02 Dec | 0 | Free agent |
| Yanic Konan Niederhauser | LAC | Out | Right Toe Soreness | 02 Dec | 0 | Free agent |
| Tyrese Haliburton | IND | Out | Rest | 02 Dec | 0 | Lauri Birds |
| Trey Murphy III | NO | Day-To-Day | Knee | 02 Dec | 0 | **us** |
| Paul Reed | DET | Day-To-Day | Right Wrist Sprain | 02 Dec | 0 | Lauri Birds |
| Matisse Thybulle | LAL | Day-To-Day | Back Spasms | 02 Dec | 0 | Free agent |
| LaMelo Ball | MIN | Out | Left Ankle | 02 Dec | 0 | Cream Abdul-Yammar |
| Kevin Huerter | DET | Day-To-Day | Left Calf Bruise | 02 Dec | 0 | Free agent |
| Julian Reese | NO | Day-To-Day | Right Knee | 02 Dec | 0 | Free agent |
| Julian Champagnie | SA | Day-To-Day | Left Hamstring | 02 Dec | 0 | Free agent |
| Josh Hart | NY | Out | Left Calf | 02 Dec | 0 | Dr White Slong |
| Jordan Clarkson | NY | Out | Right Foot | 02 Dec | 0 | Free agent |
| Jaylen Brown | PHI | Out | Left Hamstring | 02 Dec | 0 | Snow Time Lakers |
| Jaime Jaquez Jr. | MIL | Day-To-Day | Right Ankle | 02 Dec | 0 | Free agent |
| Herbert Jones | NO | Day-To-Day | Right Knee Tendinitis | 02 Dec | 0 | Free agent |
| Dean Wade | PHI | Out | Left Hamstring | 02 Dec | 0 | Free agent |
| Christian Braun | DEN | Day-To-Day | Illness | 02 Dec | 0 | Team Nic Kerr |
| Caleb Martin | DAL | Day-To-Day | Left Ankle Sprain | 02 Dec | 0 | Free agent |
| Cade Cunningham | DET | Out | Knee | 02 Dec | 0 | **us** |
| Bennedict Mathurin | NO | Day-To-Day | Foot | 02 Dec | 0 | Free agent |
| Andre Drummond | NY | Out | Concussion | 02 Dec | 0 | Free agent |

## Sources

- ESPN NBA injury feed and box scores (`site.api.espn.com`); ESPN fantasy API, league 423671879 (`kona_player_info`, `mTeam`, `mRoster`, `proTeamSchedules_wl`), read 2026-12-02 07:16 UTC.
