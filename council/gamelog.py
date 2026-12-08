#!/usr/bin/env python3
"""Game logs from ESPN box scores, games cut short, and the rate (v2).

Stdlib only and read-only. Every completed game this season is read from
ESPN's box scores (cached in council/.cache/box by injury_watch.box) and
league-scored, which gives each player a game log: date, minutes, FP.

**Stat corrections.** ESPN corrects box scores after the final. Boxes from the
last 3 days are re-read on every run, and a player whose log no longer adds up
to ESPN's season total (1+ FP off) has all his boxes re-read. Any mismatch
left over is reported in the notes.

The log is checked against ESPN's own splits: a player's season must hold the
same number of games as ESPN's. For L7, L15 and L30 the box scores decide
which games fall in the window: ESPN keeps an injured player's last game in
his L7 and L15 after he stops playing, so where ESPN's game count differs, the
log's window replaces ESPN's. Windows are the N days ending on the last day
with a completed game, inclusive, as ESPN counts them, or ending today once
ESPN has rolled its day over (window_end picks the end date whose game counts
agree with ESPN's).

**Games cut short** (`council/exits.py`) are left out of the player's own rate:
under 60% of his usual minutes, with an ejection, 5+ fouls, or leaving the floor
for good before the 4th quarter outside a blowout. Each window (season, L30,
L15, L7) is also averaged without them: the *adjusted* averages, shown as
**A → B**. An adjusted average is ESPN's window total minus the dropped games'
logged FP, over the games left.

**The rate (v2)**, the projection every report uses, validated by
`council/rate_audit.py` (docs/analysis/20261207-rate-v2-validation.md):

    rate = (sum of w_i x FP_i + 3 x base) / (sum of w_i + 3) x league exit trim

  - FP_i: each game this season, games cut short left out;
  - w_i = 0.5 ^ (games back / 8): a game's weight halves every 8 games;
  - base: last season's FP/g, else ESPN's projection (no base: k = 0);
  - league exit trim: all games' mean FP over the kept games' mean, league-wide
    (about 0.98). No one is charged for his own exit; everyone pays the
    league's average cost of exits.

A player with no game this season is rated on last season, else the
projection (no trim: those averages already include their exits).

Small sample: a rate resting on 2 games or fewer this season (after any game
cut short is left out) is flagged, and every report says so beside it.

v1 (last season x1, season x2, L30 x3, L15 x4, L7 x5 over nested windows, with
a bad-game and a short-game rule) is kept as `wrate_v1` for the rate audit, and
its `outliers` rule for the opponent factor's baseline.

Usage (a player's log, averages and rate):
  python council/gamelog.py "Rui Hachimura"
"""
import datetime as dt
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from slump_watch import ET, FANTASY, get  # noqa: E402

HALF_LIFE = 8        # games: a game's weight halves this many games back
PRIOR_GAMES = 3      # last season (or ESPN's projection) counts as this many games
PRIOR_MIN_GP = 5     # last season is the prior only with this many games; under it, ESPN's projection
REFRESH_DAYS = 3     # boxes from the last 3 days are re-read once an hour at most (ESPN's stat corrections)
TOTAL_TOLERANCE = 1.0  # FP: a log this far off ESPN's season total has its boxes re-read
SMALL_SAMPLE = 2     # a rate resting on this many games or fewer is flagged
TRIM = [1.0]         # the league exit trim of the last attach()
TOTALS_OFF = []      # players whose box scores still differ from ESPN's season total after re-reading
BAD_GAME_FP = 12     # v1 only: worst game this far below the second worst is dropped
SHORT_GAME_MIN = 10  # v1 only: fewest minutes more than this below the second fewest is dropped
WEIGHTS = {"base": 1, "current": 2, "l30": 3, "l15": 4, "l7": 5}  # v1 only
DAYS = {"l7": 7, "l15": 15, "l30": 30}
FIXED = []  # windows where ESPN's split disagreed with the box scores and the log replaced it


