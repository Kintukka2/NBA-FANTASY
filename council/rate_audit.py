#!/usr/bin/env python3
"""Rate audit: replay the season and test how well rate formulas predict what players score next.

Read-only, stdlib only. Every final box score this season (council/.cache/box)
gives each player a game log. The audit walks the season one US game day at a
time. For each player-game it builds every candidate rate from **earlier games
only** (plus last season's average and ESPN's projection), then scores the
candidates against the FP he actually scored:

  - **next game:** each player-game from the third week on, the player having
    played 5+ earlier games and 10+ minutes in the game itself (an injury exit
    is a different question: no rate predicts it);
  - **next week:** each Monday, the mean FP of the player's games Mon-Sun,
    the unit the matchup plans decide on: his games of 10+ minutes, and
    again with every game he played (the matchup's own total, and the table
    the exit rule is chosen on, since the 10-minute filter hides the very
    games the rule leaves out).

Candidates:
  - v1, the rate until 7 Dec 2026 (`council/gamelog.py` wrate_v1): last season x1, season x2,
    L30 x3, L15 x4, L7 x5 over nested windows, outlier games out;
  - other weights on the same five parts;
  - exponential decay: every earlier game weighted 0.5^(age/h), h games the
    half-life, plus k games of last season (the prior) mixed in;
  - minutes x FP per minute: the per-minute rate with a long half-life and a
    prior, the minutes with a short one (role changes show in minutes first);
  - the best decay without the outlier rule, with the short-game rule only,
    and a hybrid that switches to the minutes model on a 5-minute shift;
  - decay with **games cut short** left out (an injury, an ejection or foul
    trouble, `council/exits.py`) in place of both outlier rules, each variant
    of that rule side by side. An exit counts only from the day it is certain;
  - the same with the **league exit trim**: the player's own exits stay out,
    and every rate is scaled by what such games cost the league on average
    (all games' mean FP over the kept games' mean, earlier games only, about
    0.98). No one is charged for his own exit, and the total stays honest.
  - the same with other priors: last season only with N+ games (else ESPN's
    projection), or worth at most the games it holds. With 5+ games, this
    is v2, the CANDIDATE that `--ours` compares (`gamelog.prior`).

Only players with a last season or a projection are scored, so every
candidate is tested on the same rows. Tables are ranked by RMSE: the plans add
rates into weekly totals, and RMSE rewards the right mean (MAE rewards the
median, which sits below the mean for right-skewed fantasy scores).

Caveat: ESPN's projection is read today. If ESPN revised it in-season it has
seen games the replay pretends not to know, so its row is a reference, not a
fair contender. Last season's average has no such leak.

Usage:
  python council/rate_audit.py                        # summary to stdout
  python council/rate_audit.py --out docs/analysis/20261207-rate-backtest.md
  python council/rate_audit.py --csv /tmp/rate.csv    # every player-game's candidates, for analysis
  python council/rate_audit.py --ours "Isaiah Joe"     # v1 beside the live v2, now
"""
import argparse
import csv
import datetime as dt
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from slump_watch import ET  # noqa: E402
from gamelog import outliers  # noqa: E402
import exits  # noqa: E402

MIN_PRIOR = 5        # earlier games a player needs before his games are scored
MIN_MINUTES = 10     # a scored game needs this many minutes (injury exits are left out)
START_DAYS = 14      # the first two weeks only build history
NESTED = {  # (last season, season, L30, L15, L7), over nested windows like gamelog.weighted_rate
    "current 1/2/3/4/5": (1, 2, 3, 4, 5),
    "season only": (0, 1, 0, 0, 0),
    "1/3/0/0/0": (1, 3, 0, 0, 0),
    "1/4/2/1/0": (1, 4, 2, 1, 0),
    "2/4/2/1/1": (2, 4, 2, 1, 1),
    "1/2/1/1/1": (1, 2, 1, 1, 1),
    "1/5/3/2/1": (1, 5, 3, 2, 1),
}
V2_BASE = f"decay h=8 k=3, exits: {exits.RULE}, league trim"  # v2 as built on 7 Dec, prior = last season
CANDIDATE = f"{V2_BASE}, last season only with 5+ GP"  # v2 live (gamelog.prior), compared by --ours and names
EXITS = {}  # {rule: {(player id, ET date): {'why', 'known'}}} from council/exits.py, filled by main()
ALL = []    # [(ET date, player id, FP)] every game played, set by replay() and compare() for league_trim()
_TRIM = {}
DECAY_H = (3, 5, 8, 12, 20, 40, 1e9)   # half-lives in games (1e9: no decay)
DECAY_K = (0, 3, 6, 10, 15, 25)        # games of last season mixed in
PPM_H = (10, 20, 1e9)                  # per-minute half-life
PPM_K = (0, 150, 300, 600)             # minutes of last season's per-minute rate mixed in
MIN_H = (2, 3, 5, 8)                   # minutes half-life
PRIOR_GP = (5, 10, 20)                 # last season counts only with this many games, else ESPN's projection


