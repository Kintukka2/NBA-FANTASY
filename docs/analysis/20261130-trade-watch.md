# Trade watch: 30 Nov 2026

- Generated 2026-11-30 05:27 UTC by `council/trade_watch.py`. This is **data, not a verdict**: each trade is a question for the research step.
- **Trades read:** ESPN's NBA transactions feed, 31 Oct to 30 Nov (30 days). 1 traded player is in the league pool (rostered, free agent or waivers).
- **Team he left:** his role there, and who has taken his minutes since (games without him against games with him, from ESPN's box scores). **Team he joined:** long absences at his positions (ESPN expects them out more than 7 days), the depth there, and whose minutes he takes.
- **Rate** is the weighted, outlier-adjusted rate (`council/gamelog.py`). L7 / L15 / L30 are FP/g over the last 7, 15 and 30 days, games in brackets.

## Summary

| Date | Player | From → To | Role before | Role since | Rate | League |
|---|---|---|---|---|---:|---|
| 08 Nov | **Nique Clifford** | SAC → OKC | 8 GP, 6.2 min, 3.9 FP/g, started 0 | 10 GP, 16.0 min, 9.0 FP/g, started 0 | 9.3 | Free agent |

## Nique Clifford: SAC → OKC (08 Nov)

- ESPN: "Traded G Nique Clifford to the Oklahoma City Thunder."
- SG/SF · Free agent · rate **9.3** · season 6.7 (18) · L7 8.2 (4) · L15 10.7 (7) · L30 7.6 (14) · projected 20.8 · active
- With SAC: 8 GP, 6.2 min, 3.9 FP/g, started 0. With OKC: 10 GP, 16.0 min, 9.0 FP/g, started 0.

### The team he left: SAC

- **Role vacated:** 8 GP, 6.2 min, 3.9 FP/g, started 0. A small role: little opportunity opens.
- **Since the trade** (10 games without him, against 0 with him):

| Teammate | Pos | League | Min without / with | FP/g without / with | Starts without | Rate |
|---|---|---|---|---|---:|---:|
| De'Andre Hunter | SF/PF | Lauri Birds | 36.3 / 27.6 | 28.4 / 23.9 | 9 of 9 | 32.8 |
| Darius Acuff Jr. | PG | Team Nic Kerr | 36.6 / 30.6 | 36.5 / 30.4 | 10 of 10 | 33.4 |
| Zach LaVine | SG/SF | Waivers | 32.1 / 32.8 | 33.0 / 32.0 | 7 of 7 | 31.4 |
| Keegan Murray | SF/PF | Free agent | 31.8 / 34.1 | 23.3 / 29.3 | 8 of 10 | 20.1 |
| Domantas Sabonis | PF/C | Team Nic Kerr | 31.1 / 34.8 | 41.2 / 46.7 | 9 of 9 | 47.1 |
| Precious Achiuwa | PF/C | Free agent | 18.1 / 24.3 | 19.0 / 24.1 | 2 of 7 | 22.9 |
| Malik Monk | PG/SG | Free agent | 16.9 / 26.2 | 16.1 / 27.7 | 1 of 10 | 20.5 |
| Jonathan Mogbo | PF | Free agent | 2.0 / 12.6 | 0.0 / 11.3 | 0 of 1 | 11.6 |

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
| Jared McCain | PG/SG | Free agent | 10 GP, 31.0 min, 21.0 FP/g, started 8 | 17.9 |
| Ajay Mitchell | PG/SG | Lauri Birds | 8 GP, 30.1 min, 28.5 FP/g, started 8 | 30.2 |
| Kenrich Williams | SF | Free agent | 10 GP, 24.9 min, 27.6 FP/g, started 4 | 27.8 |
| Alex Caruso | PG/SG | Free agent | 7 GP, 21.7 min, 24.3 FP/g, started 1 | 28.7 |
| Micah Peavy | SF | Free agent | 8 GP, 19.9 min, 12.0 FP/g, started 4 | 15.1 |
| Brooks Barnhizer | SF | Free agent | 5 GP, 7.4 min, 8.8 FP/g, started 0 | 9.2 |

- **Whose minutes he takes** (10 games with him, 0 before him): minutes before / with him.


### Research

- _pending_

## Sources

- ESPN's NBA transactions feed (`site.api.espn.com/apis/site/v2/sports/basketball/nba/transactions`), ESPN's NBA injury feed, ESPN box scores (cached in `council/.cache/box`), and league 423671879 (`kona_player_info`, `mTeam`, `proTeamSchedules_wl`), read 2026-11-30 05:27 UTC.
