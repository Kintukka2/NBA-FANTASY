#!/usr/bin/env python3
"""Matchup prep: the rest of this week, day by day, and the best streams for us.

Stdlib only and read-only against ESPN. It uses the same two cookies as
council/espn_sync.py. It reads our current matchup in league 423671879:
  - the score
  - both rosters
  - every remaining game
  - our adds used against the limit

For each remaining day, an exact optimiser fills the 10 starting slots (PG,
SG, SF, PF, C, G, F and 3 UTIL) from the players with a game. That gives each
team's projected total, the open slots each day, and the value of any roster
change. A streamer is worth the change in our optimised total, not his
average: a game on a day our slots are full adds nothing.

Rate per game (council/gamelog.py, v2): this season's games, each weighted
half as much every 8 games back, plus last season (ESPN's projection when last
season has under 5 games or none) counted as 3 games, times the league exit trim. Games cut
short (council/exits.py: an ejection, 5+ fouls, or leaving for good before the
4th outside a blowout, under 60% of usual minutes) are left out. A player with
no game yet is rated on last season, else the projection.
A player listed OUT is left out until ESPN's estimated return date.
Each player table shows FP/g over the last 7, 15 and 30 days, with the value
after an arrow when a game cut short is left out.

Matchups are taken as weeks running Monday to Sunday (US time), because
ESPN publishes no matchup calendar. --end overrides the last day, for
example in two-week playoff rounds.

Guards, as in slump_watch.py:
  - It refuses to run while NBA games are live. --allow-live overrides this.
  - Every season average must re-score with scripts/league_scoring.py to
    ESPN's total.

Usage:
  python council/matchup.py                              # drop candidate: our lowest-rate player
  python council/matchup.py --drop "Payton Pritchard"    # the slot we stream with
  python council/matchup.py --drop "Payton Pritchard" "Paul Reed" --out docs/analysis/20261027-matchup2.md
  python council/matchup.py --rotate "Payton Pritchard" "Fred VanVleet@2026-10-29"   # two slots, VanVleet's from Thu
  python council/matchup.py --next --rotate "Fred VanVleet"   # next week's matchup, from Monday
  python council/matchup.py --next --swap "A=B" --preload --rotate "C"   # next week, A swapped with this week's adds
"""
import argparse
import datetime as dt
import itertools
import sys
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from injuries import injuries as injury_feed  # noqa: E402
from gamelog import FIXED, named, rate_tag, rate_text, totals_note  # noqa: E402
from injury_watch import LOG_NOTES, box, player_pool  # noqa: E402
from news_watch import overrides as news_overrides, role_rate  # noqa: E402
from opponents import audit as opponent_audit, audit_line, compute as opponent_compute, game_factor, load_games, pct  # noqa: E402
from slump_watch import (ET, FANTASY, LEAGUE, TEAM_ID, WINDOWS, get, live_games, signed, write_report,  # noqa: E402
                         window_cells, windows_note)

SLOTS = (0, 1, 2, 3, 4, 5, 6, 11, 11, 11)  # PG SG SF PF C G F UTIL UTIL UTIL
FITS = {"PG": {0, 5, 11}, "SG": {1, 5, 11}, "SF": {2, 6, 11}, "PF": {3, 6, 11}, "C": {4, 11}}
IR_SLOT = 13


def rate(r):
    if "rate" in r:  # a what-if override (--rotate's break-even search)
        return r["rate"]
    if r.get("role_rate") is not None:  # council/news_overrides.csv: a role the news watch confirmed
        return r["role_rate"]
    if r.get("wrate") is not None:  # council/gamelog.py: the v2 rate
        return r["wrate"]
    cur, other = r["current"], (r["last"] or r["projected"] or {}).get("fpg")
    if cur and cur["gp"] >= 3:
        return 0.7 * cur["fpg"] + 0.3 * (cur["fpg"] if other is None else other)
    if cur:
        return 0.5 * cur["fpg"] + 0.5 * (cur["fpg"] if other is None else other)
    return other or 0.0


def nm(r, name=None, bold=False):
    """The name with the rate attached (CLAUDE.md): 'Zach Edey (27.0)', '**Zach Edey** (27.0)' with bold."""
    v2 = r.get("wrate") is not None or r.get("role_rate") is not None
    return named(r, name, None if v2 else rate(r), bold)


def tag(r):
    """The rate tag nm() writes beside the name: '27.0', '33.9 ‡ (23.9)', '29.6 †'."""
    return rate_tag(r, None if r.get("wrate") is not None or r.get("role_rate") is not None else rate(r))


def slots_for(r):
    fits = [FITS[p] for p in (r["pos"] or "").split("/") if p in FITS]
    return frozenset(set().union(*fits)) if fits else frozenset({11})


