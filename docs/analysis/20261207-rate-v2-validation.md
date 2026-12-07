# Rate v2 validation, 7 Dec 2026

- Second full validation of the proposed rate (v2) before it replaces the current one (v1, `council/gamelog.py`). It follows the [rate audit](20261207-rate-audit.md).
- **v2 now uses your outlier rule.** It leaves out **games cut short**: by an injury, an ejection or foul trouble ([`council/exits.py`](../../council/exits.py)). Both of v1's rules are retired: the bad-game rule and the short-game rule.
- **Revised the same morning** after your review of the rule:
  - foul trouble now counts;
  - nothing has to confirm an exit;
  - blowouts still count as normal games;
  - a league-wide trim keeps the totals honest.

  Every figure below is for the revised v2.
- **Reproduce it:**
  - `python council/rate_audit.py` for the replay (tables in [20261207-rate-backtest.md](20261207-rate-backtest.md));
  - `python council/rate_audit.py --ours` for the roster table;
  - `python council/exits.py` for every game cut short.
- **Data:** 336 final games to 6 Dec ET, read 7 Dec 05:00–06:00 UTC (no games since). The replay uses earlier games only:
  - 1,433 player-weeks of 10+ minute games;
  - 1,551 player-weeks counting every game;
  - 3,870 player-games.

## Summary

**What v2 does better**

- **It is more accurate.** It is closer than v1:
  - by **0.38 FP/g per player-week** (t = 4.9);
  - by 0.25 per game (t = 5.2);
  - by 0.19 per player-week counting every game, the matchup's own total (t = 2.6).
- **It holds up everywhere we checked.** It wins:
  - every week of the season (5 of 5);
  - on weeks it was not tuned on;
  - in every rate band and at every sample size;
  - with or without ESPN's projection as the anchor.
- **Slumps and hot streaks stop swinging the rate.** A player's last 3 games carry about 22% of his rate, not 54%. Players with an L7 10+ under their season averaged their season level the next week; v1 had them 5.6 FP/g too low.
- **It is fair to early exits.** A game cut short by an injury, an ejection or foul trouble is left out of the player's own rate. Instead, every player pays the league's average cost of such games, about 2%. A bad game the player simply played badly still counts, and so does a blowout.
- **Absences don't move it.** It counts games, not days, so a player's rate holds while he sits out (Cade: 42.1 under v1, 49.0 under v2).

**What changes**

- **The formula:**
  - each game's weight halves every 8 games back;
  - last season counts as 3 games, or ESPN's projection when there is no last season;
  - every rate is multiplied by the league exit trim (0.980 today).
- **The outlier rules:** v1's two rules (bad game, short game) are replaced by one: games cut short.
- **Ranks:** 6 of our 14 players move 3+ places.
  - George climbs from 13th to 10th; Cade from 6th to 2nd.
  - Ware falls from 5th to 8th, Nurkic from 8th to 11th.
- **Our projected totals:**
  - our roster's average rate falls from 40.6 to 37.8;
  - we carry the most hot streaks of any team, so we fall the most (−2.8 per player, against a league average of −1.5). The trim accounts for about 0.7 of that, for every team alike;
  - our matchup projections will drop by about that much per game.
- **Unchanged:** news overrides (`role` ‡, `sit`, `return`), notes, the opponent factor (information only), and the L7/L15/L30 columns in every report.

## Your rule: games cut short

Your idea holds up, so it replaces both of v1's rules. A game is left out of a player's rate when he played **under 60% of his usual minutes** (usual being 15+) and one of these cut it short:

| Cause | Test | This season |
|---|---|---:|
| **Ejection** | An "Ejection" play for him in ESPN's play-by-play (under 75% of his usual minutes is enough here) | 3 |
| **Foul trouble** | 5 or more fouls, fouling out included | 9 (2 fouled out) |
| **Left the game** | He left the floor for good before the 4th quarter, with the margin under 20 at that moment | 179 |
| **Total** | | **191** |

- **Usual minutes:** the median of his earlier games (3+), else last season's minutes.
- **Source:** ESPN's box-score `ejected` flag is never set (0 of 11,331 player lines), so the rule reads the play-by-play.
- **Nothing has to confirm it.** He may play the very next game; an injury, an ejection or a foul-out still cut this one short.
- **Blowouts count as normal games.** A blowout costs the whole rotation minutes, and the same teams get blown out again, so it is part of what a player can be expected to score.

**Your review, point by point:**

