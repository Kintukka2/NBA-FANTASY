# Rate v2 validation, 7 Dec 2026

- Second full validation of the proposed rate (v2) before it replaces the current one (v1, `council/gamelog.py`). It follows the [rate audit](20261207-rate-audit.md).
- **v2 now uses your outlier rule.** It leaves out **external exits**, games an injury or an ejection cut short ([`council/exits.py`](../../council/exits.py)). Both of v1's rules are retired: the bad-game rule and the short-game rule.
- **Reproduce it:**
  - `python council/rate_audit.py` for the replay (tables in [20261207-rate-backtest.md](20261207-rate-backtest.md));
  - `python council/rate_audit.py --ours` for the roster table;
  - `python council/exits.py` for every external exit.
- **Data:** 336 final games to 6 Dec ET, read 7 Dec 05:00–05:30 UTC; 1,433 player-weeks and 3,870 player-games replayed using earlier games only.

## Summary

**What v2 does better**

- **It is more accurate.** It is closer than v1 by **0.41 FP/g per player-week** (t = 5.7) and 0.24 per game (t = 5.4).
- **It holds up everywhere we checked.** It wins:
  - every week of the season (5 of 5);
  - on weeks it was not tuned on;
  - in every rate band and at every sample size;
  - with or without ESPN's projection as the anchor.
- **Slumps and hot streaks stop swinging the rate.** A player's last 3 games carry about 22% of his rate, not 54%. Players with an L7 10+ under their season averaged their season level the next week; v1 had them 5.6 FP/g too low.
- **It is fair to early exits.** A game cut short by an injury or an ejection is left out entirely. A bad game the player simply played badly still counts, and so does one cut short by foul trouble or a blowout.
- **Absences don't move it.** It counts games, not days, so a player's rate holds while he sits out (Cade: 42.1 under v1, 50.0 under v2).

**What changes**

- **The formula:**
  - each game's weight halves every 8 games back;
  - last season counts as 3 games, or ESPN's projection when there is no last season.
- **The outlier rules:** v1's two rules (bad game, short game) are replaced by one: external exits.
- **Ranks:** 6 of our 14 players move 3+ places.
  - George climbs from 13th to 10th; Cade from 6th to 2nd.
  - Ware falls from 5th to 9th, Nurkic from 8th to 11th.
- **Our projected totals:**
  - our roster's average rate falls from 40.6 to 38.5;
  - we carry the most hot streaks of any team, so we fall the most (−2.1 per player, against a league average of −0.8);
  - our matchup projections will drop by about that much per game.
- **Unchanged:** news overrides (`role` ‡, `sit`, `return`), notes, the opponent factor (information only), and the L7/L15/L30 columns in every report.

## Your rule: external exits

Your idea holds up, so it replaces both of v1's rules. ESPN's box-score `ejected` flag is never set (0 of 11,331 player lines), so the rule reads ESPN's play-by-play.

| Exit | Test | This season |
|---|---|---:|
| **Ejection** | An "Ejection" play for him, and he played under 75% of his usual minutes | 3 of 12 player ejections (the other 9 came too late to cut his minutes much) |
| **Injury exit** | All of the following: | 74 |
| | under 60% of his usual minutes, with 15+ usual | |
| | left the floor for good before the 4th quarter | |
| | margin under 20 when he left (not a blowout) | |
| | fewer than 5 fouls (not foul trouble) | |
| | **missed his team's next game**; for his latest game, ESPN listing him as injured now | |

- **Usual minutes:** the median of his earlier games (3+), else last season's minutes.
- **Our roster:** one game is left out. **Jalen Duren, 23 Oct:** 10 minutes against his usual 28, left in Q2 at 6:45, missed the next game.
- **Games that now count:**
  - **Barnes, 25 Oct:** 12 FP in 28 minutes in a 28-point blowout.
  - **Nurkic, 3 Dec:** 6 FP in 22 minutes, played into the 4th.
  - **Jalen Smith, 4 Nov:** 7 minutes; he left in Q2 with the margin already 24, and played 30 minutes the next game.
- **Accuracy:** RMSE 8.91, against 8.92 for v1's short-game rule and 8.93 with no rule (t = 1.0, a tie). It is as accurate as the old rule, and it drops the right games for the right reason.
- **Not caught:** a player who leaves hurt but plays the next game counts as a normal game, because nothing confirms the injury. This keeps the rule conservative.