def logs_from(games):
    """{player id: [(ET date, minutes, FP, game index, started)]}, played games only, oldest first."""
    logs = {}
    for i, (day, lines) in enumerate(games):
        for team in lines.values():
            for pid, (minutes, fp, started) in team.items():
                if minutes and minutes > 0:
                    logs.setdefault(int(pid), []).append((day, minutes, fp, i, started))
    for v in logs.values():
        v.sort()
    return logs


def league_trim(day, rule=None):
    """All games' mean FP over the mean of the games the exit rule keeps, from games before `day` (about 0.98)."""
    rule = rule or exits.RULE
    if (rule, day) not in _TRIM:
        ex = EXITS.get(rule, {})
        allg = [fp for d, _, fp in ALL if d < day]
        kept = [fp for d, pid, fp in ALL if d < day and not ((pid, d) in ex and ex[(pid, d)]["known"] < day)]
        _TRIM[(rule, day)] = _mean(allg) / _mean(kept) if allg and kept and _mean(kept) else 1.0
    return _TRIM[(rule, day)]


def _set_all(logs):
    ALL[:] = sorted((g[0], pid, g[2]) for pid, log in logs.items() for g in log)
    _TRIM.clear()


def _mean(xs):
    return sum(xs) / len(xs) if xs else None


