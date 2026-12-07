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
- **Injured and on no roster, by rate** was added at 22:52 UTC from a re-run (no game in progress, 0 scoring mismatches); the rest of the report is from 04:22 UTC.

## Shortlist

For this week's matchup 8 (Mon 7 – Sun 13 Dec, 5 game days, 5 adds). The plan is in [20261207-matchup8.md](20261207-matchup8.md). **Rate** is from `council/form.py`. A rate resting on 2 games or fewer is marked small sample.

1. **Jakob Poeltl** (TOR, free agent): rate **33.0** · season 29.1 (19) · L7 31.3 (3) · L15 36.6 (5) · L30 34.6 (13) · projected 31.7. Starting center at about 30 min with Trayce Jackson-Davis out (ankle; "sounds like he'll miss some time", no timetable reported, *ESPN est.* 10 Dec). He fills one of Mon 7's three open slots. **In the plan: the Mon 7 add.**
2. **Norman Powell** (CHI, free agent): rate **34.3** · season 30.1 (13) → 32.2 (12) · L7 — · L15 — · L30 36.2 (5) · projected 36.0. **Doubtful Mon 7, possibly back Thu 10 @ORL** ([NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/norman-powell-hamstring-doubtful-monday-vs-nets)); *ESPN est.* 07 Dec, override back 08 Dec. **In the plan: a Sun 13 add**, decided on Sun 13 once he has played (or not) on Thu 10.
3. **Derik Queen** (NO, free agent): rate **33.9** · season 28.3 (23) → 29.5 (22) · L7 40.0 (3) · L15 33.3 (6) · L30 26.9 (15) → 28.6 (14) · projected 30.5. Bench big at 22–23 min, unaffected by Jalen Green's arrival (trade watch). His L7 is 11.7 over his season average with his minutes flat (23.3 against 22.0), so the gain is efficiency, not role. **In the plan: a Sun 13 add.**
4. **Isaiah Joe** (DET, **waivers**, a 24-hour claim): rate **38.5** · season 29.0 (12) → 31.5 (11) · L7 44.8 (4) · L15 41.1 (7) · L30 35.0 (9) · projected 20.1. Starts while Cade is out (no timetable reported; *ESPN est.* 10 Dec). But DET plays only Thu 10, when our lineup is full, and Sun 13. He would be a hold, not a stream, and the role ends with Cade, so he is **not in the plan**.
5. **Daniel Gafford** (DAL, free agent): rate **33.2** · season 29.7 (22) · L7 36.7 (3) · L15 35.3 (7) · L30 28.6 (14) · projected 29.3. Starts at about 33 min while Lively (foot; not cleared, no timetable reported, *ESPN est.* 14 Dec) is out. DAL plays **only Thu 10** this week, a full day for us. He is a hold candidate for next week, not this one.

## Since the last Injury Watch (5 Dec)