def season_logs(now=None, refresh=None):
    """({player id: [(ET date, minutes, FP, game id)]}, last completed ET date) from final box scores.

    Boxes from the last REFRESH_DAYS days, and any game id in `refresh`, are re-read from ESPN
    unless an earlier script re-read them in the last hour."""
    from injury_watch import box  # imported here: injury_watch imports this module
    now = now or dt.datetime.now(dt.timezone.utc)
    stamp = now.timestamp() * 1000
    games = {g["id"]: g["date"] for t in get(f"{FANTASY}?view=proTeamSchedules_wl")["settings"]["proTeams"]
             for gs in t.get("proGamesByScoringPeriod", {}).values() for g in gs if g["date"] < stamp}
    recent = stamp - REFRESH_DAYS * 86400000
    again = {gid for gid, d in games.items() if d >= recent} | set(refresh or ())
    with ThreadPoolExecutor(8) as ex:
        boxes = dict(zip(games, ex.map(lambda gid: box(gid, refresh=gid in again), games)))
    logs, last = {}, None
    for gid, b in boxes.items():
        if not b.get("final"):
            continue
        day = dt.datetime.fromtimestamp(games[gid] / 1000, ET).date()
        last = max(last or day, day)
        for lines in b["lines"].values():
            for pid, (minutes, fp, _) in lines.items():
                logs.setdefault(int(pid), []).append((day, minutes, fp, gid))
    for v in logs.values():
        v.sort()
    return logs, last


def outliers(log):
    """v1's two rules (bad game, short game), as {game id: reason}: the opponent factor and the rate audit's v1."""
    out = {}
    if len(log) >= 2:
        by_min = sorted(log, key=lambda g: g[1])
        if by_min[1][1] - by_min[0][1] > SHORT_GAME_MIN:
            out[by_min[0][3]] = f"short game: {by_min[0][1]} min against a next-lowest {by_min[1][1]}"
    if len(log) >= 3:
        by_fp = sorted(log, key=lambda g: g[2])
        if by_fp[1][2] - by_fp[0][2] >= BAD_GAME_FP:
            out.setdefault(by_fp[0][3], f"bad game: {by_fp[0][2]:.1f} FP against a next-worst {by_fp[1][2]:.1f}")
    return out


def _avg(games):
    return {"gp": len(games), "fpg": sum(g[2] for g in games) / len(games),
            "min": sum(g[1] for g in games) / len(games)} if games else None


def windows(log, last):
    """{'current', 'l30', 'l15', 'l7': list of games} for one log."""
    w = {"current": list(log)}
    for k, n in DAYS.items():
        lo = last - dt.timedelta(days=n)
        w[k] = [g for g in log if lo <= g[0] <= last]
    return w


def window_end(rows, logs, last, now=None):
    """The day ESPN's rolling windows end on: the last day with a completed game, or today once ESPN's day rolls over.

    ESPN moves its windows to the new day hours before that day's games, so
    the end date is the one whose L7 game counts agree with ESPN's for more
    players."""
    if not last:
        return last
    today = (now or dt.datetime.now(dt.timezone.utc)).astimezone(ET).date()
    if today <= last:
        return last

    def agree(end):
        n = 0
        for r in rows:
            log = logs.get(r["id"], [])
            if r.get("current") and len(log) == r["current"]["gp"]:
                n += len(windows(log, end)["l7"]) == (r.get("l7") or {}).get("gp", 0)
        return n
    return max((last, today), key=agree)


def prior(r):
    """The v2 rate's prior: last season's FP/g on PRIOR_MIN_GP+ games, else ESPN's projection, else last season.

    A cameo season is no prior: Damian Lillard's 2026 was 1 game of 3 minutes for 0 FP, which counted as
    three games at 0.0 and put him 7.5 under his season (rate_audit.py, "The prior when last season is a
    small sample")."""
    last, proj = r.get("last"), r.get("projected")
    if last and (last["gp"] >= PRIOR_MIN_GP or not proj):
        return last["fpg"]
    return (proj or last or {}).get("fpg")


def rate(log, base, drops=(), trim=1.0):
    """v2: games cut short left out, each game's weight halving every HALF_LIFE games, base worth PRIOR_GAMES games."""
    kept = [g for g in log if g[3] not in drops]
    if not log:
        return base or 0.0
    k = PRIOR_GAMES if base is not None else 0
    ws = [0.5 ** ((len(kept) - 1 - i) / HALF_LIFE) for i in range(len(kept))]
    den = sum(ws) + k
    if not den:
        return 0.0
    return (sum(w * g[2] for w, g in zip(ws, kept)) + k * (base or 0)) / den * trim


def league_trim(logs, drops):
    """All games' mean FP over the mean of the games kept, league-wide. drops: {(player id, ET date)}."""
    allg = [g[2] for log in logs.values() for g in log]
    kept = [g[2] for pid, log in logs.items() for g in log if (pid, g[0]) not in drops]
    return (sum(allg) / len(allg)) / (sum(kept) / len(kept)) if allg and kept and sum(kept) else 1.0