def candidates(prior, day, row):
    """{name: predicted FP per game} from the games before `day` and the pool row (last season, projection)."""
    last = (row.get("last") or {}).get("fpg")
    proj = (row.get("projected") or {}).get("fpg")
    base = last if last is not None else proj
    drops = outliers(prior)
    kept = [g for g in prior if g[3] not in drops]
    end = day - dt.timedelta(days=1)
    win = {"season": kept}
    for k, n in (("l30", 30), ("l15", 15), ("l7", 7)):
        lo = end - dt.timedelta(days=n)
        win[k] = [g for g in kept if lo <= g[0] <= end]
    avg = {k: _mean([g[2] for g in v]) for k, v in win.items()}
    out = {"season (raw)": _mean([g[2] for g in prior]), "season": avg["season"],
           "L30": avg["l30"] or avg["season"], "L15": avg["l15"] or avg["season"], "L7": avg["l7"] or avg["season"],
           "last season": base}
    if proj is not None:
        out["ESPN projection (leaks)"] = proj
    for name, w in NESTED.items():
        parts = [(w[0], base)] + [(wi, avg[k]) for wi, k in zip(w[1:], ("season", "l30", "l15", "l7"))]
        parts = [(wi, x) for wi, x in parts if wi and x is not None]
        out[f"nested {name}"] = sum(wi * x for wi, x in parts) / sum(wi for wi, _ in parts)
    # current rate without the outlier rule, for its effect alone
    raw = {"season": prior}
    for k, n in (("l30", 30), ("l15", 15), ("l7", 7)):
        lo = end - dt.timedelta(days=n)
        raw[k] = [g for g in prior if lo <= g[0] <= end]
    ravg = {k: _mean([g[2] for g in v]) for k, v in raw.items()}
    parts = [(1, base), (2, ravg["season"]), (3, ravg["l30"]), (4, ravg["l15"]), (5, ravg["l7"])]
    parts = [(wi, x) for wi, x in parts if x is not None]
    out["nested current, no outlier rule"] = sum(wi * x for wi, x in parts) / sum(wi for wi, _ in parts)
    # exponential decay by games, with a prior
    n = len(kept)
    for h in DECAY_H:
        ws = [0.5 ** ((n - 1 - i) / h) for i in range(n)]
        sw, sx = sum(ws), sum(w * g[2] for w, g in zip(ws, kept))
        for k in DECAY_K:
            if base is None and k:
                continue
            kk = k if base is not None else 0
            out[f"decay h={h:g} k={k}"] = (sx + kk * (base or 0)) / (sw + kk)
    # minutes x FP per minute
    lmin = (row.get("last") or {}).get("min") or (row.get("projected") or {}).get("min")
    pbase = (base / lmin) if base is not None and lmin else None
    for hr in PPM_H:
        ws = [0.5 ** ((n - 1 - i) / hr) for i in range(n)]
        sfp = sum(w * g[2] for w, g in zip(ws, kept))
        smin = sum(w * g[1] for w, g in zip(ws, kept))
        for K in PPM_K:
            if pbase is None and K:
                continue
            ppm = (sfp + K * (pbase or 0)) / (smin + (K if pbase is not None else 0))
            for hm in MIN_H:
                wm = [0.5 ** ((n - 1 - i) / hm) for i in range(n)]
                emin = sum(w * g[1] for w, g in zip(wm, kept)) / sum(wm)
                out[f"minutes h={hm:g} x per-minute h={hr:g} K={K}"] = ppm * emin
    # the best decay without the outlier rule, and a hybrid that switches to the minutes model on a role change
    allg = list(prior)
    na = len(allg)
    ws = [0.5 ** ((na - 1 - i) / 8) for i in range(na)]
    if base is not None:
        out["decay h=8 k=3, no outlier rule"] = (sum(w * g[2] for w, g in zip(ws, allg)) + 3 * base) / (sum(ws) + 3)
    if base is not None:  # the short-game rule alone (injury exits), the bad-game rule retired
        short = {k: v for k, v in drops.items() if v.startswith("short")}
        sg = [g for g in prior if g[3] not in short]
        ws = [0.5 ** ((len(sg) - 1 - i) / 8) for i in range(len(sg))]
        out["decay h=8 k=3, short-game rule only"] = (sum(w * g[2] for w, g in zip(ws, sg)) + 3 * base) / (sum(ws) + 3)
    if base is not None:  # games cut short left out (council/exits.py), each rule in place of the two old rules
        pid = row.get("id")
        short = {k for k, v in drops.items() if v.startswith("short")}
        for rule, ex in EXITS.items():
            keep = [g for g in prior if not ((pid, g[0]) in ex and ex[(pid, g[0])]["known"] < day)]
            grid = ((8, 3), (5, 3), (12, 3), (8, 6), (20, 6)) if rule == exits.RULE else ((8, 3),)
            for h, k in grid:
                ws = [0.5 ** ((len(keep) - 1 - i) / h) for i in range(len(keep))]
                out[f"decay h={h} k={k}, exits: {rule}"] = (
                    (sum(w * g[2] for w, g in zip(ws, keep)) + k * base) / (sum(ws) + k))
            out[f"decay h=8 k=3, exits: {rule}, league trim"] = out[f"decay h=8 k=3, exits: {rule}"] * league_trim(day, rule)
            if rule == exits.RULE:  # v2's prior when last season is a small sample
                out.update(prior_variants(keep, row, base, league_trim(day, rule)))
                both = [g for g in keep if g[3] not in short]
                ws = [0.5 ** ((len(both) - 1 - i) / 8) for i in range(len(both))]
                out[f"decay h=8 k=3, exits: {rule} + short-game rule"] = (
                    (sum(w * g[2] for w, g in zip(ws, both)) + 3 * base) / (sum(ws) + 3))
    if n and base is not None and pbase is not None:
        m3 = _mean([g[1] for g in kept[-3:]])
        mall = _mean([g[1] for g in kept])
        shift = abs(m3 - mall) >= 5
        out["hybrid: decay h=8 k=3, minutes model on a 5-minute shift"] = (
            out["minutes h=3 x per-minute h=20 K=150"] if shift else out["decay h=8 k=3"])
    return {k: v for k, v in out.items() if v is not None}


