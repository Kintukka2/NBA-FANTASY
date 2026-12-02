# Trade watch: 02 Dec 2026

- Generated 2026-12-02 07:16 UTC by `council/trade_watch.py`. This is **data, not a verdict**: each trade is a question for the research step.
- **Trades read:** ESPN's NBA transactions feed, 02 Nov to 02 Dec (30 days). 1 traded player is in the league pool (rostered, free agent or waivers).
- **Team he left:** his role there, and who has taken his minutes since (games without him against games with him, from ESPN's box scores). **Team he joined:** long absences at his positions (ESPN expects them out more than 7 days), the depth there, and whose minutes he takes.
- **Rate** is the weighted, outlier-adjusted rate (`council/gamelog.py`). L7 / L15 / L30 are FP/g over the last 7, 15 and 30 days, games in brackets.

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

- _pending_

## Sources

- ESPN's NBA transactions feed (`site.api.espn.com/apis/site/v2/sports/basketball/nba/transactions`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-12-02 07:16 UTC.
