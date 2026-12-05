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

## Shortlist

**This week (vs Dr White Slong) is lost:** 649 to 901, projected 840 to 1179, with 1 add left (`matchup.py`, 5 Dec 18:49 UTC). That add goes to next week as a pre-load. Next week's plan is in `20261205-matchup8.md`, with each NBA Cup semifinal priced by `--game`.

- **Pre-load:** drop Scoot Henderson after his game vs MEM tonight (tips Sun 6 2:00 PM Melbourne), then add **Charles Bassey** (GS) before **Mon 7 7:30 AM** Melbourne.
  - Bassey's start comes from the Warriors' injuries. Curry (*ESPN est.* 7 Dec) is targeting Mon 7, and a guard's return doesn't cost Bassey centre minutes. Butler is out until mid or late January (*ESPN est.* 2 Jan). Porzingis has no timetable reported (*ESPN est.* 2 Jan).
  - Form: season 24.1 (19) · L7 32.5 (2, small sample) · L15 31.0 (5) · L30 26.9 (13) · projected 14.5 · rate 28.9, role rate 33.6 ‡.
- **Tue 8 (semifinal day), injury-driven:**
  - **Toumani Camara** (POR) if POR beats MEM tonight. His minutes rose from 30.7 to 35.0 while Lillard is out (no timetable reported; *ESPN est.* 12 Dec).
  - **Julian Champagnie** (SA) if MEM wins.
- **Thu 10: Rudy Gobert** (MIN), only once he has played. He has right foot soreness: day-to-day, no timetable reported, *ESPN est.* 6 Dec.
- **Sun 13: Derik Queen** (NO).
- **Also worth a look:**
  - **Buddy Hield** starts until Powell returns, possibly Thu 10 (*ESPN est.* 10 Dec).
  - **Jakob Poeltl** is the starting centre while Jackson-Davis is in a boot (no timetable reported; *ESPN est.* 7 Dec).
  - **Daniel Gafford** has the hottest role (Lively: no timetable reported; *ESPN est.* 14 Dec), but Dallas has **no game next week**.
- **Not now:**
  - **Bones Hyland, Terrence Shannon Jr. and Joan Beringer:** their roles end when LaMelo Ball and Gobert return, both possibly Sun 6.
  - **Allen Graves:** his start ends when RJ Barrett returns, possibly Mon 7.
  - **Bryce McGowens:** Herbert Jones and Jalen Green are both day-to-day.

## Since the last Injury Watch (2 Dec)