def prior_variants(keep, row, base, trim):
    """v2 with other priors: last season only with N+ games (else ESPN's projection), or worth at most its games."""
    last, proj = row.get("last") or {}, (row.get("projected") or {}).get("fpg")
    gp = last.get("gp") or 0
    ws = [0.5 ** ((len(keep) - 1 - i) / 8) for i in range(len(keep))]
    sx, sw = sum(w * g[2] for w, g in zip(ws, keep)), sum(ws)
    v = lambda b, k: (sx + k * b) / (sw + k) * trim
    small = lambda n: last.get("fpg") is not None and gp < n and proj is not None
    out = {}
    for n in PRIOR_GP:
        out[f"{V2_BASE}, last season only with {n}+ GP"] = v(proj if small(n) else base, 3)
    capped = min(3, gp) if last.get("fpg") is not None else 3
    out[f"{V2_BASE}, prior worth at most its games"] = v(base, capped)
    for n in PRIOR_GP[:2]:
        b, k = (proj, 3) if small(n) else (base, capped)
        out[f"{V2_BASE}, {n}+ GP else projection, else at most its games"] = v(b, k)
    return out


def replay(games, pool):
    """([(target, {name: pred}, meta)] next-game rows, [...] next-week rows, [...] next-week rows on every game)."""
    logs = logs_from(games)
    _set_all(logs)
    days = sorted({d for d, _ in games})
    if not days:
        return [], [], []
    start = days[0] + dt.timedelta(days=START_DAYS)
    game_rows, week_rows, all_rows = [], [], []
    for pid, log in logs.items():
        row = pool.get(pid)
        if row is None:
            continue
        for j, g in enumerate(log):
            if g[0] < start or j < MIN_PRIOR or g[1] < MIN_MINUTES:
                continue
            prior = [x for x in log if x[0] < g[0]]
            if len(prior) < MIN_PRIOR:
                continue
            game_rows.append((g[2], candidates(prior, g[0], row),
                              {"pid": pid, "player": row["player"], "day": g[0], "min": g[1], "prior": len(prior)}))
        mondays = sorted({d - dt.timedelta(days=d.weekday()) for d in days if d >= start})
        for m in mondays:
            wa = [x for x in log if m <= x[0] < m + dt.timedelta(days=7)]
            wk = [x for x in wa if x[1] >= MIN_MINUTES]
            prior = [x for x in log if x[0] < m]
            if wa and len(prior) >= MIN_PRIOR:
                c = candidates(prior, m, row)
                meta = {"pid": pid, "player": row["player"], "day": m, "games": len(wk), "prior": len(prior)}
                all_rows.append((_mean([x[2] for x in wa]), c, dict(meta, games=len(wa))))
                if wk:
                    week_rows.append((_mean([x[2] for x in wk]), c, meta))
    return game_rows, week_rows, all_rows


def scored(rows):
    """The rows every candidate can be scored on: players with a last season or a projection to mix in."""
    return [r for r in rows if "last season" in r[1]]


def score(rows, ref="nested current 1/2/3/4/5"):
    """[(name, n, MAE, RMSE, bias, gain vs ref, t)] sorted by RMSE, over rows where every candidate exists."""
    rows = scored(rows)
    names = set.intersection(*(set(c) for _, c, _ in rows)) if rows else set()
    res = []
    for name in names:
        err = [p[name] - a for a, p, _ in rows]
        n = len(err)
        mae = sum(abs(e) for e in err) / n
        rmse = math.sqrt(sum(e * e for e in err) / n)
        bias = sum(err) / n
        gain = [abs(p[ref] - a) - abs(p[name] - a) for a, p, _ in rows]  # > 0: closer than the current rate
        gm = sum(gain) / n
        sd = math.sqrt(sum((x - gm) ** 2 for x in gain) / (n - 1)) if n > 1 else 0
        res.append((name, n, mae, rmse, bias, gm, gm / (sd / math.sqrt(n)) if sd else 0.0))
    return sorted(res, key=lambda r: r[3])


def table(res, top=None, pick=None):
    lines = ["| Rate | n | MAE | RMSE | Bias | Gain vs current (FP) | t |", "|---|---:|---:|---:|---:|---:|---:|"]
    for r in res:
        if (top is not None and res.index(r) >= top) and not (pick and r[0] in pick):
            continue
        lines.append(f"| {r[0]} | {r[1]} | {r[2]:.2f} | {r[3]:.2f} | {r[4]:+.2f} | {r[5]:+.3f} | {r[6]:+.2f} |")
    return lines