## Roster: v1 against v2

Rates from `python council/rate_audit.py --ours` and form from `python council/form.py --ours`, read 7 Dec 05:06–05:30 UTC (no games since). † and "small sample" mark a figure that rests on 2 games or fewer.

| Player | Status | Season (GP) | L7 | L15 | L30 | Proj. | **v1** | **v2** | Change | Rank v1 → v2 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Scottie Barnes | active | 52.4 (15) → 55.3 (14) | 71.0 (2), small sample | 67.8 (4) | 59.9 (7) | 43.7 | 64.2 | **53.4** | −10.8 | 1 → 1 |
| Cade Cunningham | out, right knee: no timetable reported ([Hoops Rumors, 5 Dec](https://www.hoopsrumors.com/2026/12/pistons-notes-cunningham-okorie-nba-cup-duren.html)); *ESPN est.* 10 Dec | 48.8 (15) | — | 31.0 (1), small sample | 48.7 (7) | 50.4 | 42.1 | **50.0** | +7.9 | 6 → 2 |
| Jamal Murray | active | 48.3 (20) → 50.5 (19) | 41.7 (3) | 50.2 (6) | 48.8 (13) | 43.9 | 46.9 | **47.8** | +0.9 | 2 → 3 |
| Kawhi Leonard | out, left knee: beat target Mon 14 @CHA ([TSN, 1 Dec](https://www.tsn.ca/nba/article/raptors-leonard-expected-to-be-cleared-for-live-contact-this-week/)); *ESPN est.* 13 Dec | 40.0 (2), small sample | — | — | — | 45.8 | 43.3 † | **45.9**, small sample | +2.6 | 4 → 4 |
| Jalen Duren | out, left ankle sprain: re-evaluation about 9 Dec, no timetable reported ([NBA.com, 2 Dec](https://www.nba.com/news/jalen-duren-suffers-ankle-sprain)); *ESPN est.* 10 Dec | 33.5 (2) → 44.0 (1), small sample | — | — | — | 42.2 | 44.1 † | **44.2**, small sample | +0.1 | 3 → 5 |
| Trey Murphy III | active | 33.8 (14) | 38.5 (2), small sample | 39.0 (4) | 38.7 (7) | 36.8 | 38.3 | **37.1** | −1.1 | 9 → 6 |
| Yaxel Lendeborg | active | 37.6 (21) | 41.0 (2), small sample | 35.6 (5) | 35.4 (12) | 33.7 | 37.5 | **36.1** | −1.4 | 10 → 7 |
| Jalen Smith | active | 37.0 (18) → 38.6 (17) | 40.5 (2), small sample | 39.4 (5) | 43.1 (10) | 22.4 | 39.5 | **35.2** | −4.2 | 7 → 8 |
| Kel'el Ware | active | 30.2 (24) | 53.0 (3) | 44.6 (8) | 32.6 (16) | 33.8 | 42.3 | **35.2** | −7.1 | 5 → 9 |
| **Paul George** | active | 37.6 (19) | 25.7 (3) | 31.8 (6) | 33.8 (12) | 38.5 | 31.2 | **35.1** | **+3.9** | **13 → 10** |
| Jusuf Nurkic | active | 32.6 (5) → 39.2 (4) | 31.8 (4) → 40.3 (3) | 32.6 (5) → 39.2 (4) | 32.6 (5) → 39.2 (4) | 27.6 | 39.4 | **33.7** | −5.8 | 8 → 11 |
| Matas Buzelis | active | 27.3 (21) | 39.5 (2), small sample | 33.7 (6) | 32.0 (13) | 32.5 | 34.4 | **30.7** | −3.7 | 12 → 12 |
| Coby White | questionable Mon 7 @TOR, low back soreness: no timetable reported ([NBA injury report, 6 Dec](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf)); *ESPN est.* 07 Dec | 27.2 (13) | 39.0 (2), small sample | 42.2 (5) | 30.9 (11) | 32.9 | 35.8 | **30.3** | −5.5 | 11 → 13 |
| Charles Bassey | active (news: 24 min through 13 Dec, role rate 33.6 ‡) | 24.1 (19) | 32.5 (2), small sample | 31.0 (5) | 27.0 (12) | 14.5 | 28.9 | **24.1** | −4.8 | 14 → 14 |
| **Average** | | | | | | | **40.6** | **38.5** | −2.1 | |

**Why the big movers move.** Where L7 is 5+ FP/g off the season average, the reason is given:

- **Barnes −10.8.** His L7 is +18.6 over his season, on 2 games (a small sample). His minutes are up (38.0 against 34.9). v1 put a third of his rate on those 2 games. His 25 Oct blowout game now counts too.
- **Cade +7.9.** He has played one game in the last 15 days, and v1 gave it 40% of his rate. v2 ignores the days he sits out.
- **Ware −7.1.** His L7 is +22.8 on 3 games, with his minutes up from 21.1 to 30.3. v2 counts the jump at its sample size. If the news watch confirms the new role, a `role` override sets his rate (‡), as it already does for Bassey.
- **Nurkic −5.8.** His 3 Dec 6-FP game (22 minutes, played into the 4th) was just a bad game, so it counts now.
- **Coby White −5.5.** His L7 is +11.8 on 2 games (a small sample), minutes 30.5 against 23.6.
- **Bassey −4.8.** His L7 is +8.4 on 2 games (a small sample). The plans use his news role rate (33.6 ‡), which v2 doesn't touch.
- **Jalen Smith −4.2.** His 4 Nov 7-minute blowout game now counts. His L30 runs 6 over his season.
- **George +3.9.** His L7 is −11.9 on 3 games. The cause is shooting (0-5 from three, under 40% FG in 4 of 5), with his minutes intact (31.0 against 30.4).
- **Plan A's streamers** move too: Poeltl 33.0 → 31.3, Powell 34.3 → 31.0, Queen 33.9 → 30.0, Grant 24.5 → 23.9, Wiggins 18.5 → 22.7.

## Validation Report

### Overall Assessment: Share with caveats

The method is sound and the calculations check out. v2 beats v1 on every check below. Two caveats must travel with it (see the end), and one issue (stat corrections) must be fixed as part of the switch.

### Methodology Review

- **Question:** which rate best predicts what a player scores next week, the unit our plans decide on, and in his next game.
- **Data:**
  - ESPN's final box scores, league-scored;
  - last season's FP/g, or ESPN's projection;
  - the play-by-play for exits.
- **Population:** every player-week from the third week on with 5+ earlier games and 10+ minutes per counted game. Players with no anchor at all (no last season, no projection) are left out so that every rate is scored on the same rows.
- **Look-ahead guard:** every rate uses only games before the day predicted. An injury exit counts only once its team's next game has been played. The one leak is ESPN's projection, which is read today; see the check below.
- **Metrics:**
  - RMSE, which rewards the right average, the thing plans add up;
  - MAE, the size of a typical miss;
  - paired gain against v1, with a t-statistic.

### Checks

| Check | n | v1 MAE / RMSE | v2 MAE / RMSE | v2 gain | t |
|---|---:|---:|---:|---:|---:|
| All player-weeks | 1,433 | 7.34 / 9.43 | 6.94 / 8.91 | +0.406 | +5.67 |
| All player-games | 3,870 | 10.71 / 13.85 | 10.46 / 13.51 | +0.242 | +5.38 |
| **Out of sample:** settings tuned on weeks of 2 and 9 Nov, tested on 16–30 Nov | 886 | 7.18 / 9.32 | 6.85 / 8.88 | +0.336 | +4.00 |
| Week of 2 Nov | 250 | 7.64 / 9.67 | 6.94 / 8.84 | +0.700 | +3.40 |
| Week of 9 Nov | 297 | 7.57 / 9.53 | 7.21 / 9.05 | +0.366 | +2.26 |
| Week of 16 Nov | 300 | 7.01 / 9.05 | 6.67 / 8.59 | +0.349 | +2.46 |
| Week of 23 Nov | 295 | 6.92 / 9.13 | 6.51 / 8.73 | +0.404 | +2.82 |
| Week of 30 Nov | 291 | 7.63 / 9.76 | 7.37 / 9.31 | +0.254 | +1.67 |
| Players with a real last season (no projection leak) | 1,365 | 7.31 / 9.41 | 6.93 / 8.92 | +0.382 | +5.18 |
| Players anchored on ESPN's projection | 68 | 7.97 / 9.66 | 7.09 / 8.57 | +0.881 | +3.02 |
| v1 rate under 25 | 778 | 7.11 / 9.34 | 6.83 / 8.89 | +0.287 | +3.12 |
| v1 rate 25–35 | 352 | 7.24 / 9.09 | 6.89 / 8.69 | +0.354 | +2.62 |
| v1 rate 35–45 | 204 | 7.89 / 9.84 | 7.22 / 9.14 | +0.674 | +3.51 |
| v1 rate 45+ | 99 | 8.40 / 10.36 | 7.43 / 9.33 | +0.973 | +2.41 |
| 5–8 earlier games | 426 | 7.68 / 9.77 | 7.15 / 9.01 | +0.529 | +3.46 |
| 9–12 earlier games | 408 | 7.48 / 9.72 | 7.17 / 9.31 | +0.313 | +2.29 |
| 13–16 earlier games | 344 | 6.84 / 8.78 | 6.50 / 8.49 | +0.342 | +2.73 |
| 17+ earlier games | 255 | 7.25 / 9.21 | 6.82 / 8.62 | +0.435 | +3.03 |
| Every game counted, injury exits included (no 10-minute filter) | 1,551 | 7.08 / 9.04 | 6.87 / 8.72 | +0.212 | +3.04 |
| External exits against v1's short-game rule (both on v2's decay) | 1,433 | 6.95 / 8.92 | 6.94 / 8.91 | +0.008 | +0.97 |

- **Out of sample:** tuned only on the first two weeks, the grid picks the same settings (half-life 8, prior 3). The gain on the later weeks is +0.34 against +0.41 overall, so choosing from 107 formulas inflated the result very little.
- **Gains grow with the rate:** +0.97 for players rated 45+ under v1. Those are the players our decisions hinge on.

### Issues Found

1. **[Medium] The box-score cache misses ESPN's late stat corrections.** Boxes are cached once a game is final, and ESPN sometimes corrects stats afterwards.
   - **Bassey:** a recent game was corrected by +4 FP after caching, so the replay's v1 reads 27.9 against production's 28.9. **Coby White** is off by 0.06.
   - v1 hides this by using ESPN's window totals. v2 is built from the per-game log, so it inherits the error.
   - **Fix in the switch:** re-read the last 3 days' boxes on every run, and check each player's season total against ESPN's.
2. **[Low] Five weeks of history.** One week alone (30 Nov) is not decisive (t = 1.67), though all five favour v2. The settings sit on a flat ridge (half-life 5–40, prior 3–6). Re-run the gate in mid-January.
3. **[Low] Unconfirmed injury exits stay in.** A player who leaves hurt and plays the next game is not caught, and for a latest game the rule leans on ESPN's injury status. This is conservative by design. A sourced manual entry could cover the rest if you want it.
4. **[Low] The prior never drops below 20%.** With a half-life of 8 games, this season counts as 12 games at most, so last season keeps at least a fifth of the rate. That is right for now, and the January re-run checks it.

### Calculation Spot-Checks

- **The replay's v1 against production's `gamelog.weighted_rate` for all 14 of our players:** an exact match for 12 of the 14. The two misses are Bassey (−0.97) and White (+0.06), both stat corrections; see issue 1. So the replay tested the real formula.
- **George's v2, recomputed by separate code:** 35.11, the same as `rate_audit.py`.
- **Week counts:** 250 + 297 + 300 + 295 + 291 = 1,433. ✓
- **Exits:** 77 found (3 ejections, 74 injury exits). Duren's 23 Oct game was traced by hand from the play-by-play: in Q2 at 6:45 he was substituted out for good, at an 11-point margin, and he hasn't played since.

### Visualization Review

There are no charts. The tables give each check's sample size beside its result.

### Suggested Improvements

1. **Switch to v2 together with the stat-correction fix** (issue 1). Re-run the matchup straight after, before Mon 7's add deadline (Tue 8 11:00 AM Melbourne).
2. **Show the rate's anchor share in reports**, for example "35.1 (24% last season)", so a rate leaning on last season is visible.
3. **Re-run the gate in mid-January** with twice the history, and re-tune the half-life and the prior.

### Required Caveats for Stakeholders

- Five weeks of data. Every week favours v2, but the size of the gain will move as the season grows.
- Matchup projections fall when v2 goes live: about 2 FP per player per game for us, 0.8 league-wide. That reflects v1 having overrated hot streaks; we don't get worse.
