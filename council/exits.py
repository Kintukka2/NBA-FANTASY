#!/usr/bin/env python3
"""External exits: games cut short by something outside a player's normal game.

Stdlib only and read-only. A rate should not be dragged down by one game that
an injury, an ejection or foul trouble cut short, so these games are left out
of the player's own rate (`council/rate_audit.py` charges every player the
league's average cost of such games instead). A game is left out when he
played **under 60% of his usual minutes** (usual being 15+) and one of these
cut it short:

  - **Ejection:** ESPN's play-by-play has an "Ejection" play for him (under
    75% of his usual minutes is enough here, and any usual minutes). ESPN's
    box-score `ejected` flag is never set, so the play-by-play is the source.
  - **Foul trouble:** 5 or more fouls, fouling out included.
  - **Left the game:** he left the floor for good before the 4th quarter with
    the margin under 20 at that moment (an injury or illness, mostly).

Nothing has to confirm it: he may play the next game. Both tests are needed.
Leaving before the 4th quarter alone catches starters who sat out a lopsided
4th after near-full minutes (637 games, bias +1.0 FP/g in the replay); the
minutes test alone catches benchings and coach's decisions (517 games, the
worst accuracy). Blowouts stay in: they recur, so they are part of what a
player can be expected to score.

"Usual minutes" is the median of his earlier games this season (3+), else
last season's minutes, else ESPN's projected minutes.

Each game's play-by-play is read once from ESPN's summary and cached in
council/.cache/exits (only what this needs: minutes, fouls, the moment he
last left the floor and the margin then, and who was ejected).

Usage:
  python council/exits.py                  # every external exit this season
  python council/exits.py "Jalen Duren"    # one player's
"""
import datetime as dt
import json
import statistics
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from slump_watch import SITE, get  # noqa: E402

CACHE = ROOT / ".cache" / "exits"
SHORT = 0.60          # a game cut short is under this share of his usual minutes
EJECT_SHORT = 0.75    # an ejection counts when he played under this share
MIN_USUAL = 15        # games cut short are judged only for players who usually play this much
BLOWOUT = 20          # a margin this large when he left means he may just have been rested
FOUL_TROUBLE = 5      # this many fouls is foul trouble (6 fouls out)
RULES = ("cut short", "confirmed", "cut short, fouled out only", "cut short + blowouts", "before Q4, any cause",
         "short, any cause")  # the rule in use, then the variants council/rate_audit.py tests it against
RULE = RULES[0]


def summary(gid):
    """{'players': {pid: {'team', 'min', 'pf', 'out': [period, clock, margin] or None}}, 'ejected': [pid]}, cached."""
    path = CACHE / f"{gid}.json"
    if path.exists():
        return json.loads(path.read_text())
    s = get(f"{SITE}/summary?event={gid}")
    players = {}
    for team in s.get("boxscore", {}).get("players", []):
        block = team["statistics"][0]
        for a in block["athletes"]:
            v = dict(zip(block["keys"], a.get("stats") or []))
            if str(v.get("minutes", "")).isdigit():
                pf = str(v.get("fouls", ""))
                players[str(a["athlete"]["id"])] = {"team": str(team["team"]["id"]), "min": int(v["minutes"]),
                                                    "pf": int(pf) if pf.isdigit() else 0, "out": None}
    subs, ejected = [], []
    for p in s.get("plays") or []:
        kind = (p.get("type") or {}).get("text") or ""
        ids = [str((q.get("athlete") or {}).get("id")) for q in p.get("participants") or []]
        if kind == "Substitution" and len(ids) > 1:
            subs.append((ids[0], ids[1], (p.get("period") or {}).get("number"), (p.get("clock") or {}).get("displayValue"),
                         abs((p.get("homeScore") or 0) - (p.get("awayScore") or 0))))
        elif kind == "Ejection":
            ejected += ids
    for pid, line in players.items():
        last = max((i for i, s_ in enumerate(subs) if s_[1] == pid), default=None)
        if last is not None and not any(s_[0] == pid for s_ in subs[last + 1:]):
            line["out"] = list(subs[last][2:])  # left the floor for good: period, clock, margin
    out = {"players": players, "ejected": ejected}
    final = s["header"]["competitions"][0]["status"]["type"]["state"] == "post"
    if final:
        CACHE.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(out))
    return out