def report(game_rows, week_rows, all_rows, now):
    keep = ["nested current 1/2/3/4/5", "nested current, no outlier rule", "season", "season (raw)", "L30", "L15",
            "L7", "last season", "ESPN projection (leaks)"] + [f"nested {k}" for k in NESTED]
    g, w, wa = score(game_rows), score(week_rows), score(all_rows)
    game_rows, week_rows, all_rows = scored(game_rows), scored(week_rows), scored(all_rows)
    out = [f"# Rate backtest: {now.astimezone(ET):%d %b %Y}", "",
           f"- Generated {now:%Y-%m-%d %H:%M} UTC by `council/rate_audit.py`. The season is replayed one game day "
           "at a time; every rate is built from earlier games only and scored against what the player then scored.",
           f"- **Next game:** {len(game_rows)} player-games (5+ earlier games, 10+ minutes, from the third week). "
           f"**Next week:** {len(week_rows)} player-weeks (each Monday, the mean of that week's games of 10+ "
           f"minutes), and {len(all_rows)} counting every game played. "
           "Players with no last season and no projection are left out, so every rate is scored on the same rows.",
           "- Ranked by **RMSE**: plans add rates into weekly totals, and RMSE rewards the right mean.",
           "- **MAE** and **RMSE** are in FP per game; **bias** is predicted minus actual (+ = too high). **Gain** is "
           "how much closer than v1 (the rate until 7 Dec), in absolute error per game; **t** above 2 is a real difference.",
           "- ESPN's projection is read today and may have been revised in-season, so its row has seen the "
           "future; it is shown for reference only.",
           f"- **v2** is `{CANDIDATE}`: the exit rule and the trim are chosen on the every-game table, since the "
           "10-minute filter hides the very games the rule leaves out.", "",
           "## Next week (the unit the plans decide on)", "", "Best 12, then the reference rows:", ""]
    out += table(w, top=12, pick=keep + [CANDIDATE])
    rules = [f"decay h=8 k=3, exits: {r}" for r in exits.RULES]
    out += ["", "## Next week, every game counted (the matchup's own total)", "",
            "Every game a player played counts, injury exits included: what a matchup adds up. The exit rule "
            "(`council/exits.py`) and its variants, with and without the league exit trim, then the reference "
            "rows:", ""]
    out += table(wa, top=0, pick=keep[:1] + [CANDIDATE] + rules + [f"{r}, league trim" for r in rules]
                 + ["decay h=8 k=3, short-game rule only", "decay h=8 k=3, no outlier rule"])
    out += ["", "## Next game", "", "Best 12, then the reference rows:", ""]
    out += table(g, top=12, pick=keep + [CANDIDATE])
    variants = [n for n in (all_rows[0][1] if all_rows else {}) if n.startswith(V2_BASE + ", ")]
    out += ["", "## The prior when last season is a small sample", "",
            "v2 as built on 7 Dec (last season as the prior, whatever its games) against the same rate with "
            "another prior: last season only with N+ games (else ESPN's projection, which leaks: see above), or "
            "last season worth at most the games it holds. The 5+ GP rule went live on 7 Dec "
            "(`gamelog.prior`). First every row, then only the rows where the variant differs. Gain is against "
            "the 7 Dec v2 here.", ""]
    for title, rows in (("Next week, every game counted", all_rows), ("Next week, games of 10+ minutes", week_rows),
                        ("Next game", game_rows)):
        out += [f"### {title}", ""]
        res = score(rows, ref=V2_BASE)
        out += table(res, top=0, pick=[V2_BASE] + variants)
        for name in variants:
            diff = [r for r in rows if abs(r[1][name] - r[1][V2_BASE]) > 1e-9]
            if diff:
                sub = [x for x in score(diff, ref=V2_BASE) if x[0] in (V2_BASE, name)]
                players = sorted({m["player"] for _, _, m in diff})
                out += ["", f"Rows that **{name.split(', ')[-1]}** changes ({len(diff)} rows, "
                        f"{len(players)} players: {', '.join(players[:8])}{'…' if len(players) > 8 else ''}):", ""]
                out += table(sub)
        out.append("")
    return "\n".join(out) + "\n"


