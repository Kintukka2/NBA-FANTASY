# NBA-FANTASY

Source material for the Draft Council (GONG league 423671879, 2026-27). Read
`README.md` for the data layout and its rules of engagement.

When the user asks "the council" anything, or uses `/council`, follow
`.claude/skills/council/SKILL.md`: first the non-voting researcher
(`council-researcher`) searches the web and writes a sourced briefing to
`docs/research/`, then nine persona agents (`council/members.json`,
`.claude/agents/council-*.md`) research `docs/` and `data/`, vote, and the
highest-voted answer is reported. Votes are counted by `council/tally.py`,
never by hand. Sessions are saved to `council/sessions/`.

When the user asks for the slump watch, who is underperforming, or uses
`/slump-watch`, follow `.claude/skills/slump-watch/SKILL.md`. Run
`council/slump_watch.py` and never compute its figures by hand. It refuses
to run while NBA games are live.

When the user asks for the injury watch, injury replacements, who to pick up
because of injuries, or uses `/injury-watch`, follow
`.claude/skills/injury-watch/SKILL.md`. Run `council/injury_watch.py`, then
add sourced research. It refuses to run while NBA games are live.

When the user asks for the news watch, what the news says, whether ESPN's
injury dates are right, role or minutes changes, rest days, or uses
`/news-watch`, follow `.claude/skills/news-watch/SKILL.md`. Run
`council/news_watch.py`, then research agents check every flag on the web.
It refuses to run while NBA games are live.

When the user asks for the trade watch, about NBA trades, who benefits from
a trade, or a traded player's new role, or uses `/trade-watch`, follow
`.claude/skills/trade-watch/SKILL.md`. Run `council/trade_watch.py`, then
research agents check each trade. It refuses to run while NBA games are live.

When the user asks to prepare for the matchup, who to stream, who to pick up
for particular days, or uses `/matchup`, follow
`.claude/skills/matchup/SKILL.md`. Run `council/matchup.py`, then add
research and a plan. It refuses to run while NBA games are live.

**Run all skills: two script rounds, research once.** Each skill's own steps
still apply; this sets the order:

1. `python council/espn_sync.py`.
2. Run `news_watch.py`, `trade_watch.py` and `slump_watch.py` side by side in
   one shell command (none of them reads the overrides).
3. One research round for those three reports: each flagged player once,
   however many reports flag him, with every agent spawned in one message.
4. Write the confirmed rows to `council/news_overrides.csv`. Then run
   `injury_watch.py` and `matchup.py` side by side (both read the overrides).
5. Research only what step 3 left open: new injury timelines and the top
   streamers. Then write the shortlist and the plan.
6. Build the run report once, and commit everything in one PR.

**Research once.** Never search the web again for a finding that a report
from the same run already holds: quote it with its link. A reported timeline
from the previous run carries forward with its link while it is under 24
hours old, unless ESPN's status or estimate has changed since or the reported
date has passed.

**Injury timelines, always.** Whenever a reply or a report names an injured
player, give the expected return next to the name:

- the reported timeline (team or beat source, linked) when one exists
- ESPN's estimate from `python council/injuries.py`, labelled *ESPN est.*

If nothing has been reported, say "no timetable reported" and still give
ESPN's estimate. Never list injured players by name alone.

**Rate beside every name, always.** Every reply, report, plan and ballot writes a
player's name with his rate in brackets right after it:

- `Zach Edey (27.0)`; a role rate with the plain rate inside: `Charles Bassey (33.9 ‡ (23.9))`;
  a small sample: `Kevin Porter Jr. (29.6 †)`.
