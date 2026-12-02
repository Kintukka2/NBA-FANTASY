# Trade watch: 02 Dec 2026

- Generated 2026-12-02 07:16 UTC by `council/trade_watch.py`. This is **data, not a verdict**: each trade is a question for the research step.
- **Trades read:** ESPN's NBA transactions feed, 02 Nov to 02 Dec (30 days). 1 traded player is in the league pool (rostered, free agent or waivers).
- **Team he left:** his role there, and who has taken his minutes since (games without him against games with him, from ESPN's box scores). **Team he joined:** long absences at his positions (ESPN expects them out more than 7 days), the depth there, and whose minutes he takes.
- **Rate** is the weighted, outlier-adjusted rate (`council/gamelog.py`). L7 / L15 / L30 are FP/g over the last 7, 15 and 30 days, games in brackets.

## What it means for us

- **No trade or release changes a role this week.** There is no override row, and the matchup plan stands (White → Buzelis Thu, Joe Sat, Mara Sun).
- **Rui Hachimura (ours):** an analyst names him as a possible Wizards target, but no talks are reported. He keeps starting for the Clippers.
  - Rate 32.7. Season 27.6 (18), L7 36.0 (4), L15 35.5 (8), L30 31.0 (14).
  - His L7 is 8.4 over his season, from minutes: 35.0 over his L7 against 30.4.
  - He plays Wed vs MIN and Sun @MIN.
- **Jusuf Nurkic (ours)** keeps Utah's center job after Cam Thomas's debut (16 min off the bench, 10 FP; small sample).
  - Rate 41.3. Season, L7, L15 and L30 are all 41.7 (3), because his three Utah games fall in every window.
  - He plays Thu @POR and Sun vs MIL, both open days for us.
- **Kevin Porter Jr. (free agent, rate 44.1 from last season alone)** is expected to debut Wed @DAL on a ramp-up, with no minutes figure reported.
  - Only Sun 6 @CLE could count for us.
  - If he plays real minutes Wednesday, he joins Mara, Dieng and Gobert as a Sunday option.
- **Aday Mara's return** (cleared for Wed vs BKN) takes minutes from Nique Clifford. Clifford stays off the watch (rate 10.2).

## Summary

| Date | Player | From → To | Role before | Role since | Rate | League |
|---|---|---|---|---|---:|---|
| 08 Nov | **Nique Clifford** | SAC → OKC | 8 GP, 6.2 min, 3.9 FP/g, started 0 | 11 GP, 16.1 min, 9.7 FP/g, started 0 | 10.2 | Free agent |

## Nique Clifford: SAC → OKC (08 Nov)

- ESPN: "Traded G Nique Clifford to the Oklahoma City Thunder."
- SG/SF · Free agent · rate **10.2** · season 7.3 (19) · L7 10.3 (3) · L15 10.7 (7) · L30 8.5 (14) · projected 20.8 · active
- With SAC: 8 GP, 6.2 min, 3.9 FP/g, started 0. With OKC: 11 GP, 16.1 min, 9.7 FP/g, started 0.

### The team he left: SAC

- **Role vacated:** 8 GP, 6.2 min, 3.9 FP/g, started 0. A small role: little opportunity opens.
- **Since the trade** (10 games without him, against 0 with him):

| Teammate | Pos | League | Min without / with | FP/g without / with | Starts without | Rate |
|---|---|---|---|---|---:|---:|
| De'Andre Hunter | SF/PF | Free agent | 36.9 / 27.6 | 27.4 / 23.9 | 9 of 9 | 25.5 |
| Darius Acuff Jr. | PG | Team Nic Kerr | 36.7 / 30.6 | 36.4 / 30.4 | 10 of 10 | 39.8 |
| Zach LaVine | SG/SF | Free agent | 33.3 / 32.8 | 34.8 / 32.0 | 6 of 6 | 31.7 |
| Keegan Murray | SF/PF | Free agent | 32.9 / 34.1 | 23.2 / 29.3 | 9 of 10 | 20.7 |
| Domantas Sabonis | PF/C | Team Nic Kerr | 29.6 / 34.8 | 38.8 / 46.7 | 10 of 10 | 40.9 |
| Precious Achiuwa | PF/C | Free agent | 18.0 / 24.3 | 20.1 / 24.1 | 2 of 7 | 25.1 |
| Malik Monk | PG/SG | Free agent | 16.4 / 26.2 | 16.4 / 27.7 | 1 of 9 | 18.2 |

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
| Ajay Mitchell | PG/SG | Lauri Birds | 8 GP, 31.0 min, 30.2 FP/g, started 8 | 33.8 |
| Jared McCain | PG/SG | Free agent | 10 GP, 30.4 min, 21.1 FP/g, started 7 | 18.9 |
| Kenrich Williams | SF | Free agent | 10 GP, 25.1 min, 28.7 FP/g, started 3 | 24.3 |
| Alex Caruso | PG/SG | Free agent | 7 GP, 22.6 min, 29.3 FP/g, started 1 | 29.9 |
| Micah Peavy | SF | Free agent | 8 GP, 19.1 min, 12.5 FP/g, started 5 | 12.6 |
| Brooks Barnhizer | SF | Free agent | 5 GP, 7.6 min, 7.6 FP/g, started 0 | 5.5 |

- **Whose minutes he takes** (10 games with him, 0 before him): minutes before / with him.


### Research

- **Trades not in ESPN's feed: none since 1 Dec 07:20 UTC.** I found no trade, agreed deal, release or buyout of a rotation player reported since the last run.
  - **ESPN's feed:** its newest entry is still Utah's 30 Nov move: "Signed G Cam Thomas to a rest-of-season contract. Waived C Tony Bradley." ([ESPN transactions feed, read 2 Dec 07:25 UTC](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/transactions)).
  - **Hoops Rumors:** none of its 1 Dec posts reports a trade, a buyout or the release of a rotation player ([Hoops Rumors front page, read 2 Dec](https://www.hoopsrumors.com/)).
    - The posts checked: injury notes from Southwest, Cavs and Knicks; Wizards notes at 5:43 PM; Pistons at 8:05 PM; Magic at 9:52 PM; Haliburton at 10:50 PM.
    - Its transactions page lists nothing on 1 or 2 Dec ([Hoops Rumors transactions, read 2 Dec](https://www.hoopsrumors.com/transactions)).
  - **Not new:** Orlando waived Jonathan Isaac and re-signed him on a minimum deal "this summer". He has not played this season, so no rotation minutes open ([Hoops Rumors, citing the Orlando Sentinel's Jason Beede, 1 Dec](https://www.hoopsrumors.com/2026/12/magic-notes-isaac-porter-jr-rebounding.html)).
    - **Expected return:** "no clear timetable" (same post); *ESPN est.* 06 Dec.
  - **Talk, not deals:**
    - **Wizards:** The Third Apron's Yossi Gozlan names **Rui Hachimura (ours)**, Norman Powell, Ty Jerome and Duncan Robinson as Washington's possible perimeter targets, with A.J. Green, Luke Kennard and Buddy Hield as cheaper options. "None are reported" as talks ([Hoops Rumors, 1 Dec 5:43 PM](https://www.hoopsrumors.com/2026/12/wizards-notes-caporn-long-term-plan-young-trade-targets.html)).
    - **Hachimura:** he started Tuesday's win at PHX with 17 pts in 32 min, 34 FP ([ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910073); `gamelog.py`).
      - From `form.py`: season 27.6 (18), L7 36.0 (4), L15 35.5 (8), L30 31.0 (14), Rate 32.7.
      - His L7 is 8.4 over his season, from minutes (35.0 over L7, 30.4 for the season).
    - **Powell (CHI, free agent):** see the CHI note in the injury watch. Mild right hamstring strain, not yet practising as of 30 Nov ([Roundtable Sports via Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/tiago-splitter-provides-injury-updates-193003863.html)). No timetable reported; *ESPN est.* 03 Dec.
- **Utah, Cam Thomas:** he debuted off the bench in Tuesday's 114-110 win at GS with 5 pts (2-7) in 16 min, 10 FP ([ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910075); `gamelog.py`).
  - From `form.py`: season, L7, L15 and L30 are all 10.0 (1), a small sample; Rate 10.5 (small sample).
  - **Jusuf Nurkic (ours)** started at center: 9 pts, 7 reb and 9 ast in 20 min, 29 FP (same box).
    - From `form.py`: season, L7, L15 and L30 are all 41.7 (3), Rate 41.3. They are equal because his three Utah games all fall in every window.
    - Thomas's signing has not touched his role. UTAH plays Thu 3 at POR and Sun 6 vs MIL.
- **Kevin Porter Jr. (ORL, free agent): expected to debut Wednesday.**
  - He is not on Orlando's report for Wed 2 at DAL ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)), and ESPN no longer lists him injured (`injuries.py`).
  - He has been "ramping up slowly" and needs a few games to reach full conditioning (Hoops Rumors Magic notes, above).
  - **Role:** no role or minutes figure has been reported.
  - **In our league:** Rate **44.1**, from last season alone; no game this season (`form.py`).
    - ORL plays Wed 2 at DAL (a full day for us) and Sun 6 at CLE.
- **Nique Clifford (OKC):** OKC did not play on Tuesday, and I found no new report on his role.
  - The latest piece on it has him averaging 17.8 min in his first four OKC games and "settling into a spot" in the rotation ([Inside the Thunder (SI), 16 Nov](https://www.si.com/nba/thunder/onsi/is-nique-clifford-settling-into-okc-thunder-rotation-after-trade-01m7jz67gft2)).
  - **From `form.py`:** season 7.3 (19), L7 10.3 (3), L15 10.7 (7), L30 8.5 (14), Rate **10.2** (9.4 yesterday). The move comes from the windows rolling, not from a new game.
  - **More competition from Wednesday:** Aday Mara (shin) and Nikola Topic return vs BKN ([NBC Sports, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/aday-mara-shin-removed-from-injury-report); [Inside the Thunder (SI), read 2 Dec](https://www.si.com/nba/thunder/onsi/injury-report-okc-thunder-get-aday-mara-back-versus-nets)).
  - **The long absences at his positions are unchanged:**
    - **Jalen Williams** (the report lists left ankle surgery): no timetable reported; *ESPN est.* 02 Mar.
    - **Cason Wallace** (left shoulder surgery): no timetable reported; *ESPN est.* 02 Mar.
    - Both are out Wednesday ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)).
  - **Chet Holmgren** (small right patellar tendon tear) was expected back in eight to 10 weeks from 30 Oct ([AP via NBA.com, 31 Oct](https://www.nba.com/news/chet-holmgren-out-8-10-weeks-with-patellar-tendon-tear)); *ESPN est.* 02 Jan.
  - **Verdict:** opportunity unchanged to down for Clifford. Mara and Topic take frontcourt and guard minutes back, and Clifford stays off the watch.
- **SAC table:** Zach LaVine (waivers last run, free agent now) is out Wed 2 vs PHX with right patellofemoral pain syndrome ([NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf)). SAC did not play on Tuesday.
  - **Expected return:** no timetable reported; *ESPN est.* 06 Dec.
- **Verdict:** no trade or release has changed a role since the last run, and **I propose no override row.**
  - **Porter:** debuts Wednesday on a ramp-up, with no minutes reported, so there is no `role` row. Watch Wed 2 at DAL. For us, only Sun 6 at CLE could count.
  - **Thomas:** a bench role of 16 min in one game (small sample), with no stated role. Nurkic keeps the center job.
  - **Hachimura (ours), Powell, Hield:** named as possible Wizards targets in an analyst's piece, with no talks reported. No roles change.
  - **Clifford:** stays off the watch (Rate 10.2).

## Sources

- ESPN's NBA transactions feed (`site.api.espn.com/apis/site/v2/sports/basketball/nba/transactions`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-12-02 07:16 UTC.
- **Research links:** [ESPN transactions feed, read 2 Dec 07:25 UTC](https://site.api.espn.com/apis/site/v2/sports/basketball/nba/transactions) · [Hoops Rumors front page, read 2 Dec](https://www.hoopsrumors.com/) · [Hoops Rumors transactions, read 2 Dec](https://www.hoopsrumors.com/transactions) · [Hoops Rumors, citing the Orlando Sentinel's Jason Beede, 1 Dec](https://www.hoopsrumors.com/2026/12/magic-notes-isaac-porter-jr-rebounding.html) · [Hoops Rumors, 1 Dec 5:43 PM](https://www.hoopsrumors.com/2026/12/wizards-notes-caporn-long-term-plan-young-trade-targets.html) · [ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910073) · [Roundtable Sports via Yahoo Sports, 30 Nov](https://sports.yahoo.com/nba/articles/tiago-splitter-provides-injury-updates-193003863.html) · [ESPN box, 1 Dec](https://www.espn.com/nba/boxscore/_/gameId/401910075) · [NBA injury report, 2 Dec 2:15 AM ET](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-02_02_15AM.pdf) · [Inside the Thunder (SI), 16 Nov](https://www.si.com/nba/thunder/onsi/is-nique-clifford-settling-into-okc-thunder-rotation-after-trade-01m7jz67gft2) · [NBC Sports, 1 Dec](https://www.nbcsports.com/fantasy/basketball/player-news/2026-12-01/aday-mara-shin-removed-from-injury-report) · [Inside the Thunder (SI), read 2 Dec](https://www.si.com/nba/thunder/onsi/injury-report-okc-thunder-get-aday-mara-back-versus-nets) · [AP via NBA.com, 31 Oct](https://www.nba.com/news/chet-holmgren-out-8-10-weeks-with-patellar-tendon-tear)