- **Our moves:** Barlow → Scoot Henderson (3 Dec, recorded by `espn_sync.py`). The sync today found no new move.
- **Kawhi Leonard:** cleared for live contact. ESPN moved its estimate to 13 Dec. TSN says Mon 14 @CHA is realistic, and our override is back 14 Dec.
- **Cade Cunningham:** ruled out tonight's quarterfinal, his 6th straight game missed. Still no timetable reported.
- **Jalen Duren:** ankle sprain, re-evaluated about 9 Dec.
- **Trade:** Dejounte Murray (now PHX, Cream's) is likely to debut Thu 10. Jalen Green (now NO) is questionable Mon 7 with illness.
- **New injuries:**
  - Trayce Jackson-Davis (ankle, boot).
  - Ajay Mitchell (hip, out Sun 6).
  - Kyrie Irving (back contusion; not on ESPN's injury list).
  - Quenton Jackson (Jones fracture, out 10–12 weeks).
- **Back or near:** Curry (target Mon 7), Ingram (expected Sun 6), Hachimura (day-to-day), RJ Barrett (possibly Mon 7).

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

### Notes

- **Joan Beringer, Bones Hyland, Terrence Shannon Jr.** (MIN): their minutes come from the injured backcourt and centre.
  - **Rudy Gobert** (right foot): day-to-day for Sun 6 vs LAC, no timetable reported ([HoopsNightly, 5 Dec](https://hoopsnightly.com/games/2026-12-06-lac-at-min)). *ESPN est.* 6 Dec. Beringer's start on 2 Dec was a one-off for him ([NBC, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/rudy-gobert-has-been-ruled-out-against-clippers)).
  - **LaMelo Ball** (left ankle): 4 straight games missed. Finch says the team is "hopeful he is close" ([Heavy, 2 Dec](https://heavy.com/sports/nba/minnesota-timberwolves/lamelo-injury-return-timberwolves-clippers/)). No timetable reported; *ESPN est.* 6 Dec. Shannon has started for him at 29–30 minutes, and RotoWire calls him a stream "until Ball returns" ([CBS, 3 Dec](https://www.cbssports.com/fantasy/basketball/news/timberwolves-terrence-shannon-scores-21-on-seven-shots/)).
  - **Anthony Edwards** (knee debridement): Krawczynski says "into January" ([Heavy, 24 Nov](https://heavy.com/sports/nba/minnesota-timberwolves/anthony-edwards-concerning-return-timeline-update/)). *ESPN est.* 21 Dec, which looks early.
  - **Donte DiVincenzo** (Achilles): targeting January ([Basketnews, 24 Nov](https://basketnews.com/news-260150-donte-divincenzo-return-timeline-revealed-in-massive-timberwolves-update.html)). *ESPN est.* 3 Jan.
  - Each of the three is 1 game without the absentees, a small sample.
- **Daniel Gafford** (DAL): he started the 4 Dec quarterfinal with a season-high 32 points and 11 rebounds in 33 minutes, and averages 27.3 minutes over his last 7 games ([CBS/RotoWire, 5 Dec](https://www.cbssports.com/fantasy/basketball/news/mavericks-daniel-gafford-big-double-double-against-spurs/)).
  - **Dereck Lively II** (foot): no timetable reported, and May will "err on the cautious side" ([Yahoo, 20 Nov](https://sports.yahoo.com/articles/dereck-lively-ii-injury-mavericks-231235779.html)). *ESPN est.* 14 Dec looks like a placeholder.
  - Dallas is out of the Cup and **has no game next week**, so Gafford is no use to us now.
- **Jakob Poeltl, Allen Graves** (TOR):
  - Poeltl is the starting centre. Trayce Jackson-Davis is in a walking boot (ankle), with no timetable reported ([Hoops Rumors, 3 Dec](https://www.hoopsrumors.com/2026/12/raptors-notes-barrett-barnes-jackson-davis.html)). *ESPN est.* 7 Dec looks early. Poeltl's minutes may shrink slightly when Collin Murray-Boyles returns ([NBC](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/allen-graves-turns-in-12-7-line-with-two-steals)).
  - **RJ Barrett** (hamstring) could return Mon 7 vs CHA (same Hoops Rumors piece). *ESPN est.* 13 Dec; override: back 7 Dec. That ends Graves's start ([NBC, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/rj-barrett-hamstring-to-practice-this-week)).
  - **Kawhi Leonard** is ours: see *Our injured players*.
- **Bryce McGowens** (NO): he started 30 Nov and 2 Dec ([NBC, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/bryce-mcgowens-has-22-6-3-2-in-loss-vs-lakers)). The start likely ends when these players return:
  - **Herbert Jones** (knee tendinitis): day-to-day, no timetable reported ([RotoWire, 2 Dec](https://www.rotowire.com/basketball/headlines/herbert-jones-injury-wont-play-wednesday-542089)). *ESPN est.* 7 Dec.
  - **Jalen Green** (illness, no timetable reported): questionable Mon 7. *ESPN est.* 7 Dec.
  - **Bennedict Mathurin** (plantar fasciitis): no timetable reported. *ESPN est.* 7 Dec.
- **Brook Lopez** (LAC): he has started with Ingram and Hachimura out, and had 26 points and 11 rebounds on 2 Dec ([NBC, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/clippers-start-garland-strus-kobe-jones-lopez)).
  - **Brandon Ingram** (heel management): day-to-day, expected back Sun 6 ([HoopsNightly, 3 Dec](https://hoopsnightly.com/injuries/3159-brandon-ingram-day-to-day)). *ESPN est.* 6 Dec. His return likely costs Lopez shots, not the start.
- **Buddy Hield** (CHI): starts until **Norman Powell** returns. Powell is out Mon 7 vs BKN, possibly back Thu 10 @ORL ([CBS, 5 Dec](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-practicing-but-wont-play-monday/)). *ESPN est.* 10 Dec; override: back 8 Dec, with Hield on `role 28` until 9 Dec.
- **Kenrich Williams** (OKC): started 2 Dec, his 12th start.
  - **Ajay Mitchell** (hip) is listed out Sun 6 vs LAL ([FanDuel, 3 Dec](https://www.fanduel.com/research/nba/player-news/injuries/ajay-mitchell-out-december-6-2026-against-lakers-undisclosed)). No timetable reported; *ESPN est.* 6 Dec, which the listing contradicts.
  - **Jaylin Williams** (back): no timetable reported ([Yahoo, 2 Dec](https://sports.yahoo.com/nba/articles/oklahoma-city-thunder-injury-report-185230874.html)). *ESPN est.* 10 Dec. His return is the threat to Kenrich's minutes.
  - **Chet Holmgren:** 8–10 weeks from 30 Oct ([News9, 30 Oct](https://www.news9.com/oklahoma-city-thunder/thunder-injury-update-chet-holmgren-cason-wallace)). *ESPN est.* 2 Jan.
  - **Jalen Williams** and **Cason Wallace:** re-evaluated before the end of the regular season ([Yahoo, 29 Oct](https://sports.yahoo.com/articles/thunder-star-jalen-williams-undergoes-000104540.html)). *ESPN est.* 2 Mar for both, which looks early.
- **John Collins** (DET): the starting centre while **Jalen Duren** is out. Duren is re-evaluated about 9 Dec ([NBA.com, 2 Dec](https://www.nba.com/news/jalen-duren-suffers-ankle-sprain)). With Cade out, Collins's scoring role is up. He moves back to power forward when Duren returns ([PistonPowered, 1 Dec](https://pistonpowered.com/even-john-collins-best-pistons-game-still-leaves-long-term-questions)).
- **Dominick Barlow** (PHI): we dropped him on 3 Dec. Philadelphia has no game until Sat 12.
- **Charles Bassey** (GS): Kerr's lineup gives him 24 minutes (override `role 24` until 13 Dec).
  - **Stephen Curry** is targeting Mon 7 ([Yardbarker, 4 Dec](https://www.yardbarker.com/nba/articles/warriors_steph_curry_practices_on_target_for_return_monday_at_pelicans/s1_17045_44665458)). *ESPN est.* 7 Dec. A guard's return doesn't threaten Bassey's minutes at centre.
  - **Jimmy Butler III** and **Kristaps Porzingis:** see *Yet to play*.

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

### Notes

- **Damian Lillard** (POR, right calf): out tonight vs MEM in the Cup quarterfinal, his 5th straight game, listed as "injury management". No timetable reported ([NBC, 4 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-04/damian-lillard-calf-out-again-saturday-vs-mem)). *ESPN est.* 12 Dec. Our Scoot Henderson gets the minutes.
- **Rudy Gobert:** see *Pickups*. He is day-to-day.
- **Jaren Jackson Jr.** (UTAH): re-evaluated about 8 Dec ([KSL, 27 Oct](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523)). *ESPN est.* 14 Dec; override: back 9 Dec as a floor.
- **Norman Powell** (CHI): out Mon 7, possibly back Thu 10 ([CBS, 5 Dec](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-practicing-but-wont-play-monday/)). *ESPN est.* 10 Dec.
- **Kon Knueppel** (CHA): re-evaluated about 6–8 Dec ([SI, 30 Nov](https://www.si.com/nba/hornets/onsi/hornets-look-to-snap-seven-game-losing-streak-during-matchup-with-washington-)). *ESPN est.* 12 Dec; override: back 7 Dec as a floor.
- **Caleb Wilson** (CHI): Splitter put it at about five weeks from 11 Nov ([Heavy, 2 Dec](https://heavy.com/sports/nba/chicago-bulls/caleb-wilson-injury-news-return-nears/)). *ESPN est.* 13 Dec; override: back 16 Dec.
- **Julian Reese** (NO, two-way): expected to be available Mon 7 ([HoopsNightly, 5 Dec](https://hoopsnightly.com/teams/pelicans/injuries)). *ESPN est.* 6 Dec.
- **CJ McCollum** (ATL): re-evaluated about 15 Dec ([NBC Sports, 17 Nov](https://www.nbcsports.com/nba/news/rough-hawks-injury-news-cj-mccollum-out-4-weeks-calf-strain-asa-newell-likely-out-for-season-toe)). *ESPN est.* 19 Dec; override: back 16 Dec.
- **Zach LaVine** (SAC, knee): out "at least two more weeks" from 2 Dec ([ESPN](https://www.espn.com/nba/story/_/id/50668386/kings-zach-lavine-least-2-more-weeks-due-knee)). *ESPN est.* 16 Dec, which is the re-evaluation date, so the earliest he could return.
- **Jalen Green** (NO, illness): questionable Mon 7 vs GS ([Sports Mole, 5 Dec](https://www.sportsmole.co.uk/basketball/new-orleans-pelicans/preview/golden-state-warriors-vs-new-orleans-pelicans-player-props-injury-report-and-prediction--nba_610586.html)). No timetable reported; *ESPN est.* 7 Dec. His role is disputed (trade watch).
- **Scotty Pippen Jr.** and **Jerami Grant** (MEM): out tonight @POR. Pippen is week-to-week, with override back 12 Dec (*ESPN est.* 12 Dec). Grant is re-evaluated about 7 Dec, with override back 8 Dec (*ESPN est.* 12 Dec). Details are in the news watch.
- **Tobias Harris** (SA, calf): he practised fully on Friday, but Johnson says there is "no firm target date" ([Yahoo, 4 Dec](https://sports.yahoo.com/nba/articles/tobias-harris-spurs-debut-could-202304176.html)). *ESPN est.* 8 Dec is plausible but unconfirmed. His minutes are likely to be managed. Spurs games now include the Cup semifinal.
- **Rui Hachimura** (LAC, hamstring): upgraded to day-to-day on 3 Dec ([HoopsNightly, 3 Dec](https://hoopsnightly.com/injuries/3160-rui-hachimura-day-to-day)). *ESPN est.* 6 Dec.
- **Bennedict Mathurin** (NO): out 2 Dec, possibly a re-aggravation ([RotoWire, 2 Dec](https://www.rotowire.com/basketball/headlines/bennedict-mathurin-injury-ruled-out-wednesday-542091)). No timetable reported; *ESPN est.* 7 Dec.
- **Dereck Lively II:** see *Pickups*. No timetable reported; *ESPN est.* 14 Dec.
- **Robert Williams III** (POR, illness): questionable tonight ([NBC, 4 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-04/robert-williams-illness-questionable-saturday)). *ESPN est.* 5 Dec.
- **Bradley Beal** (LAC, knee): no timetable reported. An earlier target of 29 Nov slipped ([Yahoo, 14 Nov](https://sports.yahoo.com/articles/ty-lue-shares-very-concerning-003238844.html)). *ESPN est.* 6 Dec; **no reporting supports it.**
- **T.J. McConnell** (IND, hamstring): day-to-day, next game Mon 7 vs MIA ([HoopsNightly, 3 Dec](https://hoopsnightly.com/injuries/3142-t-j-mcconnell-day-to-day)). *ESPN est.* 7 Dec. The injury keeps recurring.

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

### Notes

- **Bradley Beal** and **Tobias Harris:** see above.
- **Dereck Lively II:** see *Pickups*.
- **Jimmy Butler III** (GS, ACL): Kerr says he is "still a ways away". Reports point to mid or late January ([NBC Bay Area, 1 Dec](https://www.nbcbayarea.com/nba/golden-state-warriors/jimmy-butler-rehab-update-steph-curry/4183960/)). *ESPN est.* 2 Jan looks early.
- **Kristaps Porzingis** (GS): stepped away for his health on 6 Nov. No timetable reported ([CBS, 6 Nov](https://www.cbssports.com/nba/news/warriors-kristaps-porzingis-stepping-away-ongoing-health-issues/)). *ESPN est.* 2 Jan; nothing supports it.
- **Donte DiVincenzo** (MIN): targeting January ([Basketnews, 24 Nov](https://basketnews.com/news-260150-donte-divincenzo-return-timeline-revealed-in-massive-timberwolves-update.html)). *ESPN est.* 3 Jan.
- **Mark Williams** (PHX, labrum): "at least 5 months" from 10 Sep, which means mid-February ([SI, 11 Sep](https://www.si.com/nba/suns/onsi/insider-reveals-when-phoenix-suns-center-mark-williams-should-return-from-injury)). *ESPN est.* 3 Feb is slightly early.
- **Shaedon Sharpe** (POR, meniscus): re-evaluation in 6 months, about late February. That date is not a return ([KATU, Aug](https://katu.com/sports/trail-blazers/shaedon-sharpe-has-successful-right-meniscus-surgery-rehab-starts-reevaluation-in-6-months-portland-oregon-ucla-ripcity)). *ESPN est.* 2 Mar is optimistic.

## Our injured players

- **Cade Cunningham** (DET): Out, Right Knee; ESPN est. back 13 Dec.
  - Right knee tendinopathy. He is **ruled out tonight vs BOS** in the Cup quarterfinal, his 6th straight game missed and 7th in the last 9. He last played 22 Nov.
  - Bickerstaff on 4 Dec: "nothing yet" on a timeline ([Detroit News via Yahoo, 4 Dec](https://sports.yahoo.com/nba/articles/pistons-cade-cunningham-nba-cup-225906327.html); [Heavy, 4 Dec](https://heavy.com/sports/nba/detroit-pistons/pistons-celtics-injury-report-nba-cup/)).
  - **No timetable reported.** No reporting backs ESPN's 13 Dec.
  - Form: season 48.8 (15), L15 36.5 (2, small sample), L30 48.7 (7), projected 50.4, rate 44.3. There is no L7: he hasn't played in 7 days.
- **Jalen Duren** (DET, IR): Out, Left Ankle Sprain; ESPN est. back 13 Dec.
  - He sprained the ankle on 30 Nov in a G League workout, while rehabbing the right hamstring strain that has kept him out since 23 Oct.
  - **Re-evaluation in one week, about 9 Dec** ([NBA.com, 2 Dec](https://www.nba.com/news/jalen-duren-suffers-ankle-sprain)). ESPN's 13 Dec is the earliest plausible date.
- **Kawhi Leonard** (TOR): Out, Left Knee Inflammation; ESPN est. back 13 Dec.
  - He was cleared for live contact and scrimmaging on 4 Dec, with "optimism" he returns "at some point in December" ([Heavy, 4 Dec](https://heavy.com/sports/nba/toronto-raptors/raptors-kawhi-leonard-return-date-update/); [CBS/RotoWire, 4 Dec](https://www.cbssports.com/fantasy/basketball/news/raptors-kawhi-leonard-ramping-up-at-practice/)).
  - TSN's Lewenberg calls **Mon 14 @CHA** a realistic return ([TSN, 1 Dec](https://www.tsn.ca/nba/article/raptors-leonard-expected-to-be-cleared-for-live-contact-this-week/)). Override: back 14 Dec, so **no games next week** (TOR plays Sun 13 @OKC).
  - Form: season 40.0 (2, small sample), projected 45.8, rate 43.3 (small sample).
- **Taurean Prince** (DET, not ours): knee arthroscopy with "no specified timeframe" ([Yahoo, 20 Nov](https://sports.yahoo.com/articles/pistons-veteran-undergoes-knee-surgery-233137937.html)). No timetable reported; *ESPN est.* 26 Dec.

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

**Research (checked Sat 5 Dec 2026, US time):**

- [HoopsNightly, 5 Dec](https://hoopsnightly.com/games/2026-12-06-lac-at-min)
- [NBC, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/rudy-gobert-has-been-ruled-out-against-clippers)
- [Heavy, 2 Dec](https://heavy.com/sports/nba/minnesota-timberwolves/lamelo-injury-return-timberwolves-clippers/)
- [CBS, 3 Dec](https://www.cbssports.com/fantasy/basketball/news/timberwolves-terrence-shannon-scores-21-on-seven-shots/)
- [Heavy, 24 Nov](https://heavy.com/sports/nba/minnesota-timberwolves/anthony-edwards-concerning-return-timeline-update/)
- [Basketnews, 24 Nov](https://basketnews.com/news-260150-donte-divincenzo-return-timeline-revealed-in-massive-timberwolves-update.html)
- [CBS/RotoWire, 5 Dec](https://www.cbssports.com/fantasy/basketball/news/mavericks-daniel-gafford-big-double-double-against-spurs/)
- [Yahoo, 20 Nov](https://sports.yahoo.com/articles/dereck-lively-ii-injury-mavericks-231235779.html)
- [Hoops Rumors, 3 Dec](https://www.hoopsrumors.com/2026/12/raptors-notes-barrett-barnes-jackson-davis.html)
- [NBC](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/allen-graves-turns-in-12-7-line-with-two-steals)
- [NBC, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/rj-barrett-hamstring-to-practice-this-week)
- [NBC, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/bryce-mcgowens-has-22-6-3-2-in-loss-vs-lakers)
- [RotoWire, 2 Dec](https://www.rotowire.com/basketball/headlines/herbert-jones-injury-wont-play-wednesday-542089)
- [NBC, 2 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-02/clippers-start-garland-strus-kobe-jones-lopez)
- [HoopsNightly, 3 Dec](https://hoopsnightly.com/injuries/3159-brandon-ingram-day-to-day)
- [CBS, 5 Dec](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-practicing-but-wont-play-monday/)
- [FanDuel, 3 Dec](https://www.fanduel.com/research/nba/player-news/injuries/ajay-mitchell-out-december-6-2026-against-lakers-undisclosed)
- [Yahoo, 2 Dec](https://sports.yahoo.com/nba/articles/oklahoma-city-thunder-injury-report-185230874.html)
- [News9, 30 Oct](https://www.news9.com/oklahoma-city-thunder/thunder-injury-update-chet-holmgren-cason-wallace)
- [Yahoo, 29 Oct](https://sports.yahoo.com/articles/thunder-star-jalen-williams-undergoes-000104540.html)
- [NBA.com, 2 Dec](https://www.nba.com/news/jalen-duren-suffers-ankle-sprain)
- [PistonPowered, 1 Dec](https://pistonpowered.com/even-john-collins-best-pistons-game-still-leaves-long-term-questions)
- [Yardbarker, 4 Dec](https://www.yardbarker.com/nba/articles/warriors_steph_curry_practices_on_target_for_return_monday_at_pelicans/s1_17045_44665458)
- [NBC, 4 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-04/damian-lillard-calf-out-again-saturday-vs-mem)
- [KSL, 27 Oct](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523)
- [SI, 30 Nov](https://www.si.com/nba/hornets/onsi/hornets-look-to-snap-seven-game-losing-streak-during-matchup-with-washington-)
- [Heavy, 2 Dec](https://heavy.com/sports/nba/chicago-bulls/caleb-wilson-injury-news-return-nears/)
- [HoopsNightly, 5 Dec](https://hoopsnightly.com/teams/pelicans/injuries)
- [NBC Sports, 17 Nov](https://www.nbcsports.com/nba/news/rough-hawks-injury-news-cj-mccollum-out-4-weeks-calf-strain-asa-newell-likely-out-for-season-toe)
- [ESPN](https://www.espn.com/nba/story/_/id/50668386/kings-zach-lavine-least-2-more-weeks-due-knee)
- [Sports Mole, 5 Dec](https://www.sportsmole.co.uk/basketball/new-orleans-pelicans/preview/golden-state-warriors-vs-new-orleans-pelicans-player-props-injury-report-and-prediction--nba_610586.html)
- [Yahoo, 4 Dec](https://sports.yahoo.com/nba/articles/tobias-harris-spurs-debut-could-202304176.html)
- [HoopsNightly, 3 Dec](https://hoopsnightly.com/injuries/3160-rui-hachimura-day-to-day)
- [RotoWire, 2 Dec](https://www.rotowire.com/basketball/headlines/bennedict-mathurin-injury-ruled-out-wednesday-542091)
- [NBC, 4 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-04/robert-williams-illness-questionable-saturday)
- [Yahoo, 14 Nov](https://sports.yahoo.com/articles/ty-lue-shares-very-concerning-003238844.html)
- [HoopsNightly, 3 Dec](https://hoopsnightly.com/injuries/3142-t-j-mcconnell-day-to-day)
- [NBC Bay Area, 1 Dec](https://www.nbcbayarea.com/nba/golden-state-warriors/jimmy-butler-rehab-update-steph-curry/4183960/)
- [CBS, 6 Nov](https://www.cbssports.com/nba/news/warriors-kristaps-porzingis-stepping-away-ongoing-health-issues/)
- [SI, 11 Sep](https://www.si.com/nba/suns/onsi/insider-reveals-when-phoenix-suns-center-mark-williams-should-return-from-injury)
- [KATU, Aug](https://katu.com/sports/trail-blazers/shaedon-sharpe-has-successful-right-meniscus-surgery-rehab-starts-reevaluation-in-6-months-portland-oregon-ucla-ripcity)
- [Detroit News via Yahoo, 4 Dec](https://sports.yahoo.com/nba/articles/pistons-cade-cunningham-nba-cup-225906327.html)
- [Heavy, 4 Dec](https://heavy.com/sports/nba/detroit-pistons/pistons-celtics-injury-report-nba-cup/)
- [Heavy, 4 Dec](https://heavy.com/sports/nba/toronto-raptors/raptors-kawhi-leonard-return-date-update/)
- [CBS/RotoWire, 4 Dec](https://www.cbssports.com/fantasy/basketball/news/raptors-kawhi-leonard-ramping-up-at-practice/)
- [TSN, 1 Dec](https://www.tsn.ca/nba/article/raptors-leonard-expected-to-be-cleared-for-live-contact-this-week/)
- [Yahoo, 20 Nov](https://sports.yahoo.com/articles/pistons-veteran-undergoes-knee-surgery-233137937.html)
