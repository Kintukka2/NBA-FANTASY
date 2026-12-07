# Rate audit: the weighted rate, 7 Dec 2026

- Written 2026-12-07 for the question "why is Paul George our lowest rate?". The rate comes from `council/gamelog.py` and is used by `matchup.py` and every plan.
- **Evidence:**
  - a replay of the whole season: 1,433 player-weeks and 3,870 player-games, each predicted from earlier games only (`python council/rate_audit.py`, full tables in [20261207-rate-backtest.md](20261207-rate-backtest.md));
  - data checks on all 1,104 pool players;
  - a sourced review of how projection systems and fantasy sites weigh recent form ([docs/research/20261207-rate-weighting-methods.md](../research/20261207-rate-weighting-methods.md)).
- **Update (same day):** [20261207-rate-v2-validation.md](20261207-rate-v2-validation.md) re-validates v2. It replaces both outlier rules with **games cut short** (by an injury, an ejection or foul trouble, `council/exits.py`) plus a league-wide exit trim, and has the v1-against-v2 roster table.
- **Scorecard:** [20261207-rate-audit-scorecard.md](20261207-rate-audit-scorecard.md). **Shareable report:** [20261207-rate-audit.html](20261207-rate-audit.html).

## Verdict

You're right about George. The data behind the rate is sound, but the formula is not.

1. **Half the rate rests on three games.** The windows are nested: a game in the last 7 days also counts in L15, L30 and the season, then gets ×5 on top. So George's last 3 games carry **54%** of his rate, and each of his first 7 games carries **0.7%**.
2. **The replay proves it costs accuracy.** On next-week scoring, the current rate ranks **97th of 107** rates tested. Only 7 extreme decay settings, raw L15, last season alone and raw L7 do worse.
   - The best rate, called **v2** below, is closer by **0.40 FP/g per player-week** (t = 5.7). RMSE falls from 9.43 to 8.92.
   - It is closer on **next-game** scoring too: 0.24 FP/g, t = 5.5.
3. **Slumps revert and the current rate bets that they won't.** Take every player-week where L7 was 10+ FP/g under the season average (L7 14.7 against a season of 27.1).
   - The next week those players scored **27.8**, slightly *above* their season average.
   - The current rate predicted 22.2, a miss of **−5.6 FP/g**. v2 predicted 26.1 (−1.7).
   - Hot streaks persist only partly. When L7 was 10+ over the season, the next week came in at 32.5. The current rate said 35.7 (+3.2 too high).
4. **It changes drop decisions.** For pairs of players the current rate puts within 5 FP/g of each other, the decisions we actually face, the current rate picks the one who scores more the next week **56.0%** of the time. v2 picks right **58.8%** of the time (47,662 pairs).
5. **George under v2: 35.1** (current 31.2).
   - He is no longer our 2nd-lowest. He moves above Bassey, Coby White, Buzelis and Nurkic.
   - Per game he now out-rates Poeltl (v2 31.3), the Mon 7 add in Plan A.
   - Plan A drops him for games, not rate: he plays 2 games next week, so his break-even was 66.4. Under v2 his 2 games gain 7.8 FP against Plan A's 39.5-FP margin, but the streamers' rates move too.
   - **If you adopt v2, re-run the matchup before Mon 7's add deadline, Tue 8 11:00 AM Melbourne.**

**Recommendation: replace the rate with v2** (spec below), keep L7/L15/L30 on every report as information, and make `rate_audit.py` the gate any future change must pass. Plans are unchanged until you say go.

## Why George is lowest: the formula

`gamelog.weighted_rate` takes (last season ×1 + season ×2 + L30 ×3 + L15 ×4 + L7 ×5) / 15, over windows that contain each other:

| Part | George | Weight | Share |
|---|---:|---:|---:|
| Last season | 36.0 | 1 | 6.7% |
| Season, 19 games | 37.6 | 2 | 13.3% |
| L30, 12 games | 33.8 | 3 | 20.0% |
| L15, 6 games | 31.8 | 4 | 26.7% |
| L7, 3 games | 25.7 | 5 | 33.3% |
| **Rate** | **31.2** | 15 | |

**Paul George** (BOS, active):
- Form: season 37.6 (19), L7 25.7 (3), L15 31.8 (6), L30 33.8 (12), projected 38.5, 2026 36.0.
- His L7 is **11.9 under** his season. The cause is shooting: 0-5 from three and under 40% FG in 4 of 5, per the 7 Dec slump watch.
- His minutes are intact: 30.4 for the season, 31.0 over L7. Nothing in his role has changed.

The same games, weighted per game:

| Game | Min | FP | Current weight | v2 weight |
|---|---:|---:|---:|---:|
| 20 Oct | 31 | 72.0 | 0.7% | 1.7% |
| 23 Oct – 4 Nov (6 games) | 25–36 | 18–50 | 0.7% each | 1.8–2.8% |
| 6 Nov – 18 Nov (6 games) | 22–36 | 18–55 | 2.4% each | 3.0–4.7% |
| 21 Nov | 37 | 45.0 | 6.8% | 5.1% |
| 24 Nov | 33 | 60.0 | 6.8% | 5.6% |
| 27 Nov | 29 | 9.0 | 6.8% | 6.1% |
| 29 Nov | 26 | 17.0 | **17.9%** | 6.6% |
| 2 Dec | 33 | 33.0 | **17.9%** | 7.2% |
| 5 Dec | 34 | 27.0 | **17.9%** | 7.9% |
| Last season (36.0) | | | 6.7% | **23.6%** |
| **Rate** | | | **31.2** | **35.1** |

The current formula weights 29 Nov (17 FP) 26 times as much as 20 Oct (72 FP). In v2 the gap is 4 times, and last season's 36.0 anchors the rate.

## Findings

| # | Severity | Dimension | Finding | Evidence |
|---|---|---|---|---|
| F1 | **CRITICAL** | Accuracy | Nested windows with rising weights count a recent game up to 4 times. About half of every rate rests on the last 3 games. | George: 54% on 3 games. The replay ranks the current rate 97th of 107. A least-squares fit of the same five parts gives last season 0.34, season 0.45, L30 0.05, L15 0.08, L7 0.09; the current formula uses 0.07 / 0.13 / 0.20 / 0.27 / 0.33. |
| F2 | **HIGH** | Accuracy | Systematic bias by form: the rate underrates every slump and overrates every hot streak. | L7 10+ under: −5.6 FP/g. L7 5–10 under: −3.7. L7 5–10 over: +2.2. L7 10+ over: +3.2 (next-week means, 1,433 player-weeks). |
| F3 | **HIGH** | Accuracy | A window's weight ignores how many games are in it. A 1-game window gets the full ×4 or ×5. | 144 of the 479 players who have played (30%) have an L7 of 1–2 games at weight 5/15. **Cade Cunningham:** one 31-FP game is his whole L15, so it is **40%** of his rate (42.1, against a season of 48.8 and a projection of 50.4). |
| F4 | **HIGH** | Accuracy / Timeliness | Windows are counted in days, so a player's rate drifts while he sits out. His L7 empties and his L15 shrinks to his last game. | Cade hasn't played since 22 Nov, so his rate fell from his season level to 42.1 without his playing. v2 counts in games, so an absence leaves the rate where it was (Cade v2: 50.0). |
| F5 | **MEDIUM** | Accuracy | The bad-game rule is one-sided: it drops the worst game and never the best, and it lifts the rates it touches. | Retiring it and keeping only the short-game rule is the best variant in the replay (RMSE 8.92 against 8.94 with both rules). 39 players currently have a dropped game. |
| F6 | **MEDIUM** | Consistency | The rate drives every plan but was never tested. The opponent factor has an audit gate; the rate had none. | Fixed by this audit: `council/rate_audit.py` replays the season and scores any rate formula against what players then scored. |
| F7 | **MEDIUM** | Completeness | 48 of the 479 players who have played (10%) have no last season and no projection, so their rate has no anchor and swings on a handful of games. 153 (32%) have no ESPN projection. | Under v2 these players get a decayed average only, flagged as a small sample while it rests on 2 games or fewer. |
| F8 | **LOW** | Validity | ESPN's projection stands in for last season when a player has none. ESPN leaves out OREB, DREB, DD and TD, so it reads low, and it is read today, so it can carry in-season revisions. | Rookies like Lendeborg (projected 33.7, season 37.6) start from a low anchor. The replay's projection row is a reference only. |
| F9 | **LOW** | Timeliness | ESPN's rolling windows go stale for players who stop playing. | 106 windows replaced by box scores in this read. This is already handled by `gamelog.attach`, and it no longer matters under v2. |
| F10 | **LOW** | Accuracy | Every rate runs about 0.6–0.9 FP/g under next week's average. | A selection effect, not a model fault: the replay scores games of 10+ minutes, which leaves out early exits. No correction is needed. |