- **Cup quarterfinals:** BOS beat DET 117-103 and MEM beat POR 102-88. The Tue 8 semifinals are BOS @ATL and SA @MEM, and both count; the Fri 11 final doesn't. DET's next game is Thu 10 ([SB Nation via Yahoo, 6 Dec](https://sports.yahoo.com/nba/articles/pistons-vs-celtics-final-score-033424007.html); [CP via infonews, 6 Dec](https://infonews.ca/news/8003184/nba-cup-semifinal-matchups-set-celtics-hawks-spurs-grizzlies/)).
- **ESPN estimates moved:** Cade and Duren 13 → 10 Dec, Lillard 12 → 10 Dec, Powell 10 → 07 Dec, Beal 06 → 10 Dec, Holiday 05 → 10 Dec.
- **New absences:** Holiday (shoulder) sat Sat 5. Anunoby (hamstring), Ayton (illness) and McDaniels (illness) sat Sun 6. Giannis (toe) and Larsson (ankle) are questionable Mon 7. **Coby White (ours)** is questionable Mon 7 with low back soreness.
- **Back:** Gobert, Ingram, Hachimura and Garland played Sun 6. **Beringer's note does not trigger; he is the backup again** (news watch, `role 16` row).
- **Corrections:** Julian Reese was **not** available Mon 7. He is out on G League two-way duty (official report 6 Dec), and the 5 Dec HoopsNightly source was stale. Knueppel is ruled out Mon 7, so his override moves to 14 Dec. Gafford and Washington have **1** game this week (Thu 10 vs POR), not 0.
- **Tobias Harris** (SA) is a full practice participant and could debut Tue 8 vs MEM ([Basketnews, 6 Dec](https://basketnews.com/news-260811-tobias-harris-injury-update-spurs-coach-provides-positive-news.html)), *ESPN est.* 08 Dec. That is a risk to **Julian Champagnie** as a Tue 8 stream.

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

### Notes

Reported timelines first, *ESPN est.* beside them. This builds on the [5 Dec research](20261205-injury-watch.md).

- **Daniel Gafford** (DAL): starts at center, about 33 min. He had 32 and 11 in the 4 Dec quarterfinal ([NBC, 5 Dec](https://nbcsports.com/fantasy/basketball/player-news/2026-12-05/daniel-gafford-has-32-points-11-boards-in-loss)). Lively is not cleared, no timetable reported ([Wisevoter citing ClutchPoints, 6 Dec](https://wisevoter.com/world/us/tx/dallas/2026/12/07/mavericks-assign-moussa-cisse-texas-legends)), *ESPN est.* 14 Dec. Caleb Martin (ankle) is expected back 14 Dec per HoopsNightly ([HoopsNightly, 4 Dec](https://hoopsnightly.com/injuries/3184-caleb-martin-out)), *ESPN est.* 10 Dec. Sasser has no timetable reported, *ESPN est.* 10 Dec. His "without" figure of 52.0 rests on 2 games, a small sample. One game this week.
- **Jaxson Hayes** (UTAH): **comes off the bench behind our Nurkic** at about 24 min ([NBC, 4 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-04/jaxson-hayes-posts-double-double-off-bench)). He had 18 and 9 Sun 6 ([The Ticket, 6 Dec](https://www.theticket.com/2026/12/06/jazz-dominate-bucks-to-continue-hottest-streak-of-season/)). Rate 29.6 · L7 34.0 (4) · L15 28.0 (6) · L30 28.4 (13). His L7 is 5.8 over his season average on minutes. Jaren Jackson Jr. is reported at 6–8 weeks from late October, which puts a return around 8–22 Dec; he is to be re-evaluated this week ([KSL, 6 Dec](https://sports.ksl.com/nba/utah-jazz/utah-jazz-bucks-young-win/579444)), *ESPN est.* 14 Dec. Markkanen's re-evaluation is due about 9 Dec ([NBA.com, 11 Nov](https://www.nba.com/news/lauri-markkanen-to-be-reevaluated-in-4-weeks)), *ESPN est.* 04 Jan.
- **Jakob Poeltl** (TOR): the starting center, averaging 29.6 min over his last 5 ([RotoWire, 3 Dec](https://www.rotowire.com/basketball/headlines/jakob-poeltl-news-records-double-double-in-loss-542242)). Jackson-Davis (ankle) is out Mon 7 ([NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/trayce-jackson-davis-ankle-out-monday-vs-cha)) and "sounds like he'll miss some time", no timetable reported ([Yardbarker, 5 Dec](https://www.yardbarker.com/nba/articles/raptors_share_injury_updates_on_barnes_barrett_cmb_more/s1_14822_44668915)), *ESPN est.* 10 Dec. Murray-Boyles is expected back Mon 7 and could trim him slightly. Barrett is a wing and takes Graves's start, not Poeltl's minutes. His "without" figure of 48.0 rests on 1 game, a small sample.
- **Pelle Larsson / Nikola Jovic** (MIA): **Giannis is not out.** He is questionable Mon 7 @IND with left toe soreness ([Basketnews, 6 Dec](https://basketnews.com/news-260815-miami-heat-provide-worrying-giannis-antetokounmpo-status-update.html)), *ESPN est.* 07 Dec. Larsson starts regardless but is himself questionable with an ankle sprain ([Heat Nation, 6 Dec](https://heatnation.com/team-news/giannis-antetokounmpo-questionable-for-heat-pacers-with-sore-toe/)), *ESPN est.* 07 Dec. The Jovic gain rests on one game (22 Nov), a small sample, so he'd be a one-night gamble only if Giannis sits.
- **Bryce McGowens** (NO): down. He started only because others were out, and Green debuts and Herb Jones returns Mon 7 (trade watch).
- **Kelly Oubre Jr.** (IND): a bench role at 24–31 min with thin wing depth (news watch). The role rate (27.9) is the better guide than the rate (32.1). His L7 36.5 (2) is a small sample.
- **Peyton Watson** (CLE): starts at forward. He had 18, with 4 steals and 4 blocks, in 31 min Sun 6 ([CBS/RotoWire, 6 Dec](https://www.cbssports.com/fantasy/basketball/news/cavaliers-peyton-watson-adept-from-deep-in-loss/)). Rate 29.7 · L7 30.0 (4) · L15 32.3 (6) · L30 27.5 (13). Mobley was cleared for full activities on 30 Nov and is expected back "in 1-2 weeks" ([WKBN via Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/cavaliers-health-status-starting-forward-205717272.html)), *ESPN est.* 10 Dec. His return costs Watson usage, not the start.
- **Isaiah Joe** (DET, waivers): starts, about 32 min, and scored 21 in the quarterfinal ([NBC, 5 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-05/isaiah-joe-drops-five-three-pointers-scores-21)). The role ends when Cade returns (no timetable reported, *ESPN est.* 10 Dec). His L7 44.8 (4) is 15.8 over his season average. Reason: the start (33.0 min against 24.2).
- **Bones Hyland** (MIN): only until LaMelo Ball returns (no timetable reported, *ESPN est.* 10 Dec, next chance Thu 10). See the news watch.
- **Derrick Jones Jr.** (LAC): **starts even with Ingram and Hachimura back.** He played 30 min for 9 points Sun 6 ([NBA.com box, 6 Dec](https://www.nba.com/game/lac-vs-min-0022601209/box-score)). His 27-point game came with both out ([NBC, 3 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-03/derrick-jones-jr-ankle-scores-27-points-vs-min)), so expect that usage to fall back. Rate 29.3 · L7 37.5 (4) · L15 25.8 (8) · L30 24.3 (14). His L7 is 11.5 over his season average, on usage while both were out.
- **P.J. Washington** (DAL, waivers): starts while Caleb Martin is out (expected back 14 Dec per HoopsNightly, *ESPN est.* 10 Dec). His 41.5 min rests on 2 games, a small sample. One game this week (Thu 10), and Martin could be back for it.
- **Buddy Hield** (CHI): starts until Powell returns, possibly Thu 10. Override: `role 28` through 9 Dec.
- **Dominick Barlow** (PHI): the start probably ends when Jaylen Brown returns (no timetable reported, *ESPN est.* 10 Dec). See the news watch.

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

### Notes

- **Damian Lillard** (POR, right calf): no timetable reported, *ESPN est.* 10 Dec. He has missed 5 straight games, listed as "injury management" ([NBC, 4 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-04/damian-lillard-calf-out-again-saturday-vs-mem)). Nori is "not overly concerned … yet" ([Hoops Rumors, 2 Dec](https://www.hoopsrumors.com/2026/12/trail-blazers-notes-lillard-nori-avdija-morant.html)). POR next: Thu 10 @DAL.
- **Jaren Jackson Jr.** (UTAH, torn right MCL): re-evaluation this week, by Sun 13 ([KSL, 6 Dec](https://sports.ksl.com/nba/utah-jazz/utah-jazz-bucks-young-win/579444)). No practice or contact has been reported. *ESPN est.* 14 Dec; override floor 09 Dec. **A Sat 12 add only if UTA's Fri report clears him.**
- **Norman Powell** (CHI, hamstring): doubtful Mon 7. He practised in parts of Saturday's session, and Splitter says he won't play Monday; possibly back Thu 10 @ORL ([NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/norman-powell-hamstring-doubtful-monday-vs-nets); [CBS, 5 Dec](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-practicing-but-wont-play-monday/)). *ESPN est.* 07 Dec; override 08 Dec.
- **Kon Knueppel** (CHA, hamstring): ruled out Mon 7. The four-week re-evaluation has produced no reported result. *ESPN est.* 12 Dec; override moved to 14 Dec (news watch).
- **Jrue Holiday** (POR, waivers, left shoulder): day-to-day, no timetable reported. He sat Sat 5 and moved from out to day-to-day on 6 Dec ([HoopsNightly, 6 Dec](https://hoopsnightly.com/injuries/3216-jrue-holiday-day-to-day)). *ESPN est.* 10 Dec. Next: Thu 10 @DAL.
- **Caleb Wilson** (CHI, hand): no full-contact practice as of 5 Dec, and a minutes restriction is likely at first ([Chicago Sun-Times, 5 Dec](https://chicago.suntimes.com/bulls/2026/12/05/bulls-matas-buzelis-dismisses-team-better-without-caleb-wilson)). *ESPN est.* 13 Dec; override 16 Dec.
- **OG Anunoby** (NY, waivers, right hamstring tightness): no timetable reported. He was a late scratch Sun 6, no imaging has been reported, and his next chance is Thu 10 @CHA ([CBS/RotoWire, 6 Dec](https://www.cbssports.com/fantasy/basketball/news/knicks-og-anunoby-wont-play-sunday-542540/)). *ESPN est.* 10 Dec.
- **Julian Reese** (NO): out Mon 7 on G League two-way duty, not injured (news watch `sit` row). ESPN's 06 Dec knee label is stale.
- **CJ McCollum** (ATL, calf): re-evaluation about 15 Dec. He hoped to resume jumping and shooting Mon 7 ([Roundtable, 5 Dec](https://roundtable.io/sports/nba/hawks/news/hawks-cj-mccollum-hopes-to-resume-jumping-and-shooting-monday)). *ESPN est.* 19 Dec; override 16 Dec.
- **Zach LaVine** (SAC, knee): out at least two more weeks from 2 Dec, then re-evaluated ([ESPN, 2 Dec](https://espn.com/nba/story/_/id/50668386/kings-zach-lavine-least-2-more-weeks-due-knee)). *ESPN est.* 16 Dec, the earliest.
- **Deandre Ayton** (WSH, illness): expected back Thu 10 vs IND; Sun 6 was his first missed game ([RotoWire, 6 Dec](https://www.rotowire.com/basketball/headlines/deandre-ayton-injury-ruled-out-sunday-542509)). *ESPN est.* 10 Dec. He scores 11.3 FP/g this season.
- **Scotty Pippen Jr.** (MEM, back): out "indefinitely", no timetable reported. *ESPN est.* 08 Dec is a placeholder; override 12 Dec.
- **Tobias Harris** (SA, calf): a full practice participant and could debut Tue 8 vs MEM ([Basketnews, 6 Dec](https://basketnews.com/news-260811-tobias-harris-injury-update-spurs-coach-provides-positive-news.html); [Heavy via Yahoo, 6 Dec](https://sports.yahoo.com/nba/articles/tobias-harris-looks-great-spurs-215844155.html)). *ESPN est.* 08 Dec. He is a free agent, but with no games this season he is rated on last season and his projection only.
- **Egor Demin** (BKN, back stiffness): probable Mon 7 vs CHI ([CBS/RotoWire, 6 Dec](https://www.cbssports.com/fantasy/basketball/news/nets-egor-demin-probable-for-monday/)). *ESPN est.* 07 Dec.
- **Jerami Grant** (MEM, calf): re-evaluation due about 7 Dec, no result yet, no practice reported (news watch). *ESPN est.* 08 Dec; override 08 Dec as a floor. MEM's Tue report lands Tue 8 10:00 AM Melbourne.
- **Bennedict Mathurin** (NO, foot): questionable Mon 7; out of the rotation. *ESPN est.* 07 Dec.
- **Dereck Lively II** (DAL, foot): not cleared, no timetable reported. *ESPN est.* 14 Dec looks like a placeholder.
- **Bradley Beal** (LAC, knee): no timetable reported, and he was out Sun 6. The latest substance is Lue's "not good results" after three straight days on court ([Basketnews, 13 Nov](https://basketnews.com/news-260059-worrisome-injury-update-for-bradley-beal-not-close-to-return-to-the-court.html)). Nothing reported supports *ESPN est.* 10 Dec.

## Injured and on no roster, by rate

Every injured free agent and waiver player rated 15+, highest rate first: players to watch and stash. **Back** marks an ESPN est. within 14 days. Our five-lowest floor is 32.6. 32 more rated under 15 are in *Every injury*. Added at 22:52 UTC from a re-run of `council/injury_watch.py`, so its figures are from then, and **Games** is games left this week (07–13 Dec) / next week (14–20 Dec).

| Player | NBA | Status | Injury | ESPN est. | Days | Back | Season FP/g | L7 | L15 | L30 | Projected | 2026 | League | Owned | Games |
|---|---|---|---|---|---:|---|---:|---:|---:|---:|---:|---:|---|---:|---|
| **Jimmy Butler III** (41.6) | GS | Out | Right Knee Surgery | 02 Jan | 26 | — | — | — | — | — | 38.8 | 41.6 | Free agent | 27% | 3 / 4 |
| **Lauri Markkanen** (39.4) | UTAH | Out | Right Hand Fracture | 04 Jan | 28 | — | 32.5 | — | — | — | 38.7 | 44.4 | Free agent | 71% | 2 / 4 |
| **Chet Holmgren** (39.4) | OKC | Out | Right Knee | 02 Jan | 26 | — | 40.0 | — | — | — | 37.9 | 41.0 | Free agent | 74% | 2 / 3 |
| **Caleb Wilson** (34.3) | CHI | Out | Right Hand | 13 Dec | 6 | **back** | 34.9 | — | — | 25.0 (2) → 24.0 (1) | 34.9 | — | Free agent | 77% | 3 / 4 |
| **OG Anunoby** (34.0) | NY | Day-To-Day | Right Hamstring Soreness | 10 Dec | 3 | **back** | 32.5 | 45.5 (2) | 45.0 (3) | 34.6 (10) | 33.1 | 34.5 | Waivers | 84% | 2 / 3 |
| **Kon Knueppel** (33.5 †) | CHA | Out | Left Hamstring Strain | 12 Dec | 5 | **back** | -2.0 | — | — | — | 35.2 | 34.1 | Free agent | 76% | 3 / 4 |
| **Jaren Jackson Jr.** (33.3) | UTAH | Out | Right Knee | 14 Dec | 7 | **back** | 27.0 | — | — | — | 38.1 | 35.9 | Free agent | 54% | 2 / 4 |
| **Kristaps Porzingis** (32.3) | GS | Out | Illness | 02 Jan | 26 | — | — | — | — | — | 36.9 | 32.3 | Free agent | 30% | 3 / 4 |
| **Mark Williams** (31.9) | PHX | Out | Left Shoulder Surgery | 03 Feb | 58 | — | — | — | — | — | 31.0 | 31.9 | Free agent | 5% | 2 / 4 |
| **Shaedon Sharpe** (31.2) | POR | Out | Right Knee Surgery | 02 Mar | 85 | — | — | — | — | — | 24.8 | 31.2 | Free agent | 6% | 2 / 3 |
| **Jalen Williams** (31.0) | OKC | Out | Left Leg Fracture | 02 Mar | 85 | — | 26.3 | — | — | — | 41.0 | 35.2 | Free agent | 36% | 2 / 3 |
| **Zach LaVine** (30.5) | SAC | Out | Right Knee Soreness | 16 Dec | 9 | **back** | 32.6 | — | 32.0 (1) | 33.0 (7) | 32.0 | 28.3 | Free agent | 70% | 2 / 3 |
| **Jrue Holiday** (30.5) | POR | Day-To-Day | Left Shoulder Soreness | 10 Dec | 3 | **back** | 30.4 | 18.5 (2) | 28.8 (6) | 28.9 (14) | 28.1 | 34.9 | Free agent | 53% | 2 / 3 |
| **Norman Powell** (30.4) | CHI | Out | Right Hamstring Strain | 10 Dec | 3 | **back** | 30.1 | — | — | 36.2 (5) | 36.0 | 33.0 | Free agent | 72% | 3 / 4 |
| **CJ McCollum** (30.4) | ATL | Out | Left Calf Strain | 19 Dec | 12 | **back** | 28.9 | — | — | 36.2 (4) | 32.4 | 32.7 | Free agent | 58% | 2 / 4 |
| **Donte DiVincenzo** (29.4) | MIN | Out | Right Achilles Surgery | 03 Jan | 27 | — | — | — | — | — | 23.0 | 29.4 | Free agent | 2% | 2 / 3 |
| **Myles Turner** (29.0) | MIL | Out | Right Knee Sprain | 12 Jan | 36 | — | 28.2 | — | 32.0 (4) → 35.7 (3) | 28.4 (10) → 29.2 (9) | 28.4 | 28.6 | Free agent | 36% | 2 / 4 |
| **Tobias Harris** (28.0) | SA | Out | Left Calf Strain | 08 Dec | 1 | **back** | — | — | — | — | 30.1 | 28.0 | Free agent | 39% | 2 / 4 |
| **Justin Champagnie** (27.3) | WSH | Out | Right Foot | 25 Feb | 80 | — | 25.0 | — | — | — | — | 24.0 | Free agent | 1% | 2 / 4 |
| **Moses Moody** (24.8) | GS | Out | Left Knee Surgery | 30 Dec | 23 | — | — | — | — | — | 22.4 | 24.8 | Free agent | 0% | 3 / 4 |
| **Damian Lillard** (23.8) | POR | Out | Right Calf Soreness | 10 Dec | 3 | **back** | 31.4 | — | 40.0 (2) | 31.2 (10) | 38.6 | 0.0 | Free agent | 90% | 2 / 3 |
| **Meleek Thomas** (23.6) | CLE | Day-To-Day | Illness | 10 Dec | 3 | **back** | 24.6 | 18.5 (2) | 22.8 (5) | 25.3 (13) | — | — | Free agent | 7% | 2 / 4 |
| **Jerami Grant** (23.5) | MEM | Out | Left Calf | 12 Dec | 5 | **back** | 20.3 | — | — | 22.7 (6) → 26.8 (5) | 27.0 | 28.8 | Free agent | 6% | 2 / 4 |
| **Cason Wallace** (23.4 †) | OKC | Out | Left Shoulder Surgery | 02 Mar | 85 | — | 18.7 | — | — | — | 24.0 | 25.2 | Free agent | 6% | 2 / 3 |
| **Nolan Traore** (23.2) | BKN | Out | Right Hamstring Strain | 27 Jan | 51 | — | 24.9 | — | — | 24.7 (6) | 21.6 | 17.5 | Free agent | 3% | 3 / 4 |
| **Caleb Martin** (22.6) | DAL | Out | Left Ankle Sprain | 10 Dec | 3 | **back** | 22.4 | — | 42.0 (3) | 28.5 (10) | 12.4 | 11.7 | Free agent | 2% | 1 / 4 |
| **Ben Simmons** (22.0) | SAC | Out | Right Achilles Surgery | 01 Oct | 298 | — | — | — | — | — | 22.0 | — | Free agent | 1% | 2 / 3 |
| **Quenton Jackson** (21.4) | IND | Out | Foot Fracture | 26 Feb | 81 | — | 22.9 | 25.5 (2) | 20.2 (5) | 21.6 (12) | — | 18.3 | Free agent | 2% | 3 / 3 |
| **Dereck Lively II** (21.3) | DAL | Out | Right Foot Surgery | 22 Dec | 15 | — | — | — | — | — | 27.4 | 21.3 | Free agent | 4% | 1 / 4 |
| **Jordan Miller** (20.4) | LAC | Out | Left Shoulder Surgery | 02 Mar | 85 | — | — | — | — | — | — | 20.4 | Free agent | 0% | 2 / 3 |
| **Luguentz Dort** (20.3) | ATL | Out | Left Shoulder Sprain | 17 Dec | 10 | **back** | 19.8 | 16.3 (3) → 22.0 (2) | 22.2 (6) → 25.6 (5) | 18.3 (12) → 19.5 (11) | 21.2 | 18.7 | Free agent | 3% | 2 / 4 |
| **Jamir Watkins** (19.4) | WSH | Out | Left Knee Surgery | 02 Apr | 116 | — | — | — | — | — | — | 19.4 | Free agent | 0% | 2 / 4 |
| **Scotty Pippen Jr.** (18.7) | MEM | Out | Back Soreness | 12 Dec | 5 | **back** | 14.2 | — | — | — | 30.6 | 27.1 | Free agent | 7% | 2 / 4 |
| **Dean Wade** (18.6) | PHI | Out | Illness | 10 Dec | 3 | **back** | 19.5 | — | 7.0 (2) | 19.6 (7) | 16.3 | 18.4 | Free agent | 1% | 2 / 2 |
| **GG Jackson** (18.5) | MEM | Out | Left Foot Surgery | 18 Jan | 42 | — | 12.4 | — | — | 14.2 (4) → 17.3 (3) | 23.3 | 23.4 | Free agent | 1% | 2 / 4 |
| **Javonte Green** (18.2) | DET | Day-To-Day | Left Groin | 10 Dec | 3 | **back** | 15.9 | 8.3 (3) → 23.0 (1) | 16.0 (7) → 22.0 (5) | 17.0 (14) → 19.7 (12) | — | 17.4 | Free agent | 1% | 2 / 4 |
| **Moritz Wagner** (17.8) | BKN | Out | Left Knee Soreness | 10 Dec | 3 | **back** | 18.8 | — | 11.0 (2) → 21.0 (1) | 18.4 (9) → 20.6 (8) | 14.2 | 12.6 | Free agent | 1% | 3 / 4 |
| **Tristan Vukcevic** (17.3) | WSH | Out | Left Hip Pinched Nerve | 14 Dec | 7 | **back** | — | — | — | — | 16.9 | 17.3 | Free agent | 0% | 2 / 4 |
| **Svi Mykhailiuk** (16.9) | UTAH | Out | Left Calf Strain | 10 Dec | 3 | **back** | 13.8 | — | 26.7 (3) | 18.2 (11) | — | 18.5 | Free agent | 0% | 2 / 4 |
| **Ben Sheppard** (15.7 †) | IND | Out | Left Knee | 02 Jan | 26 | — | 5.0 | — | — | — | 13.1 | 16.1 | Free agent | 0% | 3 / 3 |
| **Mouhamed Gueye** (15.3) | ATL | Out | Left Foot Fracture | 19 Dec | 12 | **back** | — | — | — | — | 14.2 | 15.3 | Free agent | 0% | 2 / 4 |
| **Julian Reese** (15.2) | NO | Day-To-Day | Right Knee | 11 Dec | 4 | **back** | 4.3 | — | — | 4.6 (5) | — | 33.8 | Free agent | 0% | 3 / 4 |

### Notes

Players rated 27.6 or more (within 5 of our floor) and those marked **back**; reported timeline first, *ESPN est.* beside it.

- **Jimmy Butler III** (41.6, GS, ACL): Kerr says he is "still a ways away", and reports point to mid or late January ([NBC Bay Area, 1 Dec](https://www.nbcbayarea.com/nba/golden-state-warriors/jimmy-butler-rehab-update-steph-curry/4183960/)). *ESPN est.* 02 Jan looks early. He is a stash, with no game before mid-January.
- **Lauri Markkanen** (39.4, UTAH, right hand fracture): he will be re-evaluated this week, after Jaren Jackson Jr., by Sun 13, and has done on-court work pregame ([KSL, 6 Dec](https://sports.ksl.com/nba/utah-jazz/utah-jazz-bucks-young-win/579444)). *ESPN est.* 04 Jan. The re-evaluation is the date to watch: a clearance moves him into stash range for next week.
- **Chet Holmgren** (39.4, OKC, small right patellar tendon tear): out 8–10 weeks from 30 Oct, so about 25 Dec to 8 Jan ([NBA.com](https://www.nba.com/news/chet-holmgren-out-8-10-weeks-with-patellar-tendon-tear); [News9, 30 Oct](https://www.news9.com/oklahoma-city-thunder/thunder-injury-update-chet-holmgren-cason-wallace)). He says he "should be ramping up here pretty quick" ([Yahoo Sports](https://sports.yahoo.com/articles/chet-holmgren-gives-latest-nba-180006243.html)). *ESPN est.* 02 Jan sits inside the window.
- **Kristaps Porzingis** (32.3, GS): he stepped away for his health on 6 Nov, and no timetable has been reported ([CBS, 6 Nov](https://www.cbssports.com/nba/news/warriors-kristaps-porzingis-stepping-away-ongoing-health-issues/)). Since then, reports say he is "very likely" to retire and that GS has explored trades ([BasketballNews](https://www.basketballnews.com/news/basketballnews-nba-active-news-golden-state-warriors-rumor-insider-provides-update-on-kristaps-porzingis-trade-situation-involving-six-feet-ten-inches-big-man-daniel-gafford/)). *ESPN est.* 02 Jan; nothing supports it. **Not a stash.**
- **Mark Williams** (31.9, PHX, labrum): "at least 5 months" from 10 Sep, so mid-February ([SI, 11 Sep](https://www.si.com/nba/suns/onsi/insider-reveals-when-phoenix-suns-center-mark-williams-should-return-from-injury)). *ESPN est.* 03 Feb is slightly early.
- **Shaedon Sharpe** (31.2, POR, meniscus): re-evaluation 6 months after August's surgery, about late February. That is a re-evaluation date, not a return date ([KATU, Aug](https://katu.com/sports/trail-blazers/shaedon-sharpe-has-successful-right-meniscus-surgery-rehab-starts-reevaluation-in-6-months-portland-oregon-ucla-ripcity)). *ESPN est.* 02 Mar is optimistic.
- **Jalen Williams** (31.0, OKC, leg fracture): re-evaluated before the end of the regular season ([Yahoo, 29 Oct](https://sports.yahoo.com/articles/thunder-star-jalen-williams-undergoes-000104540.html)). *ESPN est.* 02 Mar looks early.
- **Donte DiVincenzo** (29.4, MIN, Achilles): targeting January ([Basketnews, 24 Nov](https://basketnews.com/news-260150-donte-divincenzo-return-timeline-revealed-in-massive-timberwolves-update.html)). *ESPN est.* 03 Jan.
- **Myles Turner** (29.0, MIL, right MCL): re-evaluated six weeks from 30 Nov, about 11 Jan ([Yahoo](https://sports.yahoo.com/nba/articles/bucks-brutal-myles-turner-injury-170900146.html)). *ESPN est.* 12 Jan.
- **Back soon, timelines in the notes above:**
  - **Caleb Wilson** (34.3): no full-contact practice as of 5 Dec, with a minutes limit likely; *ESPN est.* 13 Dec.
  - **OG Anunoby** (34.0, waivers): no timetable reported, next chance Thu 10; *ESPN est.* 10 Dec.
  - **Kon Knueppel** (33.5 †, small sample): no re-evaluation result reported; *ESPN est.* 12 Dec.
  - **Jaren Jackson Jr.** (33.3): re-evaluated by Sun 13; *ESPN est.* 14 Dec.
  - **Zach LaVine** (30.5): out at least two weeks from 2 Dec; *ESPN est.* 16 Dec.
  - **Jrue Holiday** (30.5): day-to-day, no timetable reported; *ESPN est.* 10 Dec.
  - **Norman Powell** (30.4): possibly back Thu 10 @ORL; *ESPN est.* 10 Dec.
  - **CJ McCollum** (30.4): re-evaluated about 15 Dec; *ESPN est.* 19 Dec.
  - **Tobias Harris** (28.0): full practice, could debut Tue 8 vs MEM; *ESPN est.* 08 Dec.
  - **Damian Lillard** (23.8): no timetable reported; *ESPN est.* 10 Dec.
- **Damian Lillard's rate (23.8)** read low: it counted his 2026 line, 1 game of 3 minutes for 0 FP, as three games at 0.0. His season is 31.4 FP/g over 18 games. **Fixed at 23:05 UTC:** last season is now the prior only with 5+ games, so his rate is **32.9**, which places him eighth here ([20261207-rate-prior.md](20261207-rate-prior.md)).
- The other 23 players (Lillard aside) are rated under 27.6, 5+ under our floor, and were not researched this run.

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

- **Research (reported timeline first, *ESPN est.* beside it; form from `council/form.py`):**
  - **Coby White** (CHA): questionable Mon 7 @TOR with low back soreness, no timetable reported ([NBA injury report, 6 Dec 11 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf)); *ESPN est.* 07 Dec. Rate 35.8 · season 27.2 (13) · L7 39.0 (2), small sample · L15 42.2 (5) · L30 30.9 (11) · projected 32.9. The decision usually comes about 90 min before tip, Tue 8 10:00 AM Melbourne. Details in the news watch.
  - **Cade Cunningham** (DET, right knee tendinopathy): **no timetable reported**; *ESPN est.* 10 Dec. No practice reported since he was held out on 2 Dec. Bickerstaff on Sat 5: "We want him to be at his strongest… We've got like 60 games almost left", with no long-term concerns ([Hoops Rumors, 5 Dec](https://www.hoopsrumors.com/2026/12/pistons-notes-cunningham-okorie-nba-cup-duren.html); [Heavy via Yahoo, 6 Dec](https://sports.yahoo.com/nba/articles/cade-cunningham-injury-no-concern-054738495.html)). No reporting supports ESPN's 10 Dec. Rate 42.1 · season 48.8 (15) · L7 — · L15 31.0 (1), small sample · L30 48.7 (7) · projected 50.4. DET plays Thu 10 (our lineup is full, so he adds nothing that day) and Sun 13.
  - **Jalen Duren** (DET, left ankle sprain on a right hamstring strain): re-evaluation due about 9 Dec, **no timetable reported** ([NBA.com, 2 Dec](https://www.nba.com/news/jalen-duren-suffers-ankle-sprain)); *ESPN est.* 10 Dec. He hasn't played since 23 Oct, so Thu 10 is optimistic. In our IR slot. Rate 44.1 (small sample) · season 33.5 (2) → 44.0 (1).
  - **Kawhi Leonard** (TOR, left knee): **no timetable reported**. TSN's Lewenberg names Mon 14 @CHA as a realistic date ([TSN, 1 Dec](https://www.tsn.ca/nba/article/raptors-leonard-expected-to-be-cleared-for-live-contact-this-week/)). Rajakovic on Sat 5 wouldn't confirm the contact clearance ([TSN, 5 Dec](https://www.tsn.ca/nba/article/barrett-progressing-for-raptors-still-no-update-on-leonard/)), and he is out Mon 7 ([NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/kawhi-leonard-knee-remains-out-monday-vs-cha)). *ESPN est.* 13 Dec; override 14 Dec. Rate 43.3 (small sample) · season 40.0 (2).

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

**Research (checked Sun 6 Dec 2026, US time):**

- [NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/norman-powell-hamstring-doubtful-monday-vs-nets)
- [SB Nation via Yahoo, 6 Dec](https://sports.yahoo.com/nba/articles/pistons-vs-celtics-final-score-033424007.html)
- [CP via infonews, 6 Dec](https://infonews.ca/news/8003184/nba-cup-semifinal-matchups-set-celtics-hawks-spurs-grizzlies/)
- [Basketnews, 6 Dec](https://basketnews.com/news-260811-tobias-harris-injury-update-spurs-coach-provides-positive-news.html)
- [NBC, 5 Dec](https://nbcsports.com/fantasy/basketball/player-news/2026-12-05/daniel-gafford-has-32-points-11-boards-in-loss)
- [Wisevoter citing ClutchPoints, 6 Dec](https://wisevoter.com/world/us/tx/dallas/2026/12/07/mavericks-assign-moussa-cisse-texas-legends)
- [HoopsNightly, 4 Dec](https://hoopsnightly.com/injuries/3184-caleb-martin-out)
- [NBC, 4 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-04/jaxson-hayes-posts-double-double-off-bench)
- [The Ticket, 6 Dec](https://www.theticket.com/2026/12/06/jazz-dominate-bucks-to-continue-hottest-streak-of-season/)
- [KSL, 6 Dec](https://sports.ksl.com/nba/utah-jazz/utah-jazz-bucks-young-win/579444)
- [NBA.com, 11 Nov](https://www.nba.com/news/lauri-markkanen-to-be-reevaluated-in-4-weeks)
- [RotoWire, 3 Dec](https://www.rotowire.com/basketball/headlines/jakob-poeltl-news-records-double-double-in-loss-542242)
- [NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/trayce-jackson-davis-ankle-out-monday-vs-cha)
- [Yardbarker, 5 Dec](https://www.yardbarker.com/nba/articles/raptors_share_injury_updates_on_barnes_barrett_cmb_more/s1_14822_44668915)
- [Basketnews, 6 Dec](https://basketnews.com/news-260815-miami-heat-provide-worrying-giannis-antetokounmpo-status-update.html)
- [Heat Nation, 6 Dec](https://heatnation.com/team-news/giannis-antetokounmpo-questionable-for-heat-pacers-with-sore-toe/)
- [CBS/RotoWire, 6 Dec](https://www.cbssports.com/fantasy/basketball/news/cavaliers-peyton-watson-adept-from-deep-in-loss/)
- [WKBN via Yahoo, 30 Nov](https://sports.yahoo.com/nba/articles/cavaliers-health-status-starting-forward-205717272.html)
- [NBC, 5 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-05/isaiah-joe-drops-five-three-pointers-scores-21)
- [NBA.com box, 6 Dec](https://www.nba.com/game/lac-vs-min-0022601209/box-score)
- [NBC, 3 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-03/derrick-jones-jr-ankle-scores-27-points-vs-min)
- [NBC, 4 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-04/damian-lillard-calf-out-again-saturday-vs-mem)
- [Hoops Rumors, 2 Dec](https://www.hoopsrumors.com/2026/12/trail-blazers-notes-lillard-nori-avdija-morant.html)
- [CBS, 5 Dec](https://www.cbssports.com/fantasy/basketball/news/bulls-norman-powell-practicing-but-wont-play-monday/)
- [HoopsNightly, 6 Dec](https://hoopsnightly.com/injuries/3216-jrue-holiday-day-to-day)
- [Chicago Sun-Times, 5 Dec](https://chicago.suntimes.com/bulls/2026/12/05/bulls-matas-buzelis-dismisses-team-better-without-caleb-wilson)
- [CBS/RotoWire, 6 Dec](https://www.cbssports.com/fantasy/basketball/news/knicks-og-anunoby-wont-play-sunday-542540/)
- [Roundtable, 5 Dec](https://roundtable.io/sports/nba/hawks/news/hawks-cj-mccollum-hopes-to-resume-jumping-and-shooting-monday)
- [ESPN, 2 Dec](https://espn.com/nba/story/_/id/50668386/kings-zach-lavine-least-2-more-weeks-due-knee)
- [RotoWire, 6 Dec](https://www.rotowire.com/basketball/headlines/deandre-ayton-injury-ruled-out-sunday-542509)
- [Heavy via Yahoo, 6 Dec](https://sports.yahoo.com/nba/articles/tobias-harris-looks-great-spurs-215844155.html)
- [CBS/RotoWire, 6 Dec](https://www.cbssports.com/fantasy/basketball/news/nets-egor-demin-probable-for-monday/)
- [Basketnews, 13 Nov](https://basketnews.com/news-260059-worrisome-injury-update-for-bradley-beal-not-close-to-return-to-the-court.html)
- [NBA injury report, 6 Dec 11 PM](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf)
- [Hoops Rumors, 5 Dec](https://www.hoopsrumors.com/2026/12/pistons-notes-cunningham-okorie-nba-cup-duren.html)
- [Heavy via Yahoo, 6 Dec](https://sports.yahoo.com/nba/articles/cade-cunningham-injury-no-concern-054738495.html)
- [NBA.com, 2 Dec](https://www.nba.com/news/jalen-duren-suffers-ankle-sprain)
- [TSN, 1 Dec](https://www.tsn.ca/nba/article/raptors-leonard-expected-to-be-cleared-for-live-contact-this-week/)
- [TSN, 5 Dec](https://www.tsn.ca/nba/article/barrett-progressing-for-raptors-still-no-update-on-leonard/)
- [NBC, 6 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-06/kawhi-leonard-knee-remains-out-monday-vs-cha)
- [NBC Bay Area, 1 Dec](https://www.nbcbayarea.com/nba/golden-state-warriors/jimmy-butler-rehab-update-steph-curry/4183960/)
- [NBA.com](https://www.nba.com/news/chet-holmgren-out-8-10-weeks-with-patellar-tendon-tear)
- [News9, 30 Oct](https://www.news9.com/oklahoma-city-thunder/thunder-injury-update-chet-holmgren-cason-wallace)
- [Yahoo Sports](https://sports.yahoo.com/articles/chet-holmgren-gives-latest-nba-180006243.html)
- [CBS, 6 Nov](https://www.cbssports.com/nba/news/warriors-kristaps-porzingis-stepping-away-ongoing-health-issues/)
- [BasketballNews](https://www.basketballnews.com/news/basketballnews-nba-active-news-golden-state-warriors-rumor-insider-provides-update-on-kristaps-porzingis-trade-situation-involving-six-feet-ten-inches-big-man-daniel-gafford/)
- [SI, 11 Sep](https://www.si.com/nba/suns/onsi/insider-reveals-when-phoenix-suns-center-mark-williams-should-return-from-injury)
- [KATU, Aug](https://katu.com/sports/trail-blazers/shaedon-sharpe-has-successful-right-meniscus-surgery-rehab-starts-reevaluation-in-6-months-portland-oregon-ucla-ripcity)
- [Yahoo, 29 Oct](https://sports.yahoo.com/articles/thunder-star-jalen-williams-undergoes-000104540.html)
- [Basketnews, 24 Nov](https://basketnews.com/news-260150-donte-divincenzo-return-timeline-revealed-in-massive-timberwolves-update.html)
- [Yahoo](https://sports.yahoo.com/nba/articles/bucks-brutal-myles-turner-injury-170900146.html)