def compare(pool, games, names, ours, now):
    """Markdown rows: each named player's v1 rate (retired, kept as wrate_v1) beside his live v2 rate."""
    from form import find
    logs = logs_from(games)
    _set_all(logs)
    from injury_watch import TEAM_ID
    picked = [r for r in pool.values() if r.get("owner") == TEAM_ID] if ours else []
    for name in names:
        picked += [r for r in find(pool, name) if r not in picked]
    tomorrow = now.astimezone(ET).date() + dt.timedelta(days=1)
    rows = []
    for r in picked:
        log = logs.get(r["id"], [])
        base = ((r.get("last") or r.get("projected") or {}).get("fpg"))
        new = r.get("wrate")  # production v2 (council/gamelog.py), with ESPN's latest stat corrections
        if new is not None and r.get("wrate_v1") is not None:
            out_games = [d for (pid, d) in EXITS.get(exits.RULE, {}) if pid == r["id"]]
            rows.append((r, len(log), r["wrate_v1"], new, out_games))
    rank1 = {id(x[0]): i + 1 for i, x in enumerate(sorted(rows, key=lambda x: -x[2]))}
    rank2 = {id(x[0]): i + 1 for i, x in enumerate(sorted(rows, key=lambda x: -x[3]))}
    out = [f"v2 = {CANDIDATE} (live in council/gamelog.py since 7 Dec 2026)", "",
           "| Player | Games | v1 (retired) | v2 | Change | Rank v1 → v2 | Games cut short, left out |",
           "|---|---:|---:|---:|---:|---|---|"]
    for r, n, cur, new, ex in sorted(rows, key=lambda x: -x[3]):
        flag = " (small sample)" if n <= 2 else ""
        exs = ", ".join(f"{d:%d %b}" for d in sorted(ex)) or "—"
        out.append(f'| {r["player"]} | {n} | {cur:.1f} | {new:.1f}{flag} | {new - cur:+.1f} | '
                   f'{rank1[id(r)]} → {rank2[id(r)]} | {exs} |')
    if rows:
        out.append(f"| **Average** | | **{sum(x[2] for x in rows) / len(rows):.1f}** | "
                   f"**{sum(x[3] for x in rows) / len(rows):.1f}** | "
                   f"{(sum(x[3] for x in rows) - sum(x[2] for x in rows)) / len(rows):+.1f} | | |")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out", help="write the report here instead of stdout")
    ap.add_argument("--csv", help="also write every scored row's candidates to this CSV")
    ap.add_argument("players", nargs="*", help="instead of the backtest, compare these players' rates now")
    ap.add_argument("--ours", action="store_true", help="compare our roster's rates now")
    args = ap.parse_args()
    from injury_watch import player_pool
    from opponents import load_games
    pool, _ = player_pool()
    now = dt.datetime.now(dt.timezone.utc)
    import gamelog
    logs = gamelog.season_logs(now)[0]
    facts = exits.flags(logs, pool)
    for rule in exits.RULES:
        EXITS[rule] = exits.find(logs, pool, rule, facts)
    if args.players or args.ours:
        print(compare(pool, load_games(now), args.players, args.ours, now))
        return
    game_rows, week_rows, all_rows = replay(load_games(now), pool)
    text = report(game_rows, week_rows, all_rows, now)
    if args.csv:
        week_rows, game_rows = scored(week_rows), scored(game_rows)
        names = sorted(set.intersection(*(set(c) for _, c, _ in week_rows + game_rows)))
        with open(args.csv, "w", newline="") as f:
            wr = csv.writer(f)
            wr.writerow(["kind", "pid", "player", "day", "prior", "actual"] + names)
            for kind, rows in (("game", game_rows), ("week", week_rows)):
                for a, c, m in rows:
                    wr.writerow([kind, m["pid"], m["player"], m["day"], m["prior"], round(a, 2)]
                                + [round(c[n], 3) for n in names])
    if args.out:
        Path(args.out).write_text(text)
        print(f"Wrote {args.out}")
    else:
        print(text)


if __name__ == "__main__":
    main()