**Checks that passed:** 0 duplicate player ids or names in 1,104 rows. 0 box-score logs out of line with ESPN's season game counts. Every FP/g and minutes value is in range (FP/g −4.0 to 78.7, minutes 1.0 to 36.9). The last final game was 6 Dec ET, read 7 Dec 05:07 UTC.

## What trusted sources weigh

See the research briefing: [docs/research/20261207-rate-weighting-methods.md](../research/20261207-rate-weighting-methods.md). In short:

1. **DARKO decays every stat at its own speed.** Its published half-lives for a 31-year-old are:
   - minutes 5.1 days (about 2.3 games);
   - usage 35.9 days (about 17 games);
   - points per 100 possessions 66.5 days (about 31 games);
   - FG% 133 days and 3P% 264.5 days.

   Our rate's memory works out to about 8.4 days, roughly 3.4 games, so it treats fantasy points like minutes ([DARKO](https://www.darko.app/about)).
2. **Every published method shrinks toward a prior, and none drops games.**
   - Medvedovsky's padding adds a fixed amount all season: minutes 1.52 games, usage 72 possessions, FG% 103 attempts, 3P% 243 attempts ([kmedved.com, 2020](https://kmedved.com/2020/08/06/nba-stabilization-rates-and-the-padding-approach/)).
   - Marcel weights seasons 5/4/3 and adds 1,200 plate appearances.
   - Basketball-Reference weights seasons 6/3/1 and adds 1,000 minutes ([Basketball-Reference](https://www.basketball-reference.com/about/projections.html)).
   - FiveThirtyEight counted its preseason minutes projection as 12.6 games.
3. **A 3-game window is mostly noise.** In our scoring, the median per-game SD is 14.3 FP (a local check on our box scores), so a 3-game mean is uncertain by about ±8.3 FP/g. George's 11.9 gap is 1.25 of those uncertainties. Only about 21% of a 3-game swing carried into the next 5 games, yet our rate passes 54% of it through.
4. **Fantasy columnists:** buy a shooting slump when minutes and usage are intact, and believe a change in role or usage ([RotoWire, 17 Nov 2026](https://www.rotowire.com/basketball/article/fantasy-basketball-buy-sell-hold-drop-week-5-146898); [Yahoo, 25 Nov 2026](https://sports.yahoo.com/fantasy/articles/fantasy-basketball-buy-low-sell-090500176.html)).
   - Making a field goal does not predict making the next one ([NBER w26510](https://www.nber.org/papers/w26510)).
   - No site publishes its recency weights: not Basketball Monster, Hashtag Basketball, FantasyPros or ESPN.
5. **Age (George is 36) belongs in the prior and in games played, not in the in-season weighting.** Players aged 35+ can be rested on one end of a back-to-back ([Hoops Rumors](https://hoopsrumors.com/2024/11/hoops-rumors-glossary-player-participation-policy.html)). Basketball-Reference ages per-36 rates by −1.6% at 36.

**Where the sources and our replay agree, and where they differ:**

- **They agree:** retire the bad-game rule, anchor every rate on a prior, and expect slumps to revert.
- **Prior size:** the published systems use bigger priors, but in our replay a bigger prior from the player's own last season loses. At a half-life of 8 games, RMSE runs 8.94 with a 3-game prior, 8.98 with 6, 9.14 with 10, 9.32 with 15 and 9.56 with 25. Last season alone predicts poorly this year (RMSE 10.30), so a light prior wins.
- **Half-life:** DARKO's points half-life is about 31 games. Our replay can't separate 8 games from 40 (RMSE 8.94–8.97 with a 3-game prior), because players have only about 20 games this season. The January re-run will settle it.
- **Minutes × FP per minute** is the structure the sources favour. In our replay it beats the current rate but trails plain decay (RMSE 9.08 against 8.92). Role changes stay with the news watch's `role` overrides.

## The replay

1,433 player-weeks (the Monday-to-Sunday mean, the unit plans decide on) and 3,870 player-games. Every prediction uses only games before that day. Selected rows:

| Rate | Next week MAE | RMSE | Gain vs current | t | Next game MAE | RMSE |
|---|---:|---:|---:|---:|---:|---:|
| **v2: decay, half-life 8 games, + 3 games of last season, short-game rule only** | **6.95** | **8.92** | **+0.398** | **+5.67** | **10.46** | **13.51** |
| same, both outlier rules | 6.98 | 8.94 | +0.366 | +5.55 | 10.48 | 13.53 |
| decay, half-life 40 games, + 6 games of last season | 6.99 | 8.95 | +0.357 | +4.08 | 10.51 | 13.54 |
| hybrid: v2, switching to minutes × FP/min on a 5-minute shift | 7.03 | 8.98 | +0.316 | +4.88 | 10.50 | 13.54 |
| nested 1/3/0/0/0 (last season + season only) | 7.05 | 9.03 | +0.297 | +4.15 | 10.51 | 13.58 |
| best minutes × FP-per-minute model | 7.08 | 9.08 | +0.268 | +3.95 | 10.51 | 13.59 |
| season average (all games) | 7.23 | 9.30 | +0.114 | +1.63 | 10.57 | 13.73 |
| **current: 1/2/3/4/5 nested** | **7.34** | **9.43** | 0 | | **10.71** | **13.85** |
| L15 alone | 7.61 | 9.79 | −0.269 | −5.12 | 10.90 | 14.10 |
| last season alone | 8.10 | 10.30 | −0.759 | −4.59 | 11.35 | 14.44 |
| L7 alone | 8.35 | 10.67 | −1.005 | −12.51 | 11.61 | 14.93 |

- The best rates sit on a flat ridge: a half-life of 5 to 40 games with 3 to 6 games of last season all land between 8.94 and 9.04 RMSE, and the current rate is at 9.43. **v2 is robust: it does not hang on its exact settings.**
- The best minutes × FP-per-minute model (minutes half-life 5 games, FP per minute half-life 20 games, 150 minutes of last season) is better than the current rate but behind plain decay. Minutes move faster than FP per minute, but auto-switching on a minutes shift adds nothing (hybrid row). **Role changes stay with the news watch's confirmed `role` overrides (‡)**, which already turn confirmed minutes into a role rate.
- v2 wins at every sample size: 9.02 against 9.77 RMSE with 5–8 earlier games, 9.31 against 9.72 with 9–12, 8.50 against 8.78 with 13–16, and 8.64 against 9.21 with 17+.

## Recommendation: rate v2

```
rate = (Σ wᵢ · FPᵢ + 3 · base) / (Σ wᵢ + 3)
wᵢ   = 0.5 ^ (games since game i / 8)     # this season's games, newest weight 1
base = last season's FP/g, else ESPN's projection
```

- **Decay by games, not days.** A game 8 games back counts half as much as the latest one. Absences don't move the rate (F4), and there are no windows to double-count (F1) or to rest on 1 game (F3).
- **Last season is worth 3 games.** It is 41% of the rate after 5 games, 30% after 10, 24% after 19 (George) and 21% after 30.
  - It never falls below 20%: with a half-life of 8 games, this season counts as 12 games at most.
  - The January re-run of the gate decides whether that floor still fits.
  - A player with no base gets the decayed average alone, flagged as a small sample while it rests on 2 games or fewer.
- **Keep the short-game rule** (injury exits, ejections). **Retire the bad-game rule** (F5).
- **Unchanged:** the news watch's `role` (‡ role rate) and `sit` overrides, the notes, the opponent factor (information only), and the L7/L15/L30 columns and the **A → B** outlier display in every report.
- **Gate:** `python council/rate_audit.py` stays as the audit. Any later change to the rate must beat the one in use with t ≥ 2 on next-week scoring. Re-run it in mid-January, when there are twice as many games, to re-tune the half-life and the 3.

**What changes for us today** (`python council/rate_audit.py --ours`):

| Player | Status | Season (GP) | L7 | L15 | L30 | Proj. | Current rate | v2 | Change |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Scottie Barnes | active | 52.4 (15) → 55.3 (14) | 71.0 (2), small sample | 67.8 (4) | 59.9 (7) | 43.7 | 64.2 | 53.4 | −10.8 |
| Cade Cunningham | out, right knee; no timetable reported ([Hoops Rumors, 5 Dec](https://www.hoopsrumors.com/2026/12/pistons-notes-cunningham-okorie-nba-cup-duren.html)); *ESPN est.* 10 Dec | 48.8 (15) | — | 31.0 (1), small sample | 48.7 (7) | 50.4 | 42.1 | 50.0 | +7.9 |
| Jamal Murray | active | 48.3 (20) → 50.5 (19) | 41.7 (3) | 50.2 (6) | 48.8 (13) | 43.9 | 46.9 | 47.8 | +0.9 |
| Kawhi Leonard | out, left knee; beat target Mon 14 @CHA ([TSN, 1 Dec](https://www.tsn.ca/nba/article/raptors-leonard-expected-to-be-cleared-for-live-contact-this-week/)); *ESPN est.* 13 Dec | 40.0 (2), small sample | — | — | — | 45.8 | 43.3 † | 45.9, small sample | +2.6 |
| Jalen Duren | out, left ankle sprain; re-evaluation about 9 Dec, no timetable reported ([NBA.com, 2 Dec](https://www.nba.com/news/jalen-duren-suffers-ankle-sprain)); *ESPN est.* 10 Dec | 33.5 (2) → 44.0 (1), small sample | — | — | — | 42.2 | 44.1 † | 44.2, small sample | +0.1 |
| Kel'el Ware | active | 30.2 (24) | 53.0 (3) | 44.6 (8) | 32.6 (16) | 33.8 | 42.3 | 35.2 | −7.1 |
| Jalen Smith | active | 37.0 (18) → 38.6 (17) | 40.5 (2), small sample | 39.4 (5) | 43.1 (10) | 22.4 | 39.5 | 36.0 | −3.4 |
| Jusuf Nurkic | active | 32.6 (5) → 39.2 (4) | 31.8 (4) → 40.3 (3) | 32.6 (5) → 39.2 (4) | 32.6 (5) → 39.2 (4) | 27.6 | 39.4 | 33.7 | −5.8 |
| Trey Murphy III | active | 33.8 (14) | 38.5 (2), small sample | 39.0 (4) | 38.7 (7) | 36.8 | 38.3 | 37.1 | −1.1 |
| Yaxel Lendeborg | active | 37.6 (21) | 41.0 (2), small sample | 35.6 (5) | 35.4 (12) | 33.7 | 37.5 | 36.1 | −1.4 |
| Coby White | questionable Mon 7 @TOR, low back soreness; no timetable reported ([NBA injury report, 6 Dec](https://ak-static.cms.nba.com/referee/injury/Injury-Report_2026-12-06_11_00PM.pdf)); *ESPN est.* 07 Dec | 27.2 (13) | 39.0 (2), small sample | 42.2 (5) | 30.9 (11) | 32.9 | 35.8 | 30.3 | −5.5 |
| Matas Buzelis | active | 27.3 (21) | 39.5 (2), small sample | 33.7 (6) | 32.0 (13) | 32.5 | 34.4 | 30.7 | −3.7 |
| **Paul George** | active | 37.6 (19) | 25.7 (3) | 31.8 (6) | 33.8 (12) | 38.5 | **31.2** | **35.1** | **+3.9** |
| Charles Bassey | active | 24.1 (19) | 32.5 (2), small sample | 31.0 (5) | 27.0 (12) | 14.5 | 28.9 | 24.1 | −4.8 |

Notes on the biggest moves (L7 5+ off the season, and why):

- **Barnes** (L7 +18.6, 2 games: small sample). Minutes 38.0 against 34.9. His 25 Oct 12-FP game stays out of the current rate but counts in v2, so v2 lands at 53.4, near his season.
- **Ware** (L7 +22.8, 3 games). A real minutes jump: 30.3 against 21.1. If the news watch confirms the role, a `role` override sets his rate (‡). Until then v2 counts the jump at its sample size.
- **Coby White** (L7 +11.8, 2 games: small sample). Minutes 30.5 against 23.6.
- **Buzelis** (L7 +12.2, 2 games: small sample). Minutes 31.0 against 28.8.
- **Nurkic.** His 3 Dec 6-FP game (22 minutes) is dropped by the bad-game rule today. v2 keeps it, so his rate falls from 39.4 to 33.7.
- **Cade** rises 7.9 because v2 ignores the days he sits out (F4).

Under v2 our five lowest are Bassey 24.1, White 30.3, Buzelis 30.7, Nurkic 33.7 and George 35.1. The best free agents by v2:
- Markkanen 40.2, 8 games;
- Holmgren 40.2, 3 games;
- Anunoby 34.7;
- Caleb Wilson 34.1;
- Jaren Jackson Jr. 34.0, 4 games;
- Poeltl 31.3.

Isaiah Joe falls from 38.5 to 30.3.

## Beyond v2: further upgrades, in order of value

1. **Usage when teammates sit.** The notes (`notes.py`) already record cases like Beringer with Gobert out. A box-score with/without split per teammate, shrunk toward zero, is the next real gain. `injury_watch.py` computes it already but does not feed it into the rate.
2. **Back-to-back and rest risk.** Plans count every scheduled game. An expected-games discount on a back-to-back's second night for players 33 and over (George is 36) would price rest days.
3. **Per-36 and stat-level stabilisation.** Rebounds and blocks stabilise in a few games and threes take many more. A per-category model would separate a shooting slump (George) from a role loss. This is a larger build, worth doing only if v2's gate shows room.

## Sources

- `council/rate_audit.py` (replay of 336 final games, 6 Dec ET), `council/gamelog.py`, `council/form.py --ours`, `council/rate_audit.py --ours`, read 2026-12-07 05:00–05:10 UTC.
- ESPN fantasy API, league 423671879, ESPN's NBA injury feed, and the 7 Dec news, injury and slump watches for the timelines above.
- Research briefing: [docs/research/20261207-rate-weighting-methods.md](../research/20261207-rate-weighting-methods.md).