1. **"Left for good before the 4th" alone is not enough.** On its own it leaves out 637 games. Most are starters who sat out a lopsided 4th after near-full minutes. It lifts every rate by about 1 FP/g (bias +1.01 untrimmed).
   - The minutes test is what proves the game was actually cut short.
   - The minutes test alone (517 games) catches benchings and coach's decisions, and is the least accurate version (8.90).
   - Each test removes the other's false alarms.
2. **Blowouts stay in.** Counting blowout exits too adds 26 games and is no more accurate (8.74 against 8.73). On our roster it would drop only Jalen Smith's 4 Nov game: 7 minutes, out in Q2 at a 24-point margin, then 30 minutes the next game.
3. **Foul trouble is in.** Zach Edey has two games out:
   - **27 Nov:** he fouled out with 12 minutes against his usual 21, leaving in Q4 at 4:14;
   - **25 Nov:** he left in Q2 at 7:37 with 0 fouls, after 9 minutes.

   His 2 Nov foul-out (19 minutes, in overtime) cost him little, so it counts.
4. **No confirmation.** The first version asked for a missed game and left out 77 games. This one leaves out 191. Kel'el Ware's 8 Nov game is now out: 9 minutes against his usual 17, left in Q2 at 8:09, then played the next game.

**The league exit trim.** Every player risks an injury, an ejection or a foul-out in any game. Leaving those games out therefore lifts every rate a little: untrimmed, v2 over-projects by +0.56 FP/g. So v2 multiplies every rate by one league-wide figure, computed from earlier games:

- the figure is all games' mean FP over the mean of the games the rule keeps;
- it is 0.980 today, and ran 0.976–0.980 through the season;
- no player is charged for his own exit, and everyone pays the same 2%;
- the bias falls to +0.02 and ranks don't move.

**Every version of the rule, against what players scored the next week (every game counted, 1,551 player-weeks, all trimmed):**