- It goes with the name everywhere: prose, bullets, headings, table cells, calendar
  moves and steps ("Drop **Bassey (33.9 ‡ (23.9))** after his game @NO → add
  **Edey (27.0)**"). A bold name keeps the rate outside the bold in script output:
  `**Zach Edey** (27.0)`.
- The only exception is a table row that already shows that player's rate in a Rate column.
- The rate is the one the plans use, as a script prints it (`form.py`'s **Rate**, the
  report tables). Never compute it by hand. The scripts write names this way through
  `gamelog.named()`; a player with no rate (outside the pool) stands alone.

**Recent form, always: 7, 15 and 30 days.** Every player analysis (a reply,
a report, a plan, a council ballot) that judges a player gives their FP/g
over the last 7, 15 and 30 days, with games played, beside the season
average and ESPN's projection:

- The report scripts print them as `L7`, `L15` and `L30` columns. For any
  other player, run `python council/form.py "<name>" ...` (or `--ours`) and
  quote it. Never compute the windows by hand.
- When L7 is 5+ FP/g off the season average, say so and give the reason
  (minutes, role, injury, shooting), or say that none was found.
- State the sample: a window of 1 or 2 games is noise and is called that.
  Early in the season L15 and L30 equal the season average, and the scripts
  say so.
- **Games cut short** (`council/exits.py`) are dropped: under 60% of his
  usual minutes (15+), with an ejection, 5+ fouls, or leaving the floor for
  good before the 4th quarter outside a blowout (margin under 20). Nothing has
  to confirm it. Bad games and blowouts count. The scripts show such a window
  as **A → B**, B being the average without the game. Quote both.

**Small samples, always flagged.** When a player's rate or an average rests on
2 games or fewer (after any game cut short is dropped), say "small sample"
beside it, in every reply, report, plan and ballot. The scripts mark these
rates with **†** or "(small sample)". Example: Jalen Duren's rate rests on one
44-FP game after his 23 Oct exit (10 minutes, out in Q2) was dropped.

**The rate every plan uses** (v2, `council/gamelog.py`, used by `matchup.py`):

- each game this season, weighted half as much every 8 games back;
- plus last season, counted as 3 games: ESPN's projection stands in when last season
  has under 5 games or none (`gamelog.prior`; a 3-minute cameo is no prior);
- games cut short dropped;
- times the league exit trim (about 0.98), so that nobody is charged for
  his own exit and everyone pays the league's average cost of exits.

`form.py` prints it as **Rate**. Never compute it by hand. It was validated by
`council/rate_audit.py` against v1 (the old nested windows), whose rate stays
on each row as `wrate_v1` (docs/analysis/20261207-rate-v2-validation.md); the 5-game rule
for the prior is in docs/analysis/20261207-rate-prior.md.
Re-run `python council/rate_audit.py` in mid-January 2027 to re-tune it.

**Opponent factor: information only.** `matchup.py` shows each game's
**opponent factor** (`council/opponents.py`: what opponents score against
that team over their own averages, by position, shrunk toward even and
capped at ±15%) as `@WSH +6%`. `b2b` marks a back-to-back's second night.

- The factor stays out of projections, gains and plans until its audit
  (`python council/opponents.py --audit`) certifies it.
- The audit replays the season with only earlier games and tests the factor
  against what players actually scored. Every matchup header prints its
  verdict.
- `--opp` applies the factor as a what-if. Label any such figure as a what-if.

**ESPN's labels are not taken at face value.** Return dates, roles and rest
days that the news watch research confirms go into `council/news_overrides.csv`
(`return`, `sit`, `role`), one sourced row each, with a date it ends.
`matchup.py` applies them in place of ESPN's estimate and the rate:

- a **role rate** (FP per minute this season × the confirmed minutes) replaces the rate, marked **‡**;
- quote the role rate beside the rate;
- never add a row without a linked source, and remove expired rows.

**Plans and scenarios: a calendar, left to right.** Whenever a reply, report or
plan lays out moves or compares scenarios, use a table with one column per
remaining US game day, in date order:

- Each move goes in the column of the US day its added player first counts.
  Write it as an instruction that names the game: **"Drop Lopez after his game
  vs NO → add Powell"**. When the dropped player has no game before the move,
  write **"Drop Buzelis now (no game until Sat) → add Bassey"**. Never write a
  bare `Drop → Add`, and never "after Friday's game" without the opponent.
- Separate two moves on one day with `;`. Use `—` for a day with no move.
- Each day's header gives the US date and the add deadline in Melbourne time
  (that day's first tip-off).
- The last columns are the lineup projection and the final score.
- Below the table, list the steps for the chosen plan, two lines per move:
  "Drop **X** after his game at **OPP** ends (DAY, tip-off DAY TIME Melbourne)."
  and "Add **Y** before DEADLINE Melbourne, that day's first NBA tip-off." The
  added player's own tip-off is left out. Use the opponent ESPN's schedule
  shows (`@GS`, `vs NO`). The matchup skill sets the plan's headings.

| Plan | Fri 20 · adds by Sat 11:00 AM | Sat 21 · by Sun 5:00 AM | Sun 22 · by Mon 7:30 AM | Lineup | Final |
|---|---|---|---|---:|---|
| Murphy plays | Drop Gobert now (no game until Sun) → add Murphy | — | Drop Bey after his game @SAC → add Queta; drop Missi after his game vs NY → add Mara | 909.6 | about 1,810–1,575 |

**Add deadlines: the day's first tip-off.** ESPN locks this league's rosters
at the first NBA tip-off of each US day. A player added after that counts only
from the next day, even if his own game is later. Every plan and reply gives
that deadline (the *By* line in `matchup.py`), never the player's own tip-off.

**Adds left: only from `matchup.py`.** The weekly limit follows that week's
NBA game days, so a week with an empty day has 6. Quote the limit and the
adds used from the script's **Adds** line (`--next` for next week). Live
games don't change that line, so `--allow-live` is fine for it. Never
assume 7.

**ESPN is the source of truth for rosters.** `python council/espn_sync.py`
writes `council/roster.csv` and `council/taken.txt` to match the ESPN app:
adds, drops, IR moves and trades. Every skill runs it first. Commit what it
changes and name the moves it recorded in the reply. No confirmation from the
user is needed. When the user mentions a move, run the sync rather than
editing the file by hand. A planned move is not on ESPN, so it is not
recorded.

**Notes: what the user spots is kept.** When the user points out a finding worth
remembering, such as "Dieng scored 57 and 43 with Jaquez out", record it:

- Check it against the box scores first (`python council/gamelog.py "<player>"`),
  and state any confound, such as another starter out in the same games.
- Add it with `python council/notes.py add "<player>" --when-out "<teammate>"
  --note "..." --source "..."`. Leave out `--when-out` for a note that always
  applies, and add `--until` when it should lapse.
- Commit `council/notes.csv` and confirm the note in the reply.
- The injury watch, news watch, matchup and form reports print a **Notes**
  section. A note is *triggered* when its teammate is out: in ESPN's injury
  feed, any status, or held out by a news override.
- Quote every triggered note in the reply, and weigh it in shortlists, plans and
  research briefs.
- Remove a note (`notes.py list`, then `notes.py remove N`) when the user says
  it no longer holds.

**Pending trades never block a drop.** Never cite a pending trade offer as a
reason to keep a player or to avoid dropping one, in a reply, a report, a plan
or a ballot. Streaming plans treat players in pending offers like any other.

**Run report, always.** After any skill run, and once at the end of "run all
skills", run `python council/run_report.py`. It writes one HTML page for the run
in `docs/runs/`. The page shows the scoreboard, what changed since the last run
(roster, overrides, flags, suggested moves), the moves suggested then and now,
and every report of the run in full. It also rebuilds the archive. Then:

- commit `docs/runs/` with the reports;
- republish the archive page (link and steps in `docs/runs/README.md`):
  `docs/runs/viewer.html`, plus `runs/<run>.html` for the new run and the run
  before it;
- link the archive in the reply.
