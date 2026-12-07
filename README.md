# NBA-FANTASY — GONG league 423671879, 2026-27

Source material for the Draft Council. League: 8 teams, H2H points,
**custom scoring**, snake, 13 rounds, no keepers. Our team is
**Come-in Cider (`CCDR`)**, picking **6 of 8** (corrected 8 Oct 2026; earlier material said 8).

## Read in this order

1. **`docs/scoring.md`** — why this league does not play like a standard
   one. Steals and blocks at +4, offensive rebounds scored twice, every
   attempt −1. Read before forming any opinion about a player.
2. **`docs/data-dictionary.md`** — provenance, every column, and the
   known traps in the source data.
3. **`docs/offseason-impact.md`** — every roster change since 1 June
   2026 for all 30 teams, organised by whether last season's number
   still describes this season's situation. The draft-night injury
   board, 21 format-specific buys, and **24 situations left explicitly
   unresolved in §7 — do not invent answers for those.** Appendix A
   reconciles the whole document against the CSV.
4. **`data/processed/players_scored.csv`** — 1,095 players, 67 columns,
   league-scored. Start here for analysis.

## Layout

```
data/raw/     ESPN_...xlsx          the source workbook, committed
              master.csv            verbatim transcription, 1,095 rows
              actuals_2026.csv      558 rows
              projections_2027.csv  348 rows
              league_settings.csv   league config
data/processed/
              players_scored.csv    raw + 17 computed columns
              verification.csv      per-player cross-check vs ESPN
scripts/      league_scoring.py     canonical scoring function
              export_raw.py         xlsx -> data/raw/*.csv
              recompute.py          raw -> data/processed/*
docs/         scoring.md            the formula and what it implies
              data-dictionary.md    provenance, columns, traps
              offseason-impact.md   situational analysis, all 30 teams
              league-rules.md       full league configuration
              methodology.md        how the pool was extracted and verified
              research/             web briefings, one per council meeting
              analysis/             Claude's analyses (not council verdicts)
              runs/                 one HTML page per skill run (what changed, moves then and now,
                                    every report) and index.html, the archive; see runs/README.md
```

## Ask the council

```
/council Clingan or Sengun with pick 24?
```

First a non-voting researcher (Wire) searches the web for the latest news
on the players involved and writes a sourced briefing to `docs/research/`.
Then nine persona agents research `docs/` (briefing included) and `data/`,
vote (yes/no, a selection, or a suggestion), settle any split in a runoff,
and report the highest-voted answer. See `council/PROTOCOL.md`.

```
council/      members.json          personas, skills, sources, vote weights
              PROTOCOL.md           how a question is decided
              lookup.py             fast queries over players_scored.csv
              espn_sync.py          syncs roster.csv and taken.txt to ESPN (needs ESPN_S2, ESPN_SWID)
              slump_watch.py        every roster vs ESPN's projection (same cookies)
              injuries.py           every injured NBA player, ESPN's estimated return
              injury_watch.py       who takes injured players' minutes; pickups for us
              matchup.py            this week (or --next week) day by day; best streams for our slot
              rookies.py            rookies' actual output against projection; estimate for one
              form.py               any player's L7 / L15 / L30 FP/g beside season and projection, and the rate
              gamelog.py            game logs from box scores, games cut short, the rate (v2)
              exits.py              games cut short: ejections, foul trouble, early exits (play-by-play)
              rate_audit.py         replays the season to test rate formulas against real results
              opponents.py          FP each team gives up by position, against opponents' own averages;
                                    --audit replays the season to test it against real results
              news_watch.py         ESPN player news against injury labels and box scores: injury,
                                    role, minutes, rest and gap flags, and the role rate
              news_overrides.csv    researched return dates, rest days and roles that matchup.py applies
              notes.py, notes.csv   findings the user recorded about players (e.g. a big game while a
                                    teammate sat), brought back by the injury watch, news watch, matchup
                                    and form reports when that teammate is out again
              trade_watch.py        NBA trades: the role a traded player vacated and who takes it, the gap
                                    he can fill on his new team (injuries, depth), waived rotation players
              run_report.py         the HTML run page for a skill run and the archive of runs (docs/runs/)
              tally.py              weighted vote count, runoff, tiebreaks
              build_agents.py       members.json -> .claude/agents/council-*.md
                                    (nine members + council-researcher)
              taken.txt             players on any league roster
              roster.csv            our live roster, synced from ESPN by espn_sync.py
              sessions/             every council session, as JSON
```

## Slump Watch

```
/slump-watch          # flag players 10+ FP/g under ESPN's projection
/slump-watch 8        # a different threshold
```

`council/slump_watch.py` reads all eight rosters live and flags every
player whose current FP/g is at or past the threshold below ESPN's
projected FP/g. For each flagged player it gives:

- minutes, current against projected
- a driver label: *minutes*, *efficiency* or *both*
- the category drivers of the gap

The report also lists:

- players near the line
- players under their 2026 average but not under projection
- our pending trades

The skill adds sourced news for each flagged player and saves the report
as `docs/analysis/<YYYYMMDD>-slump-watch.md`.

The script has two guards:

- It refuses to run while any NBA game is in progress, because ESPN counts
  a half-played game as played.
- It exits without a report if a figure fails to re-score with
  `scripts/league_scoring.py`, or if the latest completed scoring period
  fails to match ESPN's final box scores.

## Injury Watch