def weighted_rate(r, use_adjusted=True):
    """v1's weighted rate for one pool row (after attach), kept as wrate_v1 for the rate audit."""
    base = (r.get("last") or r.get("projected") or {}).get("fpg")
    if not r.get("current"):
        return base or 0.0
    parts = [(WEIGHTS["base"], base)] if base is not None else []
    adj = (r.get("adj") or {}) if use_adjusted else {}
    for k in ("current", "l30", "l15", "l7"):
        s = adj[k] if k in adj else r.get(k)  # a window emptied by its dropped games is skipped
        if s and s.get("gp"):
            parts.append((WEIGHTS[k], s["fpg"]))
    return sum(w * x for w, x in parts) / sum(w for w, _ in parts)


def _season_total_off(r, log):
    cur = r.get("current")
    if not cur or len(log) != cur["gp"]:
        return None
    off = sum(g[2] for g in log) - cur["fpg"] * cur["gp"]
    return off if abs(off) >= TOTAL_TOLERANCE else None


def attach(rows, now=None):
    """Add 'log', 'drops', 'adj', 'wrate', 'wrate_v1' and 'small' to each pool row. Returns mismatch notes."""
    import exits
    rows = list(rows)
    logs, last = season_logs(now)
    from injury_watch import CACHE as BOX_CACHE
    day_ago = (now or dt.datetime.now(dt.timezone.utc)).timestamp() - 86400
    stale = {g[3] for r in rows if _season_total_off(r, logs.get(r["id"], [])) for g in logs.get(r["id"], [])
             if not (BOX_CACHE / f"{g[3]}.json").exists() or (BOX_CACHE / f"{g[3]}.json").stat().st_mtime < day_ago}
    if stale:  # a stat correction older than REFRESH_DAYS: re-read that player's boxes (once a day)
        logs, last = season_logs(now, refresh=stale)
    last = window_end(rows, logs, last, now)
    found = exits.find(logs, {r["id"]: r for r in rows})
    TRIM[0] = league_trim(logs, set(found))
    notes = []
    FIXED.clear()
    TOTALS_OFF.clear()
    for r in rows:
        r["adj"], r["drops"], r["log"] = {}, {}, None
        log = logs.get(r["id"], [])
        base = prior(r)
        if r.get("current") and last:
            w = windows(log, last)
            ok = len(w["current"]) == r["current"]["gp"]
            if not ok:
                notes.append(f'{r["player"]}: {len(w["current"])} games in the box scores, '
                             f'{r["current"]["gp"]} in ESPN\'s season split')
            else:
                off = _season_total_off(r, log)
                if off:
                    TOTALS_OFF.append((r["player"], off))
                for k in DAYS:  # ESPN keeps a stale last game in a window the player has not played in
                    espn = r.get(k)
                    if len(w[k]) != (espn["gp"] if espn else 0):
                        r[k] = _avg(w[k])
                        FIXED.append(f'{r["player"]} {k}')
            v1_drops = outliers(log) if ok else {}
            r["drops"] = {g[3]: found[(r["id"], g[0])]["why"] for g in log if (r["id"], g[0]) in found}
            if ok:
                r["log"] = log
            for drops, key in ((v1_drops, "adj_v1"), (r["drops"] if ok else {}, "adj")):
                r[key] = {}
                for k, games in w.items():
                    out = [g for g in games if g[3] in drops]
                    if out:
                        espn, left = r[k], len(games) - len(out)
                        r[key][k] = ({"gp": left, "fpg": (espn["fpg"] * espn["gp"] - sum(g[2] for g in out)) / left}
                                     if left else None)
        r["wrate_v1"] = weighted_rate({**r, "adj": r.get("adj_v1") or {}})
        r["wrate"] = rate(log, base, r["drops"], TRIM[0]) if log else (
            r["wrate_v1"] if r.get("current") else (base or 0.0))
        kept = len(log) - len(r["drops"]) if log else (r.get("current") or {}).get("gp", 0)
        r["small"] = bool(r.get("current")) and kept <= SMALL_SAMPLE
    return notes


