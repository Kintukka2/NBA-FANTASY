# Data Quality Scorecard: the weighted rate (`council/gamelog.py`)

**Assessed by:** Claude Code (data-quality-audit)
**Date:** 2026-12-07
**Table / dataset:** the rate inputs for all 1,104 pool players (ESPN splits re-scored with league scoring, box-score game logs, last season, ESPN projection) and the rate formula built on them
**Pipeline / source:** ESPN fantasy API plus cached box scores (`council/.cache/box`), read on every skill run
**Assessment scope:** the full pool (1,104 players, 479 with a game this season), plus a replay of the season to date: 336 final games, 1,433 player-weeks, 3,870 player-games

Full report: [20261207-rate-audit.md](20261207-rate-audit.md) · [HTML](20261207-rate-audit.html) · replay tables: [20261207-rate-backtest.md](20261207-rate-backtest.md)

---

## Quality Dimension Scores

| Dimension | Weight | Score (0–10) | Weighted | Key Issues |
|---|---|---|---|---|
| Completeness | 20% | 8.0 | 1.60 | 48 of 479 players who have played (10%) have no last season and no projection, so their rate has no anchor. 32% have no ESPN projection. |
| Accuracy | 20% | 4.0 | 0.80 | The formula ranks 97th of 107 in the replay. 54% of George's rate rests on 3 games. Slumps are underrated by 5.6 FP/g and hot streaks overrated by 3.2. |
| Consistency | 20% | 6.0 | 1.20 | The rate was never tested, while the opponent factor has an audit gate. 106 ESPN windows disagreed with the box scores (reconciled). |
| Timeliness | 15% | 8.5 | 1.28 | Data current to the last final game. But the rate drifts while a player sits out, because windows count days (Cade: 42.1 against a season of 48.8). |
| Uniqueness | 15% | 10.0 | 1.50 | 0 duplicate player ids or names. |
| Validity | 10% | 7.0 | 0.70 | All values in range. The projection stand-in leaves out OREB, DREB, DD and TD. The small-sample flag checks the season part only, not 1-game windows. |
| **Overall** | **100%** | | **7.1 / 10** | |

**Overall verdict: CONDITIONAL.**
- The overall score clears 7.0, and the inputs are approved.
- A CRITICAL finding on the formula (F1) blocks it until the formula is replaced.

---

## Critical Findings (must fix before production use)

| # | Dimension | Finding | Rows affected | Impact |
|---|---|---|---|---|
| F1 | Accuracy | Nested windows with rising weights count a recent game up to 4 times, so about half of every rate rests on the last 3 games. | Every player with a game this season (479) | The rate is 0.40 FP/g per player-week less accurate than v2 (t = 5.7). Close drop decisions go right 56.0% of the time, against 58.8% under v2. |

## High Severity (fix within 5 business days)

| # | Dimension | Finding | Rows affected | Impact |
|---|---|---|---|---|
| F2 | Accuracy | Bias by form: slumps underrated, hot streaks overrated. | 502 of 1,433 player-weeks had L7 5+ off the season | −5.6 FP/g (L7 10+ under), +3.2 (L7 10+ over). |
| F3 | Accuracy | A window's weight ignores its game count, so a 1-game window gets the full ×4 or ×5. | 144 players with an L7 of 1–2 games; 69 with an L15 of 1–2 | Cade: one 31-FP game is 40% of his rate. |
| F4 | Accuracy / Timeliness | Day-based windows make an absent player's rate drift. | Every injured player | Cade's rate is 42.1; under v2 it is 50.0. |

## Medium / Low (document and monitor)

| # | Dimension | Finding | Notes |
|---|---|---|---|
| F5 | Accuracy | The bad-game rule is one-sided and lifts the rates it touches. | Retire it and keep the short-game rule (best variant in the replay). 39 players currently have a dropped game. |
| F6 | Consistency | The rate had no audit. | Fixed: `council/rate_audit.py` is now the gate. |
| F7 | Completeness | 48 players have no anchor at all. | v2 flags them as a small sample while they rest on 2 games or fewer. |
| F8 | Validity | The ESPN projection stand-in reads low and may carry in-season revisions. | Reference only in the replay. |
| F9 | Timeliness | ESPN's windows go stale for absent players. | 106 windows replaced by box scores; this no longer matters under v2. |
| F10 | Accuracy | Rates run 0.6–0.9 FP/g under next week's average. | A selection effect of scoring 10+ minute games. No fix needed. |

---

## Checks Performed

Checks run with pandas on a 1,104-row export of the rate inputs, applying the same tests as the skill's scripts. Referential integrity was checked through `gamelog.attach`.

| Check | Script | Result | Details |
|---|---|---|---|
| Null audit | pandas (null_counter logic) | WARN | Among the 479 players who have played: last season null 13.6%, projection null 31.9%, both null 10.0%. L7 null 22.1% and L30 null 4.8%, both expected (players out). |
| Duplicate detection | pandas (duplicate_finder logic) | PASS | 0 duplicate ids, 0 duplicate names. |
| Referential integrity | `gamelog.attach` | PASS | 0 box-score logs whose game count differs from ESPN's season split. All 14 of our roster rows found in the pool. |
| Value range validation | pandas (value_range_validator logic) | PASS | 0 violations. FP/g −4.0 to 78.7; minutes 1.0 to 36.9; rate −4.0 to 77.2. |
| Freshness | `opponents.load_games` | PASS | Last final game 6 Dec ET, read 7 Dec 05:07 UTC. SLA: before each US day's first tip-off. |
| Formula accuracy | `council/rate_audit.py` | FAIL | Current rate: RMSE 9.43, 97th of 107. v2: RMSE 8.92, t = 5.7. |

---

## Sign-off

**Approved for use in:**
- the inputs: all reports;
- the formula: pending replacement with v2, at the user's call.

**Approver:** the user
**Review date:** re-run `python council/rate_audit.py` in mid-January 2027 to re-tune v2's half-life and prior.

**Action items:**

| Action | Owner | Due date | Status |
|---|---|---|---|
| Replace `gamelog.weighted_rate` with v2: decay with a half-life of 8 games, 3 games of last season, games cut short left out (`council/exits.py`), the league exit trim ([validation](20261207-rate-v2-validation.md)) | Claude Code | on approval | Done 7 Dec (v1 kept as `wrate_v1`) |
| Re-read the last 3 days of box scores on every run, so ESPN's stat corrections reach v2 | Claude Code | with the swap | Done 7 Dec (plus a once-a-day re-read for players 1+ FP off ESPN's season total) |
| Update the rate text in CLAUDE.md, README.md, form.py and matchup.py headers | Claude Code | with the swap | Done 7 Dec (also the skill files and every report script) |
| Re-run the matchup on v2 before Mon 7's add deadline (Tue 8 11:00 AM Melbourne) | Claude Code | on approval | Done 7 Dec ([matchup 8](20261207-matchup8.md)) |
| Re-run the replay gate and re-tune | Claude Code | mid-January 2027 | Open |