@lru_cache(maxsize=200_000)  # bounded: a three-slot --rotate visits millions of lineups and ran out of memory
def best_lineup(players):
    """Highest total rate the 10 slots can hold. players: tuple of (rate, frozenset of slots)."""
    @lru_cache(maxsize=None)
    def fill(i, used):
        if i == len(SLOTS):
            return 0.0
        top = fill(i + 1, used)
        for j, (value, fits) in enumerate(players):
            if not used >> j & 1 and SLOTS[i] in fits:
                top = max(top, value + fill(i + 1, used | 1 << j))
        return top
    return fill(0, 0)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--drop", nargs="*", default=None, metavar="NAME",
                    help="our players to test as the streaming slot (default: our lowest-rate player)")
    ap.add_argument("--top", type=int, default=12, help="streamers listed per drop candidate (default 12)")
    ap.add_argument("--min-minutes", type=float, default=12, help="current minutes a streamer needs (default 12)")
    ap.add_argument("--tz", default="Australia/Melbourne", help="second time zone shown beside ET")
    ap.add_argument("--end", help="last day of the matchup, YYYY-MM-DD (US date); default: this Sunday")
    ap.add_argument("--out", help="write the report here instead of stdout")
    ap.add_argument("--rotate", nargs="+", metavar="NAME[@YYYY-MM-DD]",
                    help="our flexible slots: the best sequence of streamers through them for the rest of the week. "
                         "A date is the first US day the slot may change (default: the first day his game hasn't started)")
    ap.add_argument("--sit", nargs="+", default=[], metavar="NAME@YYYY-MM-DD",
                    help="treat a player as not playing on that US date, e.g. a planned rest on a back-to-back")
    ap.add_argument("--swap", nargs="+", default=[], metavar="OUT=IN",
                    help="what-if: our roster with OUT replaced by IN, e.g. a planned add or waiver claim")
    ap.add_argument("--from", dest="start", metavar="YYYY-MM-DD",
                    help="count only days from this US date, e.g. what each player is worth after a claim processes")
    ap.add_argument("--pool", type=int, default=14, help="free agents --rotate considers (default 14, plus each day's top 3)")
    ap.add_argument("--beam", type=int, default=80, help="with 3+ --rotate slots, slot line-ups kept per add count each "
                    "day (default 80); 1-2 slots are searched exactly")
    ap.add_argument("--returning", action="store_true",
                    help="also consider injured free agents who have not played this season, from ESPN's estimated "
                         "return, rated on last season (or the projection)")
    ap.add_argument("--next", action="store_true",
                    help="prepare for next week's matchup (its opponent and its Monday to Sunday) instead of this one")
    ap.add_argument("--opp", action="store_true", help="what-if: value each game at the rate x the opponent factor "
                    "(council/opponents.py). Off by default until its audit certifies it")
    ap.add_argument("--game", nargs="+", default=[], metavar="AWAY@HOME:YYYY-MM-DD",
                    help="what-if: a game ESPN's schedule does not list yet, e.g. an NBA Cup semifinal once the "
                         "quarterfinals are known (ESPN abbreviations, US date; tip-off taken as 7:00 PM ET)")
    ap.add_argument("--allow-live", action="store_true", help="run even while games are in progress")
    ap.add_argument("--preload", action="store_true",
                    help="with --next and --swap: the swaps are adds made before next week starts, with this "
                         "week's leftover adds, so they do not count against next week's limit")
    args = ap.parse_args()
    if args.preload and not (args.next and args.swap):
        ap.error("--preload needs --next and --swap")
    charged = 0 if args.preload else len(args.swap)  # swaps that use this matchup's adds
    local = ZoneInfo(args.tz)

    live = live_games()
    if live and not args.allow_live:
        sys.exit("Games in progress, so ESPN's averages include half-played games:\n  "
                 + "\n  ".join(live) + "\nRun again once they are final, or pass --allow-live.")

    now = dt.datetime.now(dt.timezone.utc)
    pool, mismatches = player_pool()
    if mismatches:
        sys.exit("league_scoring.py no longer reproduces ESPN:\n  " + "\n  ".join(mismatches[:20]))
    feed = injury_feed()
    league = get(f"{LEAGUE}?view=mTeam&view=mRoster&view=mMatchupScore&view=mSettings&view=mStatus", cookies=True)
    teams = {t["id"]: t for t in league["teams"]}

    pro_teams = get(f"{FANTASY}?view=proTeamSchedules_wl")["settings"]["proTeams"]
    abbrev = {t["id"]: t["abbrev"] for t in pro_teams}
    tips = {}  # (pro team, period) -> tip-off (UTC)
    first = {}  # period -> first tip-off
    tipped = {}  # pro team -> ids of games that have tipped
    vs_team = {}  # (pro team, period) -> (opponent, at home)
    for t in pro_teams:
        for p, gs in t.get("proGamesByScoringPeriod", {}).items():
            for g in gs:
                when = dt.datetime.fromtimestamp(g["date"] / 1000, dt.timezone.utc)
                tips[(t["id"], int(p))] = when
                home = g.get("homeProTeamId") == t["id"]
                vs_team[(t["id"], int(p))] = (g.get("awayProTeamId") if home else g.get("homeProTeamId"), home)
                if when <= now:
                    tipped.setdefault(t["id"], []).append(g["id"])
                first[int(p)] = min(first.get(int(p), when), when)
    by_abbrev = {a.upper(): i for i, a in abbrev.items()}
    p0 = min(first)  # scoring periods are consecutive US days, game or not
    for spec in args.game:  # what-if: a game the schedule does not list yet (an NBA Cup semifinal)
        try:
            teams_part, day = spec.split(":")
            away, home = (by_abbrev[x.strip().upper()] for x in teams_part.split("@"))
            day = dt.date.fromisoformat(day)
        except (ValueError, KeyError):
            sys.exit(f"--game {spec}: use AWAY@HOME:YYYY-MM-DD with ESPN's abbreviations, e.g. PHI@DET:2026-12-08")
        p = p0 + (day - first[p0].astimezone(ET).date()).days
        when = dt.datetime.combine(day, dt.time(19), ET).astimezone(dt.timezone.utc)
        for tid, opp, at_home in ((away, home, False), (home, away, True)):
            if (tid, p) in tips:
                sys.exit(f"--game {spec}: {abbrev[tid]} already plays on {day}")
            tips[(tid, p)], vs_team[(tid, p)] = when, (opp, at_home)
        first[p] = min(first.get(p, when), when)
    today = now.astimezone(ET).date()
    news = news_overrides(today)  # council/news_overrides.csv: what the news watch research confirmed
    by_name = {r["player"].lower(): r for r in pool.values()}
    unknown = [n for n in news if n not in by_name]
    for n, o in news.items():
        if "role" in o and n in by_name:
            r = by_name[n]
            r["plain_rate"] = rate(r)  # his rate once the role row ends
            r["role_until"] = max(dt.date.fromisoformat(x["until"]) for x in o["rows"] if x["kind"] == "role")
            r["role_rate"] = role_rate(r, o["role"])
    team_id = {a.upper(): i for i, a in abbrev.items()}
    for n, o in news.items():
        if "team" in o and n in by_name:  # traded: ESPN's fantasy feed still has his old team
            if o["team"] not in team_id:
                sys.exit(f"news_overrides.csv: {n}: unknown team {o['team']} (use ESPN's abbreviation, e.g. NO)")
            r = by_name[n]
            if r["pro"] != team_id[o["team"]]:
                r["old_pro"], r["pro"] = r["pro"], team_id[o["team"]]
    monday = today - dt.timedelta(days=today.weekday()) + dt.timedelta(days=7 if args.next else 0)
    end = dt.date.fromisoformat(args.end) if args.end else monday + dt.timedelta(days=6)
    in_matchup = [p for p, w in first.items() if monday <= w.astimezone(ET).date() <= end]
    # ESPN rolls currentMatchupPeriod over hours after a week's last game, so
    # count weeks from the week of its latest scoring period instead.
    matchup = league["status"]["currentMatchupPeriod"]
    latest = first.get(league["status"].get("latestScoringPeriod"))
    if latest:
        latest_day = latest.astimezone(ET).date()
        matchup += (monday - (latest_day - dt.timedelta(days=latest_day.weekday()))).days // 7
    else:
        matchup += 1 if args.next else 0
    game = next(m for m in league["schedule"] if m["matchupPeriodId"] == matchup
                and TEAM_ID in (m["home"]["teamId"], m["away"]["teamId"]))
    us, them = (game["home"], game["away"]) if game["home"]["teamId"] == TEAM_ID else (game["away"], game["home"])
    opp = them["teamId"]
    days = sorted(p for p in in_matchup if any(w > now for (tid, q), w in tips.items() if q == p))
    if args.start:
        days = [p for p in days if first[p].astimezone(ET).date() >= dt.date.fromisoformat(args.start)]
    if not days:
        sys.exit("No games left in this matchup.")
    if days[0] > league.get("scoringPeriodId", days[0]):  # rosters as ESPN will field them on the first day ahead, moves already made included
        for t in get(f"{LEAGUE}?view=mRoster&scoringPeriodId={days[0]}", cookies=True)["teams"]:
            teams[t["id"]]["roster"] = t["roster"]
    label = lambda p: (f'{first[p].astimezone(ET):%a %d %b}', f'{first[p].astimezone(local):%a %d}')

    sits_out = set()
    for spec in args.sit:
        name, _, when = spec.rpartition("@")
        sits_out.add((name.strip().lower(), dt.date.fromisoformat(when)))

    def plays(r, p):
        day = first[p].astimezone(ET).date()
        if (r["pro"], p) not in tips or (r["player"].lower(), day) in sits_out:
            return False
        o = news.get(r["player"].lower())
        if o and day in o["sit"]:
            return False
        if o and "return" in o:  # the researched return replaces ESPN's estimate and label
            return day >= o["return"]
        i = feed.get(r["id"])
        if i and i["status"].lower() == "out":
            return bool(i["return"]) and i["return"] <= first[p].astimezone(ET).date()
        return True

    season_games = load_games(now)
    fac = opponent_compute(season_games, pool)  # council/opponents.py: shown beside each game
    opp_audit = opponent_audit(pool, season_games)  # replayed against real results; certifies the factor or not
    played_on = {}  # pro team -> ET dates it plays
    for (tid, q), when in tips.items():
        played_on.setdefault(tid, set()).add(when.astimezone(ET).date())

    def factor(r, p):
        return game_factor(fac, vs_team.get((r["pro"], p), (None, True))[0], r["pos"])

    def value(r, p):
        """A player's expected FP in his game on day p: his rate (times the opponent factor with --opp).
        A role rate counts only for games on or before its row's 'until' date; later games use the rate."""
        v = rate(r)
        if "rate" not in r and r.get("role_rate") is not None and first[p].astimezone(ET).date() > r["role_until"]:
            v = r["plain_rate"]
        return v * factor(r, p) if args.opp else v

    def second_night(tid, p):
        return (tid, p) in tips and tips[(tid, p)].astimezone(ET).date() - dt.timedelta(days=1) in played_on.get(tid, ())

    def vs(r, p):
        """'@WSH +6%' (with ' b2b' on a back-to-back's second night) for a player's game on day p."""
        opp, home = vs_team.get((r["pro"], p), (None, True))
        return (f'{"" if home else "@"}{abbrev.get(opp, "?")}' + (f" {pct(factor(r, p))}" if fac else "")
                + (" b2b" if second_night(r["pro"], p) else ""))

    def total(roster, p):
        return best_lineup(tuple(sorted((value(r, p), slots_for(r)) for r in roster if plays(r, p))))

    def roster(tid):
        return [pool[e["playerPoolEntry"]["player"]["id"]] for e in teams[tid]["roster"]["entries"]
                if e["lineupSlotId"] != IR_SLOT and e["playerPoolEntry"]["player"]["id"] in pool]

    ours, theirs = roster(TEAM_ID), roster(opp)
    for spec in args.swap:
        name_out, _, name_in = spec.partition("=")
        gone = next((r for r in ours if r["player"].lower() == name_out.strip().lower()), None)
        new = next((r for r in pool.values() if r["player"].lower() == name_in.strip().lower()), None)
        if gone is None or new is None:
            sys.exit(f"--swap {spec}: " + (f"{name_out} is not on our active roster" if gone is None
                                           else f"{name_in} is not in the player pool"))
        ours = [new if r is gone else r for r in ours]
    ir = [nm(pool[e["playerPoolEntry"]["player"]["id"]]) if e["playerPoolEntry"]["player"]["id"] in pool
          else e["playerPoolEntry"]["player"]["fullName"]
          for e in teams[TEAM_ID]["roster"]["entries"] if e["lineupSlotId"] == IR_SLOT]
    ours_by = {p: total(ours, p) for p in days}

    # A game that has already tipped can't be gained or lost by a roster move:
    # the dropped player keeps it, and a streamer added now can't get it.
    # ESPN won't drop a player once his game has started, so while the drop
    # candidate is locked, no streamer can arrive that day either.
    started = lambda r, p: (r["pro"], p) in tips and tips[(r["pro"], p)] <= now
    # This league's rosters also lock at the first tip-off of each US day
    # (mSettings rosterLocktimeType FIRSTGAME_SCORINGPERIOD): a player added
    # after it counts only from the next day, and a player dropped after it
    # keeps that day. Checked against the transaction log: an add at 4:51 PM ET
    # on 31 Oct, after the 3 PM first tip and before the player's 7 PM game,
    # was not on that team's roster that day. Roster moves use `locked`;
    # projecting games not yet tipped still uses `started`.
    day_lock = league["settings"]["rosterSettings"].get("rosterLocktimeType") == "FIRSTGAME_SCORINGPERIOD"
    locked = lambda r, p: started(r, p) or (day_lock and p in first and first[p] <= now)
    deadline = lambda p, rs: first[p] if day_lock else min(tips[(r["pro"], p)] for r in rs if (r["pro"], p) in tips)
    # ESPN moves a day's points into totalPoints only when the scoring period
    # rolls over, hours after its last game; totalPointsLive has them at once.
    # Games that have tipped are in that score, so only the rest is projected.
    score_us = us.get("totalPointsLive", us.get("totalPoints", 0))
    score_them = them.get("totalPointsLive", them.get("totalPoints", 0))
    left = lambda roster, p: total(roster, p) - total([r for r in roster if started(r, p)], p)
    rem_us = {p: left(ours, p) for p in days}
    rem_them = {p: left(theirs, p) for p in days}

    acq = league["settings"]["acquisitionSettings"]
    per = acq.get("matchupAcquisitionLimit", -1)
    limit = (per * len(in_matchup) if acq.get("matchupLimitPerScoringPeriod") else per) if per >= 0 else None
    used = (teams[TEAM_ID].get("transactionCounter") or {}).get("matchupAcquisitionTotals", {}).get(str(matchup), 0)
    # The adds behind that count, from ESPN's transaction log: our executed free-agent and waiver adds whose
    # scoring period is in this matchup (the run page shows them on the used pips).
    add_log = []
    named_log = lambda n, r: f"{n} ({r})" if r else n
    if used and not args.next:
        who = lambda i: (pool[i]["player"], tag(pool[i])) if i in pool else (f"player {i}", "")
        for t in sorted(get(f"{LEAGUE}?view=mTransactions2", cookies=True).get("transactions", []),
                        key=lambda t: t.get("proposedDate") or 0):
            if (t.get("teamId") != TEAM_ID or t.get("status") != "EXECUTED" or t.get("type") not in ("FREEAGENT", "WAIVER")
                    or t.get("scoringPeriodId") not in in_matchup):
                continue
            drops = [who(i["playerId"]) for i in t.get("items", []) if i.get("type") == "DROP"]
            made = dt.datetime.fromtimestamp(t["proposedDate"] / 1000, local) if t.get("proposedDate") else None
            for i in t.get("items", []):
                if i.get("type") == "ADD":
                    (a_, a_r), (d_, d_r) = who(i["playerId"]), (drops[0] if drops else ("", ""))
                    # ESPN files the move under the day it was made; under the day lock it counts from the next
                    # day whose first tip-off is still ahead of it (Pritchard, added during Mon 7's games: Tue 8).
                    p_ = next((q for q in sorted(in_matchup) if made and first[q] > made), t["scoringPeriodId"]) \
                        if day_lock else t["scoringPeriodId"]
                    add_log.append({"day": f'{first[p_].astimezone(ET):%a %d %b}', "add": a_,
                                    "add_rate": a_r, "drop": d_, "drop_rate": d_r,
                                    "how": "waivers" if t["type"] == "WAIVER" else "free agent",
                                    "made_mel": f"{made:%a %d %b, %I:%M %p}".replace(" 0", " ") if made else ""})

    names = {r["player"].lower(): r for r in ours}
    drops = ([names[n.lower()] for n in args.drop if n.lower() in names] if args.drop
             else [min(ours, key=rate)])
    missing = [n for n in (args.drop or []) if n.lower() not in names]
    if missing:
        sys.exit("Not on our active roster: " + ", ".join(missing))

    fa = [r for r in pool.values() if r["league"] == "FREEAGENT" and all(r is not o for o in ours)  # --swap may add one
          and ((r["current"] and r["current"]["min"] >= args.min_minutes)
               or (args.returning and not r["current"] and r["id"] in feed and (r["last"] or r["projected"])))]
    fmt = lambda x: "—" if x is None else f"{x:.1f}"
    def news_note(r):
        """What council/news_overrides.csv says about this player, or ''."""
        o = news.get(r["player"].lower())
        if not o:
            return ""
        bits = ([f'news: traded to {o["team"]}'] if "team" in o else []) + \
               ([f'news: back {o["return"]:%d %b}'] if "return" in o else []) + \
               (["news: sits " + ", ".join(f"{d:%d %b}" for d in sorted(o["sit"]))] if o["sit"] else [])
        if "role" in o and r.get("role_rate") is not None:
            bits.append(f'news: {o["role"]:g} min through {r["role_until"]:%d %b}, role rate {r["role_rate"]:.1f} ‡ '
                        f'(rate {r.get("wrate") or 0:.1f})')
        return "; ".join(bits)

    espn_est = lambda r: (f'{feed[r["id"]]["status"].lower()}, ESPN est. {feed[r["id"]]["return"]:%d %b}'
                          if r["id"] in feed and feed[r["id"]]["return"] else
                          (feed[r["id"]]["status"].lower() if r["id"] in feed else ""))
    est = lambda r: "; ".join(x for x in (espn_est(r), news_note(r)) if x)
    mark = lambda r, p: "x" + ("+" if factor(r, p) >= 1.05 else "−" if factor(r, p) <= 0.95 else "")
    grid = lambda r: " | ".join(mark(r, p) if plays(r, p) else ("o" if (r["pro"], p) in tips else "") for p in days)
    line = lambda r: (f'{r["current"]["gp"]}, {r["current"]["min"]:.1f}, {r["current"]["fpg"]:.1f}'
                      if r["current"] else "—")
    form = lambda r: ", ".join(f"{label_} {cell}" for label_, cell in zip(WINDOWS.values(), window_cells(r)))
    owner = lambda r: teams[r["owner"]]["name"].strip() if r.get("owner") else ""

    @lru_cache(maxsize=None)
    def team_boxes(tid):
        with ThreadPoolExecutor(8) as ex:
            return tuple(b["lines"].get(str(tid), {}) for b in ex.map(box, tipped.get(tid, [])))

    def starts(r):
        """Games started of games played this season, from ESPN's box scores."""
        games = [g[str(r["id"])] for t in {r["pro"], r.get("old_pro", r["pro"])} for g in team_boxes(t) if str(r["id"]) in g]
        return f'{sum(g[2] for g in games)} of {len(games)}' if games else "—"

    out = [f"# Matchup {matchup}: {teams[TEAM_ID]['name'].strip()} vs {teams[opp]['name'].strip()}", "",
           f"- Generated {now:%Y-%m-%d %H:%M} UTC by `council/matchup.py`. This is **a report, not a council verdict**.",
           (f"- **Next week's matchup** (`--next`): not started. It runs {monday:%a %d %b} to {end:%a %d %b} "
            f"(US dates), {len(days)} game days." if args.next else
            f"- **Score:** {score_us:.0f} to {score_them:.0f} "
            f"({'up' if score_us >= score_them else 'down'} "
            f"{abs(score_us - score_them):.0f}), every finished game included. The matchup runs {monday:%a %d %b} to "
            f"{end:%a %d %b} (US dates), with {len(days)} days left."),
           f"- **Adds:** {used} used this matchup"
           + (f" of {limit:g}, so **{limit - used:g} left**." if limit is not None else ", no limit.")
           + (" Used: " + "; ".join(f'{x["day"]}, {named_log(x["add"], x["add_rate"])}'
                                    + (f' for {named_log(x["drop"], x["drop_rate"])}' if x["drop"] else "")
                                    + f' ({x["how"]})' for x in add_log) + "." if add_log else "")
           + (f" The what-if swap{'s are' if len(args.swap) > 1 else ' is a'} pre-load{'s' if len(args.swap) > 1 else ''} "
              f"made before this matchup starts, with last week's adds (`--preload`), so all "
              f"**{limit - used:g}** stay for the plan below."
              if args.preload and limit is not None else
              f" The what-if swap{'s' if len(args.swap) > 1 else ''} use{'' if len(args.swap) > 1 else 's'} "
              f"{len(args.swap)} of them, leaving **{limit - used - len(args.swap):g}** for the plan below."
              if args.swap and limit is not None else "")
           + " Free agents arrive at once; waiver players take 24 hours.",
           f"- **Method:** an exact optimiser fills the 10 starting slots each day. **Rate** per game "
           f"(`council/gamelog.py`, v2): {rate_text()}. "
           + ("**What-if (`--opp`):** each game is worth the rate × the **opponent factor** at the player's "
              "positions (`council/opponents.py`), which its audit has not certified. "
              if args.opp else "Each game is valued at the plain rate. The **opponent factor** beside each game "
              "(`@WSH +6%`: what opponents score against that team over their own averages, by position, shrunk "
              "toward even and capped at ±15%) is for information only, and stays out of the projections until "
              "its audit certifies it. ")
           + "`b2b` marks a back-to-back's second night. "
           + "A player "
           f"listed OUT is left out until ESPN's estimated return, unless `council/news_overrides.csv` sets another. Streamers need {args.min_minutes:g}+ minutes this season.",
           f"- **Checks:** {'**games were live** (--allow-live)' if live else 'no NBA game was in progress'}. "
           f"All {len(pool)} pool players' current, L7, L15, L30, projected and 2026 averages re-score with "
           "`scripts/league_scoring.py` (0 mismatches).",
           windows_note(ours + theirs + fa),
           f"- {audit_line(opp_audit)}",
           "- **† Small sample:** the player's rate rests on 2 games or fewer this season (after any game cut "
           "short is left out), so it can swing far from his true level.",
           *([f"- **News overrides** (`council/news_overrides.csv`, confirmed by the news watch research), applied "
              "in place of ESPN's label and the rate: " + "; ".join(
                  f'{nm(by_name[n])}: {news_note(by_name[n])}' for n in news if n in by_name)
              + ". **‡** marks a role rate (FP per minute this season × the confirmed minutes)."
              + (f" Not in the player pool, so ignored: {', '.join(unknown)}." if unknown else "")]
             if news else []),
           *([f"- **Game logs:** {len(LOG_NOTES)} pool players' box-score logs do not match ESPN's season "
              "splits; their windows keep ESPN's averages, with no game left out."] if LOG_NOTES else []),
           *([totals_note()] if totals_note() else []),
           *([f"- **Stale ESPN windows:** {len(FIXED)} L7/L15/L30 windows (injured players who have not played "
              "in them) are taken from the box scores instead of ESPN's split."] if FIXED else []),
           f"- Times are ET and {args.tz.split('/')[-1].replace('_', ' ')}."]
    out += ([f"- **What-if:** treated as sitting: {', '.join(args.sit)}."] if args.sit else [])
    out += ([f"- **What-if:** games ESPN's schedule does not list yet: {', '.join(args.game)}. Tip-off and the add "
             "deadline are taken as 7:00 PM ET that day until the time is set."] if args.game else [])
    out += ([f"- **Returning players** (`--returning`): injured free agents yet to play this season are included "
             "from ESPN's estimated return, rated on last season (or the projection). ESPN's estimate is often early."]
            if args.returning else [])
    out += ([f"- **What-if:** roster swaps {', '.join(s.replace('=', ' → ') for s in args.swap)}."] if args.swap else [])
    out += ([f"- **From {args.start}:** only days from this US date are counted."] if args.start else []) + [""]

    loc = lambda when: f"{when.astimezone(local):%a %d %I:%M%p}"  # 'Wed 09 11:00AM', as the tip-off list writes it
    unsign = lambda v: signed(v, True).replace("\u2212", "-")
    data = {  # the figures council/run_report.py reads (<report>.json)
        "title": f"Matchup {matchup}: {teams[TEAM_ID]['name'].strip()} vs {teams[opp]['name'].strip()}",
        "opponent": teams[opp]["name"].strip(), "score": None if args.next else [round(score_us), round(score_them)],
        "adds": None if limit is None else {"used": int(used), "limit": int(limit), "left": int(limit - used),
                                            "log": add_log},
        "swaps": [s.replace("=", " → ") for s in args.swap], "projection": None, "best": None, "moves": [],
        "holding": None, "lines": [], "days": [], "week": [], "streamers": {},
        "locks": {f"{first[p].astimezone(ET):%a %d}": loc(first[p]) for p in days} if day_lock else {},
        "tips": {}, "ours": [], "theirs": []}
    if args.swap and not args.preload and limit is not None:
        data["adds"]["plan"] = int(limit - used - len(args.swap))
    mentioned = {r["id"]: r for r in ours + theirs + [pool[e["playerPoolEntry"]["player"]["id"]]  # their rates go to the run page
                 for e in teams[TEAM_ID]["roster"]["entries"] if e["playerPoolEntry"]["player"]["id"] in pool]}

    import notes as notebook  # council/notes.csv: findings the user recorded
    absent_map = notebook.absent_from(feed, news, today)
    norm_r = {notebook.norm(r["player"]): r for r in pool.values()}
    def note_tag(n):
        r = norm_r.get(notebook.norm(n))
        if not r:
            return ""
        who = "us" if r.get("owner") == TEAM_ID else (owner(r) or ("free agent" if r["league"] == "FREEAGENT" else "waivers"))
        return f'{abbrev.get(r["pro"], "")}, {who}'
    rate_of = lambda n: (lambda r: rate_tag(r, None if r.get("wrate") is not None or r.get("role_rate") is not None
                                            else rate(r)) if r else "")(norm_r.get(notebook.norm(n)))
    out += notebook.section(notebook.load(today), [r["player"] for r in ours + theirs + fa], absent_map, note_tag,
                            rate_of=rate_of)

    out += ["## The rest of the week", "",
            "Lineups count only games that have not tipped; the rest are in the score.", "",
            f"| Day (US) | {args.tz.split('/')[-1]} | Ours playing | Open slots | Our lineup | Theirs playing | Their lineup |",
            "|---|---|---:|---:|---:|---:|---:|"]
    for p in days:
        n_us = sum(plays(r, p) for r in ours)
        n_them = sum(plays(r, p) for r in theirs)
        a, b = label(p)
        out.append(f"| {a} | {b} | {n_us} | {max(0, len(SLOTS) - n_us)}{' (overfull)' if n_us > len(SLOTS) else ''} | "
                   f"{rem_us[p]:.0f} | {n_them} | {rem_them[p]:.0f} |")
        data["week"].append({"day": a, "mel": b, "ours_n": n_us, "open": max(0, len(SLOTS) - n_us),
                             "overfull": n_us > len(SLOTS), "our_lineup": round(rem_us[p]), "theirs_n": n_them,
                             "their_lineup": round(rem_them[p])})
    rest_us, rest_them = sum(rem_us.values()), sum(rem_them.values())
    if not args.start:
        data["projection"] = [round(score_us + rest_us), round(score_them + rest_them)]
    out += ["", (f"**Projection from {args.start}:** {rest_us:.0f} for us and {rest_them:.0f} for them." if args.start else
                 f"**Projection:** {rest_us:.0f} more for us and {rest_them:.0f} for them, for a final of "
                 f"**{score_us + rest_us:.0f} to {score_them + rest_them:.0f}**."), ""]

    head = "| Player | NBA | Rate | L7 | L15 | L30 | " + " | ".join(label(p)[0][:6] for p in days) + " | Status |"
    rule = "|---|---|---:|---:|---:|---:|" + ":-:|" * len(days) + "---|"
    out += ["## Our roster", "", "x = plays (x+ a soft opponent, x− a tough one: 5%+ either way, "
            + ("in the projection with `--opp`" if args.opp else "for information only") + "), "
            "o = has a game but is listed out.", "", head, rule]
    out += [f'| {r["player"]} | {abbrev.get(r["pro"])} | {rate(r):.1f}{" †" if r.get("small") else ""}{" ‡" if r.get("role_rate") is not None else ""} | ' + " | ".join(window_cells(r))
            + f' | {grid(r)} | {est(r)} |'
            for r in sorted(ours, key=rate, reverse=True)]
    if ir:
        out += ["", f"IR: {', '.join(ir)} (cannot score while in the IR slot)."]
    out += ["", "What each player adds this week: our lineup total with him, minus without him. Low numbers "
            "mean his games fall on days we are already full.", "",
            "| Player | Adds this week |", "|---|---:|"]
    adds = {nm(r): sum(ours_by[p] - total([x for x in ours if x is not r], p) for p in days) for r in ours}
    out += [f"| {n} | {v:.1f} |" for n, v in sorted(adds.items(), key=lambda kv: kv[1])]
    cell = lambda r, p: mark(r, p) if plays(r, p) else ("o" if (r["pro"], p) in tips else "")
    for side, roster_ in (("ours", ours), ("theirs", theirs)):
        data[side] = [{"player": r["player"], "rate": f'{rate(r):.1f}{" †" if r.get("small") else ""}'
                       f'{" ‡" if r.get("role_rate") is not None else ""}', "team": abbrev.get(r["pro"]),
                       "days": {label(p)[0][:6]: cell(r, p) for p in days if cell(r, p)}, "status": est(r)}
                      for r in sorted(roster_, key=rate, reverse=True)]
    out += ["", f"## {teams[opp]['name'].strip()}", "", head, rule]
    out += [f'| {r["player"]} | {abbrev.get(r["pro"])} | {rate(r):.1f}{" †" if r.get("small") else ""}{" ‡" if r.get("role_rate") is not None else ""} | ' + " | ".join(window_cells(r))
            + f' | {grid(r)} | {est(r)} |'
            for r in sorted(theirs, key=rate, reverse=True)]
    out.append("")

    shown = set()
    for d in drops:
        base = [r for r in ours if r is not d]
        stays = lambda p: ours if locked(d, p) else base
        base_by = {p: total(stays(p), p) for p in days}
        keep = {p: ours_by[p] - base_by[p] for p in days}
        gain = {}
        for x in fa:
            m = {p: (total(stays(p) + [x], p) - base_by[p])
                 if plays(x, p) and not locked(x, p) and not locked(d, p) else 0.0 for p in days}
            if sum(m.values()) > 0:
                gain[x["id"]] = (x, m)
        ranked = sorted(gain.values(), key=lambda g: -sum(g[1].values()))
        out += [f"## Streaming the slot of {nm(d)}", "",
                f"Keeping {nm(d)} ({abbrev.get(d['pro'])}) is worth **{sum(keep.values()):.1f}** this week: "
                + ", ".join(f"{label(p)[0][:6]} {keep[p]:.0f}" for p in days if (d['pro'], p) in tips) + ".", "",
                "### One add, now", "",
                "| Free agent | NBA | Games | Now: GP, min, FP/g | L7 | L15 | L30 | Started | 2026 FP/g | Owned | vs keeping |",
                "|---|---|---|---|---:|---:|---:|---|---:|---:|---:|"]
        for x, m in ranked[:args.top]:
            shown.add(x["pro"])
            mentioned[x["id"]] = x
            gd = ", ".join(f"{label(p)[0][:3]} {vs(x, p)}" for p in days
                           if plays(x, p) and not locked(x, p) and not locked(d, p))
            out.append(f'| {nm(x, bold=True)}{" (" + est(x) + ")" if est(x) else ""}{" small sample" if x.get("small") else ""} | {abbrev.get(x["pro"])} | {gd} | '
                       f'{line(x)} | ' + " | ".join(window_cells(x)) + f' | {starts(x)} | '
                       f'{fmt(x["last"] and x["last"]["fpg"])} | {x["owned"]:.0f}% | '
                       f'**{signed(sum(m.values()) - sum(keep.values()), True)}** |')
        out += ["", "### Best streamer each day", "",
                "If the slot turns over daily, these are the best adds for each day alone.", ""]
        for p in days:
            top = sorted(gain.values(), key=lambda g: -g[1][p])[:4]
            mentioned.update((x["id"], x) for x, m in top if m[p] > 0.5)
            if d is drops[0]:
                data["streamers"][label(p)[0]] = [{"name": x["player"], "rate": tag(x), "team": abbrev.get(x["pro"]),
                                                   "gain": f"+{m[p]:.0f}"} for x, m in top if m[p] > 0.5]
            out.append(f"- **{label(p)[0]}:** " + (", ".join(f'{nm(x)} ({abbrev.get(x["pro"])}, +{m[p]:.0f})'
                                                         for x, m in top if m[p] > 0.5) or "no streamer adds anything"))
        chains = []
        top_by = lambda span: sorted(gain.values(), key=lambda g: -sum(g[1][p] for p in span))[:25]
        for s in range(1, len(days)):
            a_span, b_span = days[:s], days[s:]
            for x, mx in top_by(a_span):
                for y, my in top_by(b_span):
                    if x is not y:
                        v = sum(mx[p] for p in a_span) + sum(my[p] for p in b_span) - sum(keep.values())
                        chains.append((v, x, y, b_span[0]))
        chains.sort(key=lambda c: -c[0])
        seen, picked = set(), []
        for c in chains:
            if (c[1]["id"], c[2]["id"]) not in seen:
                seen.add((c[1]["id"], c[2]["id"]))
                picked.append(c)
            if len(picked) == 5:
                break
        out += ["", "### Two adds in the slot", "",
                "The first streamer comes in now and is swapped out before the second one's first game.", "",
                "| First add | Until | Second add | From | vs keeping |", "|---|---|---|---|---:|"]
        for v, x, y, start in picked:
            shown.update({x["pro"], y["pro"]})
            mentioned.update({x["id"]: x, y["id"]: y})
            prev = days[days.index(start) - 1]
            out.append(f'| {nm(x)} ({abbrev.get(x["pro"])}) | {label(prev)[0]} | {nm(y)} '
                       f'({abbrev.get(y["pro"])}) | {label(start)[0]} | **{signed(v, True)}** |')
        if ranked:
            x = ranked[0][0]
            plan = base + [x]
            out += ["", f"### Lineup with {nm(x)} in the slot", "", "| Day | Lineup | Playing | Sits |", "|---|---:|---:|---|"]
            for p in days:
                day_roster = ours if locked(d, p) else plan
                live_ = [r for r in day_roster if plays(r, p)]
                v = total(day_roster, p)
                sits = [nm(r) for r in live_ if len(live_) > len(SLOTS)
                        and abs(total([q for q in day_roster if q is not r], p) - v) < 1e-6]
                out.append(f'| {label(p)[0]} | {v:.0f} | {len(live_)} | {", ".join(sits) or "—"} |')
        out.append("")

    if args.rotate:
        origs, frees = [], []
        for spec in args.rotate:
            name, _, when = spec.partition("@")
            r = names.get(name.strip().lower())
            if r is None:
                sys.exit(f"Not on our active roster: {name}")
            on = dt.date.fromisoformat(when) if when else None
            free = next((p for p in days if (first[p].astimezone(ET).date() >= on if on else not locked(r, p))), None)
            if free is None:
                sys.exit(f"No day left in this matchup when {name}'s slot can change.")
            origs.append(r)
            frees.append(free)
        n = len(origs)
        budget = int(limit - used - charged) if limit is not None else len(days) * n  # a swap is a planned add, unless pre-loaded
        rdays = [p for p in days if p >= min(frees)]
        empty = [r for r in ours if all(r is not o for o in origs)]
        counts = lambda r, p: plays(r, p) and not locked(r, p)
        solo = {x["id"]: {p: total(empty + [x], p) - total(empty, p) if counts(x, p) else 0.0 for p in rdays}
                for x in fa}
        cands = sorted(fa, key=lambda x: -sum(solo[x["id"]].values()))[:args.pool]
        for p in rdays:  # one-day specialists, so a single big day is never missed
            cands += [x for x in sorted(fa, key=lambda x: -solo[x["id"]][p])[:3]
                      if solo[x["id"]][p] > 0 and all(x is not c for c in cands)]

        def rotate(origs, frees, keep=6):
            """Best moves through the slots at each add count: {adds: (total, moves)}, and keeping all.

            A slot changes only from its free day, and only before its occupant's game
            that day. A streamer scores games that haven't tipped. Nobody is added twice."""
            people = origs + cands
            rank = lambda v, moves: (round(v, 6), -sum(m[2] in origs for m in moves), -len(moves))
            @lru_cache(maxsize=None)
            def value(p, occ):
                return total(empty + [people[i] for i in occ if i < n or counts(people[i], p)], p)
            start = tuple(range(n))
            states = {(start, 0): [(0.0, frozenset(), ())]}

            def prune(entries):
                """The best `keep` entries, one per set of players used."""
                entries.sort(key=lambda e: rank(e[0], e[2]), reverse=True)
                seen, kept = set(), []
                for e in entries:
                    if e[1] not in seen and len(kept) < keep:
                        seen.add(e[1])
                        kept.append(e)
                return kept
            for p in rdays:
                movers = [i for i in range(n, len(people)) if counts(people[i], p)]
                nxt = {}
                for (occ, adds), entries in states.items():
                    choices = [[occ[s]] + (movers if frees[s] is not None and p >= frees[s]
                                           and not locked(people[occ[s]], p) else []) for s in range(n)]
                    for new in itertools.product(*choices):
                        changed = [s for s in range(n) if new[s] != occ[s]]
                        k = len(changed)
                        if adds + k > budget or len(set(new)) < n:
                            continue
                        day = value(p, tuple(sorted(new)))
                        bucket = nxt.setdefault((new, adds + k), [])
                        for v, done, moves in entries:
                            if not any(new[s] in done for s in changed):
                                bucket.append((v + day, done | {new[s] for s in changed},
                                               moves + tuple((p, s, people[occ[s]], people[new[s]]) for s in changed)))
                        if len(bucket) > 4 * keep:  # trim as we go, or three slots run out of memory
                            bucket[:] = prune(bucket)
                states = {key: kept for key, entries in nxt.items() if (kept := prune(entries))}
                if n >= 3:  # beam: keep the best slot line-ups for each add count
                    by_adds = {}
                    for key, kept in states.items():
                        by_adds.setdefault(key[1], []).append((rank(kept[0][0], kept[0][2]), key))
                    allowed = {key for group in by_adds.values()
                               for _, key in sorted(group, reverse=True)[:args.beam]}
                    states = {key: kept for key, kept in states.items() if key in allowed}
            best = {}
            for (occ, adds), entries in states.items():
                for b in range(adds, budget + 1):
                    if b not in best or rank(*entries[0][::2]) > rank(*best[b]):
                        best[b] = (entries[0][0], entries[0][2])
            return best, sum(value(p, start) for p in rdays)

        best, hold = rotate(origs, frees)

        def move_list(moves):
            """The run page's moves: each with its add deadline, the dropped player's last game before it
            (since he joined, for a streamer) and the added player's first game."""
            joined, out_ = {}, []
            for p, s, a, x in moves:
                by = deadline(p, (a, x))
                game_ = lambda r, q: {"day": label(q)[0], "opp": vs(r, q).split()[0], "tip_mel": loc(tips[(r["pro"], q)])}
                before = [q for q in days if joined.get(a["id"], days[0]) <= q < p and plays(a, q)]
                after = [q for q in days if q >= p and counts(x, q)]
                out_.append({"day": label(p)[0], "drop": a["player"], "drop_rate": tag(a), "add": x["player"],
                             "add_rate": tag(x), "team": abbrev.get(x["pro"]), "by_et": f"{by.astimezone(ET):%I:%M%p} ET",
                             "by_mel": loc(by), "lock_mel": loc(first[p]) if day_lock else "",
                             "drop_after": game_(a, before[-1]) if before else None,
                             "add_before": game_(x, after[0]) if after else None})
                joined[x["id"]] = p
                mentioned.update({a["id"]: a, x["id"]: x})
            return out_
        short = lambda r: r["player"].split(" ", 1)[-1]
        when = lambda p: f'{label(p)[0][:6]}'
        summary = lambda moves: "; ".join(f'{when(p)}: {nm(a, short(a))} → {nm(x)} ({abbrev.get(x["pro"])})'
                                          for p, s, a, x in moves) or "keep"
        title = " and ".join(nm(o) for o in origs)
        out += [f"## Rotating the slot{'s' if n > 1 else ''} of {title}", "",
                "- Free from: " + ", ".join(f"{nm(o)} {label(f)[0]}" for o, f in zip(origs, frees))
                + ". A slot can change from that US day, before its occupant's game that day.",
                f"- Each change is one add. {budget} left this matchup, usable on any day: the limit is a "
                "matchup total, not a daily cap.",
                f"- Streamers considered: the {len(cands)} free agents worth most to an empty slot over these days "
                f"(with {args.min_minutes:g}+ minutes), plus the top three for each day."
                + (f" With {n} slots the search keeps the best {args.beam} slot line-ups for each add count "
                   "each day (`--beam`), so the plan is near-best rather than proven best." if n >= 3 else ""),
                f"- Keeping {'both' if n == 2 else 'them'} scores **{hold:.0f}** in our lineup over "
                f"{label(rdays[0])[0]} to {label(rdays[-1])[0]}.", "",
                f"| Adds | vs keeping | Moves |", "|---:|---:|---|"]
        prev = None
        for b in range(1, budget + 1):
            if b in best and (prev is None or best[b][0] > prev + 0.05):
                out.append(f"| {len(best[b][1])} | **{signed(best[b][0] - hold, True)}** | {summary(best[b][1])} |")
                data["lines"].append({"adds": len(best[b][1]), "gain": unsign(best[b][0] - hold),
                                      "moves": move_list(best[b][1])})
                prev = best[b][0]
        top_total, top_moves = best[budget]
        for x in {id(x): x for _, _, _, x in top_moves}.values():
            shown.add(x["pro"])

        nxt_week = [q for q in first if end < first[q].astimezone(ET).date() <= end + dt.timedelta(days=7)]
        later = lambda r: sum((r["pro"], q) in tips for q in nxt_week)
        finale = {s: max((p for p in rdays if plays(o, p)), default=None) for s, o in enumerate(origs)}

        def kept(s):
            """The slots' free days with slot s held through its player's last game this week."""
            after = next((p for p in rdays if finale[s] is None or p > finale[s]), None)
            return [after if t == s else f for t, f in enumerate(frees)]

        out += ["", "Every drop of a player below is permanent: after his last game this week, dropping him still "
                "gains this week but costs his games next week ("
                + ", ".join(f"{nm(o)} {later(o)}" for o in origs) + ").", ""]
        if n > 1:
            out += ["### Keep one, rotate the other", "",
                    "Keeping a player here means through his last game this week; his slot can still turn over after it.", "",
                    "| Scenario | Adds | vs keeping both |", "|---|---:|---:|"]
            out.append(f"| Rotate both | {len(top_moves)} | {signed(top_total - hold, True)} |")
            for s, o in enumerate(origs):
                alone, _ = rotate(origs, kept(s))
                until = f" through {label(finale[s])[0]}" if finale[s] is not None else ""
                out.append(f"| Keep {nm(o)}{until}, rotate the rest | {len(alone[budget][1])} | "
                           f"{signed(alone[budget][0] - hold, True)} |")
                if kept(s)[s] is not None:
                    never, _ = rotate(origs, [None if t == s else f for t, f in enumerate(frees)])
                    out.append(f"| Keep {nm(o)} all week (never drop), rotate the rest | {len(never[budget][1])} | "
                               f"{signed(never[budget][0] - hold, True)} |")
            out.append("")
        out += ["### Break-even", "",
                "The rate a player needs for keeping him through his last game this week to beat dropping him "
                "sooner, with the other slots rotating as above.", ""]
        for s, o in enumerate(origs):
            if kept(s)[s] is not None and kept(s)[s] <= frees[s]:
                out.append(f"- {nm(o, bold=True)}: no game left after his slot frees up, so there is nothing to weigh.")
                continue

            def moved(R, s=s):
                trial = [dict(q, rate=R) if t == s else q for t, q in enumerate(origs)]
                return rotate(trial, frees)[0][budget][0] > rotate(trial, kept(s))[0][budget][0] + 0.05
            lo, hi = 0.0, 90.0
            if not moved(lo):
                out.append(f"- {nm(o, bold=True)}: keeping him wins at any rate.")
                continue
            if moved(hi):
                out.append(f"- {nm(o, bold=True)}: streaming his slot wins at any rate.")
                continue
            for _ in range(8):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if moved(mid) else (lo, mid)
            line_ = f"- {nm(o, bold=True)}: keep him while his rate is above **{hi:.1f}**."
            before = [p for p in days if p < frees[s] and counts(o, p)]
            if before and o["current"]:
                c = o["current"]
                after = lambda g: rate(dict(o, current=dict(c, gp=c["gp"] + 1, fpg=(c["fpg"] * c["gp"] + g) / (c["gp"] + 1))))
                g_lo, g_hi = -20.0, 150.0
                if after(g_lo) >= hi:
                    line_ += f" No single game on {when(before[0])} takes him below it."
                elif after(g_hi) < hi:
                    line_ += f" No single game on {when(before[0])} lifts him above it."
                else:
                    for _ in range(30):
                        g = (g_lo + g_hi) / 2
                        g_lo, g_hi = (g, g_hi) if after(g) < hi else (g_lo, g)
                    line_ += (f" His {when(before[0])} game moves it: under **{g_hi:.0f} FP** "
                              f"(he averages {c['fpg']:.1f}) takes it below.")
            out.append(line_)

        occupants = list(origs)
        out += ["", f"### Best plan: {len(top_moves)} adds, {signed(top_total - hold, True)} "
                f"({top_total:.0f} in our lineup over these days)", "",
                "| Day (US) | " + args.tz.split("/")[-1] + " | " + " | ".join(f"Slot {s + 1}" for s in range(n))
                + " | Our lineup | vs keeping | Sits |",
                "|---|---|" + "---|" * n + "---:|---:|---|"]
        for p in rdays:
            for q, s, a, x in top_moves:
                if q == p:
                    occupants[s] = x
            scoring = [r for r in empty if plays(r, p)] + [o for t, o in enumerate(occupants)
                                                         if (counts(o, p) if o is not origs[t] else plays(o, p))]
            v = best_lineup(tuple(sorted((value(r, p), slots_for(r)) for r in scoring)))
            k = best_lineup(tuple(sorted((value(r, p), slots_for(r)) for r in empty + origs if plays(r, p))))
            sat = [r for r in scoring if len(scoring) > len(SLOTS) and abs(best_lineup(tuple(sorted(
                (value(q, p), slots_for(q)) for q in scoring if q is not r))) - v) < 1e-6]
            sits = [nm(r) for r in sat]
            on = lambda o, t: counts(o, p) if o is not origs[t] else plays(o, p)
            data["days"].append({"day": label(p)[0], "lineup": round(v), "gain": unsign(v - k),
                                 "occ": [{"name": o["player"], "rate": tag(o), "team": abbrev.get(o["pro"]),
                                          "opp": vs(o, p).split()[0] if on(o, t) else None} for t, o in enumerate(occupants)],
                                 **({"sits": [[r["player"], tag(r)] for r in sat]} if sat else {})})
            cell = lambda o, t: (f'{nm(o)} ({abbrev.get(o["pro"])})'
                                 + (f" plays {vs(o, p)}" if (counts(o, p) if o is not origs[t] else plays(o, p))
                                    else ", idle"))
            out.append(f"| {label(p)[0]} | {label(p)[1]} | " + " | ".join(cell(o, t) for t, o in enumerate(occupants))
                       + f" | {v:.0f} | {signed(v - k, True)} | {', '.join(sits) or '—'} |")
        out += ["", ("Moves, each made before that day's first NBA tip-off: ESPN locks this league's rosters then, "
                     "and a player added later counts only from the next day:") if day_lock else
                "Moves, each made before the earlier tip-off of the two players that day:", ""]
        for i, (p, s, a, x) in enumerate(top_moves, 1):
            by = deadline(p, (a, x))
            out.append(f'{i}. **{label(p)[0]}:** drop {nm(a)}, add {nm(x, bold=True)} ({abbrev.get(x["pro"])}; '
                       f'GP, min, FP/g {line(x)}; {form(x)}; started {starts(x)}{"; " + est(x) if est(x) else ""}{"; small sample: rate rests on 2 games or fewer" if x.get("small") else ""}). By {by.astimezone(ET):%I:%M%p} ET / '
                       f'{by.astimezone(local):%a %d %I:%M%p}.'
                       + (f' Losing {nm(a)} also costs his {later(a)} games next week.' if any(a is o for o in origs) else ''))
        out += ["", "Left holding at the end of the week: " + ", ".join(
            f'{nm(o)} ({abbrev.get(o["pro"])}, {later(o)} games next week)'
            for o in occupants) + ".", ""]
        data.update(best={"adds": len(top_moves), "gain": unsign(top_total - hold)}, moves=move_list(top_moves),
                    holding=out[-2].split(": ", 1)[1])

    out += ["## Tip-off times", "", f"For the teams named above. Times are ET / {args.tz.split('/')[-1].replace('_', ' ')}.", ""]
    if day_lock:
        out.append("- **First game of the day (adds lock):** " + "; ".join(
            f'{first[p].astimezone(ET):%a %d %I:%M%p} / {first[p].astimezone(local):%a %d %I:%M%p}' for p in days))
    for tid in sorted(shown | {d["pro"] for d in drops} | {r["pro"] for r in ours}, key=lambda t: abbrev.get(t, "")):
        data["tips"].update({f'{abbrev.get(tid)}|{tips[(tid, p)].astimezone(ET):%a %d}': loc(tips[(tid, p)])
                             for p in days if (tid, p) in tips})
        out.append(f"- **{abbrev.get(tid)}:** " + "; ".join(
            f'{tips[(tid, p)].astimezone(ET):%a %d %I:%M%p} / {tips[(tid, p)].astimezone(local):%a %d %I:%M%p}'
            for p in days if (tid, p) in tips))
    out += ["", "## Sources", "",
            f"- ESPN fantasy API, league 423671879 (`mRoster`, `mTeam`, `mMatchupScore`, `mSettings`, `mStatus`, "
            f"`kona_player_info`, `proTeamSchedules_wl`) and ESPN's NBA injury feed, read {now:%Y-%m-%d %H:%M} UTC.", ""]

    report = "\n".join(out)
    if args.out:
        mentioned.update((by_name[n]["id"], by_name[n]) for n in news if n in by_name)
        data["rates"] = {r["player"]: tag(r) for r in mentioned.values() if tag(r)}
        write_report(args.out, report, data)
        print(f"Wrote {args.out}")
    else:
        print(report)


if __name__ == "__main__":
    main()
