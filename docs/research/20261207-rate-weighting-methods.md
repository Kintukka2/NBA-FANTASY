# Research briefing: how trusted sources weigh recent form against longer samples

- Searched: 2026-12-07, 04:55–05:20 UTC. This reviews our weighted "rate" (`council/gamelog.py`): last season ×1 (or ESPN's projection), this season ×2, L30 ×3, L15 ×4, L7 ×5, with the windows nested and bad outlier games dropped.
- Example under review: **Paul George** (BOS, ours, active, no injury), quoted from `python council/form.py "Paul George"` (05:15 UTC). Season **37.6 FP/g (19 GP)**, L7 **25.7 (3)**, L15 **31.8 (6)**, L30 **33.8 (12)**, last season 36.0, ESPN projection 38.5, **Rate 31.2**. Minutes: 30.4 on the season, 31.0 over L7. L7 is **11.9 under** his season average. The caller and the unchanged minutes put that down to shooting. `gamelog.py` dropped no game. The 3-game L7 is a short window: treat it as mostly noise (see §2).
- Labels used below. **Published method**: a documented model or a reproducible analysis. **Blog/opinion**: a column, a hobby project or an unsourced claim. **Local check**: computed in this session from our cached ESPN box scores (`council/.cache/box`, 403 games, league scoring). Scratch scripts are in the session scratchpad and are not part of the repo.

## Summary: the decision-relevant findings

1. **Our rate carries a memory of about 8 days.** For George's 19-game log, the 3 games in L7 carry **53.8%** of the rate's weight. A game in L7 counts **25.5×** a game more than 30 days old, and last season counts **6.7%**. Fitting an exponential to those per-game weights gives an implied **half-life of about 8.4 days (≈3.4 games)**. (Local check, from the weights alone.)
2. **DARKO decays each stat at its own speed.** For a 31-year-old, its published half-lives are **minutes 5.1 days (≈2.3 games)**, **usage 35.9 days (≈16.6 games)**, **points per 100 possessions 66.5 days (≈30.7 games)**, **FG% 133 days (≈73 games)** and **3P% 264.5 days (≈127 games, about 1.5 seasons)**. So our rate treats fantasy points as if they were a role stat like minutes, when the scoring and shooting inside them change slowly. [DARKO, accessed 2026-12-07](https://www.darko.app/about)
3. **The padding (prior) sizes are small for role and volume, large for shooting.** Kostya Medvedovsky fitted the amount of league-average performance to add to year-to-date stats to best predict the rest of the season. Minutes need **1.52 games**, usage **72 possessions** (about one game), FG% **103 FGA**, 3P% **243 3PA** and steals **633 possessions**. [kmedved.com, 2020-08-06](https://kmedved.com/2020/08/06/nba-stabilization-rates-and-the-padding-approach/)
4. **A 3-game window is very noisy.** For players on 28+ minutes, the per-game SD of fantasy points (league scoring) has a median of **14.3 FP**, a coefficient of variation of **0.40**. That makes the standard error of a 3-game mean about **8.3 FP/g** (5.8 over 6 games, 4.1 over 12). George's own SD is **16.5**, so his 3-game standard error is **9.5**, and his 11.9 gap is only about 1.25 standard errors. (Local check.)
5. **Most of a short slump goes away.** Measured from a 10+ game season-to-date average, only about **21%** of a 3-game FP deviation carried into the next 5 games, and about **41%** of a 6-game deviation. Minutes deviations persisted more (**30%** over 3 games) than FP-per-minute deviations (**19%**). Our rate passes **54%** of a 3-game deviation straight through. (Local check, this season only.)
6. **Published methods phase the prior out slowly.** FiveThirtyEight weighted its preseason minutes projection as **12.6 games**. It ignored in-season RAPTOR until **100 minutes** and phased it in up to **1,000 minutes**. [FiveThirtyEight methodology, via search index](https://fivethirtyeight.com/methodology/how-our-nba-predictions-work/) Marcel weights seasons **5/4/3** and adds **1,200 PA** of league average. Basketball-Reference's system weights them **6/3/1** and adds **1,000 minutes**. Each of these keeps the padding constant all season rather than giving it a fixed share.
7. **None of the published methods drops bad games.** DARKO, the padding approach, Marcel, Basketball-Reference and FiveThirtyEight all shrink every game toward a prior. None of them trims games.
8. **Fantasy sites separate role from shooting.** The common rule in columns is to buy a slump that is "almost entirely" shooting with minutes and usage intact, and to believe a change in usage or role. [RotoWire, 2026-11-17](https://www.rotowire.com/basketball/article/fantasy-basketball-buy-sell-hold-drop-week-5-146898) Field-goal "hot hand" streaks do not predict the next shot. [NBER w26510](https://www.nber.org/papers/w26510)
9. **Age changes the prior, not the in-season weighting.** NBA performance falls fastest at ages **29–31** and again at **36–38**. [Wakim & Jin, arXiv 2014](https://arxiv.org/abs/1403.7548) Basketball-Reference ages per-36 rates by **−0.2% a year past 28**, which is −1.6% at 36. Players aged **35+ on opening night** can be rested on one end of a back-to-back. [Hoops Rumors, 2024-11-26](https://hoopsrumors.com/2024/11/hoops-rumors-glossary-player-participation-policy.html) For a 36-year-old, the risk shows up as missed games, not as a lower FP/g on the nights he plays.

## 1. DARKO (Kostya Medvedovsky): how it weighs recent games

- **The method (published, but not fully specified).** "Daily Adjusted and Regressed Kalman Optimized." Each stat is weighted by **β^t**, where t is days since the game. "Each stat has its own β", fitted by "a differential evolution optimizer". A "modified Kalman filter" runs alongside: a Bayesian update whose step depends on the player, the stat and its confidence in the prior. "A gradient boosted decision tree is used to combine the decay and Kalman projections." [DARKO, "What is DARKO?", accessed 2026-12-07](https://www.darko.app/about)
- **Earlier description.** DARKO "takes into account every game of a player's career, without any arbitrary endpoints, weighting every past game by X^DaysAgo, where X is between 0 and 1." [Medvedovsky on X, 2021-01-30](https://x.com/kmedved/status/1355310189235363840) (text from the search index; the page was not fetched)
- **Published half-lives.** "Half-lives in games during a season, for a 31-year-old; DARKO adjusts them with age." The direction of the age adjustment is not published. The values below were read from the page's own data (its "Show all 36 stats" table). Days are the decay unit; games are the site's own conversion. [DARKO, accessed 2026-12-07](https://www.darko.app/about)

| Stat | Half-life, days | ≈ games |
|---|---:|---:|
| Starting | 1.9 | 0.9 |
| Minutes | 5.1 | 2.3 |
| Playing at all | 6.5 | 3 |
| Share of shots from three | 27.3 | 12.6 |
| Usage | 35.9 | 16.6 |
| Shot attempts /100 | 36.8 | 17 |
| Blocks /100 | 40.6 | 40.6* |
| Assist rate | 52.3 | 24.2 |
| Assists /100 | 59.3 | 27.4 |
| **Points /100** | **66.5** | **30.7** |
| FTA /100 | 78 | 36 |
| Defensive rebounds /100 | 98.6 | 45.5 |
| Two-point % | 106.4 | 79.9 |
| Offensive rebounds /100 | 119.8 | 55.3 |
| Field-goal % | 133.2 | 72.8 |
| Fouls /100 | 156.1 | 72.1 |
| Turnovers /100 | 204.1 | 94.2 |
| Free-throw % | 249.2 | 115 |
| Three-point % | 264.5 | 126.7 |
| Steals /100 | 273.3 | 126.2 |
| % at the rim | 448.3 | 207 |
| Corner three % | 1503.2 | 694 |

\* For blocks /100 (and free-throw rate and three-point shot distance) the site lists the same number for days and games, which looks like a data slip on the site.

- **Minutes.** DARKO calls minutes "the hardest thing any projection system forecasts." They come from "recent playing time and role". [DARKO](https://www.darko.app/about)
- **Between seasons.** Projections are "pulled back toward average". A change of team raises the learning rate. Neither strength is published. [DARKO](https://www.darko.app/about)
- **Independent rebuild (blog/hobby).** A community re-implementation fitted half-lives of about **7 days for minutes**, **about 3½ months for points** and **about two seasons for 3P%**, which it says are close to DARKO's. Next-game error on shooting % improved about 0%, because "single games are mostly noise". [avyayv/nba on GitHub, accessed 2026-12-07](https://github.com/avyayv/nba)
- **Our scheme beside DARKO (local check).** Spread George's 19 games plus a 70-game last season over real dates and apply DARKO's points half-life (66.5 days). L7 would hold about **16%** of the weight, days 8–15 **15%**, days 16–30 **27%**, older games this season **26%** and last season **15%**. Our scheme gives **54 / 20 / 14 / 5 / 7%**, which is close to what DARKO's **minutes** half-life gives (65 / 23 / 11 / 1 / 0%).

## 2. Stat stabilisation and reliability

- **Padding values (published analysis).** These were fitted by differential evolution on every game since 2001 (about 750K rows), to predict rest-of-season performance from year-to-date stats padded with league average. Medvedovsky calls minutes "extremely stable (duh)" and plus/minus "extremely noisy". [kmedved.com, 2020-08-06](https://kmedved.com/2020/08/06/nba-stabilization-rates-and-the-padding-approach/)

| Metric | Padding | Unit |
|---|---:|---|
| Minutes | 1.52 | games |
| 3PA share of FGA | 3.64 | FGA |
| Assist % | 17.93 | assist chances |
| FT% | 24.11 | FTA |
| 3PA /100 | 29.29 | possessions |
| Assists /100 | 55.57 | possessions |
| Rebounds /100 | 60.52 | possessions |
| Usage % | 72.41 | possessions |
| FGA /100 | 89.62 | possessions |
| FG% | 102.92 | FGA |
| Blocks /100 | 151.22 | possessions |
| Turnovers /100 | 425.69 | possessions |
| 3P% | 242.61 | 3PA |
| Steals /100 | 632.61 | possessions |
| Plus/minus /100 | 1,007.21 | possessions |

  - The padding is league average, not the player's own history. For a veteran with a long record, the right prior is stronger than these numbers suggest.
  - Medvedovsky stresses that "there's nothing magical about the 'stabilization point'". The padding keeps acting after the 50/50 point.
- **The older 750-attempt figure.** Darryl Blackport (2014, KR-21 reliability) put 3P% "stabilization" at **750 attempts**. Medvedovsky's predictive method gives **242**. [kmedved.com, 2020](https://kmedved.com/2020/08/06/nba-stabilization-rates-and-the-padding-approach/) The original Nylon Calculus post was not found.
- **Is FP per minute steadier than minutes?** No source measured this for fantasy points. The sources agree that minutes are the most predictable *level* (padding 1.52 games) but change fastest when the role changes (DARKO half-life 5.1 days). Shooting efficiency is the slowest to trust (FG% 103 FGA of padding, half-life 133 days). In a points league that scores FGM +2 and FGA −1, a run of poor shooting moves FP sharply on unchanged minutes.
  - **Local check, this season.** Players on 20+ mpg, a random 3 games against another 3 games: split-half r = **0.55** for FP/g, **0.56** for minutes, **0.51** for FP/min. At 6 games r = 0.73, 0.65 and 0.65.
  - As in point 5 of the summary, minutes deviations persisted more than FP/min deviations.
- **Per-game SD of fantasy points.**
  - **Web.** Ryan Knaus (NBC/Rotoworld, NBA official scoring, not ours) gave SDs "above 11.0" for Joel Embiid (52.6 FP/g) and Nikola Vučević (44.5). He calls that "comparable to" Tim Hardaway Jr. (31.9) and De'Aaron Fox (35.7). The Consistency Index formula is not fully defined in the piece. [NBC Sports, 2018-12-05](https://www.nbcsports.com/fantasy/basketball/news/article-numbers-game-nba-consistency-volatility) No current published league-wide figure was found.
  - **Local check (our scoring).** Players on 28+ mpg with 12+ games (n = 94): median SD **14.3 FP** (IQR 12.5–16.1) on a median 35.4 FP/g, CV **0.40** (0.35–0.45). Players on 20+ mpg (n = 202): SD **13.1**, CV 0.46.
  - Holding minutes at each player's mean still leaves about **80%** of the variance, so most game-to-game swing comes from per-minute output, not minutes.
  - **Standard error of a k-game mean** at SD 14.3: **8.3 (3 games), 5.8 (6), 4.1 (12)**.
- **Streaks.** For field goals, "if a player makes a field goal, he is no more or less likely to make his next field goal attempt". Longer streaks of makes slightly lower the next shot's chance. Free throws show a small hot hand. Data run 2004-05 to 2015-16; the paper was later published in the *Journal of Sports Economics* (2021). [Lantis & Nesson, NBER w26510](https://www.nber.org/papers/w26510)
- **Hobby backtests (blog).** For next-game points, one project found a season-to-date MAE of **4.864**, against **5.007** for the last 5 games and **4.868** for the last 10 (2025-26, 22,383 player-games). [EricXYang/nba-predictor](https://github.com/EricXYang/nba-predictor) Another found a season MAE of **4.71** and a last-10 MAE of **4.68** (28,062 player-games). [SuhasG239/nba-player-projections](https://github.com/SuhasG239/nba-player-projections) Short windows do no better than the season average.

## 3. Regression to the mean and Bayesian blending

- **Padding, the "add N of prior" form (published).** The projection is (observed + X × prior) / (n + X), with **X constant all season**: "You don't need to use different coefficients depending how much of the season has elapsed." [kmedved.com, 2020](https://kmedved.com/2020/08/06/nba-stabilization-rates-and-the-padding-approach/) The prior's share decays as X/(n+X) as games accumulate. Medvedovsky credits the approach to Justin Kubatko and Tom Tango.
- **Marcel (Tom Tango, published baseline).**
  - "Weight each season as 5/4/3."
  - "forced in that player's league average to come in at a total of 1200 PA for each player (2 weights x 600 PA)".
  - Age: (age − 29) × 0.003 past 29.
  - Quoted in [PyMC Labs (C. Fonnesbeck), updated 2024-08-01](https://www.pymc-labs.com/blog-posts/bayesian-marcel). Tango's own pages returned 503. [Tango archive](https://www.tangotiger.net/archives/stud0346.shtml)
- **Basketball-Reference Simple Projection System (published).** Seasons are weighted **6/3/1**, and **1,000 minutes** of league-average production are added. Age: (28 − age) × 0.004 under 28 and × 0.002 over 28. [Basketball-Reference](https://www.basketball-reference.com/about/projections.html)
- **FiveThirtyEight, now defunct (published, last version before the 2023 shutdown).**
  - "applying a weight of 12.6 games to the preseason MPG projection, added to his current-season minutes and divided by 12.6 plus his current-season games played".
  - In-season RAPTOR was not used "until he has played 100 minutes" and was "phased in more slowly between 100 and 1,000 minutes".
  - Source: [FiveThirtyEight, "How our NBA predictions work"](https://fivethirtyeight.com/methodology/how-our-nba-predictions-work/). The page now redirects; the quotes come from the search index.
  - For near-term games, a rolling average of recent minutes got **60%** weight for today's game and was phased out for games 15 days out. [FiveThirtyEight, 2022-23 model changes, via search index](https://fivethirtyeight.com/features/how-were-improving-our-nba-forecast-for-2022-23)
- **DARKO's Kalman step** is the Bayesian version of the same idea: the update size depends on its confidence in the prior. No parameters are published. [DARKO](https://www.darko.app/about)
- **Baseball comparison (published, other sport).** For September, the best mix was **62% preseason ZiPS / 38% season-to-date** for hitters' wRC+ and **69/31** for pitchers' ERA+ (2004–2025). [Dan Szymborski, FanGraphs, 2026-09-02](https://blogs.fangraphs.com/yes-preseason-projections-still-matter/) Baseball's per-game noise is far higher than the NBA's, so those weights do not carry over. The direction (a lasting prior) does.
- **Our scheme beside these.** Last season holds a fixed **1/15 = 6.7%**, however few games have been played this season. With padding, a prior of X games would hold X/(n+X): for example **14%** for X = 3 and n = 19. This is arithmetic, not a source.

## 4. What fantasy sites say

- **Basketball Monster.** "Our rest of season projections are updated daily based on today's news and changing player roles". "Josh Lloyd maintains our main projection set." No weighting of recent games is published. The 1 Week, 2 Weeks and Season views are ranking windows, not projection inputs. [Basketball Monster](https://basketballmonster.com/)
- **Hashtag Basketball.** It offers "Rest of Season" and "Short Term" projections with options labelled BLEND7/14/30 and STREAM7/14/30, updated 07 December 2026 by Joseph Mamone. The weights are not explained. [Hashtag Basketball](https://hashtagbasketball.com/fantasy-basketball-projections)
- **FantasyPros.** Its ROS rankings are an expert consensus showing each player's best, worst and average rank and the SD of those ranks. It publishes no recency weighting. [FantasyPros ROS](https://www.fantasypros.com/nba/rankings/ros-pg.php)
- **RotoWire.**
  - ROS rankings "combine quantitative predictions with qualitative analysis". They take in lineup changes and the injury report. [Mark Strotman, RotoWire, updated 2025-12-10](https://www.rotowire.com/basketball/article/fantasy-basketball-rest-of-season-ros-rankings-explained-97794)
  - **Opinion column.** Jalen Johnson's slump "come[s] down almost entirely to his 3-point shooting … A shooting slump this extreme is exactly what tends to correct over a full season". On Trae Young, "The bigger concern is role: his assist-included usage rate is a career-low 27.5 percent." [Alex Barutha, RotoWire, 2026-11-17](https://www.rotowire.com/basketball/article/fantasy-basketball-buy-sell-hold-drop-week-5-146898)
- **Yahoo (RotoWire column, opinion).** "Playing time isn't an issue for Mitchell because he averaged 28 minutes over that seven-game span". It flags a real decline when usage falls (Sarr "25.7% to 16.3%"). It gives no minimum sample. [Mike Barner, Yahoo Sports, 2026-11-25](https://sports.yahoo.com/fantasy/articles/fantasy-basketball-buy-low-sell-090500176.html) Who makes Yahoo's own NBA projections was not found.
- **ESPN.** André Snellings' ROS ranks are "influenced by my projections, current player performance, injury, and player situation factors", with no weights given. [ESPN, via search index](https://africa.espn.com/fantasy/basketball/story/_/id/25256980/fantasy-basketball-rest-season-fantasy-basketball-rankings-points-leagues) ESPN pages did not render for fetching. ESPN's L7/L15/L30 splits are a display, and no source says how ESPN's projection uses them.
- **NBC/Rotoworld.** The consistency study cited in §2. [Ryan Knaus, 2018-12-05](https://www.nbcsports.com/fantasy/basketball/news/article-numbers-game-nba-consistency-volatility)
- **Razzball Stocktonator (published blog method).** It builds "'per 36 minute' rate stats … using past performance backtested to determine proper weighting", then projects minutes from recent games and starter or bench role, scaled to team totals. [Rudy Gamble, Razzball, 2017-01-26](https://basketball.razzball.com/?p=43097)
- **The common thread.** No site publishes nested-window weights like ours. The practitioners' consensus treats short windows as a check for role and usage changes and expects shooting slumps to correct.

## 5. Minutes-based projection

- The structure **expected minutes × FP per minute**, with recent windows used mainly to read the role, is what DARKO's half-lives encode. Role stats (starting 1.9 d, minutes 5.1 d, playing at all 6.5 d) are short-memory; production per possession is long-memory. [DARKO](https://www.darko.app/about)
- Razzball builds per-36 rates times projected minutes. [Razzball, 2017](https://basketball.razzball.com/?p=43097) FiveThirtyEight blended preseason and recent minutes separately from its talent ratings. [FiveThirtyEight](https://fivethirtyeight.com/methodology/how-our-nba-predictions-work/)
- **Caveat (blog, untested).** Per-minute rates may not hold when minutes rise sharply, because of tougher matchups and fatigue. [simulnba explainer](https://www.simulnba.com/definitions/per-36-stats) No empirical test was found.
- **Local check.** A recent minutes change persists about 1.5× as much as a recent FP-per-minute change (3-game slopes 0.30 against 0.19). That supports a short half-life on minutes and a long one on FP/min.
- **For George.** His minutes are unchanged (30.4 against 31.0 over L7). A minutes × FP/min model would keep his minutes, and a slow FP/min decay would leave his rate close to his longer-run level. Any variant should be run through `gamelog.py`, never computed by hand.

## 6. Ageing (35+)

- **Shape.** 645 NBA players (Win Shares): peak at **26.3**, "performance decrease most rapidly at ages 29-31 and … another rapid decrease between ages 36-38." [Wakim & Jin, arXiv 2014](https://arxiv.org/abs/1403.7548) A larger study (2,845 players, WS/VORP/PER) found that decline "is not constant and slows down in older age", and that "some players, in fact, do not decline". [Vaci et al., *Behavior Research Methods* 2019](https://pmc.ncbi.nlm.nih.gov/articles/PMC6690864/)
- **Rates used by projection systems.** Basketball-Reference: per-36 × (1 + (28 − age) × 0.002), which is **−1.6% at 36**. [Basketball-Reference](https://www.basketball-reference.com/about/projections.html) Marcel (baseball): −0.3% a year past 29. [PyMC Labs](https://www.pymc-labs.com/blog-posts/bayesian-marcel)
- **Survivorship (hobby project).** Naive curves overstate decline by about **45% at age 34** (−2.8 against −1.9 BPM from the age-27 level). The curves stop at 36 for lack of data. [rustin-khaz/nba-aging](https://github.com/rustin-khaz/nba-aging)
- **Rest and availability.**
  - A star aged **35+ as of opening night**, or with **34,000+ career minutes** or **1,000+ games**, can be approved to sit one end of a back-to-back. He must play the nationally televised or NBA Cup game. [Hoops Rumors, 2024-11-26](https://hoopsrumors.com/2024/11/hoops-rumors-glossary-player-participation-policy.html)
  - Rest days had a positive effect on performance across ages, but the abstract gives no numbers. [Nakamura-Sakai et al., arXiv 2024](https://arxiv.org/abs/2402.12400)
- **Not found.** No source gives per-year decline rates for players aged 35+, games missed by age, or evidence that an older player's in-season slump is more likely to be real. DARKO adjusts its half-lives by age but does not say which way.
- **What this means for our rate.** Ageing belongs in the prior (last season or the projection, aged down slightly) and in games played (back-to-back rest). It is no reason to put more weight on a 3-game window.

## Sources

- DARKO, "What is DARKO?", accessed 2026-12-07: https://www.darko.app/about
- Kostya Medvedovsky on X, 2021-01-30: https://x.com/kmedved/status/1355310189235363840
- avyayv/nba (DARKO rebuild), GitHub, accessed 2026-12-07: https://github.com/avyayv/nba
- NBAstuffer, DARKO overview: https://www.nbastuffer.com/analytics101/darko-daily-plus-minus/
- Kostya Medvedovsky, "NBA Stabilization Rates and the Padding Approach", 2020-08-06: https://kmedved.com/2020/08/06/nba-stabilization-rates-and-the-padding-approach/
- Ryan Knaus, "NBA Consistency & Volatility", NBC Sports, 2018-12-05: https://www.nbcsports.com/fantasy/basketball/news/article-numbers-game-nba-consistency-volatility
- Lantis & Nesson, "Hot Shots", NBER w26510: https://www.nber.org/papers/w26510
- EricXYang/nba-predictor, GitHub: https://github.com/EricXYang/nba-predictor
- SuhasG239/nba-player-projections, GitHub: https://github.com/SuhasG239/nba-player-projections
- Basketball-Reference, Simple Projection System: https://www.basketball-reference.com/about/projections.html
- C. Fonnesbeck, "Bayesian MARCEL", PyMC Labs, 2024-08-01: https://www.pymc-labs.com/blog-posts/bayesian-marcel
- Tango on Baseball archive (503 when fetched): https://www.tangotiger.net/archives/stud0346.shtml
- FiveThirtyEight, "How our NBA predictions work" (redirects; quoted via search index): https://fivethirtyeight.com/methodology/how-our-nba-predictions-work/
- FiveThirtyEight, 2022-23 forecast changes (redirects; via search index): https://fivethirtyeight.com/features/how-were-improving-our-nba-forecast-for-2022-23
- Dan Szymborski, "Yes, Preseason Projections Still Matter", FanGraphs, 2026-09-02: https://blogs.fangraphs.com/yes-preseason-projections-still-matter/
- Basketball Monster homepage: https://basketballmonster.com/
- Hashtag Basketball projections: https://hashtagbasketball.com/fantasy-basketball-projections
- FantasyPros ROS rankings: https://www.fantasypros.com/nba/rankings/ros-pg.php
- Mark Strotman, "ROS Rankings Explained", RotoWire, 2025-12-10: https://www.rotowire.com/basketball/article/fantasy-basketball-rest-of-season-ros-rankings-explained-97794
- Alex Barutha, "Buy, Sell, Hold, Drop: Week 5", RotoWire, 2026-11-17: https://www.rotowire.com/basketball/article/fantasy-basketball-buy-sell-hold-drop-week-5-146898
- Mike Barner, "Take advantage of current slumps", Yahoo Sports, 2026-11-25: https://sports.yahoo.com/fantasy/articles/fantasy-basketball-buy-low-sell-090500176.html
- ESPN ROS points rankings (Snellings; via search index): https://africa.espn.com/fantasy/basketball/story/_/id/25256980/fantasy-basketball-rest-season-fantasy-basketball-rankings-points-leagues
- Rudy Gamble, "Birth of Stocktonator", Razzball, 2017-01-26: https://basketball.razzball.com/?p=43097
- simulnba, "Per 36 Stats": https://www.simulnba.com/definitions/per-36-stats
- Wakim & Jin, "Functional Data Analysis of Aging Curves in Sports", arXiv 2014: https://arxiv.org/abs/1403.7548
- Vaci et al., "Large data and Bayesian modeling — aging curves of NBA players", 2019: https://pmc.ncbi.nlm.nih.gov/articles/PMC6690864/
- rustin-khaz/nba-aging, GitHub: https://github.com/rustin-khaz/nba-aging
- Luke Adams, "Player Participation Policy", Hoops Rumors, 2024-11-26: https://hoopsrumors.com/2024/11/hoops-rumors-glossary-player-participation-policy.html
- Nakamura-Sakai, Forastiere & Macdonald, arXiv 2402.12400, 2024: https://arxiv.org/abs/2402.12400
- Local checks: `council/.cache/box` (403 final games, read-only), `council/form.py` and `council/gamelog.py` for Paul George, 2026-12-07 05:15 UTC.