def rate_text():
    """One sentence for report headers: how the rate is built, with today's trim."""
    return (f"this season's games, each weighted half as much every {HALF_LIFE} games back, plus last season "
            f"(ESPN's projection when last season has under {PRIOR_MIN_GP} games or none) counted as {PRIOR_GAMES} "
            f"games, × the league exit trim ({TRIM[0]:.3f}). Games cut "
            "short are left out (`council/exits.py`: under 60% of his usual minutes with an ejection, 5+ fouls, or "
            "leaving for good before the 4th outside a blowout)")


def totals_note():
    """Header bullet on box scores that still differ from ESPN's season totals, or ''."""
    if not TOTALS_OFF:
        return ""
    worst = max(abs(x) for _, x in TOTALS_OFF)
    return (f"- **Box scores against ESPN:** {len(TOTALS_OFF)} players' box scores, re-read, still differ from ESPN's "
            f"season totals by up to {worst:.0f} FP over the season; the rate uses the box scores.")


def rate_tag(r, value=None):
    """The rate as it goes beside a name: '27.0', '33.9 ‡ (23.9)' for a role rate, '29.6 †' on a small sample.

    `value` overrides the main figure (matchup.py's own rate() for rows without a v2 rate). '' when there is none."""
    plain = r.get("wrate")
    role = r.get("role_rate")
    main = value if value is not None else (role if role is not None else plain)
    if main is None:
        return ""
    tag = f"{main:.1f}"
    if role is not None and plain is not None and abs(role - main) < 0.05:
        tag += f" ‡ ({plain:.1f})"
    return tag + (" †" if r.get("small") else "")


def named(r, name=None, value=None, bold=False):
    """'Zach Edey (27.0)': a player's name with his rate attached, the rule in CLAUDE.md for every report.

    `name` replaces the full name (e.g. a surname); `value` as in rate_tag; `bold` gives '**Zach Edey** (27.0)'."""
    tag = rate_tag(r, value)
    who = name or r.get("player") or r.get("name") or ""
    who = f"**{who}**" if bold else who
    return f"{who} ({tag})" if tag else who


NAME_TAG = re.compile(r" \((\d+\.\d)(?: ‡ \(\d+\.\d\))?(?: †)?\)")


def untag(s):
    """('Zach Edey', '27.0'): a name with its rate tag split off, for parsers that key on names."""
    m = None
    for m in NAME_TAG.finditer(s):
        pass
    if m and m.end() == len(s.rstrip()):
        return s[:m.start()].rstrip(), m.group(0)[2:-1]
    return s.strip(), ""


def adj_cell(r, k):
    """'23.3 (6)', or '23.3 (6) → 28.6 (5)' when an outlier is dropped from that window."""
    s, a = r.get(k), (r.get("adj") or {}).get(k)
    if not s:
        return "—"
    cell = f'{s["fpg"]:.1f} ({s["gp"]})'
    if k in (r.get("adj") or {}):
        cell += f' → {a["fpg"]:.1f} ({a["gp"]})' if a else " → —"
    return cell


def drops_note(r):
    """One line naming the dropped games, or ''."""
    if not r.get("drops"):
        return ""
    byid = {g[3]: g for g in r.get("log") or []}
    return "; ".join(f'{byid[gid][0]:%d %b} ({why})' for gid, why in r["drops"].items() if gid in byid)


def main():
    from injury_watch import player_pool
    from form import find
    import gamelog  # the module injury_watch filled (this file runs as __main__)
    TRIM[0] = None
    if len(sys.argv) < 2:
        sys.exit(__doc__.split("Usage")[1])
    pool, _ = player_pool()
    TRIM[0] = gamelog.TRIM[0]
    for name in sys.argv[1:]:
        for r in find(pool, name):
            print(f'## {r["player"]}')
            for d, m, fp, _ in r.get("log") or []:
                print(f'- {d:%a %d %b}: {fp:.1f} FP in {m} min' + (" (dropped)" if _ in r["drops"] else ""))
            print("- Cut short, left out: " + (drops_note(r) or "none"))
            for k, lab in (("current", "Season"), ("l30", "L30"), ("l15", "L15"), ("l7", "L7")):
                print(f"- {lab}: {adj_cell(r, k)}")
            base = prior(r)
            print(f'- Prior (last season on {PRIOR_MIN_GP}+ games, else projection): {base:.1f}'
                  if base is not None else "- Prior: none")
            print(f'- Rate (v2): {r["wrate"]:.1f}, league exit trim x{TRIM[0]:.3f} (v1 was {r["wrate_v1"]:.1f})'
                  + (" — small sample: it rests on 2 games or fewer" if r.get("small") else ""))


if __name__ == "__main__":
    main()