```
/injury-watch                  # every injury, projected 10+ FP/g; back-soon window 14 days
/injury-watch --soon 21        # a longer back-soon window
```

`council/injury_watch.py` reads ESPN's injury feed and takes every injured
player ESPN projects at `--min-proj` (default 10) FP/g or more, whatever the
expected absence, day-to-day included. `--min-days N` narrows it to absences
ESPN expects to last more than N days. For each one it reads
the team's recent box scores and splits every teammate's minutes, starts
and FP into two groups:

- games without the absentees
- games with them, or ESPN's projection when the absence predates the
  season

The report then lists:

- the best-placed replacements on each team
- the free agents and waiver players among them, against our five lowest
  FP/g
- injured free agents due back soon, with our IR slot's status
- every injury in the league, with ESPN's estimated return

The skill adds sourced research on timelines and roles, plus a shortlist,
and saves the report as `docs/analysis/<YYYYMMDD>-injury-watch.md`. Its
guards match the Slump Watch: no runs while games are live, and no report
if any average fails to re-score. Finished box scores are cached in
`council/.cache/` (gitignored).

## Matchup prep

```
/matchup                       # the skill picks the streaming slot
/matchup Pritchard             # stream with a named player's slot
/matchup Pritchard VanVleet    # rotate two flexible slots
```

`council/matchup.py` reads our current matchup:

- the score
- both rosters' remaining games
- our adds left

For each remaining day, an exact optimiser fills the 10 starting slots
(PG, SG, SF, PF, C, G, F and 3 UTIL). From that it reports:

- the open slots and projected lineup totals for both teams, and the
  projected final
- what each of our players adds this week
- every free agent valued as a replacement for the streaming slot: one
  add now, two adds in a chain, and the best stream for each day
- lineup sits on overfull days
- tip-off times in ET and Melbourne
- with `--rotate`, the best sequence of streamers through one or more
  flexible slots at every add count, within the matchup's add limit (a total;
  several adds can go on one day), with each slot's break-even rate
- with `--sit`, a what-if for a planned rest
- with `--swap OUT=IN` and `--from DATE`, what a roster move is worth from the day it lands, e.g. a
  waiver claim's drop player

Whether a player is starting comes from ESPN's box scores (the *Started*
column).

Each move's deadline is the first NBA tip-off of the day it lands. ESPN locks
this league's rosters then, so a player added later counts only from the next
day, and a player dropped later keeps that day.

A streamer is worth the change in our optimised total, so a game on a day
we're already full counts for nothing. Each game is valued at the player's
rate. Beside it, the report shows the opponent factor from
`council/opponents.py`: how much opponents score against that team over
their own averages, at his positions, shrunk toward even and capped at ±15%.
The factor stays out of the projections until
`python council/opponents.py --audit` certifies it. The audit replays the
season with only earlier games and tests the factor against what players
actually scored. `--opp` applies it as a what-if.
`council/news_overrides.csv` (from the news watch) sets researched returns,
rest days and roles. The skill adds sourced research and
a plan, and saves the report as `docs/analysis/<YYYYMMDD>-matchup<N>.md`.
Its guards match the Slump Watch.

## Reproduce

```bash
pip install -r requirements.txt
python scripts/export_raw.py
python scripts/recompute.py
git diff --stat          # empty means the committed data matches
```

`recompute.py` exits non-zero if the formula stops reproducing ESPN's
own league-scored figures. Both scripts are deterministic, so a diff is
always signal.

Nothing is in Git LFS, deliberately — agents cannot read pointer files.

## Rules of engagement

- **Import `scripts/league_scoring.py`.** Do not re-derive the formula
  from prose, including from `docs/scoring.md`.
- **`A_GP` first, always.** Several apparent bargains rest on fewer than
  20 games.
- **2026 actuals lead; 2027 projections inform.** Standing instruction
  from the owner. ESPN's projections also omit `OREB`, `DREB`, `PF`,
  `DD` and `TD` entirely, so they understate rebounding bigs by design.
- **Recent form, always.** Every player analysis gives FP/g over the
  last 7, 15 and 30 days (`L7`, `L15`, `L30`, ESPN's rolling splits) with
  games played, beside the season and the projection. The report scripts
  print them; `council/form.py` gives them for anyone else. A gap of 5+
  FP/g between L7 and the season gets a reason or "none found".
- **`ADP` is standard-scoring.** Treat it as market consensus, never as
  a valuation. The gap between ADP and league-scored production is the
  opportunity this whole repo exists to find.
- **Add columns rather than asking for them.** The pipeline is a script,
  not a fixed table. If the question needs a stat that is not there,
  compute it.
- **Nothing in this repo ranks players.** No tiers, no board, no
  valuation — on purpose. Those are the council's output, not its input.

## Known state of the prose

`docs/offseason-impact.md` has been reconciled against the CSV. Twelve
figures that the research pass got wrong were corrected in place rather
than footnoted, so there is no longer a body-versus-appendix split to
trip over. Appendix A lists every correction and what it changed, which
is worth reading on its own as a map of where the research was weakest.

Two of those corrections matter enough to restate here. **Jokić, not
Wembanyama, is the top asset** — 74.97 FP/g against 59.50. And **Clingan
was undersold by a third**: 41.0 FP/g over a full 77 games at ADP 81.8,
because the first pass counted only his rebounding and blocks.

Anything in the prose that disagrees with the CSV is wrong. The CSV is
regenerated and verified on every run of `recompute.py`; the prose is
not.
