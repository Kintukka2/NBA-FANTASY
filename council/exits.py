#!/usr/bin/env python3
"""External exits: games a player left early for a reason outside his own play.

Stdlib only and read-only. A rate should not be dragged down by a game that
an injury or an ejection cut short, so these games are found and left out:

  - **Ejection:** ESPN's play-by-play has an "Ejection" play for him, and he
    played under 75% of his usual minutes. (ESPN's box-score `ejected` flag is
    never set, so the play-by-play is the source.)
  - **Injury exit:** he played under 60% of his usual minutes (usual being
    15+), left the floor for good before the 4th quarter with the margin
    under 20 at that moment (not a blowout), had fewer than 5 fouls (not foul
    trouble), and then **missed his team's next game**. For his latest game,
    before the team has played again, ESPN listing him as injured now stands
    in for the missed game.

"Usual minutes" is the median of his earlier games this season (3+), else
last season's minutes, else ESPN's projected minutes. Foul trouble,
blowouts, and coach's decisions are part of the game and stay in.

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
SHORT = 0.60          # an injury exit is under this share of his usual minutes
EJECT_SHORT = 0.75    # an ejection counts when he played under this share
MIN_USUAL = 15        # injury exits are judged only for players who usually play this much
BLOWOUT = 20          # a margin this large when he left means he may just have been rested
FOUL_TROUBLE = 5      # this many fouls means the short night was his own doing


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


def find(logs, pool, today=None):
    """{(player id, ET date): {'why', 'known'}} for every external exit, `known` being the day it became certain.

    logs: {pid: [(ET date, minutes, FP, game id)]} from gamelog.season_logs; pool: {pid: row}."""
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
            if not usual:
                continue
            if str(pid) in summ[gid]["ejected"] and minutes < EJECT_SHORT * usual:
                out[(pid, day)] = {"why": f"ejected ({minutes} min, usually {usual:.0f})", "known": day}
                continue
            o = line["out"]
            if (usual < MIN_USUAL or minutes >= SHORT * usual or line["pf"] >= FOUL_TROUBLE or not o
                    or (o[0] or 9) > 3 or o[2] >= BLOWOUT):
                continue
            nxt = next(((d, g) for d, g in team_days.get(line["team"], []) if d > day), None)
            if nxt:
                if str(pid) not in summ[nxt[1]]["players"]:
                    out[(pid, day)] = {"why": f"injury exit ({minutes} min, usually {usual:.0f}; left in Q{o[0]} "
                                              f"{o[1]}, missed the next game)", "known": nxt[0]}
            elif injured and i == len(log) - 1:
                out[(pid, day)] = {"why": f"injury exit ({minutes} min, usually {usual:.0f}; left in Q{o[0]} "
                                          f"{o[1]}, injured now)", "known": day}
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
    rows = sorted((k[1], pool.get(k[0], {}).get("player", k[0]), v["why"]) for k, v in ex.items()
                  if pids is None or k[0] in pids)
    print(f"# External exits: {len(rows)} game(s)\n")
    for day, name, why in rows:
        print(f"- {day:%a %d %b}: **{name}**, {why}")


if __name__ == "__main__":
    main()