| Rule | Games left out | Ours left out | RMSE | Bias |
|---|---:|---|---:|---:|
| **Cut short (v2)** | 191 | Duren 23 Oct, Ware 8 Nov | **8.73** | +0.02 |
| Fouled out only (5 fouls don't count) | 184 | same | 8.74 | +0.03 |
| Cut short + blowouts | 217 | + Jalen Smith 4 Nov | 8.74 | +0.01 |
| Confirmed by a missed game (first version) | 77 | Duren 23 Oct | 8.71 | +0.22 |
| Left before the 4th, any cause | 637 | 14 games, incl. George 6 and 15 Nov | 8.74 | −0.12 |
| Under 60% of usual minutes, any cause | 517 | + Buzelis 23 Oct | 8.90 | −0.62 |
| v1, for reference | — | — | 9.04 | +0.23 |

- **The rule is a fairness choice, and costs nothing measurable.** The sensible versions sit within 0.03 FP/g of each other, and no gap is significant (v2 against the first version: t = −1.7). v1 sits 0.31 behind.
- **Our roster:** two games are left out, Duren 23 Oct (10 minutes against his usual 28, left in Q2 at 6:45) and Ware 8 Nov.
- **Games that count as normal games:**
  - **Barnes, 25 Oct:** 12 FP in 28 minutes in a 28-point blowout.
  - **Nurkic, 3 Dec:** 6 FP in 22 minutes, played into the 4th.
  - **Jalen Smith, 4 Nov:** the blowout exit above.

## Roster: v1 against v2

Rates from `python council/rate_audit.py --ours` and form from `python council/form.py --ours`, read 7 Dec 05:06–05:57 UTC (no games since). Every v2 rate includes the league exit trim (×0.980), so a player whose form is steady shows about −0.7. † and "small sample" mark a figure that rests on 2 games or fewer.

| Player | Status | Season (GP) | L7 | L15 | L30 | Proj. | **v1** | **v2** | Change | Rank v1 → v2 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Scottie Barnes | active | 52.4 (15) → 55.3 (14) | 71.0 (2), small sample | 67.8 (4) | 59.9 (7) | 43.7 | 64.2 | **52.4** | −11.9 | 1 → 1 |
| Cade Cunningham | out, right knee: no timetable reported ([Hoops Rumors, 5 Dec](https://www.hoopsrumors.com/2026/12/pistons-notes-cunningham-okorie-nba-cup-duren.html)); *ESPN est.* 10 Dec | 48.8 (15) | — | 31.0 (1), small sample | 48.7 (7) | 50.4 | 42.1 | **49.0** | +6.9 | 6 → 2 |
| Jamal Murray | active | 48.3 (20) → 50.5 (19) | 41.7 (3) | 50.2 (6) | 48.8 (13) | 43.9 | 46.9 | **46.9** | 0.0 | 2 → 3 |
| Kawhi Leonard | out, left knee: beat target Mon 14 @CHA ([TSN, 1 Dec](https://www.tsn.ca/nba/article/raptors-leonard-expected-to-be-cleared-for-live-contact-this-week/)); *ESPN est.* 13 Dec | 40.0 (2), small sample | — | — | — | 45.8 | 43.3 † | **45.0**, small sample | +1.7 | 4 → 4 |
| Jalen Duren | out, left ankle sprain: re-evaluation about 9 Dec, no timetable reported ([NBA.com, 2 Dec](https://www.nba.com/news/jalen-duren-suffers-ankle-sprain)); *ESPN est.* 10 Dec | 33.5 (2) → 44.0 (1), small sample | — | — | — | 42.2 | 44.1 † | **43.4**, small sample | −0.7 | 3 → 5 |
| Trey Murphy III | active | 33.8 (14) | 38.5 (2), small sample | 39.0 (4) | 38.7 (7) | 36.8 | 38.3 | **36.4** | −1.8 | 9 → 6 |
| Yaxel Lendeborg | active | 37.6 (21) | 41.0 (2), small sample | 35.6 (5) | 35.4 (12) | 33.7 | 37.5 | **35.4** | −2.1 | 10 → 7 |
| Kel'el Ware | active | 30.2 (24) | 53.0 (3) | 44.6 (8) | 32.6 (16) | 33.8 | 42.3 | **35.0** | −7.2 | 5 → 8 |
| Jalen Smith | active | 37.0 (18) → 38.6 (17) | 40.5 (2), small sample | 39.4 (5) | 43.1 (10) | 22.4 | 39.5 | **34.5** | −4.9 | 7 → 9 |
| **Paul George** | active | 37.6 (19) | 25.7 (3) | 31.8 (6) | 33.8 (12) | 38.5 | 31.2 | **34.4** | **+3.2** | **13 → 10** |
| Jusuf Nurkic | active | 32.6 (5) → 39.2 (4) | 31.8 (4) → 40.3 (3) | 32.6 (5) → 39.2 (4) | 32.6 (5) → 39.2 (4) | 27.6 | 39.4 | **33.0** | −6.4 | 8 → 11 |
| Matas Buzelis | active | 27.3 (21) | 39.5 (2), small sample | 33.7 (6) | 32.0 (13) | 32.5 | 34.4 | **30.1** | −4.3 | 12 → 12 |
| Coby White | questionable Mon 7 @TOR, low back soreness: no timetable reported ([NBA injury report, 6 Dec](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf)); *ESPN est.* 07 Dec | 27.2 (13) | 39.0 (2), small sample | 42.2 (5) | 30.9 (11) | 32.9 | 35.8 | **29.7** | −6.1 | 11 → 13 |
| Charles Bassey | active (news: 24 min through 13 Dec, role rate 33.6 ‡) | 24.1 (19) | 32.5 (2), small sample | 31.0 (5) | 27.0 (12) | 14.5 | 28.9 | **23.6** | −5.3 | 14 → 14 |
| **Average** | | | | | | | **40.6** | **37.8** | −2.8 | |

**Why the big movers move.** Where L7 is 5+ FP/g off the season average, the reason is given:

- **Barnes −11.9.** His L7 is +18.6 over his season, on 2 games (a small sample). His minutes are up (38.0 against 34.9). v1 put a third of his rate on those 2 games. His 25 Oct blowout game now counts too.
- **Cade +6.9.** He has played one game in the last 15 days, and v1 gave it 40% of his rate. v2 ignores the days he sits out.
- **Ware −7.2.** His L7 is +22.8 on 3 games, with his minutes up from 21.1 to 30.3. v2 counts the jump at its sample size. His 8 Nov exit (9 minutes) is now left out, which lifts him 0.5 before the trim. If the news watch confirms the new role, a `role` override sets his rate (‡), as it already does for Bassey.
- **Nurkic −6.4.** His 3 Dec 6-FP game (22 minutes, played into the 4th) was just a bad game, so it counts now.
- **Coby White −6.1.** His L7 is +11.8 on 2 games (a small sample), minutes 30.5 against 23.6.
- **Bassey −5.3.** His L7 is +8.4 on 2 games (a small sample). The plans use his news role rate (33.6 ‡), which v2 doesn't touch.
- **Jalen Smith −4.9.** His 4 Nov 7-minute blowout game counts. His L30 runs 6 over his season.
- **George +3.2.** His L7 is −11.9 on 3 games. The cause is shooting (0-5 from three, under 40% FG in 4 of 5), with his minutes intact (31.0 against 30.4).
- **Plan A's streamers** move too: Poeltl 33.0 → 31.3 (28 Oct exit left out), Powell 34.3 → 30.4, Queen 33.9 → 29.4, Grant 24.5 → 23.5 (19 Nov exit left out), Wiggins 18.5 → 22.2.

## Validation Report

### Overall Assessment: Share with caveats

The method is sound and the calculations check out. v2 beats v1 on every check below. Two caveats must travel with it (see the end), and one issue (stat corrections) must be fixed as part of the switch.

### Methodology Review

- **Question:** which rate best predicts what a player scores next week, the unit our plans decide on, and in his next game.
- **Data:**
  - ESPN's final box scores, league-scored;
  - last season's FP/g, or ESPN's projection;
  - the play-by-play for exits.
- **Population:** every player-week from the third week on with 5+ earlier games, scored two ways: the mean of his 10+ minute games, and the mean of every game he played (the matchup's own total, on which the exit rule and the trim were chosen, because the 10-minute filter hides the very games the rule leaves out). Players with no anchor at all (no last season, no projection) are left out so that every rate is scored on the same rows.
- **Look-ahead guard:** every rate uses only games before the day predicted. A game cut short is known on the night, so it is left out from the next day on, and the league trim uses earlier games only. The one leak is ESPN's projection, which is read today; see the check below.
- **Metrics:**
  - RMSE, which rewards the right average, the thing plans add up;
  - MAE, the size of a typical miss;
  - paired gain against v1, with a t-statistic.

### Checks

| Check | n | v1 MAE / RMSE | v2 MAE / RMSE | v2 gain | t |
|---|---:|---:|---:|---:|---:|
| All player-weeks | 1,433 | 7.34 / 9.43 | 6.97 / 8.93 | +0.379 | +4.94 |
| All player-games | 3,870 | 10.71 / 13.85 | 10.46 / 13.52 | +0.250 | +5.23 |
| **Every game counted** (no 10-minute filter, the matchup's total) | 1,551 | 7.08 / 9.04 | 6.89 / 8.73 | +0.194 | +2.62 |
| **Out of sample:** settings tuned on weeks of 2 and 9 Nov, tested on 16–30 Nov | 886 | 7.18 / 9.32 | 6.86 / 8.90 | +0.324 | +3.66 |
| Week of 2 Nov | 250 | 7.64 / 9.67 | 6.97 / 8.83 | +0.674 | +3.02 |
| Week of 9 Nov | 297 | 7.57 / 9.53 | 7.28 / 9.11 | +0.293 | +1.65 |
| Week of 16 Nov | 300 | 7.01 / 9.05 | 6.72 / 8.65 | +0.299 | +1.99 |
| Week of 23 Nov | 295 | 6.92 / 9.13 | 6.50 / 8.72 | +0.415 | +2.77 |
| Week of 30 Nov | 291 | 7.63 / 9.76 | 7.37 / 9.32 | +0.257 | +1.61 |
| Every game, weeks of 2 / 9 / 16 / 23 / 30 Nov | 258 / 317 / 327 / 328 / 321 | | | +0.49 / +0.10 / +0.06 / +0.25 / +0.13 | +2.24 / +0.58 / +0.42 / +1.69 / +0.85 |
| Players with a real last season (no projection leak) | 1,365 | 7.31 / 9.41 | 6.96 / 8.95 | +0.353 | +4.48 |
| Players anchored on ESPN's projection | 68 | 7.97 / 9.66 | 7.08 / 8.54 | +0.891 | +2.79 |
| v1 rate under 25 | 778 | 7.11 / 9.34 | 6.86 / 8.92 | +0.252 | +2.69 |
| v1 rate 25–35 | 352 | 7.24 / 9.09 | 6.91 / 8.72 | +0.328 | +2.33 |
| v1 rate 35–45 | 204 | 7.89 / 9.84 | 7.20 / 9.09 | +0.688 | +3.16 |
| v1 rate 45+ | 99 | 8.40 / 10.36 | 7.48 / 9.44 | +0.916 | +1.90 |
| 5–8 earlier games | 426 | 7.68 / 9.77 | 7.18 / 9.01 | +0.493 | +3.03 |
| 9–12 earlier games | 408 | 7.48 / 9.72 | 7.20 / 9.35 | +0.280 | +1.90 |
| 13–16 earlier games | 344 | 6.84 / 8.78 | 6.49 / 8.51 | +0.349 | +2.60 |
| 17+ earlier games | 255 | 7.25 / 9.21 | 6.87 / 8.66 | +0.385 | +2.52 |

**v2 against its own variants** (every game counted, 1,551 player-weeks; the second column is the variant):

| v2 against | Variant MAE / RMSE | v2 MAE / RMSE | v2 gain | t |
|---|---:|---:|---:|---:|
| v2 without the trim | 6.90 / 8.75 | 6.89 / 8.73 | +0.016 | +1.05 |
| The first version (confirmed by a missed game), trimmed | 6.87 / 8.71 | 6.89 / 8.73 | −0.024 | −1.70 |
| v1's short-game rule on v2's decay | 6.86 / 8.71 | 6.89 / 8.73 | −0.030 | −1.59 |

- **Out of sample:** tuned only on the first two weeks, the grid picks the same settings (half-life 8, prior 3). The gain on the later weeks is +0.32 against +0.38 overall, so choosing from the grid inflated the result very little.
- **Every week favours v2** on both targets, 10 of 10, though single weeks are not decisive on their own.
- **Gains grow with the rate:** +0.92 for players rated 45+ under v1 (99 player-weeks). Those are the players our decisions hinge on.
- **The variants are a tie:** v2 and its variants differ by 0.03 FP/g at most and no gap reaches t = 2. The rule is chosen for fairness and the trim for an honest total; neither costs measurable accuracy.

### Issues Found

1. **[Medium] The box-score cache misses ESPN's late stat corrections.** Boxes are cached once a game is final, and ESPN sometimes corrects stats afterwards.
   - **Bassey:** a recent game was corrected by +4 FP after caching, so the replay's v1 reads 27.9 against production's 28.9. **Coby White** is off by 0.06.
   - v1 hides this by using ESPN's window totals. v2 is built from the per-game log, so it inherits the error.
   - **Fix in the switch:** re-read the last 3 days' boxes on every run, and check each player's season total against ESPN's.
2. **[Low] Five weeks of history.** Single weeks are not decisive (9 Nov t = 1.65, 30 Nov t = 1.61), though all five favour v2. The settings sit on a flat ridge (half-life 5–40, prior 3–6). Re-run the gate in mid-January.
3. **[Low] The rule can't see why a player left.** A player pulled before the 4th for his play, not hurt, with under 60% of his usual minutes, is left out too. The margin test removes blowout rests, and the trim charges what is left back to every player alike.
4. **[Low] The prior never drops below 20%.** With a half-life of 8 games, this season counts as 12 games at most, so last season keeps at least a fifth of the rate. That is right for now, and the January re-run checks it.

### Calculation Spot-Checks

- **The replay's v1 against production's `gamelog.weighted_rate` for all 14 of our players:** an exact match for 12 of the 14. The two misses are Bassey (−0.97) and White (+0.06), both stat corrections; see issue 1. So the replay tested the real formula.
- **George's v2, recomputed by separate code:** 34.42 with the trim (0.9803, also recomputed), the same as `rate_audit.py`.
- **Week counts:** 250 + 297 + 300 + 295 + 291 = 1,433 ✓; every game: 258 + 317 + 327 + 328 + 321 = 1,551 ✓.
- **Games cut short:** 191 found: 3 ejections, 9 foul trouble (2 fouled out), 179 left the game. Two traced by hand from the play-by-play:
  - **Duren, 23 Oct:** substituted out for good in Q2 at 6:45, at an 11-point margin;
  - **Edey, 27 Nov:** his 6th foul came in Q4 at 4:14, after 12 minutes.

### Visualization Review

There are no charts. The tables give each check's sample size beside its result.

### Suggested Improvements

1. **Switch to v2 together with the stat-correction fix** (issue 1). Re-run the matchup straight after, before Mon 7's add deadline (Tue 8 11:00 AM Melbourne).
2. **Show the rate's anchor share in reports**, for example "34.4 (24% last season)", so a rate leaning on last season is visible.
3. **Re-run the gate in mid-January** with twice the history, and re-tune the half-life and the prior.

### Required Caveats for Stakeholders

- Five weeks of data. Every week favours v2, but the size of the gain will move as the season grows.
- Matchup projections fall when v2 goes live: about 2.8 FP per player per game for us, 1.5 league-wide. About 0.7 of that is the trim, the average cost of exits that v1 left in the rate. The rest reflects v1 having overrated hot streaks; we don't get worse.
