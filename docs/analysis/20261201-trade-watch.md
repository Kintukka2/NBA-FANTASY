# Trade watch: 01 Dec 2026

- Generated 2026-12-01 07:13 UTC by `council/trade_watch.py`. This is **data, not a verdict**: each trade is a question for the research step.
- **Trades read:** ESPN's NBA transactions feed, 01 Nov to 01 Dec (30 days). 1 traded player is in the league pool (rostered, free agent or waivers).
- **Team he left:** his role there, and who has taken his minutes since (games without him against games with him, from ESPN's box scores). **Team he joined:** long absences at his positions (ESPN expects them out more than 7 days), the depth there, and whose minutes he takes.
- **Rate** is the weighted, outlier-adjusted rate (`council/gamelog.py`). L7 / L15 / L30 are FP/g over the last 7, 15 and 30 days, games in brackets.

## What it means for us

- **No trade or release changes a role this week**, so there is no override row, and the matchup plan stands.
- **Jalen Smith (ours):** the Bulls reportedly want to "build up the value" of Smith, Hield and Powell before the 11 Feb deadline. That is talk, not a deal. He keeps starting.
  - Rate 35.8. L7 27.5 (2), a small sample around his illness; L15 42.4 (5); L30 39.1 (10) → 42.3 (9).
  - He plays Tue and Thu, both open days. No action.
- **Jusuf Nurkic (ours)** keeps Utah's center job after the Cam Thomas signing. He plays Tue @GS, Thu @POR and Sun vs MIL, all open days for us. His rate of 47.2 rests on 2 games (small sample).
- **Kevin Porter Jr. (free agent, rate 44.1 from last season alone):** no debut yet (day-to-day, not injury related; *ESPN est.* 2 Dec).
  - Only Sun 6 @CLE could count for us.
  - If he plays real minutes Wed @DAL, he is a Sunday alternative to Gobert in the plan's last step.
- **Buddy Hield:** the trade talk doesn't change this week. He starts while Powell is out (no timetable reported; *ESPN est.* 3 Dec), which is why he is the plan's Thursday add.

## Summary

| Date | Player | From → To | Role before | Role since | Rate | League |
|---|---|---|---|---|---:|---|
| 08 Nov | **Nique Clifford** | SAC → OKC | 8 GP, 6.2 min, 3.9 FP/g, started 0 | 11 GP, 16.1 min, 9.7 FP/g, started 0 | 9.4 | Free agent |

## Nique Clifford: SAC → OKC (08 Nov)

- ESPN: "Traded G Nique Clifford to the Oklahoma City Thunder."
- SG/SF · Free agent · rate **9.4** · season 7.3 (19) · L7 7.2 (4) · L15 11.5 (8) · L30 8.3 (15) · projected 20.8 · active
- With SAC: 8 GP, 6.2 min, 3.9 FP/g, started 0. With OKC: 11 GP, 16.1 min, 9.7 FP/g, started 0.

### The team he left: SAC

- **Role vacated:** 8 GP, 6.2 min, 3.9 FP/g, started 0. A small role: little opportunity opens.
- **Since the trade** (10 games without him, against 0 with him):

| Teammate | Pos | League | Min without / with | FP/g without / with | Starts without | Rate |
|---|---|---|---|---|---:|---:|
| De'Andre Hunter | SF/PF | Waivers | 36.9 / 27.6 | 27.4 / 23.9 | 9 of 9 | 27.8 |
| Darius Acuff Jr. | PG | Team Nic Kerr | 36.7 / 30.6 | 36.4 / 30.4 | 10 of 10 | 36.9 |
| Zach LaVine | SG/SF | Waivers | 33.3 / 32.8 | 34.8 / 32.0 | 6 of 6 | 31.4 |
| Keegan Murray | SF/PF | Free agent | 32.9 / 34.1 | 23.2 / 29.3 | 9 of 10 | 20.7 |
| Domantas Sabonis | PF/C | Team Nic Kerr | 29.6 / 34.8 | 38.8 / 46.7 | 10 of 10 | 41.8 |
| Precious Achiuwa | PF/C | Free agent | 18.0 / 24.3 | 20.1 / 24.1 | 2 of 7 | 24.0 |
| Malik Monk | PG/SG | Free agent | 16.4 / 26.2 | 16.4 / 27.7 | 1 of 9 | 20.5 |

### The team he joined: OKC

- **Long absences at his positions** (SF/SG):

| Player | Pos | Injury | ESPN est. | Min/g this season | FP/g |
|---|---|---|---|---:|---:|
| Jalen Williams | SF/PF | Left Leg Fracture | 02 Mar | 31.7 | 26.3 |
| Cason Wallace | PG/SG | Left Shoulder Surgery | 02 Mar | 16.3 | 18.7 |

- About **48 minutes a game** at his positions are out long-term (their season or last-season minutes).
- **Depth at his positions**, last 10 games:

| Player | Pos | League | Role | Rate |
|---|---|---|---|---:|
| Ajay Mitchell | PG/SG | Lauri Birds | 8 GP, 31.0 min, 30.2 FP/g, started 8 | 31.9 |
| Jared McCain | PG/SG | Free agent | 10 GP, 30.4 min, 21.1 FP/g, started 7 | 19.4 |
| Kenrich Williams | SF | Free agent | 10 GP, 25.1 min, 28.7 FP/g, started 3 | 26.6 |
| Alex Caruso | PG/SG | Free agent | 7 GP, 22.6 min, 29.3 FP/g, started 1 | 30.2 |
| Micah Peavy | SF | Free agent | 8 GP, 19.1 min, 12.5 FP/g, started 5 | 12.7 |
| Brooks Barnhizer | SF | Free agent | 5 GP, 7.6 min, 7.6 FP/g, started 0 | 7.0 |

- **Whose minutes he takes** (10 games with him, 0 before him): minutes before / with him.


### Research

- **Trades not in ESPN's feed: none since last night.** I found no trade, agreed deal, release or buyout of a rotation player reported since the evening of 30 Nov.
  - **ESPN's feed:** its newest entry is now Utah's 30 Nov move: "Signed G Cam Thomas to a rest-of-season contract. Waived C Tony Bradley." ([ESPN transactions feed, read 1 Dec 07:20 UTC](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/transactions)).
    - Last night the feed listed neither move.
    - Its "rest-of-season" wording differs from the reported two-year deal (below).
  - **Hoops Rumors:** none of its later 30 Nov posts includes a trade or a player release ([Hoops Rumors archive, read 1 Dec](https://www.hoopsrumors.com/2026/11)).
    - The posts checked: Bulls notes at 4:21 PM, Jazz at 4:55 PM, Wizards at 6:07 PM, injury notes at 8:37 PM and Central notes at 11:05 PM.
    - Its December archive does not exist yet (404).
    - Its transactions page lists only Utah's two moves on 30 Nov, and nothing on 1 Dec ([Hoops Rumors transactions, read 1 Dec](https://www.hoopsrumors.com/transactions)).
  - **Spotrac:** its transactions page now returns 402 (paywall), so it was not checked.
  - **Talk, not deals:**
    - **Bulls:** Tre Jones has drawn "multiple trade inquiries". The Bulls reportedly want to "build up the value" of Norman Powell, Buddy Hield and **Jalen Smith (ours)** before trading them for draft assets ahead of the 11 Feb deadline ([Hoops Rumors, citing the Chicago Tribune's Julia Poe, 30 Nov](https://www.hoopsrumors.com/2026/11/bulls-notes-jones-giddey-powell-buzelis-hield-smith.html)).
      - Nothing is agreed. Smith is averaging career highs in points (13.8), rebounds (7.8) and minutes (25.6), per The Athletic's Joel Lorenzi (same post).
    - **Anthony Davis (WSH):** Shams Charania expects Davis to meet with the Wizards around the 25-to-30-game mark (mid-to-late December). The talks will be about a trade or a "long-term" extension ([Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/wizards-rumors-davis-winger-young-future-iisalo.html)). No deal is reported.
    - **Zach LaVine (SAC, on waivers in our league):** *unchanged.* Rival teams think the Kings are "quite willing" to move him, but his $48.9MM salary makes a trade or a buyout difficult ([Hoops Rumors, citing Marc Stein, 30 Nov](https://www.hoopsrumors.com/2026/11/steins-latest-keefe-jenkins-lavine-cisse-bates-highsmith.html)).
      - He sat Monday's 113-105 loss to NO with right knee soreness ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910067)). No timetable reported; *ESPN est.* 02 Dec.
    - **Moussa Cisse (DAL):** *unchanged.* Stein expects a trade eventually, but Cisse cannot be moved this season without his consent (same Stein post).
- **Utah, Cam Thomas and Tony Bradley:** both moves are now in ESPN's feed (above).
  - **Thomas:** he is not on Utah's report for Tue 1 at GS, which lists only injured and two-way players ([NBA injury report, 1 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_15AM.pdf)). He is in line to debut there.
    - No role or minutes figure has been reported.
    - The Jazz can waive him until early January, when his contract becomes fully guaranteed for the season ([KSL Sports, 29 Nov, updated 30 Nov](https://sports.ksl.com/nba/utah-jazz/utah-jazz-cam-thomas/579303)).
    - *Unchanged:* "he'll likely start off in a minor bench role" ([Jazz On SI, 30 Nov](https://www.si.com/nba/jazz/onsi/utah-jazz-sign-cam-thomas-waive-veteran-center-in-roster-shakeup)).
    - In our league he is a free agent with no game this season, with a Rate of **16.8** from last season alone (`form.py`).
  - **Jusuf Nurkic (ours)** keeps the center job, and he is not on Utah's Tuesday report (official report above).
    - From `form.py`: season, L7, L15 and L30 are all 48.0 (2), a small sample; Rate 47.2 (small sample).
    - UTAH plays Tue 1 at GS, Thu 3 at POR and Sun 6 vs MIL, all open days for our lineup.
  - **Utah's injured forwards:**
    - **Jaren Jackson Jr.:** Tuesday's official report now lists him with a "Right MCL Tear" (official report above). ESPN says "Right Knee".
      - No new timetable has been reported. The re-evaluation is due about 8 Dec ([KSL Sports, 27 Oct](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523)). *ESPN est.* 14 Dec.
      - Our `return` row (2026-12-09) stands. The new wording is worth a check by the news watch.
    - **Lauri Markkanen:** *unchanged.* To be re-evaluated four weeks after 11 Nov ([NBA.com, 11 Nov](https://www.nba.com/news/lauri-markkanen-to-be-reevaluated-in-4-weeks)); *ESPN est.* 04 Jan.
    - **Svi Mykhailiuk:** out Tuesday with a left calf strain (official report above). No timetable reported; *ESPN est.* 03 Dec.
- **Giannis Antetokounmpo (MIA), Jaren Jackson Jr. (UTAH) and Anthony Davis (WSH) are old trades.** This is unchanged, and ESPN's labels are correct.
  - Giannis moved to Miami in the offseason, official on 6 July 2026 ([Milwaukee Journal Sentinel via Yahoo Sports, 6 Jul](https://sports.yahoo.com/articles/official-giannis-antetokounmpo-trade-heat-170807523.html)).
  - Jackson moved to Utah on 3 Feb 2026 ([AP via KSAT, 3 Feb](https://www.ksat.com/sports/2026/02/03/jaren-jackson-jr-traded-from-memphis-to-utah-in-8-player-deal-that-includes-3-draft-picks)).
  - Davis moved to Washington, announced on 5 Feb 2026 ([Wizards release, 5 Feb](https://www.nba.com/wizards/news/wizards-acquire-10-time-all-star-anthony-davis)).
  - All three are already in every rate.
  - **Giannis**, on our opponent's roster, is **questionable** for Tue 1 vs ATL with left posterior tibialis tightness (official report above). No timetable reported; *ESPN est.* 01 Dec.
- **Kevin Porter Jr. (ORL): still no debut, and nothing new since 29 Nov.**
  - **Status:** ESPN lists him **Day-To-Day** ("Not Injury Related"), *ESPN est.* 02 Dec (`injuries.py`, 1 Dec).
    - Orlando played neither Monday nor Tuesday, and it had not submitted its report for Wed 2 at DAL (official report above).
  - **Role:** Sean Sweeney has not committed to starting him or bringing him off the bench. The staff is "gradually increasing his workload" on a ramp-up plan with the medical team ([Yahoo Sports, 28 Nov](https://sports.yahoo.com/nba/articles/sean-sweeney-details-kevin-porter-170504350.html)). No minutes figure has been reported.
  - **Expected return:** his first possible game is Wed 2 at DAL ([NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/kevin-porter-jr-reconditioning-remains-out)); *ESPN est.* 02 Dec. ORL plays only Wed 2 at DAL and Sun 6 at CLE this week.
  - **In our league** he is a free agent (38% owned), with a Rate of **44.1** from last season alone (`form.py`).
    - Wednesday is a full day for our lineup, so only Sun 6 at CLE could count.
  - **Unchanged, since ORL has not played:**
    - **Anthony Black (waivers):** season 33.9 (15), L7 10.0 (2), a small sample, L15 27.3 (6), L30 33.4 (12), Rate 23.9.
    - **Jalen Suggs (free agent):** Rate 28.7.
    - **Paolo Banchero (Dr White Slong):** "right on schedule" ([Hoops Rumors, citing the Orlando Sentinel's Jason Beede, 29 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-banchero-porter-pistons-clark-edey.html)). No timetable reported; *ESPN est.* 06 Dec.
- **Nique Clifford (OKC):** in Monday's 109-101 win at BKN he had 2 pts, 6 reb, 1 stl and 1 blk off the bench in 17 min, 17 FP ([ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910063); `gamelog.py`).
  - His Rate went from 7.9 to **9.4**. From `form.py`: season 7.3 (19), L7 7.2 (4), L15 11.5 (8), L30 8.3 (15), projected 20.8.
  - The guards ahead of him scored more off the same bench: Jared McCain 20 pts and Alex Caruso 16 pts, both in 25 min (same box).
  - **SAC table:** De'Andre Hunter (waivers) had 7 pts (2-9) and 5 TO in 36 min as a starter on Monday, 8 FP (ESPN box, NO@SAC above; `gamelog.py`).
    - His Rate fell from 32.8 to **27.8**. From `form.py`: season 23.3 (18) → 25.1 (17), L7 19.2 (4) → 28.0 (3), L15 25.9 (7) → 31.3 (6), L30 23.8 (13) → 26.4 (12). His −7-FP game of 29 Nov is dropped.
- **Verdict:** no trade or release changes a role this week, and **I propose no override row.**
  - **Porter:** still day-to-day, with no debut and no minutes reported, so there is no `role` row. Watch Wed 2 at DAL. For us, only Sun 6 at CLE could count.
  - **Thomas:** a signing, available Tuesday, with no minutes reported. Nurkic's job is unaffected.
  - **Bulls and Wizards:** Smith (ours), Hield, Powell, Jones and Davis are trade talk only. Nothing is agreed, so no role changes yet.
  - **Clifford** stays off the watch (Rate 9.4).

## Sources

- ESPN's NBA transactions feed (`site.api.espn.com/apis/site/v2/sports/basketball/nba/transactions`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-12-01 07:13 UTC.
- **Research links:** [ESPN transactions feed, read 1 Dec 07:20 UTC](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/transactions) · [Hoops Rumors archive, read 1 Dec](https://www.hoopsrumors.com/2026/11) · [Hoops Rumors transactions, read 1 Dec](https://www.hoopsrumors.com/transactions) · [Hoops Rumors, citing the Chicago Tribune's Julia Poe, 30 Nov](https://www.hoopsrumors.com/2026/11/bulls-notes-jones-giddey-powell-buzelis-hield-smith.html) · [Hoops Rumors, 30 Nov](https://www.hoopsrumors.com/2026/11/wizards-rumors-davis-winger-young-future-iisalo.html) · [Hoops Rumors, citing Marc Stein, 30 Nov](https://www.hoopsrumors.com/2026/11/steins-latest-keefe-jenkins-lavine-cisse-bates-highsmith.html) · [ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910067) · [NBA injury report, 1 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-01_02_15AM.pdf) · [KSL Sports, 29 Nov, updated 30 Nov](https://sports.ksl.com/nba/utah-jazz/utah-jazz-cam-thomas/579303) · [Jazz On SI, 30 Nov](https://www.si.com/nba/jazz/onsi/utah-jazz-sign-cam-thomas-waive-veteran-center-in-roster-shakeup) · [KSL Sports, 27 Oct](https://sports.ksl.com/nba/utah-jazz/jazz-injury-update-markkanen-jackson-jr/578523) · [NBA.com, 11 Nov](https://www.nba.com/news/lauri-markkanen-to-be-reevaluated-in-4-weeks) · [Milwaukee Journal Sentinel via Yahoo Sports, 6 Jul](https://sports.yahoo.com/articles/official-giannis-antetokounmpo-trade-heat-170807523.html) · [AP via KSAT, 3 Feb](https://www.ksat.com/sports/2026/02/03/jaren-jackson-jr-traded-from-memphis-to-utah-in-8-player-deal-that-includes-3-draft-picks) · [Wizards release, 5 Feb](https://www.nba.com/wizards/news/wizards-acquire-10-time-all-star-anthony-davis) · [Yahoo Sports, 28 Nov](https://sports.yahoo.com/nba/articles/sean-sweeney-details-kevin-porter-170504350.html) · [NBC Sports, 29 Nov](https://www.nbcsports.com/fantasy/basketball/player-news/2026-11-29/kevin-porter-jr-reconditioning-remains-out) · [Hoops Rumors, citing the Orlando Sentinel's Jason Beede, 29 Nov](https://www.hoopsrumors.com/2026/11/injury-notes-banchero-porter-pistons-clark-edey.html) · [ESPN box, 30 Nov](https://www.espn.com/nba/boxscore/_/gameId/401910063)