def flags(logs, pool):
    """{(player id, ET date): facts} for every game where he played under his usual minutes.

    facts: minutes, usual, share (minutes / usual), ejected, fouled_out (6 fouls), fouls, left (period he left
    the floor for good, None if he finished the game), margin when he left, missed_next (True/False, None while
    his team has not played again), next_day, injured_now (latest game and ESPN lists him injured)."""
    gids = sorted({g[3] for log in logs.values() for g in log})
    with ThreadPoolExecutor(8) as ex:
        summ = dict(zip(gids, ex.map(summary, gids)))
    day_of = {g[3]: g[0] for log in logs.values() for g in log}
    team_days = {}
    for gid, s in summ.items():
        for t in {p["team"] for p in s["players"].values()}:
            team_days.setdefault(t, []).append((day_of[gid], gid))
    for v in team_days.values():
        v.sort()
    out = {}
    for pid, log in logs.items():
        row = pool.get(pid, {})
        base_min = (row.get("last") or row.get("projected") or {}).get("min")
        injured = (row.get("status") or "active").lower() not in ("active", "")
        for i, (day, minutes, fp, gid) in enumerate(log):
            line = summ.get(gid, {}).get("players", {}).get(str(pid))
            if not line:
                continue
            before = [g[1] for g in log[:i]]
            usual = statistics.median(before) if len(before) >= 3 else (base_min or (
                statistics.median([g[1] for g in log if g[3] != gid]) if len(log) > 1 else None))
            if not usual or minutes >= usual:
                continue
            o = line["out"]
            nxt = next(((d, g) for d, g in team_days.get(line["team"], []) if d > day), None)
            out[(pid, day)] = {
                "minutes": minutes, "usual": usual, "share": minutes / usual, "fp": fp,
                "ejected": str(pid) in summ[gid]["ejected"], "fouls": line["pf"], "fouled_out": line["pf"] >= 6,
                "left": o[0] if o and o[0] and o[0] <= 4 else None, "clock": o[1] if o else None,
                "margin": o[2] if o else None, "next_day": nxt[0] if nxt else None,
                "missed_next": (str(pid) not in summ[nxt[1]]["players"]) if nxt else None,
                "injured_now": injured and i == len(log) - 1}
    return out


def _why(f):
    exit_ = f"left in Q{f['left']} {f['clock']}" if f["left"] else "finished the game"
    return f"{f['minutes']} min, usually {f['usual']:.0f}; {exit_}"


def classify(f, rule=None):
    """(reason, known day or None for the game day) when the rule leaves this game out, else None.

    "cut short" (the rule in use): see the module docstring. The variants:
      - "confirmed": the first version; left before Q4 outside a blowout, under 5 fouls, then missed his
        team's next game (ESPN listing him injured stands in for a latest game);
      - "cut short, fouled out only": 6 fouls count, 5 don't;
      - "cut short + blowouts": a blowout exit counts too;
      - "before Q4, any cause": no minutes test; "short, any cause": no cause test."""
    rule = rule or RULE
    short = f["share"] < SHORT and f["usual"] >= MIN_USUAL
    early = f["left"] is not None and f["left"] <= 3
    blowout = early and (f["margin"] or 0) >= BLOWOUT
    if f["ejected"] and f["share"] < EJECT_SHORT:
        return f"ejected ({_why(f)})", None
    if rule == "confirmed":
        if short and early and not blowout and f["fouls"] < FOUL_TROUBLE and (f["missed_next"] or f["injured_now"]):
            return f"injury exit ({_why(f)}, then missed time)", f["next_day"] if f["missed_next"] else None
        return None
    if rule == "before Q4, any cause":
        if early or (f["fouled_out"] and short):
            return f"left early ({_why(f)})", None
        return None
    if rule == "short, any cause":
        return (f"short game ({_why(f)})", None) if short else None
    if not short:
        return None
    if f["fouled_out"] or (f["fouls"] >= FOUL_TROUBLE and rule != "cut short, fouled out only"):
        return f"{'fouled out' if f['fouled_out'] else 'foul trouble'} ({_why(f)}, {f['fouls']} fouls)", None
    if early and not blowout:
        return f"left the game ({_why(f)}, margin {f['margin']})", None
    if early and blowout and rule == "cut short + blowouts":
        return f"blowout ({_why(f)}, margin {f['margin']})", None
    return None


def find(logs, pool, rule=None, facts=None):
    """{(player id, ET date): {'why', 'known'}} for every game the rule leaves out, `known` being the day it is certain.

    logs: {pid: [(ET date, minutes, FP, game id)]} from gamelog.season_logs; pool: {pid: row}."""
    facts = facts if facts is not None else flags(logs, pool)
    out = {}
    for key, f in facts.items():
        c = classify(f, rule)
        if c:
            out[key] = {"why": c[0], "known": c[1] or key[1]}
    return out


def main():
    import gamelog
    from injury_watch import player_pool
    from form import find as find_player
    pool, _ = player_pool()
    logs, _ = gamelog.season_logs()
    ex = find(logs, pool)
    names = sys.argv[1:]
    pids = {r["id"] for n in names for r in find_player(pool, n)} if names else None
    rows = sorted((k[1], pool.get(k[0], {}).get("player", str(k[0])), v["why"]) for k, v in ex.items()
                  if pids is None or k[0] in pids)
    print(f"# External exits: {len(rows)} game(s)\n")
    for day, name, why in rows:
        print(f"- {day:%a %d %b}: **{name}**, {why}")


if __name__ == "__main__":
    main()
