"""Run report: one HTML page per skill run, what changed since the last run, and an archive.

    python council/run_report.py                 # the run for today's reports (UTC date)
    python council/run_report.py --date 20261116 # rebuild one past date
    python council/run_report.py --backfill      # every date in docs/analysis, oldest first

Each run page holds, each section with one job and linking to the others rather than repeating them:
- a header with the four watches (news, injury, slump, trade) as expanding cards, and a sticky
  bar of section links;
- the scoreboard: score, projected final, adds left and the next move as two steps (the drop
  after his game, the add before that day's first NBA tip-off);
- the projections across the matchup: each run's projected final, the plan line and the score,
  with a table view;
- the week, day by day: our lineup with the plan against theirs, the add deadline, the moves,
  our and their games with tip-offs, and the best free agents for an empty slot;
- the plan: the call, the steps and every plan's lineup total; the rest of the plan folds away;
- what changed since the previous run, with each new pickup paired with the one it replaced and
  the run that first suggested it;
- the moves now beside the previous run's, one line per player;
- every report of the run, less what the sections above show (those parts link back up), with
  the notes cut to one line each.

Writes, under docs/runs/:
- <key>.html and <key>.json: the run page and its snapshot (key = YYYYMMDD-HHMM UTC
  of the run's latest report);
- index.html: every run, newest first;
- viewer.html: the same archive as one page for the Artifact tool, loading
  runs/<key>.html on demand.

The figures come from the reports and from council/roster.csv and
council/news_overrides.csv as they stood at the run (git history for past
dates). Nothing is recomputed here; the page adds only margins and the plan line (the projected
final plus the plan's gain).
"""
import argparse
import csv
import datetime as dt
import html
import io
import json
import os
import posixpath
import re
import subprocess
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ANALYSIS = os.path.join(ROOT, "docs", "analysis")
RUNS = os.path.join(ROOT, "docs", "runs")
REPO_BLOB = "https://github.com/Kintukka2/NBA-FANTASY/blob/main/"
MEL = ZoneInfo("Australia/Melbourne")
UTC = dt.timezone.utc

KINDS = [  # (base kind, label)
    ("matchup", "Matchup"),
    ("news-watch", "News watch"),
    ("injury-watch", "Injury watch"),
    ("slump-watch", "Slump watch"),
    ("trade-watch", "Trade watch"),
    ("rookies", "Rookies"),  # retired 8 Dec 2026 (council/rookies.py removed); kept so old runs still rebuild
]
LABEL = dict(KINDS)
FNAME = re.compile(r"^(\d{8})([a-z]?)-(.+)\.md$")
GENERATED = re.compile(r"Generated (\d{4}-\d{2}-\d{2}) (\d{2}):(\d{2}) UTC")


# ---------------------------------------------------------------- reports

def base_kind(kind):
    return "matchup" if kind.startswith("matchup") else kind


def generated_at(md):
    m = GENERATED.search(md)
    if not m:
        return None
    return dt.datetime.strptime(f"{m.group(1)} {m.group(2)}:{m.group(3)}", "%Y-%m-%d %H:%M").replace(tzinfo=UTC)


def report_files(date):
    """{base kind: [report dicts, latest first]} for one UTC date."""
    out = {}
    for f in sorted(os.listdir(ANALYSIS)):
        m = FNAME.match(f)
        if not m or m.group(1) != date:
            continue
        path = os.path.join(ANALYSIS, f)
        md = open(path, encoding="utf-8").read()
        title = re.search(r"^# (.+)$", md, re.M)
        out.setdefault(base_kind(m.group(3)), []).append({
            "file": f, "kind": m.group(3), "suffix": m.group(2), "md": md,
            "title": title.group(1).strip() if title else f,
            "generated": generated_at(md),
        })
    for k, v in out.items():
        v.sort(key=lambda r: (r["generated"] or dt.datetime.min.replace(tzinfo=UTC), r["suffix"]), reverse=True)
    return out


def all_dates():
    return sorted({m.group(1) for f in os.listdir(ANALYSIS) if (m := FNAME.match(f))})


def sections(md, level=2):
    """[(title, body)] for headings of exactly this level."""
    mark = "#" * level + " "
    out, title, buf = [], None, []
    for line in md.split("\n"):
        if line.startswith(mark) and not line.startswith(mark + "#"):
            if title is not None:
                out.append((title, "\n".join(buf)))
            title, buf = line[len(mark):].strip(), []
        elif title is not None:
            if re.match(r"^#{1,%d} " % (level - 1), line):
                out.append((title, "\n".join(buf)))
                title, buf = None, []
            else:
                buf.append(line)
    if title is not None:
        out.append((title, "\n".join(buf)))
    return out


def table_rows(body):
    """Data rows of the first markdown table in body, as lists of cell text."""
    rows, started = [], False
    for line in body.split("\n"):
        s = line.strip()
        if s.startswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if all(re.fullmatch(r":?-+:?", c) for c in cells if c):
                started = True
                continue
            if started:
                rows.append(cells)
        elif started:
            break
    return rows


def plain(s):
    return re.sub(r"\*\*|\*|`", "", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)).strip()


def num(s):
    return int(s.replace(",", ""))


def ival(s):
    """An integer from a table cell ('1,249', '0 (overfull)', '**1249**'); 0 when it holds none."""
    m = re.search(r"\d[\d,]*(?:\.\d+)?", s or "")
    return int(round(float(m.group(0).replace(",", "")))) if m else 0


TAG = r"\d+\.\d(?: ‡ \(\d+\.\d\))?(?: †)?"  # a rate beside a name (CLAUDE.md): 27.0, 33.9 ‡ (23.9), 29.6 †


def untag(s):
    """('Zach Edey', '27.0') from 'Zach Edey (27.0)'; ('Zach Edey', '') when the name has no rate."""
    m = re.fullmatch(r"(.+?) \((%s)\)" % TAG, s.strip())
    return (m.group(1).strip(), m.group(2)) if m else (s.strip(), "")


def who(name, tag):
    """A name with its rate attached, the way every report writes it."""
    return f"{name} ({tag})" if tag else name


NAMED = re.compile(r"(?<![\w'’.-])((?:[A-Z][\w'’.-]* ){1,3}[A-Z][\w'’.-]*)(?:\*\*)? \((%s)\)" % TAG)


def rates_of(s):
    """{name: rate tag} for a run: its matchup report's, plus the league pool's for names it left untagged."""
    return {**(s.get("rates") or {}), **((s.get("matchup") or {}).get("rates") or {})}


def fill_rates(snap, prev):
    """Give snap['rates'] the plans' rate, from the league pool now, for every name this run's change list or
    roster panel shows that its reports left untagged (e.g. a pickup only an older, untagged report named).
    Only the run being built calls it, so an archived run keeps the rates it had. Offline, names stand alone."""
    names = {r["player"] for s in (snap, prev or {}) for r in s.get("roster", []) + s.get("overrides", [])}
    names |= {m[k] for s in (snap, prev or {}) for m in (s.get("matchup") or {}).get("moves", []) for k in ("drop", "add")}
    have = {**rates_of(prev or {}), **rates_of(snap)}
    missing = sorted(n for n in names if n and not have.get(n))
    if not missing:
        return
    try:
        import sys
        sys.path.insert(0, os.path.join(ROOT, "council"))
        from gamelog import rate_tag
        from injury_watch import player_pool
        from news_watch import role_rates
        from notes import norm
        pool, _ = player_pool()
        role_rates(pool.values(), dt.datetime.now(ZoneInfo("America/New_York")).date())
        by = {norm(r["player"]): r for r in pool.values()}
        snap["rates"] = {n: rate_tag(by[norm(n)]) for n in missing if norm(n) in by and rate_tag(by[norm(n)])}
    except Exception as e:  # noqa: BLE001 - the page still builds; those names stand alone
        print(f"Rate tags: league pool unavailable ({e}); {len(missing)} names stand alone.")


def rate_map(md):
    """{name: rate tag} from a matchup report: the roster tables, then the fuller tags in the
    news-overrides line, the move list and the plan's day table."""
    out = {g.group(1): g.group(2) for g in NAMED.finditer(md)}
    for line in md.split("\n"):
        m = re.match(r"^\| ([^|*]+?) \| [A-Z]+ \| (\d+\.\d(?: [†‡])*) \|", line.strip())
        if m:
            out[m.group(1).strip()] = m.group(2).replace(" ‡", "").strip()
    m = re.search(r"^- \*\*News overrides\*\*.*$", md, re.M)
    for g in re.finditer(r"(?:: |; )([^;:()]+?) \((%s)\): news" % TAG, m.group(0) if m else ""):
        out[g.group(1).strip()] = g.group(2)
    return out


def week_table(md):
    """The rest of the week, one row per US day: our and their lineups and our open slots (matchup.py)."""
    out = []
    for t, b in sections(md):
        if t != "The rest of the week":
            continue
        for r in table_rows(b):
            if len(r) < 7 or not re.match(r"^\w{3} \d{1,2} \w{3}$", r[0]):
                continue
            o = re.match(r"(\d+)", r[3])
            out.append({"day": r[0], "mel": r[1], "ours_n": ival(r[2]), "open": int(o.group(1)) if o else 0,
                        "overfull": "overfull" in r[3], "our_lineup": ival(r[4]), "theirs_n": ival(r[5]),
                        "their_lineup": ival(r[6])})
    return out


def roster_table(body):
    """[{player, rate, team, days: {'Mon 07': 'x+'}, status}] from a roster table with one column per game day."""
    lines = [l for l in body.split("\n") if l.strip().startswith("|")]
    if len(lines) < 3:
        return []
    head = [c.strip() for c in lines[0].strip().strip("|").split("|")]
    if head[:3] != ["Player", "NBA", "Rate"]:
        return []
    dcols = [(k, h) for k, h in enumerate(head) if re.fullmatch(r"\w{3} \d{2}", h)]
    st = head.index("Status") if "Status" in head else None
    out = []
    for line in lines[2:]:
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) < len(head):
            continue
        out.append({"player": plain(c[0]), "rate": c[2], "team": c[1],
                    "days": {h: c[k] for k, h in dcols if c[k]}, "status": plain(c[st]) if st is not None else ""})
    return out


def streamers(md):
    """{'Mon 07 Dec': [{name, rate, team, gain}]}: the first Best streamer each day list (the best adds for an empty slot)."""
    for t, b in sections(md, 3):
        if t != "Best streamer each day":
            continue
        out = {}
        for line in b.split("\n"):
            m = re.match(r"^- \*\*(\w{3} \d{1,2} \w{3}):\*\* (.+)$", line.strip())
            if not m:
                continue
            out[m.group(1)] = [{"name": g.group(1).strip(), "rate": g.group(2), "team": g.group(3), "gain": g.group(4)}
                               for g in re.finditer(r"(?:^|, )([^,()]+?) \((%s)\) \(([A-Z]+), ([+\-−][\d.]+)\)" % TAG, m.group(2))]
        return out
    return {}


def plan_alternatives(plan_md):
    """[{plan, lineup, chosen}] from the plan's calendar table: every plan it compares, with its lineup total."""
    lines = [l for l in (plan_md or "").split("\n") if l.strip().startswith("|")]
    out = []
    for k, line in enumerate(lines):
        head = [c.strip() for c in line.strip().strip("|").split("|")]
        if head and head[0] == "Plan" and "Lineup" in head and k + 2 <= len(lines):
            li = head.index("Lineup")
            for row in lines[k + 2:]:
                c = [x.strip() for x in row.strip().strip("|").split("|")]
                if len(c) != len(head) or c[0] == "Plan":
                    break
                v = ival(c[li])
                if v:
                    out.append({"plan": plain(c[0]), "lineup": v, "chosen": c[0].startswith("**")})
            break
    return out


def parse_matchup(md):
    d = {"title": None, "score": None, "adds": None, "projection": None, "moves": [],
         "best": None, "holding": None, "plan_title": None, "plan_md": None}
    m = re.search(r"^# (Matchup \d+: .+)$", md, re.M)
    d["title"] = m.group(1).strip() if m else None
    m = re.search(r"\*\*Score:\*\* ([\d,]+) to ([\d,]+)", md)
    if m:
        d["score"] = [num(m.group(1)), num(m.group(2))]
    m = re.search(r"\*\*Adds:\*\* (\d+) used this matchup of (\d+), so \*\*(\d+) left", md)
    if m:
        d["adds"] = {"used": int(m.group(1)), "limit": int(m.group(2)), "left": int(m.group(3))}
    m = re.search(r"leaving \*\*(\d+)\*\* for the plan below", md)
    if m and d["adds"]:
        d["adds"]["plan"] = int(m.group(1))
    m = re.search(r"^- \*\*What-if:\*\* roster swaps (.+?)\.$", md, re.M)
    d["swaps"] = [x.strip() for x in m.group(1).split(",")] if m else []
    m = re.search(r"for a final of \*\*([\d,]+) to ([\d,]+)\*\*", md)
    if m:
        d["projection"] = [num(m.group(1)), num(m.group(2))]
    m = re.search(r"^### Best plan: (\d+) adds?, ([+\-−][\d.]+)", md, re.M)
    if m:
        d["best"] = {"adds": int(m.group(1)), "gain": m.group(2).replace("−", "-")}
    i = md.find("Moves, each made before")
    if i >= 0:
        for line in md[i:].split("\n")[1:]:
            if not line.strip():
                if d["moves"]:
                    break
                continue
            mv = re.match(r"^\d+\. \*\*([^*]+?):\*\* drop (.+?), add \*\*([^*]+)\*\*(?: \((%s)\))? \(([A-Z]+)" % TAG, line)
            if not mv:
                break
            by = re.search(r"By ([^/]+?) / ([^.]+)\.", line)
            dname, dtag = untag(mv.group(2))
            d["moves"].append({"day": mv.group(1).strip(), "drop": dname, "drop_rate": dtag, "add": mv.group(3).strip(),
                               "add_rate": mv.group(4) or "", "team": mv.group(5), "by_et": by.group(1).strip() if by else "",
                               "by_mel": by.group(2).strip() if by else ""})
    m = re.search(r"^Left holding at the end of the week: (.+)$", md, re.M)
    d["holding"] = m.group(1).strip() if m else None
    d["rates"] = rate_map(md)
    for mv in d["moves"]:
        for k in ("drop", "add"):
            if mv[k + "_rate"]:
                d["rates"][mv[k]] = mv[k + "_rate"]
    days = plan_days(md)
    attach_games(d["moves"], days, tip_times(md))
    fill_drop_after(d["moves"], md)
    set_locks(d["moves"], md)
    m = re.search(r"^# Matchup \d+: .+? vs (.+)$", md, re.M)
    d["opponent"] = m.group(1).strip() if m else None
    d["week"] = week_table(md)
    d["locks"] = lock_times(md)
    d["tips"] = {f"{t}|{day}": v[1] for (t, day), v in tip_times(md).items()}
    tables = [(t, roster_table(b)) for t, b in sections(md)]
    d["ours"] = next((r for t, r in tables if t == "Our roster" and r), [])
    d["theirs"] = next((r for t, r in tables if t == d["opponent"] and r), [])
    d["streamers"] = streamers(md)
    d["days"] = days
    plans = [(t, b) for t, b in sections(md) if re.match(r"(Plan|Update|Check-in)\b", t)]
    if plans:
        d["plan_title"], d["plan_md"] = plans[-1]
        d["alternatives"] = plan_alternatives(d["plan_md"])
        m = re.search(r"\*\*Plan line:\*\* (\d+) adds?", d["plan_md"])
        if m:  # the plan chose a shorter line of the rotation table than the script's best plan
            picked = rotation_line(md, int(m.group(1)))
            if picked:
                d["best"] = {"adds": int(m.group(1)), "gain": picked[0]}
                d["moves"] = line_moves(picked[1], md)
                set_locks(d["moves"], md)
                d["holding"] = None
                d["days"] = []  # the best plan's day table is not this line's
    return d


def rotation_line(md, n):
    """(gain, moves text) of the n-add row of the rotation table."""
    for line in md.split("\n"):
        m = re.match(r"^\| (\d+) \| \*\*([+\-−][\d.]+)\*\* \| (.+) \|$", line.strip())
        if m and int(m.group(1)) == n:
            return m.group(2).replace("−", "-"), m.group(3)
    return None


def line_moves(text, md):
    """Moves from a rotation-table row, with game timing from the tip-off list."""
    days = week_days(md) or [d["day"] for d in plan_days(md)]
    full_day = lambda short: next((d for d in days if d.startswith(short + " ")), short)
    teams = {}
    for t, b in sections(md):
        if t == "Our roster":
            for r in table_rows(b):
                teams[plain(r[0])] = r[1]
    tips = tip_times(md)
    tip_days = lambda team: [d for d in days if (team, " ".join(d.split()[:2])) in tips]
    moves, joined = [], {}
    for seg in text.split("; "):
        m = re.match(r"^(\w{3} \d{1,2}): (.+?) → (.+?) \(([A-Z]+)\)$", seg.strip())
        if not m:
            continue
        day, team = full_day(m.group(1)), m.group(4)
        (short, dtag), (add, atag) = untag(m.group(2)), untag(m.group(3))
        drop = next((p for p in list(joined) + list(teams) if p == short or p.endswith(" " + short)), short)
        mv = {"day": day, "drop": drop, "drop_rate": dtag, "add": add, "add_rate": atag, "team": team, "by_et": "", "by_mel": ""}
        at = days.index(day) if day in days else len(days)
        dteam = joined.get(drop, (teams.get(drop), 0))
        if dteam[0]:  # no game left before the move reads as "drop any time"
            before = [d for d in tip_days(dteam[0]) if dteam[1] <= days.index(d) < at]
            mv["drop_after"] = None
            if before:
                tip = tips[(dteam[0], " ".join(before[-1].split()[:2]))]
                mv["drop_after"] = {"day": before[-1], "opp": None, "tip_mel": tip[1]}
        after = [d for d in tip_days(team) if days.index(d) >= at]
        mv["add_before"] = None
        if after:
            tip = tips[(team, " ".join(after[0].split()[:2]))]
            mv["add_before"] = {"day": after[0], "opp": None, "tip_mel": tip[1]}
            mv["by_mel"] = tip[1]
        joined[add] = (team, at)
        moves.append(mv)
    return moves


def week_days(md):
    """Every remaining day of the matchup ('Fri 20 Nov'), from The rest of the week table.

    The rotation table can start later than the week (a slot freed on Sunday), and a dropped
    player's last game may fall before it."""
    for t, b in sections(md):
        if t == "The rest of the week":
            return [r[0] for r in table_rows(b) if re.match(r"^\w{3} \d{1,2} \w{3}$", r[0])]
    return []


def plan_days(md):
    """The best plan's day table: [{day: 'Wed 18 Nov', occ: [{name, team, opp}]}]; opp is None when idle."""
    i = md.find("### Best plan")
    if i < 0:
        return []
    j = md.find("Moves, each made before", i)
    lines = [l for l in md[i:j if j > 0 else None].split("\n") if l.strip().startswith("|")]
    if len(lines) < 3:
        return []
    head = [c.strip() for c in lines[0].strip().strip("|").split("|")]
    slots = [k for k, h in enumerate(head) if h.startswith("Slot")]
    col = lambda name: head.index(name) if name in head else None
    li, gi, si = col("Our lineup"), col("vs keeping"), col("Sits")
    days = []
    for line in lines[2:]:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        occ = []
        for k in slots:
            m = re.match(r"^(.+?) \(([A-Z]+)\)(?:,? plays (@?[A-Z]+))?", cells[k]) if k < len(cells) else None
            if m:
                name, tag = untag(m.group(1))
                occ.append({"name": name, "rate": tag, "team": m.group(2), "opp": m.group(3)})
        day = {"day": cells[0], "occ": occ}
        if li is not None and li < len(cells):
            day["lineup"] = ival(cells[li])
        if gi is not None and gi < len(cells):
            day["gain"] = cells[gi].replace("−", "-")
        if si is not None and si < len(cells) and cells[si] not in ("", "—"):
            day["sits"] = [list(untag(x)) for x in re.split(r"(?<=\)), ", cells[si])]
        days.append(day)
    return days


def tip_times(md):
    """{(team, 'Wed 18'): (ET time, Melbourne day and time)} from the Tip-off times section."""
    out = {}
    for t, b in sections(md):
        if t != "Tip-off times":
            continue
        for line in b.split("\n"):
            m = re.match(r"^- \*\*([A-Z]+):\*\* (.+)$", line.strip())
            if not m:
                continue
            for part in m.group(2).split(";"):
                g = re.match(r"\s*(\w{3} \d{1,2}) (\d{1,2}:\d{2}[AP]M) / (\w{3} \d{1,2} \d{1,2}:\d{2}[AP]M)", part)
                if g:
                    out[(m.group(1), g.group(1))] = (g.group(2), g.group(3))
    return out


def lock_times(md):
    """{'Fri 20': Melbourne day and time} of each day's first tip-off, when ESPN locks this league's adds."""
    m = re.search(r"^- \*\*First game of the day \(adds lock\):\*\* (.+)$", md, re.M)
    out = {}
    for part in (m.group(1).split(";") if m else []):
        g = re.match(r"\s*(\w{3} \d{1,2}) \d{1,2}:\d{2}[AP]M / (\w{3} \d{1,2} \d{1,2}:\d{2}[AP]M)", part)
        if g:
            out[g.group(1)] = g.group(2)
    return out


def set_locks(moves, md):
    """Give each move the add deadline: the first tip-off of the day it lands."""
    locks = lock_times(md)
    for mv in moves:
        mv["lock_mel"] = locks.get(" ".join(mv["day"].split()[:2]), "")


def clock(s):
    """'Thu 19 02:00PM' -> 'Thu 19, 2:00 PM'."""
    return re.sub(r"(\w{3} \d{1,2} )?0?(\d{1,2}):(\d{2})([AP]M)",
                  lambda m: f"{(m.group(1) or '').strip()}{', ' if m.group(1) else ''}{int(m.group(2))}:{m.group(3)} {m.group(4)}", s)


def game_tip(tips, occ, day):
    """A game's tip-off from either team's line (the list names only some teams)."""
    d = " ".join(day.split()[:2])
    return tips.get((occ["team"], d)) or tips.get((occ["opp"].lstrip("@"), d))


def attach_games(moves, days, tips):
    """Give each move the dropped player's last game before it and the added player's first game."""
    order = [d["day"] for d in days]
    for mv in moves:
        at = order.index(mv["day"]) if mv["day"] in order else None
        mv["drop_after"] = mv["add_before"] = None
        if at is None:
            continue
        for d in reversed(days[:at]):
            o = next((x for x in d["occ"] if x["name"] == mv["drop"]), None)
            if o and o["opp"]:
                tip = game_tip(tips, o, d["day"])
                mv["drop_after"] = {"day": d["day"], "opp": o["opp"], "tip_mel": tip[1] if tip else ""}
                break
        for d in days[at:]:
            o = next((x for x in d["occ"] if x["name"] == mv["add"]), None)
            if o and o["opp"]:
                tip = game_tip(tips, o, d["day"])
                mv["add_before"] = {"day": d["day"], "opp": o["opp"], "tip_mel": tip[1] if tip else ""}
                break


def fill_drop_after(moves, md):
    """The dropped player's last game before the move, from the whole week, when the best plan's
    day table starts later (a slot freed on Saturday) and so cannot show his earlier games."""
    days, tips = week_days(md), tip_times(md)
    teams = {plain(r[0]): r[1] for t, b in sections(md) if t == "Our roster" for r in table_rows(b)}
    for mv in moves:
        team = teams.get(mv["drop"])
        if mv.get("drop_after") or not team or mv["day"] not in days:
            continue
        before = [d for d in days[:days.index(mv["day"])] if (team, " ".join(d.split()[:2])) in tips]
        if before:
            tip = tips[(team, " ".join(before[-1].split()[:2]))]
            mv["drop_after"] = {"day": before[-1], "opp": None, "tip_mel": tip[1]}


def versus(opp):
    if not opp:
        return ""
    return f"at {opp[1:]}" if opp.startswith("@") else f"vs {opp}"


def game(opp):
    return f"his game {versus(opp)}" if opp else "his game"


def drop_text(mv):
    a = mv.get("drop_after")
    if a:
        return (f"Drop {who(mv['drop'], mv.get('drop_rate'))} after {game(a['opp'])} ends ({a['day']}"
                + (f", tip-off {clock(a['tip_mel'])} Melbourne" if a["tip_mel"] else "") + ").")
    if "drop_after" in mv:
        return f"Drop {who(mv['drop'], mv.get('drop_rate'))} any time: he has no game left before the move."
    return f"Drop {who(mv['drop'], mv.get('drop_rate'))}."


def add_text(mv):
    """The add step: only the deadline matters, the day's first NBA tip-off (ESPN locks adds then)."""
    if mv.get("lock_mel"):
        return f"Add {who(mv['add'], mv.get('add_rate'))} before {clock(mv['lock_mel'])} Melbourne, that day's first NBA tip-off."
    if mv.get("by_mel"):
        return f"Add {who(mv['add'], mv.get('add_rate'))} before {clock(mv['by_mel'])} Melbourne."
    return f"Add {who(mv['add'], mv.get('add_rate'))}."


def parse_news(md):
    flags, changed = [], None
    for t, b in sections(md):
        if t == "Summary":
            for r in table_rows(b):
                if len(r) >= 7:
                    flags.append({"player": plain(r[0]), "team": r[1], "league": r[2], "flags": r[3],
                                  "rate": plain(r[4]), "status": plain(r[6])})
        elif t.startswith("What changed for us"):
            changed = b
    return {"flags": flags, "changed_md": changed}


def parse_slump(md):
    flagged = []
    for t, b in sections(md):
        if t != "By team":
            continue
        for team, tb in sections(b, 3):
            m = re.match(r"(.+): (\d+)$", team)
            if not m or m.group(2) == "0":
                continue
            for r in table_rows(tb):
                gap = next((plain(c) for c in r if re.fullmatch(r"\*\*[−-][\d.]+\*\*", c)), "")
                name, tag = untag(plain(r[0]))
                flagged.append({"player": name, "rate": tag, "fantasy": m.group(1), "gap": gap.replace("−", "-")})
    m = re.search(r"\*\*(\d+) rostered players? (?:is|are) 10\+", md)
    return {"flagged": flagged, "headline": m.group(0).replace("**", "") if m else None}


def parse_injury(md):
    names = []
    for t, b in sections(md):
        if t == "Shortlist":
            for line in b.split("\n"):
                m = re.match(r"^\s*(?:- |\| |\d+\. )\*\*([^*]+)\*\*", line)
                if m and m.group(1).strip() not in names:
                    names.append(m.group(1).strip())
    m = re.search(r"\*\*Injuries:\*\* (\d+) players", md)
    return {"shortlist": names, "injuries": int(m.group(1)) if m else None, "loose": loose_injured(md)}


def loose_injured(md):
    """'Injured and on no roster, by rate': [{player, rate, team, est, days, back, league}], highest rate first."""
    for t, b in sections(md):
        if t.startswith("Injured and on no roster"):
            out = []
            for c in table_rows(b):
                if len(c) < 7:
                    continue
                name, rate = untag(plain(c[0]))
                days = int(c[5]) if re.fullmatch(r"-?\d+", c[5]) else None
                out.append({"player": name, "rate": rate, "team": c[1], "est": c[4], "days": days,
                            "back": "back" in c[6].lower(), "league": plain(c[-3]) if len(c) >= 14 else ""})
            return out
    return []


def parse_trade(md):
    trades = []
    for t, b in sections(md):
        if t == "Summary":
            for r in table_rows(b):
                if len(r) >= 3:
                    trades.append({"date": r[0], "player": plain(r[1]), "move": plain(r[2])})
    return {"trades": trades}


PARSERS = {"matchup": parse_matchup, "news-watch": parse_news, "slump-watch": parse_slump,
           "injury-watch": parse_injury, "trade-watch": parse_trade}


# ------------------------------------------------------------- csv state

def git_rev_at(date):
    """Last commit on or before the end of a UTC date."""
    iso = f"{date[:4]}-{date[4:6]}-{date[6:]}T23:59:59Z"
    r = subprocess.run(["git", "-C", ROOT, "rev-list", "-1", f"--before={iso}", "HEAD"],
                       capture_output=True, text=True)
    return r.stdout.strip() or None


def read_csv_at(rel, rev):
    if rev is None:
        path = os.path.join(ROOT, rel)
        text = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    else:
        r = subprocess.run(["git", "-C", ROOT, "show", f"{rev}:{rel}"], capture_output=True, text=True)
        text = r.stdout if r.returncode == 0 else ""
    return list(csv.DictReader(io.StringIO(text))) if text.strip() else []


# ---------------------------------------------------------------- snapshot

def build_snapshot(date, use_git):
    reps = report_files(date)
    if not reps:
        return None, None
    chosen = {k: v[0] for k, v in reps.items()}
    times = [r["generated"] for r in chosen.values() if r["generated"]]
    when = max(times) if times else dt.datetime.strptime(date + "2359", "%Y%m%d%H%M").replace(tzinfo=UTC)
    key = when.strftime("%Y%m%d-%H%M")
    rev = git_rev_at(date) if use_git else None
    roster = [{"player": r["player"], "team": r.get("team", ""), "slot": r.get("slot", "")}
              for r in read_csv_at("council/roster.csv", rev)]
    overrides = [{k: r.get(k, "") for k in ("player", "kind", "value", "until", "source", "note")}
                 for r in read_csv_at("council/news_overrides.csv", rev)]
    snap = {"key": key, "date": date, "when_utc": when.isoformat(), "roster": roster, "overrides": overrides,
            "reports": [{"kind": k, "file": r["file"], "title": r["title"],
                         "generated": r["generated"].isoformat() if r["generated"] else None,
                         "versions": [x["file"] for x in reps[k][1:]]}
                        for k, r in sorted(chosen.items(), key=lambda kv: kind_rank(kv[0]))]}
    for k, fn in PARSERS.items():
        if k in chosen:
            snap[k] = fn(chosen[k]["md"])
    return snap, chosen


def kind_rank(k):
    order = [x for x, _ in KINDS]
    return (order.index(k) if k in order else len(order), k)


# -------------------------------------------------------------------- diff

def first_suggested(name, history):
    """The run that first suggested adding name, in the unbroken streak of runs up to the newest of history."""
    first = None
    for s in reversed(history or []):
        if name in {m["add"] for m in (s.get("matchup") or {}).get("moves", [])}:
            first = s
        else:
            break
    return short_label(first) if first else None


def diff(prev, cur, history=None):
    """[(group, [(change, text, note)])] — change is added / removed / changed / replaced / moved / kept / picked-up.
    history: the earlier runs of cur's matchup, oldest first, for when each pickup was first suggested."""
    out = []
    if prev is None:
        return out

    def by(rows, key):
        return {key(r): r for r in rows}

    g = []
    rates = {**rates_of(prev), **rates_of(cur)}
    rt = lambda n: who(n, rates.get(n, ""))
    pr, cr = by(prev.get("roster", []), lambda r: r["player"]), by(cur.get("roster", []), lambda r: r["player"])
    for p in cr:
        if p not in pr:
            g.append(("added", f"{rt(p)} ({cr[p]['team']})"))
    for p in pr:
        if p not in cr:
            g.append(("removed", f"{rt(p)} ({pr[p]['team']})"))
    for p in cr:
        if p in pr and cr[p]["slot"] != pr[p]["slot"]:
            g.append(("changed", f"{rt(p)}: {pr[p]['slot']} → {cr[p]['slot']}"))
    out.append(("Our roster", g))

    g = []
    pm, cm = prev.get("matchup") or {}, cur.get("matchup") or {}
    if cm.get("title") and cm.get("title") != pm.get("title"):
        g.append(("changed", f"New matchup: {cm['title']}"))
    if cm.get("score") and pm.get("score") and cm.get("title") == pm.get("title") and cm["score"] != pm["score"]:
        g.append(("changed", f"Score {fmt_pair(pm['score'])} → {fmt_pair(cm['score'])}"))
    if cm.get("projection") and pm.get("projection") and cm.get("title") == pm.get("title"):
        a, b = margin(pm["projection"]), margin(cm["projection"])
        if cm["projection"] != pm["projection"]:
            g.append(("changed", f"Projected final {fmt_pair(pm['projection'])} → {fmt_pair(cm['projection'])} "
                                 f"(margin {a:+,} → {b:+,})"))
    if cm.get("adds") and pm.get("adds") and cm.get("title") == pm.get("title") and cm["adds"]["left"] != pm["adds"]["left"]:
        g.append(("changed", f"Adds left {pm['adds']['left']} → {cm['adds']['left']}"))
    out.append(("Matchup", g))

    g = []
    pmv = {m["add"]: m for m in pm.get("moves", [])} if cm.get("title") == pm.get("title") else {}
    cmv = {m["add"]: m for m in cm.get("moves", [])}
    gone = [n for n in pmv if n not in cmv]
    taken = set()
    day = lambda mv: " ".join(mv["day"].split()[:2])
    for n, mv in cmv.items():
        since = first_suggested(n, history)
        note = f"suggested since {since}" if since else ""
        if n in pmv:
            if pmv[n]["day"] != mv["day"] or pmv[n]["drop"] != mv["drop"]:
                g.append(("moved", f"{rt(n)}: {day(pmv[n])}, for {rt(pmv[n]['drop'])} → {day(mv)}, for {rt(mv['drop'])}", note))
            else:
                g.append(("kept", f"{rt(n)}: {day(mv)}, for {rt(mv['drop'])}", note))
            continue
        was = next((r for r in gone if r not in taken and (pmv[r]["drop"] == mv["drop"] or pmv[r]["day"] == mv["day"])), None)
        if was:
            taken.add(was)
            ws = first_suggested(was, history) or (short_label(prev) if prev else "")
            g.append(("replaced", f"{rt(was)} → {rt(n)}: {day(mv)}, for {rt(mv['drop'])}",
                      f"{was.split()[-1]} was suggested from {ws}" if ws else ""))
        else:
            g.append(("added", f"{rt(n)}: {day(mv)}, for {rt(mv['drop'])}", ""))
    for n in gone:
        if n in taken:
            continue
        ws = first_suggested(n, history) or (short_label(prev) if prev else "")
        if n in cr and n not in pr:
            g.append(("picked-up", f"{rt(n)}", f"suggested from {ws}" if ws else ""))
        else:
            g.append(("removed", f"{rt(n)}: no longer suggested", f"suggested from {ws}" if ws else ""))
    order = {"replaced": 0, "added": 1, "moved": 2, "removed": 3, "picked-up": 4, "kept": 5}
    g.sort(key=lambda x: order[x[0]])
    out.append(("Suggested pickups", g))

    g = []
    po = by(prev.get("overrides", []), lambda r: (r["player"], r["kind"]))
    co = by(cur.get("overrides", []), lambda r: (r["player"], r["kind"]))
    for k, r in co.items():
        if k not in po:
            g.append(("added", f"{rt(r['player'])}: {r['kind']} {r['value']}" + (f" until {r['until']}" if r["until"] else "")))
        elif (r["value"], r["until"]) != (po[k]["value"], po[k]["until"]):
            g.append(("changed", f"{rt(r['player'])}: {r['kind']} {po[k]['value']} → {r['value']}"))
    for k, r in po.items():
        if k not in co:
            g.append(("removed", f"{rt(r['player'])}: {r['kind']} {r['value']}"))
    out.append(("News overrides", g))

    g = []
    if "news-watch" in cur and "news-watch" in prev:
        pf = by(prev["news-watch"]["flags"], lambda r: r["player"])
        cf = by(cur["news-watch"]["flags"], lambda r: r["player"])
        rank = lambda r: 0 if r["league"] == "us" else 2 if r["league"] in ("free agent", "waivers") else 1
        rows = []
        for p, r in cf.items():
            if p not in pf:
                rows.append((rank(r), "added", f"{p} ({r['team']}, {r['league']}): {r['flags']}"))
            elif r["status"] != pf[p]["status"]:
                rows.append((rank(r), "changed", f"{p}: {pf[p]['status']} → {r['status']}"))
        for p, r in pf.items():
            if p not in cf:
                rows.append((rank(r) + 3, "removed", f"{p} ({r['team']}): no longer flagged"))
        g = [(c, t) for _, c, t in sorted(rows, key=lambda x: x[0])]
    out.append(("News flags", g))

    g = []
    if "slump-watch" in cur and "slump-watch" in prev:
        ps = {r["player"] for r in prev["slump-watch"]["flagged"]}
        for r in cur["slump-watch"]["flagged"]:
            if r["player"] not in ps:
                g.append(("added", f"{who(r['player'], r.get('rate', ''))} ({r['fantasy']}) {r['gap']}"))
        cs = {r["player"] for r in cur["slump-watch"]["flagged"]}
        for r in prev["slump-watch"]["flagged"]:
            if r["player"] not in cs:
                g.append(("removed", f"{who(r['player'], r.get('rate', ''))} ({r['fantasy']}) is back within 10"))
    out.append(("Slump flags", g))

    g = []
    if "injury-watch" in cur and "injury-watch" in prev:
        ps, cs = prev["injury-watch"]["shortlist"], cur["injury-watch"]["shortlist"]
        g += [("added", n) for n in cs if n not in ps] + [("removed", n) for n in ps if n not in cs]
    out.append(("Injury shortlist", g))

    g = []
    if "trade-watch" in cur:
        pt = {t["player"] for t in (prev.get("trade-watch") or {}).get("trades", [])}
        g += [("added", f"{t['player']}: {t['move']} ({t['date']})") for t in cur["trade-watch"]["trades"]
              if t["player"] not in pt]
    out.append(("Trades", g))
    return out


def margin(pair):
    return pair[0] - pair[1]


def fmt_pair(pair):
    return f"{pair[0]:,} to {pair[1]:,}"


# ---------------------------------------------------------------- markdown

def safe_href(url):
    if re.fullmatch(r"#[a-z][\w-]*", url):  # a section of this page
        return url
    if url.startswith(("http://", "https://")):
        return url
    path = url.split("#")[0]
    if path.endswith(".md"):
        return REPO_BLOB + posixpath.normpath(posixpath.join("docs/analysis", path))
    return None


def emph(t):
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?![\s*])(.+?)(?<![\s*])\*(?![\w*])", r"<em>\1</em>", t)
    t = re.sub(r"(?<![\w])_(?![\s_])(.+?)(?<![\s_])_(?![\w])", r"<em>\1</em>", t)
    return t


def inline(text):
    keep = []

    def hold(s):
        keep.append(s)
        return f"\x00{len(keep) - 1}\x00"

    t = html.escape(text, quote=False)
    t = re.sub(r"`([^`]+)`", lambda m: hold(f"<code>{m.group(1)}</code>"), t)

    def link(m):
        href = safe_href(html.unescape(m.group(2)))
        label = emph(m.group(1))
        if not href:
            return hold(label)
        if href.startswith("#"):
            return hold(f'<a href="{html.escape(href, quote=True)}">{label}</a>')
        return hold(f'<a href="{html.escape(href, quote=True)}" target="_blank" rel="noopener noreferrer">{label}</a>')

    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, t)
    t = emph(t)
    while "\x00" in t:
        t = re.sub(r"\x00(\d+)\x00", lambda m: keep[int(m.group(1))], t)
    return t


LIST_ITEM = re.compile(r"^(\s*)([-*+]|\d+\.)\s+(.*)$")


def md_to_html(md, shift=1, skip_h1=True):
    lines = md.split("\n")
    out, i, n, para = [], 0, len(lines), []

    def flush():
        if para:
            out.append(f"<p>{inline(' '.join(para))}</p>")
            para.clear()

    while i < n:
        line = lines[i]
        s = line.strip()
        if s.startswith("```"):
            flush()
            j, buf = i + 1, []
            while j < n and not lines[j].strip().startswith("```"):
                buf.append(lines[j])
                j += 1
            out.append(f'<div class="scroll"><pre><code>{html.escape(chr(10).join(buf))}</code></pre></div>')
            i = j + 1
            continue
        h = re.match(r"^(#{1,6})\s+(.*)$", line)
        if h:
            flush()
            lvl = len(h.group(1))
            if not (skip_h1 and lvl == 1):
                tag = f"h{min(6, lvl + shift)}"
                out.append(f"<{tag}>{inline(h.group(2).strip())}</{tag}>")
            i += 1
            continue
        if re.fullmatch(r"(-{3,}|\*{3,})", s):
            flush()
            out.append("<hr>")
            i += 1
            continue
        if s.startswith("|") and i + 1 < n and re.match(r"^\s*\|?\s*:?-{2,}", lines[i + 1]):
            flush()
            head = [c.strip() for c in s.strip("|").split("|")]
            seps = [c.strip() for c in lines[i + 1].strip().strip("|").split("|")]
            align = ["num" if c.endswith(":") and not c.startswith(":") else "" for c in seps]
            rows, j = [], i + 2
            while j < n and lines[j].strip().startswith("|"):
                rows.append([c.strip() for c in lines[j].strip().strip("|").split("|")])
                j += 1

            def cell(tag, c, k):
                cls = f' class="{align[k]}"' if k < len(align) and align[k] else ""
                return f"<{tag}{cls}>{inline(c)}</{tag}>"

            th = "".join(cell("th", c, k) for k, c in enumerate(head))
            tb = "".join("<tr>" + "".join(cell("td", c, k) for k, c in enumerate(r)) + "</tr>" for r in rows)
            out.append(f'<div class="scroll"><table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>')
            i = j
            continue
        if LIST_ITEM.match(line):
            flush()
            items, j = [], i
            while j < n:
                m = LIST_ITEM.match(lines[j])
                if m:
                    items.append([len(m.group(1).expandtabs(4)), m.group(2)[0].isdigit(), m.group(3),
                                  m.group(2)[:-1] if m.group(2)[0].isdigit() else None])
                    j += 1
                elif lines[j].strip() and lines[j].startswith((" ", "\t")) and items:
                    items[-1][2] += " " + lines[j].strip()
                    j += 1
                elif not lines[j].strip() and j + 1 < n and (LIST_ITEM.match(lines[j + 1]) or
                                                             lines[j + 1].startswith(("  ", "\t"))):
                    j += 1
                else:
                    break
            out.append(build_list(items))
            i = j
            continue
        if s.startswith(">"):
            flush()
            buf, j = [], i
            while j < n and lines[j].strip().startswith(">"):
                buf.append(lines[j].strip()[1:].strip())
                j += 1
            out.append(f"<blockquote>{md_to_html(chr(10).join(buf), shift, skip_h1)}</blockquote>")
            i = j
            continue
        if not s:
            flush()
        else:
            para.append(s)
        i += 1
    flush()
    return "\n".join(out)


def build_list(items):
    html_out, idx = [], 0
    while idx < len(items):
        part, idx = _list(items, idx, items[idx][0])
        html_out.append(part)
    return "".join(html_out)


def _list(items, idx, indent):
    ordered, start = items[idx][1], items[idx][3]
    tag = "ol" if ordered else "ul"
    attr = f' start="{start}"' if ordered and start and start != "1" else ""
    parts = [f"<{tag}{attr}>"]
    while idx < len(items) and items[idx][0] == indent:
        text = inline(items[idx][2])
        idx += 1
        child = ""
        while idx < len(items) and items[idx][0] > indent:
            sub, idx = _list(items, idx, items[idx][0])
            child += sub
        parts.append(f"<li>{text}{child}</li>")
    parts.append(f"</{tag}>")
    return "".join(parts), idx


# ------------------------------------------------------------------- html

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700'
         '&family=Fira+Code:wght@500&family=Fira+Sans:ital,wght@0,400;0,500;0,600;1,400&display=swap">')

CSS = """
/* Layout: a sticky run bar, a scoreboard strip, the change ledger and moves, then each report as an expandable panel. */
:root {
  --bg: #F4F6F8; --surface: #FFFFFF; --sunken: #ECEFF3; --ink: #16202A; --muted: #556170; --line: #D8DDE4;
  --accent: #B04E19; --accent-ink: #FFFFFF; --accent-soft: #FAEADF;
  --good: #1C6E46; --good-soft: #E2F2E9; --bad: #AD2A20; --bad-soft: #FAE6E3; --info: #24539F; --info-soft: #E5EDF9;
  --font-display: "Barlow Condensed", "Arial Narrow", "Roboto Condensed", system-ui, sans-serif;
  --font-body: "Fira Sans", system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
  --font-mono: "Fira Code", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {
  --bg: #0E1318; --surface: #151C23; --sunken: #1B232C; --ink: #E4E9EF; --muted: #9BA7B3; --line: #2A3440;
  --accent: #F08A4C; --accent-ink: #1B0F07; --accent-soft: #3A2416;
  --good: #5CC995; --good-soft: #13301F; --bad: #F2867B; --bad-soft: #3B1A17; --info: #8EB2F2; --info-soft: #18263D;
  color-scheme: dark; } }
:root[data-theme="dark"] {
  --bg: #0E1318; --surface: #151C23; --sunken: #1B232C; --ink: #E4E9EF; --muted: #9BA7B3; --line: #2A3440;
  --accent: #F08A4C; --accent-ink: #1B0F07; --accent-soft: #3A2416;
  --good: #5CC995; --good-soft: #13301F; --bad: #F2867B; --bad-soft: #3B1A17; --info: #8EB2F2; --info-soft: #18263D;
  color-scheme: dark; }
* { box-sizing: border-box; }
body { margin: 0; background: var(--bg); color: var(--ink); font: 400 15px/1.55 var(--font-body); }
body::before { content: ""; position: fixed; inset: 0 0 auto; height: env(safe-area-inset-top, 0px); z-index: 10; background: var(--surface); }
a { color: var(--info); text-underline-offset: 2px; }
a:hover { color: var(--accent); }
a:focus-visible, summary:focus-visible, button:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; border-radius: 3px; }
.wrap { max-width: 1180px; margin: 0 auto; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }
.runbar { position: sticky; top: env(safe-area-inset-top, 0px); z-index: 5; background: var(--surface); border-bottom: 1px solid var(--line); }
.runbar .wrap { display: flex; flex-wrap: wrap; align-items: center; gap: 8px 16px; padding-block: 10px; }
.brand { font: 700 18px/1 var(--font-display); letter-spacing: .04em; text-transform: uppercase; color: var(--accent); }
.runbar .when { color: var(--muted); font-size: 13px; }
.runbar nav { margin-left: auto; display: flex; flex-wrap: wrap; gap: 6px; }
.btn { display: inline-flex; align-items: center; min-height: 36px; padding: 0 12px; border: 1px solid var(--line); border-radius: 18px; color: var(--ink); text-decoration: none; font-size: 13px; font-weight: 500; background: var(--surface); transition: border-color .15s, color .15s; }
.btn:hover { border-color: var(--accent); color: var(--accent); }
.btn[aria-disabled="true"] { color: var(--muted); opacity: .55; pointer-events: none; }
main { padding-block: 20px 56px; display: grid; gap: 28px; }
main > * { min-width: 0; }
h1, h2 { font-family: var(--font-display); font-weight: 700; letter-spacing: .01em; text-wrap: balance; margin: 0; }
h1 { font-size: clamp(28px, 4.4vw, 40px); line-height: 1.05; }
h2 { font-size: 24px; line-height: 1.15; }
.eyebrow { font: 500 11px/1.3 var(--font-mono); letter-spacing: .1em; text-transform: uppercase; color: var(--muted); margin: 0 0 6px; }
.sub { color: var(--muted); margin: 6px 0 0; }
.board { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 12px; }
.tile { background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 14px 16px; display: grid; gap: 4px; align-content: start; min-width: 0; }
.tile .label { font: 500 11px/1.2 var(--font-mono); letter-spacing: .09em; text-transform: uppercase; color: var(--muted); }
.tile .value { font: 700 36px/1 var(--font-display); font-variant-numeric: tabular-nums; }
.tile .value small { font-size: 18px; color: var(--muted); font-weight: 600; }
.tile .note { font-size: 13px; color: var(--muted); }
.tile.next .value { font-size: 22px; line-height: 1.15; }
.tile .step { display: grid; grid-template-columns: 20px 1fr; gap: 6px; font-size: 13px; line-height: 1.45; }
.tile .step b { font: 600 11px/20px var(--font-mono); text-align: center; height: 20px; border-radius: 50%; background: var(--accent-soft); color: var(--accent); }
.lead-up { color: var(--good); } .lead-down { color: var(--bad); }
.pips { display: flex; gap: 5px; margin-top: 4px; }
.pip { width: 14px; height: 14px; border-radius: 50%; border: 2px solid var(--accent); }
.pip.on { background: var(--accent); }
.panel { background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 18px 20px; min-width: 0; }
.panel > h2 { margin-bottom: 12px; }
.ledger { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px 24px; }
.ledger h3 { font: 600 13px/1.3 var(--font-body); margin: 0 0 6px; color: var(--muted); text-transform: uppercase; letter-spacing: .06em; }
.ledger ul { list-style: none; margin: 0; padding: 0; display: grid; gap: 6px; }
.ledger li { display: flex; gap: 8px; align-items: baseline; }
.ledger details.more { margin-top: 8px; }
.ledger details.more > summary { cursor: pointer; color: var(--info); font-size: 13px; font-weight: 500; min-height: 32px; display: flex; align-items: center; }
.ledger details.more ul { margin-top: 6px; }
.chip { flex: none; font: 500 10.5px/1 var(--font-mono); letter-spacing: .06em; text-transform: uppercase; padding: 4px 7px; border-radius: 4px; }
.chip.added { background: var(--good-soft); color: var(--good); }
.chip.removed { background: var(--bad-soft); color: var(--bad); }
.chip.changed { background: var(--info-soft); color: var(--info); }
.chip.new { background: var(--accent-soft); color: var(--accent); }
.quiet { color: var(--muted); font-size: 14px; margin: 0; }
.compare { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 16px; }
.compare h3 { font: 600 15px/1.3 var(--font-body); margin: 0 0 8px; }
.compare ol { margin: 0; padding-left: 22px; display: grid; gap: 8px; }
.compare .when2 { color: var(--muted); font-size: 13px; }
.move b { font-weight: 600; }
.move .by { display: block; color: var(--muted); font-size: 13px; }
.toc { display: flex; flex-wrap: wrap; gap: 6px; }
details.report { background: var(--surface); border: 1px solid var(--line); border-radius: 10px; min-width: 0; }
details.report + details.report { margin-top: 10px; }
details.report > summary { list-style: none; cursor: pointer; padding: 14px 18px; display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 12px; }
details.report > summary::-webkit-details-marker { display: none; }
details.report > summary::before { content: "+"; font: 700 18px/1 var(--font-mono); color: var(--accent); width: 14px; }
details.report[open] > summary::before { content: "\\2212"; }
details.report > summary .t { font: 700 20px/1.15 var(--font-display); }
details.report > summary .d { color: var(--muted); font-size: 13px; }
.md { padding: 0 20px 20px; border-top: 1px solid var(--line); min-width: 0; }
.md h2, .md h3 { font-family: var(--font-display); font-weight: 700; font-size: 20px; margin: 22px 0 8px; }
.md h4 { font-size: 16px; margin: 18px 0 6px; }
.md h5, .md h6 { font-size: 14px; margin: 14px 0 4px; }
.md p, .md li { max-width: 78ch; }
.md ul, .md ol { padding-left: 22px; }
.md li + li { margin-top: 3px; }
.md code { font: 500 12.5px/1.4 var(--font-mono); background: var(--sunken); padding: 1px 5px; border-radius: 4px; }
.md pre { margin: 0; padding: 12px; background: var(--sunken); border-radius: 8px; }
.md pre code { background: none; padding: 0; }
.md blockquote { margin: 10px 0; padding: 4px 14px; border-left: 3px solid var(--line); color: var(--muted); }
.md hr { border: 0; border-top: 1px solid var(--line); margin: 18px 0; }
.scroll { overflow-x: auto; margin: 10px 0; max-width: 100%; }
table { border-collapse: collapse; font-size: 13px; font-variant-numeric: tabular-nums; min-width: 100%; }
th, td { text-align: left; vertical-align: top; padding: 6px 10px; border-bottom: 1px solid var(--line); }
th { font-weight: 600; color: var(--muted); background: var(--sunken); white-space: nowrap; }
td.num, th.num { text-align: right; }
tbody tr:hover td { background: var(--sunken); }
.call .md { border-top: 0; padding: 0; }
.runs { list-style: none; margin: 0; padding: 0; display: grid; gap: 8px; }
.run { display: grid; grid-template-columns: minmax(150px, 1.1fr) minmax(170px, 1.6fr) minmax(120px, 1fr) minmax(130px, 1fr); gap: 6px 16px; align-items: center; background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 12px 16px; text-decoration: none; color: var(--ink); transition: border-color .15s; }
.run:hover { border-color: var(--accent); color: var(--ink); }
.run .d1 { font: 700 18px/1.1 var(--font-display); }
.run .d2, .run .meta { color: var(--muted); font-size: 13px; }
.run .mt { font-weight: 500; }
.run .nums { font-variant-numeric: tabular-nums; font-size: 14px; }
.bar { position: relative; height: 10px; background: var(--sunken); border-radius: 5px; margin-top: 6px; }
.bar::after { content: ""; position: absolute; left: 50%; top: -2px; bottom: -2px; width: 1px; background: var(--muted); }
.bar span { position: absolute; top: 0; bottom: 0; border-radius: 5px; }
.bar .pos { left: 50%; background: var(--good); }
.bar .neg { right: 50%; background: var(--bad); }
.latest { display: grid; gap: 4px; }
footer { color: var(--muted); font-size: 13px; padding-block: 0 40px; }
@media (max-width: 720px) {
  .run { grid-template-columns: 1fr 1fr; }
  .tile .value { font-size: 30px; }
  .md { padding: 0 14px 16px; }
  details.report > summary { padding: 12px 14px; }
  .panel { padding: 16px 14px; }
}
@media (prefers-reduced-motion: reduce) { * { transition: none !important; scroll-behavior: auto !important; } }
"""


CAL_N = 7  # the calendar's CSS covers up to seven game days
CSS += """
/* Chart series: us orange, them blue (validated with dataviz/validate_palette.js, light on #FFFFFF, dark on #151C23). */
:root { --us: #B04E19; --them: #24539F; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) { --us: #E07A3C; --them: #6E9AE6; } }
:root[data-theme="dark"] { --us: #E07A3C; --them: #6E9AE6; }
/* Sections link to each other; the sticky bar must not cover a heading it jumps to. */
[id^="sec-"], details.report { scroll-margin-top: 116px; }
.runbar .secnav { border-top: 1px solid var(--line); margin-left: 0; display: block; }
.runbar .secnav .wrap { flex-wrap: nowrap; }
.secnav .wrap { display: flex; gap: 2px; overflow-x: auto; padding-block: 4px; scrollbar-width: thin; }
.secnav a { flex: none; display: inline-flex; align-items: center; min-height: 34px; padding: 0 10px; border-radius: 6px; font-size: 13px; font-weight: 500; color: var(--muted); text-decoration: none; white-space: nowrap; }
.secnav a:hover { background: var(--sunken); color: var(--ink); }
/* Header: the run's name on the left, the four watches as expanding cards on the right. */
.hero { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.3fr); gap: 18px 28px; align-items: stretch; }
.hero h1 { margin-top: 2px; }
.skills { display: flex; gap: 6px; min-height: 252px; padding: 6px; border-radius: 10px; background: var(--sunken); border: 1px solid var(--line); }
.sk { flex: 1 1 0; min-width: 46px; position: relative; overflow: hidden; cursor: pointer; border-radius: 7px; background: var(--surface); border: 1px solid color-mix(in srgb, var(--accent) 45%, var(--line)); transition: flex-grow .5s ease, border-color .2s; }
.sk:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px; }
.sk-tab { position: absolute; left: 50%; top: 50%; width: 16em; text-align: center; transform: translate(-50%, -50%) rotate(-90deg); transition: transform .5s, opacity .25s; font: 600 12px/1.2 var(--font-mono); letter-spacing: .1em; text-transform: uppercase; color: var(--accent); white-space: nowrap; }
.sk-tab b { color: var(--ink); margin-left: 6px; }
.sk-body { position: absolute; inset: 0; min-width: 260px; padding: 12px 14px; display: grid; align-content: start; gap: 6px; opacity: 0; visibility: hidden; transition: opacity .25s; }
.sk-body h3 { margin: 0; font: 700 19px/1.1 var(--font-display); color: var(--accent); }
.sk-body .big { font: 700 28px/1 var(--font-display); font-variant-numeric: tabular-nums; }
.sk-body .big small { font: 500 13px/1.3 var(--font-body); color: var(--muted); margin-left: 6px; }
.sk-body ul { margin: 0; padding-left: 16px; font-size: 13px; line-height: 1.4; display: grid; gap: 3px; }
.sk-body .sub { margin: 0; font-size: 12px; font-weight: 600; color: var(--muted); }
.sk-body .go { font-size: 13px; font-weight: 600; }
.sk-body .when3 { font-size: 12px; color: var(--muted); }
.sk:hover, .sk:focus-within, .skills:not(:hover):not(:focus-within) .sk.lead { flex-grow: 4.2; border-color: var(--accent); }
.sk:hover .sk-tab, .sk:focus-within .sk-tab, .skills:not(:hover):not(:focus-within) .sk.lead .sk-tab { opacity: 0; transform: translate(-50%, -50%) rotate(0); }
.sk:hover .sk-body, .sk:focus-within .sk-body, .skills:not(:hover):not(:focus-within) .sk.lead .sk-body { opacity: 1; visibility: visible; transition-delay: .18s; }
/* Projections chart */
.chart { position: relative; height: 290px; outline: none; }
.chart:focus-visible { outline: 2px solid var(--accent); outline-offset: 4px; border-radius: 6px; }
.chart svg { position: absolute; inset: 0; overflow: visible; }
.chart svg text { font-family: var(--font-body); font-size: 12px; fill: var(--muted); paint-order: stroke; stroke: var(--surface); stroke-width: 4px; stroke-linejoin: round; }
.chart svg text.end { fill: var(--ink); font-weight: 600; }
.chart .g { stroke: var(--line); stroke-width: 1; }
.chart .g.z { stroke: var(--muted); }
.chart .mk { stroke: var(--surface); stroke-width: 2; }
.chart .guide { stroke: var(--muted); stroke-width: 1; stroke-dasharray: 3 3; }
.chart .hit { cursor: crosshair; }
.chart .tip { position: absolute; z-index: 2; pointer-events: none; min-width: 180px; padding: 8px 10px; border-radius: 8px; background: var(--surface); border: 1px solid var(--line); box-shadow: 0 4px 14px rgba(0, 0, 0, .14); font-size: 13px; line-height: 1.45; font-variant-numeric: tabular-nums; }
.legend { display: flex; flex-wrap: wrap; gap: 6px 16px; margin: 4px 0 10px; font-size: 13px; color: var(--muted); }
.legend span { display: inline-flex; align-items: center; gap: 6px; }
.legend i { display: inline-block; width: 22px; border-top: 2px solid; }
.legend i.dash { border-top-style: dashed; }
.legend i.dot { border-top: 3px dotted; width: 18px; }
details.tbl { margin-top: 10px; }
details.tbl > summary, details.psub > summary { cursor: pointer; color: var(--info); font-size: 13px; font-weight: 500; min-height: 36px; display: flex; align-items: center; }
.ph { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 4px 16px; }
/* The week: one card per game day; the chosen day's detail below. Radios keep it working without script. */
.cal { position: relative; }
.cal > input { position: absolute; opacity: 0; width: 1px; height: 1px; pointer-events: none; }
.days { display: grid; grid-auto-flow: column; grid-auto-columns: minmax(150px, 1fr); gap: 8px; overflow-x: auto; scroll-snap-type: x mandatory; padding: 2px 2px 6px; }
.day { scroll-snap-align: start; display: grid; gap: 6px; align-content: start; padding: 10px 12px; border: 1px solid var(--line); border-radius: 10px; background: var(--surface); cursor: pointer; transition: border-color .15s, background .15s; }
.day:hover { border-color: var(--accent); }
.day .dd { font: 700 24px/1 var(--font-display); }
.day .dm { font-size: 12px; color: var(--muted); line-height: 1.35; }
.vs { display: grid; grid-template-columns: auto minmax(0, 1fr) auto; gap: 3px 6px; align-items: center; font-size: 12px; font-variant-numeric: tabular-nums; }
.vs .b { height: 7px; border-radius: 4px; background: var(--sunken); position: relative; overflow: hidden; }
.vs .b span { position: absolute; left: 0; top: 0; bottom: 0; border-radius: 4px; }
.mvc { display: block; font-size: 12px; line-height: 1.35; padding: 5px 7px; border-radius: 6px; background: var(--accent-soft); }
.panes { margin-top: 10px; }
.pane { display: none; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 16px 24px; padding: 14px 16px; border: 1px solid var(--line); border-radius: 10px; background: var(--surface); }
.pane .phd { grid-column: 1 / -1; display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 16px; }
.pane .phd b { font: 700 20px/1.1 var(--font-display); }
.pane .phd span { color: var(--muted); font-size: 13px; }
.pane h3 { margin: 0 0 6px; font: 600 13px/1.3 var(--font-body); color: var(--muted); }
.pane ul { list-style: none; margin: 0; padding: 0; display: grid; gap: 4px; font-size: 13.5px; }
.pane li { display: flex; justify-content: space-between; gap: 10px; }
.pane li .t { color: var(--muted); white-space: nowrap; font-variant-numeric: tabular-nums; }
.pane li .st { display: block; color: var(--muted); font-size: 12px; line-height: 1.35; }
.pane ul.steps { gap: 6px; }
.pane ul.steps li { display: block; }
.badge { font-size: 11px; font-weight: 600; padding: 1px 6px; border-radius: 4px; margin-left: 6px; white-space: nowrap; background: var(--sunken); color: var(--muted); }
.badge.soft { background: var(--good-soft); color: var(--good); }
.badge.tough { background: var(--bad-soft); color: var(--bad); }
.badge.out, .badge.sits { background: var(--bad-soft); color: var(--bad); }
.badge.stream { background: var(--accent-soft); color: var(--accent); }
/* The plan: the call, every plan on one scale, the steps; the rest folds away. */
.callbox { border-left: 3px solid var(--accent); padding: 2px 0 2px 14px; }
.callbox .md, .stepsbox .md { border-top: 0; padding: 0; }
.plan-grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 18px 28px; margin-top: 16px; }
.plan-grid h3, .moves-col h3 { margin: 0 0 8px; font: 600 15px/1.3 var(--font-body); }
.alts { display: grid; gap: 8px; }
.alt { display: grid; grid-template-columns: minmax(0, 1.5fr) minmax(90px, 1.3fr) auto; gap: 4px 10px; align-items: center; font-size: 13px; line-height: 1.35; }
.alt .trk { position: relative; height: 22px; }
.alt .trk::before { content: ""; position: absolute; left: 0; right: 0; top: 50%; border-top: 1px solid var(--line); }
.alt .ref { position: absolute; top: 0; bottom: 0; border-left: 1px dashed var(--muted); }
.alt .dot { position: absolute; top: 50%; width: 12px; height: 12px; margin: -6px 0 0 -6px; border-radius: 50%; background: var(--muted); box-shadow: 0 0 0 2px var(--surface); }
.alt.on .dot { background: var(--us); width: 14px; height: 14px; margin: -7px 0 0 -7px; }
.alt.on .nm, .alt.on .v { font-weight: 600; }
.alt .v { white-space: nowrap; font-variant-numeric: tabular-nums; }
.alts .axis { display: flex; justify-content: space-between; font-size: 12px; color: var(--muted); }
details.psub { border-top: 1px solid var(--line); margin-top: 6px; }
details.psub[open] { padding-bottom: 6px; }
details.psub .md { border-top: 0; padding: 0; }
/* Moves: one line per player */
.mvlist { list-style: none; margin: 0; padding: 0; display: grid; gap: 10px; }
.mvlist .mvd { font-weight: 600; }
.mvlist .mvd span { font-weight: 400; color: var(--muted); font-size: 13px; }
.mvlist ul { margin: 2px 0 0; padding-left: 18px; display: grid; gap: 2px; }
.ledger .nt { color: var(--muted); font-size: 13px; }
.chip.replaced, .chip.moved { background: var(--info-soft); color: var(--info); }
.chip.kept { background: var(--sunken); color: var(--muted); }
.chip.picked-up { background: var(--good-soft); color: var(--good); }
@media (max-width: 860px) { .hero, .plan-grid { grid-template-columns: minmax(0, 1fr); } }
@media (max-width: 600px) {
  .runbar .wrap { flex-wrap: nowrap; gap: 8px; padding-block: 8px; }
  .runbar .secnav .wrap { padding-block: 2px; }
  .runbar .when { display: none; }
  .brand { font-size: 15px; flex: none; }
  .runbar nav { flex-wrap: nowrap; gap: 4px; }
  .runbar nav .btn { min-height: 36px; padding: 0 9px; font-size: 12px; white-space: nowrap; }
  .skills { flex-direction: column; min-height: 0; }
  .sk { flex: none; }
  .sk-tab { position: static; display: block; width: auto; text-align: left; transform: none; padding: 13px 14px; }
  .sk-body { position: static; display: none; min-width: 0; padding: 0 14px 14px; }
  .sk-body h3 { display: none; }
  .sk:hover .sk-tab, .sk:focus-within .sk-tab, .skills:not(:hover):not(:focus-within) .sk.lead .sk-tab { opacity: 1; transform: none; }
  .sk:hover .sk-body, .sk:focus-within .sk-body, .skills:not(:hover):not(:focus-within) .sk.lead .sk-body { display: grid; }
  .chart { height: 250px; }
  .alt { grid-template-columns: minmax(0, 1fr) auto; }
  .alt .trk { grid-column: 1 / -1; grid-row: 2; }
}
""" + "".join(
    f".cal > input:nth-of-type({i}):checked ~ .days > .day:nth-child({i}) {{ border-color: var(--accent); background: var(--accent-soft); box-shadow: inset 0 0 0 1px var(--accent); }}\n"
    f".cal > input:nth-of-type({i}):checked ~ .panes > .pane:nth-child({i}) {{ display: grid; }}\n"
    f".cal > input:nth-of-type({i}):focus-visible ~ .days > .day:nth-child({i}) {{ outline: 2px solid var(--accent); outline-offset: 2px; }}\n"
    for i in range(1, CAL_N + 1))


def esc(s):
    return html.escape(str(s), quote=True)


def mel(when_iso):
    w = dt.datetime.fromisoformat(when_iso)
    return w.astimezone(MEL)


def run_label(snap):
    m = mel(snap["when_utc"])
    return f"{m:%a} {m.day} {m:%b %Y}, {m:%-I:%M %p} Melbourne"


def short_label(snap):
    m = mel(snap["when_utc"])
    return f"{m:%a} {m.day} {m:%b}"


def when_label(snap):
    m = mel(snap["when_utc"])
    return f"{m:%a} {m.day} {m:%b}, {m:%-I:%M %p}"


def page(title, body, standalone=True, script=""):
    head = (f"<title>{esc(title)}</title>"
            '<meta name="claude:viewport-fit-sides" content="cover">'
            f"{FONTS}<style>{CSS}</style>")
    if not standalone:
        return head + body
    return ("<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\">"
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
            f"{head}</head><body>{body}{script}</body></html>")


def time_of(mel_clock):
    """'Wed 09 11:00AM' -> '11:00 AM'."""
    m = re.search(r"0?(\d{1,2}):(\d{2})([AP]M)", mel_clock or "")
    return f"{int(m.group(1))}:{m.group(2)} {m.group(3)}" if m else ""


def rate_num(tag):
    m = re.match(r"\d+\.\d", tag or "")
    return float(m.group(0)) if m else 0.0


def last_name(name):
    parts = name.split()
    return " ".join(parts[-2:]) if len(parts) > 2 and parts[-1].rstrip(".") in ("Jr", "Sr", "II", "III", "IV") else parts[-1]


def verdict(lead):
    return f"win by {lead:,}" if lead > 0 else f"lose by {-lead:,}" if lead < 0 else "tie"


# ------------------------------------------------------------- the header

SKILLS = [("news-watch", "News watch"), ("injury-watch", "Injury watch"), ("slump-watch", "Slump watch"), ("trade-watch", "Trade watch")]


def skill_card(snap, rates, statuses=None):
    """The four watches as expanding cards: a count on the tab, the headline and a link to the report inside."""
    present = {r["kind"]: r for r in snap["reports"]}
    cards = []
    for kind, label in SKILLS:
        rep = present.get(kind)
        if not rep or kind not in snap:
            continue
        d, sub = snap[kind], ""
        st = lambda n: f' · {statuses[n]}' if INJURED.search((statuses or {}).get(n, "")) else ""
        rt = lambda n, own="": who(n, rates.get(n) or own)
        if kind == "news-watch":
            flags = d.get("flags", [])
            ours = [f for f in flags if f["league"] == "us"]
            count, unit = len(flags), f"players flagged, {len(ours)} of ours"
            items = [f'{rt(f["player"], f.get("rate", ""))}: {f["flags"]}{st(f["player"])}' for f in ours[:3]]
        elif kind == "injury-watch":
            count, unit = d.get("injuries") or 0, "injured players across the league"
            back = [r for r in d.get("loose", []) if r["back"]][:3]
            short = d.get("shortlist", [])
            sub = "Best due back soon, on no roster" if back else ""
            items = [f'{who(r["player"], r["rate"])} ({r["team"]}{", waivers" if r["league"] == "Waivers" else ""}): '
                     f'ESPN est. {r["est"]}' for r in back]
            items += ([f'Shortlist: {", ".join(rt(n) + st(n) for n in short[:2])}'] if short
                      else [] if back else ["No pickup shortlisted this run."])
        elif kind == "slump-watch":
            fl = d.get("flagged", [])
            count, unit = len(fl), "rostered players 10+ FP/g under projection"
            items = [f'{rt(r["player"], r.get("rate", ""))} {r["gap"]} ({r["fantasy"]}){st(r["player"])}' for r in fl[:3]]
        else:
            tr = d.get("trades", [])
            count, unit = len(tr), "traded players this season"
            items = [f'{rt(t["player"])}: {t["move"]}, {t["date"]}{st(t["player"])}' for t in tr[:3]]
        gen = mel(rep["generated"]).strftime("%a %-d %b, %-I:%M %p") if rep.get("generated") else ""
        cards.append(f'<div class="sk{" lead" if not cards else ""}" tabindex="0" aria-label="{esc(label)}: {count} {esc(unit)}">'
                     f'<span class="sk-tab" aria-hidden="true">{esc(label)}<b>{count}</b></span>'
                     f'<div class="sk-body"><h3>{esc(label)}</h3><div class="big">{count:,}<small>{esc(unit)}</small></div>'
                     + (f'<p class="sub">{esc(sub)}</p>' if sub else "")
                     + (f'<ul>{"".join(f"<li>{esc(t)}</li>" for t in items)}</ul>' if items else "")
                     + f'<a class="go" href="#rep-{esc(kind)}">Read the report ↓</a>'
                     + (f'<span class="when3">Run {esc(gen)} Melbourne</span>' if gen else "") + "</div></div>")
    return f'<div class="skills" aria-label="Watches in this run">{"".join(cards)}</div>' if cards else ""


def section_nav(links):
    return ('<nav class="secnav" aria-label="Sections"><div class="wrap">'
            + "".join(f'<a href="#{esc(h)}">{esc(t)}</a>' for h, t in links) + "</div></nav>")


# ------------------------------------------------------------- the scoreboard

def tiles(snap):
    m = snap.get("matchup") or {}
    out = []
    if m.get("score"):
        us, them = m["score"]
        lead = us - them
        cls = "lead-up" if lead > 0 else "lead-down" if lead < 0 else ""
        word = "up" if lead > 0 else "down" if lead < 0 else "level"
        out.append(f'<div class="tile"><span class="label">Score</span><span class="value">{us:,}<small> to </small>{them:,}</span>'
                   f'<span class="note {cls}">{word} {abs(lead):,}</span></div>')
    if m.get("projection"):
        us, them = m["projection"]
        lead = us - them
        cls = "lead-up" if lead > 0 else "lead-down"
        label = ("Projected final, after " + ", ".join(esc(x) for x in m["swaps"])) if m.get("swaps") else "Projected final, no more moves"
        best = m.get("best") or {}
        plan = plan_final(m)
        out.append(f'<div class="tile"><span class="label">{label}</span><span class="value">{us:,}<small> to </small>{them:,}</span>'
                   f'<span class="note {cls}">margin {lead:+,}</span>'
                   + (f'<span class="note">With the plan ({esc(best["gain"])}, {best["adds"]} adds): about {plan:,} to {them:,}. '
                      '<a href="#sec-plan">The plan ↓</a></span>' if plan is not None else "") + "</div>")
    if m.get("adds"):
        a = m["adds"]
        pips = "".join(f'<span class="pip{" on" if k < a["left"] else ""}"></span>' for k in range(a["limit"]))
        plan_note = (f'<span class="note">{a["left"] - a["plan"]} planned for {", ".join(esc(x) for x in m.get("swaps", []))}, '
                     f'{a["plan"]} for the moves</span>' if a.get("plan") is not None else "")
        out.append(f'<div class="tile"><span class="label">Adds left</span><span class="value">{a["left"]}<small> of {a["limit"]}</small></span>'
                   f'<span class="pips" role="img" aria-label="{a["left"]} of {a["limit"]} adds left">{pips}</span>{plan_note}</div>')
    for sw in m.get("swaps", []):
        out_p, _, in_p = sw.partition(" → ")
        out.append(f'<div class="tile next"><span class="label">Planned first · claim or swap</span>'
                   f'<span class="value">{esc(out_p)} → {esc(in_p)}</span>'
                   f'<span class="note">The plan assumes {esc(in_p)} replaces {esc(out_p)}.</span></div>')
    if m.get("moves"):
        mv = m["moves"][0]
        lock = clock(mv["lock_mel"]) if mv.get("lock_mel") else ""
        out.append(f'<div class="tile next"><span class="label">Next move · {esc(mv["day"])}</span>'
                   + (f'<span class="value">Adds by {esc(lock)}</span>' if lock else "")
                   + f'<span class="step"><b>1</b>{esc(drop_text(mv))}</span>'
                   f'<span class="step"><b>2</b>{esc(add_text(mv))}</span>'
                   f'<a class="note" href="#sec-week">The whole week ↓</a></div>')
    return f'<section class="board" id="sec-overview" aria-label="Scoreboard">{"".join(out)}</section>' if out else ""


def plan_final(m):
    """Our final with the chosen plan: the projected final with no moves plus the plan's gain over no moves (both matchup.py's)."""
    best = m.get("best") or {}
    if not m.get("projection") or not best.get("gain"):
        return None
    return int(round(m["projection"][0] + float(best["gain"])))


# ------------------------------------------------------------- the projections chart

def matchup_runs(snaps, snap):
    """The runs of this run's matchup, oldest first, up to and including it."""
    t = (snap.get("matchup") or {}).get("title")
    if not t:
        return []
    return [s for s in sorted(snaps, key=lambda s: s["key"])
            if (s.get("matchup") or {}).get("title") == t and s["key"] <= snap["key"]]


def chart_section(runs, sid="sec-chart"):
    pts = []
    for s in runs:
        m = s["matchup"]
        if not m.get("projection"):
            continue
        w = mel(s["when_utc"])
        pts.append({"label": f"{w:%a} {w.day}", "time": f"{w:%-I:%M %p}", "score": m.get("score"),
                    "proj": m["projection"], "plan": plan_final(m), "gain": (m.get("best") or {}).get("gain")})
    if not pts:
        return ""
    labels = [p["label"] for p in pts]
    for p in pts:
        if labels.count(p["label"]) > 1:
            p["tick"] = p["label"] + " " + p["time"].replace(":00", "").replace(" ", "").lower()
    last = pts[-1]
    head = f"Projected to {verdict(last['proj'][0] - last['proj'][1])} with no more moves"
    if last["plan"] is not None:
        head += f", to {verdict(last['plan'] - last['proj'][1])} with the plan"
    title = runs[-1]["matchup"]["title"].split(":")[0]
    rows = "".join(
        f'<tr><td>{esc(p["label"] + ", " + p["time"])}</td><td class="num">{fmt_pair(p["score"]) if p["score"] else "—"}</td>'
        f'<td class="num">{fmt_pair(p["proj"])}</td><td class="num">{f"{p[chr(112) + chr(108) + chr(97) + chr(110)]:,}" if p["plan"] is not None else "—"}</td></tr>'
        for p in pts)
    data = json.dumps({"points": pts}, separators=(",", ":"))
    return (f'<section class="panel"{f" id={chr(34)}{sid}{chr(34)}" if sid else ""}><div class="ph"><h2>{esc(head)}</h2></div>'
            f'<p class="sub" style="margin:2px 0 8px">{esc(title)}, {len(pts)} run{"s" if len(pts) != 1 else ""}: each run\'s projected final and the score at that run. '
            'The plan line is the projected final plus the chosen plan\'s gain over no moves, both from <code>matchup.py</code>.</p>'
            '<div class="legend"><span><i style="border-color:var(--us)"></i>Us, projected final</span>'
            '<span><i class="dash" style="border-color:var(--us)"></i>Us, with the plan</span>'
            '<span><i style="border-color:var(--them)"></i>Them, projected final</span>'
            '<span><i class="dot" style="border-color:var(--us)"></i><i class="dot" style="border-color:var(--them)"></i>Score at the run</span></div>'
            f'<div class="chart" tabindex="0" data-chart="{esc(data)}" role="img" '
            f'aria-label="{esc(head)}. Use the left and right arrow keys to step through the runs."></div>'
            '<details class="tbl"><summary>Show the numbers as a table</summary><div class="scroll"><table><thead><tr><th>Run (Melbourne)</th>'
            '<th class="num">Score</th><th class="num">Projected final</th><th class="num">With the plan</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div></details></section>')


# ------------------------------------------------------------- the week calendar

MARKS = {"x+": ("soft", "soft matchup"), "x−": ("tough", "tough matchup"), "x-": ("tough", "tough matchup"),
         "o": ("out", "listed out"), "stream": ("stream", "stream"), "sits": ("sits", "sits")}


INJURED = re.compile(r"\b(out|day-to-day|doubtful|questionable|suspended|back \d|sits)\b", re.I)


def _player_rows(rows, statuses):
    out = []
    for name, rate, team, mark, tip in sorted(rows, key=lambda r: -rate_num(r[1])):
        cls, word = MARKS.get(mark, ("", ""))
        st = (statuses or {}).get(name, "")
        out.append(f'<li><span>{esc(who(name, rate))} <span class="t">{esc(team)}</span>'
                   + (f'<span class="badge {cls}">{esc(word)}</span>' if word else "")
                   + (f'<span class="st">{esc(st)}</span>' if st and INJURED.search(st) else "")
                   + f'</span><span class="t">{esc(time_of(tip))}</span></li>')
    return f'<ul>{"".join(out)}</ul>' if out else '<p class="quiet">Nobody.</p>'


def slots_text(w):
    if w.get("overfull"):
        return "overfull: a game adds nothing"
    return f"{w['open']} open slot{'' if w['open'] == 1 else 's'}"


def week_calendar(m, uid, statuses=None):
    week = (m.get("week") or [])[:CAL_N]
    if not week:
        return ""
    order = {w["day"]: i for i, w in enumerate(week)}
    plan = {d["day"]: d for d in m.get("days", [])}
    moves = m.get("moves", [])
    gone = {}
    for mv in moves:
        if mv["day"] in order:
            gone.setdefault(mv["drop"], order[mv["day"]])
    added = {mv["add"] for mv in moves}
    tips, locks = m.get("tips", {}), m.get("locks", {})
    rates = m.get("rates", {})
    scale = max([w["our_lineup"] or 0 for w in week] + [w["their_lineup"] or 0 for w in week]
                + [d.get("lineup") or 0 for d in plan.values()]) or 1
    inputs, cards, panes = [], [], []
    for i, w in enumerate(week):
        short = " ".join(w["day"].split()[:2])
        pd = plan.get(w["day"], {})
        ours = pd.get("lineup", w["our_lineup"]) or 0
        theirs = w["their_lineup"] or 0
        lock = time_of(locks.get(short, ""))
        day_moves = [mv for mv in moves if mv["day"] == w["day"]]
        inputs.append(f'<input type="radio" name="{uid}" id="{uid}-{i}"{" checked" if i == 0 else ""} '
                      f'aria-label="{esc(w["day"])}">')
        chips = "".join(f'<span class="mvc">{esc(who(last_name(mv["drop"]), mv.get("drop_rate")))} → '
                        f'{esc(who(last_name(mv["add"]), mv.get("add_rate")))}</span>' for mv in day_moves)
        gain = pd.get("gain", "")
        cards.append(
            f'<label class="day" for="{uid}-{i}"><span class="dd">{esc(short)}</span>'
            f'<span class="dm">Melbourne {esc(w["mel"])}' + (f' · adds by {esc(lock)}' if lock else "") + '</span>'
            f'<span class="vs"><span>Us</span><span class="b"><span style="width:{100 * ours / scale:.0f}%;background:var(--us)"></span></span><span>{ours:,}</span>'
            f'<span>Them</span><span class="b"><span style="width:{100 * theirs / scale:.0f}%;background:var(--them)"></span></span><span>{theirs:,}</span></span>'
            f'<span class="dm">{esc(slots_text(w))}'
            + (f' · plan {esc(gain)}' if gain and gain not in ("+0.0", "0.0") else "") + "</span>"
            + (chips or '<span class="dm">No move</span>') + "</label>")
        sits = {n for n, _ in pd.get("sits", [])}
        ours_rows = []
        for p in m.get("ours", []):
            mark = p["days"].get(short)
            if not mark or (p["player"] in gone and gone[p["player"]] <= i):
                continue
            ours_rows.append((p["player"], rates.get(p["player"]) or p["rate"], p["team"], "sits" if p["player"] in sits else mark,
                              tips.get(f'{p["team"]}|{short}', "")))
        for o in pd.get("occ", []):
            if o["opp"] and o["name"] in added and not any(r[0] == o["name"] for r in ours_rows):
                ours_rows.append((o["name"], o["rate"] or rates.get(o["name"], ""), o["team"], "stream",
                                  tips.get(f'{o["team"]}|{short}', "")))
        theirs_rows = [(p["player"], rates.get(p["player"]) or p["rate"], p["team"], p["days"][short], tips.get(f'{p["team"]}|{short}', ""))
                       for p in m.get("theirs", []) if p["days"].get(short)]
        streams = (m.get("streamers") or {}).get(w["day"], [])[:4]
        steps = "".join(f"<li>{esc(drop_text(mv))}</li><li>{esc(add_text(mv))}</li>" for mv in day_moves)
        panes.append(
            f'<div class="pane"><div class="phd"><b>{esc(w["day"])}</b><span>Melbourne {esc(w["mel"])}'
            + (f' · adds lock {esc(lock)}' if lock else "") + f'</span><span>Us {ours:,} · them {theirs:,} · {esc(slots_text(w))}</span></div>'
            + (f'<div><h3>Moves</h3><ul class="steps">{steps}</ul></div>' if steps else "")
            + f'<div><h3>Our games ({len(ours_rows)})</h3>{_player_rows(ours_rows, statuses)}</div>'
            + (f'<div><h3>Best free agents for an empty slot</h3><ul>'
               + "".join(f'<li><span>{esc(who(s["name"], s["rate"]))} <span class="t">{esc(s["team"])}</span>'
                         + (f'<span class="st">{esc(statuses[s["name"]])}</span>' if INJURED.search((statuses or {}).get(s["name"], "")) else "")
                         + '</span>'
                         f'<span class="t">{esc(s["gain"])}</span></li>' for s in streams) + "</ul></div>" if streams else "")
            + f'<div><h3>{esc(m.get("opponent") or "Their")} games ({len(theirs_rows)})</h3>{_player_rows(theirs_rows, statuses)}</div></div>')
    return (f'<div class="cal">{"".join(inputs)}<div class="days">{"".join(cards)}</div>'
            f'<div class="panes">{"".join(panes)}</div></div>')


def player_status(snap):
    """{name: status} for the calendar and the cards: the matchup's roster tables, then the news watch, then a
    news override's confirmed return (ESPN's estimate stays beside it, labelled, as the scripts write it)."""
    m = snap.get("matchup") or {}
    out = {}
    for f in (snap.get("news-watch") or {}).get("flags", []):
        if f.get("status") and f["status"] != "active":
            out[f["player"]] = f["status"]
    for r in snap.get("overrides", []):
        if r.get("kind") == "return" and r.get("value"):
            try:
                back = f"news: back {dt.date.fromisoformat(r['value']):%d %b}"
            except ValueError:
                continue
            out[r["player"]] = f"{out[r['player']]}; {back}" if r["player"] in out and "news:" not in out[r["player"]] else out.get(r["player"], back)
    for p in m.get("ours", []) + m.get("theirs", []):
        if p.get("status"):
            out[p["player"]] = p["status"]
    return out


def week_section(m, uid, sid="sec-week", statuses=None):
    cal = week_calendar(m, uid, statuses)
    if not cal:
        return ""
    return (f'<section class="panel"{f" id={chr(34)}{sid}{chr(34)}" if sid else ""}><div class="ph"><h2>This week, day by day</h2></div>'
            '<p class="sub" style="margin:2px 0 12px">Each card is a US game day: our lineup with the plan against theirs, '
            'the add deadline in Melbourne time and the moves that land that day. Pick a day for its games, tip-offs and free agents. '
            '“Soft” and “tough” matchups are information only.</p>' + cal + "</section>")


# ------------------------------------------------------------- the plan

PLAN_ROLES = {"The call", "Calendar", "Steps"}


def alternatives(alts, them):
    if len(alts) < 2:
        return ""
    vals = [a["lineup"] for a in alts]
    lo, hi = min(vals), max(vals)
    pad = max(8, (hi - lo) * 0.12)
    lo, hi = lo - pad, hi + pad
    pos = lambda v: 100 * (v - lo) / (hi - lo)
    base = next((a["lineup"] for a in alts if re.search(r"no moves", a["plan"], re.I)), None)
    rows = "".join(
        f'<div class="alt{" on" if a["chosen"] else ""}"><span class="nm">{esc(a["plan"])}</span>'
        f'<span class="trk">' + (f'<span class="ref" style="left:{pos(base):.1f}%"></span>' if base is not None else "")
        + f'<span class="dot" style="left:{pos(a["lineup"]):.1f}%"></span></span><span class="v">{a["lineup"]:,}</span></div>'
        for a in alts)
    return (f'<div class="alts" role="img" aria-label="Our lineup total for each plan">{rows}'
            f'<div class="axis"><span>{lo:,.0f}</span><span>dashed line: no moves</span><span>{hi:,.0f}</span></div></div>')


def plan_section(m):
    pm = m.get("plan_md")
    if not pm:
        return ""
    subs = sections(pm, 3)
    named = dict(subs)
    alts = alternatives(m.get("alternatives") or [], (m.get("projection") or [0, 0])[1])
    if "The call" not in named:  # a plan written before the fixed layout: as written
        return (f'<section class="panel call" id="sec-plan"><p class="eyebrow">Matchup plan</p><h2>{esc(plain(m["plan_title"]))}</h2>'
                + (f'<div class="plan-grid"><div><h3>Every plan, our lineup total</h3>{alts}</div></div>' if alts else "")
                + f'<div class="md">{md_to_html(pm, shift=1)}</div></section>')
    call = named["The call"].strip()
    mh = re.match(r"^\*\*(.+?)\*\*\s*", call)
    head = re.sub(r"^The call:\s*", "", plain(mh.group(1))).rstrip(".") if mh else "The call"
    rest = call[mh.end():] if mh else call
    folds = "".join(f'<details class="psub"><summary>{esc(t)}</summary><div class="md">{md_to_html(b, shift=2)}</div></details>'
                    for t, b in subs if t not in PLAN_ROLES and b.strip())
    cal = named.get("Calendar", "").strip()
    return (f'<section class="panel" id="sec-plan"><p class="eyebrow">Matchup plan</p><h2>{esc(head)}</h2>'
            f'<div class="callbox" style="margin-top:10px"><div class="md">{md_to_html(rest, shift=2)}</div></div>'
            f'<div class="plan-grid"><div class="stepsbox"><h3>Steps</h3><div class="md">{md_to_html(named.get("Steps", ""), shift=2)}</div></div>'
            + (f'<div><h3>Every plan, our lineup total</h3>{alts}</div>' if alts else "<div></div>") + "</div>"
            + (f'<details class="psub"><summary>Calendar for every plan</summary><div class="md">{md_to_html(cal, shift=2)}</div></details>' if cal else "")
            + folds + "</section>")


# ------------------------------------------------------------- what changed, and the moves

def ledger(changes, prev):
    if prev is None:
        return ('<section class="panel" id="sec-changes"><h2>What changed</h2><p class="quiet">This is the first run in the archive, '
                "so there is nothing to compare with.</p></section>")
    groups = []

    def li(item):
        c, t = item[0], item[1]
        note = f'<span class="nt"> · {esc(item[2])}</span>' if len(item) > 2 and item[2] else ""
        return f'<li><span class="chip {c}">{c.replace("-", " ")}</span><span>{esc(t)}{note}</span></li>'

    for name, items in changes:
        if items:
            shown, rest = items[:8], items[8:]
            more = (f'<details class="more"><summary>Show {len(rest)} more</summary><ul>{"".join(li(x) for x in rest)}</ul></details>'
                    if rest else "")
            groups.append(f"<div><h3>{esc(name)}</h3><ul>{''.join(li(x) for x in shown)}</ul>{more}</div>")
    body = "".join(groups) or '<p class="quiet">Nothing in the tracked lists changed.</p>'
    return (f'<section class="panel" id="sec-changes"><h2>What changed since {esc(short_label(prev))}</h2>'
            f'<p class="sub" style="margin:-6px 0 14px">Against the previous run, {esc(run_label(prev))}.</p>'
            f'<div class="ledger">{body}</div></section>')


def moves_list(moves, other_adds, rates=None):
    if not moves:
        return '<p class="quiet">No move list in this run\'s matchup report.</p>'
    groups = []
    for mv in moves:
        mv = {**mv, **{k + "_rate": mv.get(k + "_rate") or (rates or {}).get(mv[k], "") for k in ("drop", "add")}}
        if groups and groups[-1][0] == mv["day"]:
            groups[-1][1].append(mv)
        else:
            groups.append((mv["day"], [mv]))
    out = []
    for day, mvs in groups:
        lock = clock(mvs[0]["lock_mel"]) if mvs[0].get("lock_mel") else ""
        lines = []
        for mv in mvs:
            new = ' <span class="chip new">new</span>' if other_adds is not None and mv["add"] not in other_adds else ""
            lines.append(f'<li>Drop {esc(who(mv["drop"], mv.get("drop_rate")))}</li>'
                         f'<li>Add <b>{esc(mv["add"])}</b>{esc(" (" + mv["add_rate"] + ")" if mv.get("add_rate") else "")} ({esc(mv["team"])}){new}</li>')
        out.append(f'<li><div class="mvd">{esc(day)}' + (f'<span> · adds by {esc(lock)}</span>' if lock else "")
                   + f'</div><ul>{"".join(lines)}</ul></li>')
    return f'<ol class="mvlist">{"".join(out)}</ol>'


def compare(snap, prev):
    cm = snap.get("matchup") or {}
    pm = (prev or {}).get("matchup") or {}
    if not cm and not pm:
        return ""
    prev_adds = {m["add"] for m in pm.get("moves", [])} if prev else None
    rates = {**rates_of(prev or {}), **rates_of(snap)}
    left = (f'<div class="moves-col"><h3>Suggested now</h3><p class="quiet">'
            + (f'Best plan {esc(cm["best"]["gain"])} with {cm["best"]["adds"]} adds. ' if cm.get("best") else "")
            + 'Steps with deadlines: <a href="#sec-week">This week</a>.</p>'
            + moves_list(cm.get("moves"), prev_adds, rates)
            + (f'<p class="quiet" style="margin-top:8px">Left holding: {esc(cm["holding"])}</p>' if cm.get("holding") else "") + "</div>")
    right = ""
    if prev:
        right = (f'<div class="moves-col"><h3>At the last run · {esc(when_label(prev))}</h3><p class="quiet">'
                 + (f'{esc(pm.get("title", "").split(":")[0])}, best plan {esc(pm["best"]["gain"])} with {pm["best"]["adds"]} adds.'
                    if pm.get("best") else esc(pm.get("title") or "")) + "</p>"
                 + moves_list(pm.get("moves"), None, rates) + "</div>")
    return f'<section class="panel" id="sec-moves"><h2>Moves: now and last run</h2><div class="compare">{left}{right}</div></section>'


def digest(kind, snap, rep):
    if kind == "matchup":
        m = snap.get("matchup") or {}
        bits = []
        if m.get("score"):
            bits.append(f"score {fmt_pair(m['score'])}")
        if m.get("projection"):
            bits.append(f"projected {fmt_pair(m['projection'])}")
        return " · ".join(bits)
    if kind == "news-watch":
        return f"{len(snap['news-watch']['flags'])} players flagged"
    if kind == "slump-watch":
        return snap["slump-watch"]["headline"] or f"{len(snap['slump-watch']['flagged'])} flagged"
    if kind == "injury-watch":
        i = snap["injury-watch"]
        return (f"{i['injuries']} injuries" if i["injuries"] else "") + (f" · shortlist {', '.join(i['shortlist'])}" if i["shortlist"] else "")
    if kind == "trade-watch":
        return f"{len(snap['trade-watch']['trades'])} traded players"
    m = re.search(r"lottery rookies are running at \*\*([\d.]+)×", rep["md"])
    return f"lottery rookies at {m.group(1)}× projection" if m else ""


# ------------------------------------------------------------- the reports, without what the page already shows

STUBS = {  # matchup report sections the page shows elsewhere -> one line that links there
    "The rest of the week": "Day by day in [This week](#sec-week).",
    "Tip-off times": "Each day's add deadline and our games' tip-offs are in [This week](#sec-week).",
    "Best streamer each day": "Each day's best free agents are in [This week](#sec-week).",
    "Best plan": "The best plan's days and moves are in [This week](#sec-week), its steps in [The plan](#sec-plan).",
}
SENTENCE = re.compile(r"(?<!\bJr)(?<!\bSr)(?<!\bvs)(?<!\bSt)(?<!\bNo)\.\s+(?=[A-Z])")


def condense_notes(body):
    """A report's Notes section (council/notes.csv), one sentence per note."""
    out = [f"From [council/notes.csv]({REPO_BLOB}council/notes.csv), one line each; the report file has them in full."]
    for line in body.split("\n"):
        s = line.strip()
        if s.startswith("**Triggered now") or s.startswith("**About players"):
            out += ["", s, ""]
            continue
        m = re.match(r"^- \*\*(.+?)\*\*(.*)$", s)
        if not m:
            continue
        name, rest = m.group(1), m.group(2)
        rate = re.match(r" \((%s)\)" % TAG, rest)
        rest = re.sub(r"^(?: \((?:[^()]|\([^()]*\))*\))*,?\s*", "", rest)
        rest = re.sub(r"\s*\*\(Recorded.*$", "", rest)
        cond = ""
        c = re.match(r"^when (.+?) is out \(", rest)
        if c:
            end = rest.find("): ")
            in_force = "(now:" in rest[:end + 1]
            cond = f", when {c.group(1)} is out ({'in force now' if in_force else 'not in force now'})"
            rest = rest[end + 3:] if end >= 0 else rest
        first = SENTENCE.split(rest, maxsplit=1)[0].rstrip(".")
        out.append(f"- **{name}**" + (f" ({rate.group(1)})" if rate else "") + f"{cond}: {first}.")
    return "\n".join(out)


def trim_report(kind, md, plan_title=None):
    lines, out, i = md.split("\n"), [], 0
    while i < len(lines):
        line = lines[i]
        h = re.match(r"^(#{2,3}) (.+)$", line)
        if h:
            lvl, title = len(h.group(1)), h.group(2).strip()
            j = i + 1
            while j < len(lines) and not re.match(r"^#{1,%d} " % lvl, lines[j]):
                j += 1
            body = "\n".join(lines[i + 1:j])
            stub = None
            if kind == "matchup":
                if lvl == 2 and plan_title and title == plan_title:
                    stub = "The plan is laid out in [The plan](#sec-plan)."
                else:
                    stub = next((v for k, v in STUBS.items() if title.startswith(k)), None)
            if lvl == 2 and title == "Notes" and "council/notes.csv" in body:
                out += [line, "", condense_notes(body), ""]
                i = j
                continue
            if stub:
                out += [line, "", stub, ""]
                i = j
                continue
        out.append(line)
        i += 1
    return "\n".join(out)


# ------------------------------------------------------------- pages

def nav_html(prev, nxt):
    nav = (f'<a class="btn" href="{esc(prev["key"])}.html" data-run="{esc(prev["key"])}">← {esc(short_label(prev))}</a>' if prev
           else '<a class="btn" aria-disabled="true">← Older</a>')
    nav += '<a class="btn" href="index.html" data-run="">All runs</a>'
    nav += (f'<a class="btn" href="{esc(nxt["key"])}.html" data-run="{esc(nxt["key"])}">{esc(short_label(nxt))} →</a>' if nxt
            else '<a class="btn" aria-disabled="true">Newer →</a>')
    return f'<nav aria-label="Runs">{nav}</nav>'


def run_page(snap, chosen, prev, nxt, standalone=True, history=None):
    m = snap.get("matchup") or {}
    rates = rates_of(snap)
    title = m.get("title") or "Skill run"
    history = history or [snap]
    chart = chart_section(history) if m else ""
    statuses = player_status(snap)
    week = week_section(m, f"c{snap['key'].replace('-', '')}", statuses=statuses) if m else ""
    plan = plan_section(m) if m else ""
    links = [("sec-overview", "Overview")] if m else []
    links += [(h, t) for h, t, ok in (("sec-chart", "Projections", chart), ("sec-week", "This week", week), ("sec-plan", "The plan", plan)) if ok]
    links += [("sec-changes", "What changed"), ("sec-moves", "Moves")] if m else [("sec-changes", "What changed")]
    links += [("sec-reports", "Reports"), ("sec-roster", "Roster")]
    bar = (f'<header class="runbar"><div class="wrap"><span class="brand">Draft Council</span>'
           f'<span class="when">Run of {esc(run_label(snap))}</span>{nav_html(prev, nxt)}</div>{section_nav(links)}</header>')
    head = (f'<div class="hero"><div><p class="eyebrow">Skill run · {esc(snap["key"])} UTC</p><h1>{esc(title)}</h1>'
            f'<p class="sub">Run of {esc(run_label(snap))}.</p>'
            f'<p class="sub">Reports: ' + ", ".join(f'<a href="#rep-{esc(r["kind"])}">{esc(LABEL.get(r["kind"], r["kind"]))}</a>'
                                                     for r in snap["reports"]) + ".</p></div>"
            f'{skill_card(snap, rates, statuses)}</div>')
    reps = []
    for r in snap["reports"]:
        rep = chosen[r["kind"]]
        gen = mel(r["generated"]).strftime("%-I:%M %p %a %-d %b") + " Melbourne" if r["generated"] else ""
        vers = ""
        if r["versions"]:
            vers = (" · earlier today: " + ", ".join(f'<a href="{esc(REPO_BLOB + "docs/analysis/" + v)}" target="_blank" rel="noopener noreferrer">{esc(v)}</a>'
                                                     for v in r["versions"]))
        src = f'<a href="{esc(REPO_BLOB + "docs/analysis/" + r["file"])}" target="_blank" rel="noopener noreferrer">{esc(r["file"])}</a>'
        md = trim_report(base_kind(r["kind"]), rep["md"], m.get("plan_title") if r["kind"] == "matchup" else None)
        reps.append(f'<details class="report" id="rep-{esc(r["kind"])}">'
                    f'<summary><span class="t">{esc(r["title"])}</span><span class="d">{esc(digest(r["kind"], snap, rep))}</span></summary>'
                    f'<div class="md"><p class="quiet">Generated {esc(gen)} · source {src}{vers}</p>{md_to_html(md)}</div></details>')
    roster = ", ".join(esc(f"{who(p['player'], rates.get(p['player'], ''))} ({p['team']}{', ' + p['slot'] if p['slot'] not in ('', 'roster') else ''})") for p in snap["roster"])
    body = (f'{bar}<main id="run" class="wrap">{head}{tiles(snap)}{chart}{week}{plan}'
            f'{ledger(diff(prev, snap, history[:-1]), prev)}{compare(snap, prev)}'
            f'<section id="sec-reports"><h2 style="margin-bottom:6px">Reports</h2><p class="quiet" style="margin-bottom:12px">'
            'Each report in full, less what the sections above already show; those parts link back up.</p>'
            f'{"".join(reps)}</section>'
            f'<section class="panel" id="sec-roster"><h2>Our roster at this run</h2><p style="margin:0">{roster or "Not recorded."}</p></section>'
            f'</main><footer class="wrap">Built by <code>council/run_report.py</code> from the run\'s reports, '
            f'<code>council/roster.csv</code> and <code>council/news_overrides.csv</code>. Figures are the scripts\'; the page adds only margins and the plan line.</footer>')
    return page(f"Run {short_label(snap)}", body, standalone, f"<script>{RUN_JS}RunPage.init(document);</script>")


def index_body(snaps, link):
    """The archive's front page: the latest run's scoreboard, projections and week, then every run. link(key) gives each run's href."""
    rows = []
    margins = [abs(margin(s["matchup"]["projection"])) for s in snaps if (s.get("matchup") or {}).get("projection")]
    top = max(margins) if margins else 1
    for k, s in enumerate(snaps):
        m = s.get("matchup") or {}
        score = f"score {fmt_pair(m['score'])}" if m.get("score") else "no score yet"
        proj, bar = "", ""
        if m.get("projection"):
            mg = margin(m["projection"])
            proj = f"projected {fmt_pair(m['projection'])} ({mg:+,})"
            w = 50 * abs(mg) / top
            bar = f'<div class="bar" aria-hidden="true"><span class="{"pos" if mg >= 0 else "neg"}" style="width:{w:.1f}%"></span></div>'
        prev = snaps[k + 1] if k + 1 < len(snaps) else None
        n = sum(1 for _, v in diff(prev, s) for x in v if x[0] != "kept") if prev else 0
        kinds = ", ".join(LABEL.get(r["kind"], r["kind"]) for r in s["reports"])
        rows.append(f'<li><a class="run" href="{esc(link(s["key"]))}" data-run="{esc(s["key"])}">'
                    f'<span><span class="d1">{esc(short_label(s))}</span><br><span class="d2">{esc(mel(s["when_utc"]).strftime("%-I:%M %p"))} Melbourne</span></span>'
                    f'<span><span class="mt">{esc(m.get("title") or "No matchup report")}</span><br><span class="meta">{esc(kinds)}</span></span>'
                    f'<span class="nums">{esc(score)}<br><span class="meta">{esc(proj)}</span>{bar}</span>'
                    f'<span class="meta">{n} change{"s" if n != 1 else ""} since the run before</span></a></li>')
    latest = snaps[0] if snaps else None
    hero, extra = "", ""
    if latest:
        lm = latest.get("matchup") or {}
        hero = (f'<div class="latest"><p class="eyebrow">Latest run</p><h1>{esc(lm.get("title") or "Skill runs")}</h1>'
                f'<p class="sub">{esc(run_label(latest))}. <a href="{esc(link(latest["key"]))}" data-run="{esc(latest["key"])}">Open the latest run</a> '
                'for the plan, what changed and every report.</p></div>')
        if lm:
            extra = chart_section(matchup_runs(snaps, latest), sid="") + week_section(lm, f"i{latest['key'].replace('-', '')}", sid="", statuses=player_status(latest))
    return (f'<div id="indexview"><header class="runbar"><div class="wrap"><span class="brand">Draft Council</span>'
            f'<span class="when">{len(snaps)} runs, newest first</span></div></header>'
            f'<main class="wrap">{hero}{tiles(latest) if latest else ""}{extra}'
            f'<section><h2 style="margin-bottom:12px">Every run</h2><ul class="runs">{"".join(rows)}</ul></section></main>'
            f'<footer class="wrap">Each run page shows the scoreboard, the projections across the matchup, the week day by day, the plan, '
            f'what changed since the run before and every report. The bar is the projected final margin with no more moves, to one scale across runs.</footer></div>')


RUN_JS = r"""
(function () {
  if (window.RunPage) return;
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return '&#' + c.charCodeAt(0) + ';'; }); }
  function f(n) { return Math.round(n).toLocaleString('en-US'); }
  function sgn(n) { n = Math.round(n); return (n > 0 ? '+' : n < 0 ? '\u2212' : '\u00b1') + Math.abs(n).toLocaleString('en-US'); }
  function niceStep(span, count) {
    var raw = span / count, mag = Math.pow(10, Math.floor(Math.log(raw) / Math.LN10)), r = raw / mag;
    return (r <= 1 ? 1 : r <= 2 ? 2 : r <= 2.5 ? 2.5 : r <= 5 ? 5 : 10) * mag;
  }
  var SERIES = [
    { v: function (p) { return p.proj ? p.proj[0] : null; }, c: 'var(--us)', dash: '', name: 'Us', end: true, dot: true },
    { v: function (p) { return p.proj ? p.proj[1] : null; }, c: 'var(--them)', dash: '', name: 'Them', end: true, dot: true },
    { v: function (p) { return p.plan; }, c: 'var(--us)', dash: '7 5', name: 'Plan', end: true, dot: true },
    { v: function (p) { return p.score ? p.score[0] : null; }, c: 'var(--us)', dash: '0.1 6', name: '', end: false, dot: false },
    { v: function (p) { return p.score ? p.score[1] : null; }, c: 'var(--them)', dash: '0.1 6', name: '', end: false, dot: false }
  ];
  function draw(box) {
    var d;
    try { d = JSON.parse(box.getAttribute('data-chart')); } catch (e) { return; }
    var W = box.clientWidth, H = box.clientHeight;
    if (!W || !H || !d.points.length) return;
    var pts = d.points, n = pts.length, narrow = W < 520;
    var M = { l: 46, r: narrow ? 86 : 108, t: 12, b: 30 };
    var all = [1];
    pts.forEach(function (p) { SERIES.forEach(function (s) { var v = s.v(p); if (v != null) all.push(v); }); });
    var hi = Math.max.apply(null, all), step = niceStep(hi, 4), top = Math.ceil(hi * 1.04 / step) * step;
    var iw = W - M.l - M.r, ih = H - M.t - M.b;
    function X(i) { return n === 1 ? M.l + iw / 2 : M.l + 14 + i * (iw - 28) / (n - 1); }
    function Y(v) { return M.t + ih * (1 - v / top); }
    var s = '';
    for (var t = 0; t <= top + 1e-9; t += step) {
      s += '<line class="g' + (t === 0 ? ' z' : '') + '" x1="' + M.l + '" x2="' + (W - M.r + 4) + '" y1="' + Y(t) + '" y2="' + Y(t) + '"/>';
      s += '<text x="' + (M.l - 8) + '" y="' + (Y(t) + 4) + '" text-anchor="end">' + f(t) + '</text>';
    }
    var every = narrow && n > 4 ? 2 : 1;
    pts.forEach(function (p, i) {
      if ((n - 1 - i) % every) return;
      s += '<text x="' + X(i) + '" y="' + (H - 8) + '" text-anchor="middle">' + esc(p.tick || p.label) + '</text>';
    });
    SERIES.forEach(function (sr) {
      var seg = '', pen = false;
      pts.forEach(function (p, i) {
        var v = sr.v(p);
        if (v == null) { pen = false; return; }
        seg += (pen ? 'L' : 'M') + X(i).toFixed(1) + ' ' + Y(v).toFixed(1); pen = true;
      });
      if (seg) s += '<path d="' + seg + '" fill="none" stroke="' + sr.c + '" stroke-width="' + (sr.dot ? 2 : 2.6) + '" stroke-linecap="round" stroke-linejoin="round"' + (sr.dash ? ' stroke-dasharray="' + sr.dash + '"' : '') + '/>';
      pts.forEach(function (p, i) { var v = sr.v(p); if (v != null) s += '<circle class="mk" cx="' + X(i) + '" cy="' + Y(v) + '" r="' + (sr.dot ? 4.5 : 3.5) + '" fill="' + sr.c + '"/>'; });
    });
    var last = pts[n - 1], labs = [];
    SERIES.forEach(function (sr) { if (sr.end && sr.v(last) != null) labs.push({ y: Y(sr.v(last)), t: sr.name + ' ' + f(sr.v(last)) }); });
    labs.sort(function (a, b) { return a.y - b.y; });
    for (var k = 1; k < labs.length; k++) if (labs[k].y - labs[k - 1].y < 15) labs[k].y = labs[k - 1].y + 15;
    labs.forEach(function (l) { s += '<text class="end" x="' + (X(n - 1) + 10) + '" y="' + (l.y + 4) + '">' + esc(l.t) + '</text>'; });
    s += '<line class="guide" x1="0" x2="0" y1="' + M.t + '" y2="' + (M.t + ih) + '" visibility="hidden"/>';
    s += '<rect class="hit" x="' + M.l + '" y="' + M.t + '" width="' + Math.max(iw, 1) + '" height="' + ih + '" fill="transparent"/>';
    box.innerHTML = '<svg width="' + W + '" height="' + H + '" aria-hidden="true">' + s + '</svg><div class="tip" hidden></div>';
    var svg = box.firstChild, tip = box.lastChild, guide = svg.querySelector('.guide');
    box._show = function (i) {
      var p = pts[i], x = X(i), h = '<b>' + esc(p.label + ', ' + p.time) + ' Melbourne</b>';
      if (p.score) h += '<div>Score ' + f(p.score[0]) + ' \u2013 ' + f(p.score[1]) + '</div>';
      if (p.proj) h += '<div>Projected final ' + f(p.proj[0]) + ' \u2013 ' + f(p.proj[1]) + ' (' + sgn(p.proj[0] - p.proj[1]) + ')</div>';
      if (p.plan != null) h += '<div>With the plan ' + f(p.plan) + (p.gain ? ' (' + esc(p.gain) + ')' : '') + '</div>';
      guide.setAttribute('x1', x); guide.setAttribute('x2', x); guide.setAttribute('visibility', 'visible');
      tip.innerHTML = h; tip.hidden = false;
      var tw = tip.offsetWidth, left = x + 12;
      if (left + tw > W) left = x - tw - 12;
      tip.style.left = Math.max(0, left) + 'px'; tip.style.top = M.t + 'px';
      box._i = i;
    };
    box._hide = function () { guide.setAttribute('visibility', 'hidden'); tip.hidden = true; };
    box._n = n;
    var hit = svg.querySelector('.hit');
    hit.addEventListener('pointermove', function (ev) {
      var r = svg.getBoundingClientRect(), x = ev.clientX - r.left, best = 0, bd = 1e9;
      for (var i = 0; i < n; i++) { var dd = Math.abs(X(i) - x); if (dd < bd) { bd = dd; best = i; } }
      box._show(best);
    });
    hit.addEventListener('pointerleave', function () { box._hide(); });
  }
  function init(root) {
    (root || document).querySelectorAll('.chart[data-chart]').forEach(function (box) {
      draw(box);
      if (!box._ro && window.ResizeObserver) { box._ro = new ResizeObserver(function () { draw(box); }); box._ro.observe(box); }
      if (!box._kb) {
        box._kb = 1;
        box.addEventListener('keydown', function (e) {
          if (!box._show || (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight')) return;
          e.preventDefault();
          var i = box._i == null ? box._n - 1 : box._i + (e.key === 'ArrowRight' ? 1 : -1);
          box._show(Math.max(0, Math.min(box._n - 1, i)));
        });
        box.addEventListener('blur', function () { if (box._hide) box._hide(); });
      }
    });
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (!a) return;
    var id = a.getAttribute('href').slice(1);
    if (!id || /^r-\d/.test(id) || id === 'all') return;
    var root = a.closest('#reader, #indexview') || document;
    var el = root.querySelector('[id="' + id.replace(/["\\]/g, '') + '"]');
    if (!el) return;
    e.preventDefault();
    for (var p = el; p; p = p.parentElement) if (p.tagName === 'DETAILS') p.open = true;
    var calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    el.scrollIntoView({ block: 'start', behavior: calm ? 'auto' : 'smooth' });
  });
  window.RunPage = { init: init };
})();
"""

VIEWER_JS = """
<div id="reader" hidden></div>
<script>""" + RUN_JS + """
(function () {
  var index = document.getElementById('indexview'), reader = document.getElementById('reader');
  function wire(root) {
    root.querySelectorAll('a[data-run]').forEach(function (a) {
      var k = a.getAttribute('data-run');
      a.setAttribute('href', k ? '#r-' + k : '#all');
      a.removeAttribute('target');
    });
  }
  function show(key) {
    if (!key) {
      reader.hidden = true; index.hidden = false;
      RunPage.init(index);
      window.scrollTo(0, 0); return;
    }
    reader.innerHTML = '<main class="wrap"><p class="quiet">Loading the run…</p></main>';
    reader.hidden = false; index.hidden = true;
    fetch('runs/' + key + '.html').then(function (r) {
      if (!r.ok) throw new Error(r.status);
      return r.text();
    }).then(function (t) {
      var doc = new DOMParser().parseFromString(t, 'text/html');
      var bar = doc.querySelector('.runbar'), main = doc.querySelector('main'), foot = doc.querySelector('footer');
      reader.innerHTML = (bar ? bar.outerHTML : '') + '<main class="wrap">' + (main ? main.innerHTML : '') + '</main>' +
        (foot ? foot.outerHTML : '');
      wire(reader);
      RunPage.init(reader);
      window.scrollTo(0, 0);
    }).catch(function () {
      reader.innerHTML = '<main class="wrap"><p>This run could not be loaded. <a href="#all">Go back to every run</a>.</p></main>';
    });
  }
  function route() {
    var h = location.hash.replace(/^#/, '');
    show(/^r-\\d{8}-\\d{4}$/.test(h) ? h.slice(2) : '');
  }
  wire(index);
  window.addEventListener('hashchange', route);
  route();
})();
</script>
"""


# -------------------------------------------------------------------- main

def load_snaps():
    snaps = []
    if os.path.isdir(RUNS):
        for f in sorted(os.listdir(RUNS)):
            if re.fullmatch(r"\d{8}-\d{4}\.json", f):
                snaps.append(json.load(open(os.path.join(RUNS, f), encoding="utf-8")))
    return sorted(snaps, key=lambda s: s["key"])


def build(dates, today):
    os.makedirs(RUNS, exist_ok=True)
    built = {}
    for date in dates:
        snap, chosen = build_snapshot(date, use_git=(date != today))
        if not snap:
            continue
        for f in os.listdir(RUNS):  # a same-day run whose reports moved on: keep only the latest key per date
            if f.startswith(date + "-") and f[:13] != snap["key"] and f.endswith(".json"):
                old = json.load(open(os.path.join(RUNS, f), encoding="utf-8"))
                if old.get("files") == [r["file"] for r in snap["reports"]]:
                    os.remove(os.path.join(RUNS, f))
                    if os.path.exists(os.path.join(RUNS, f[:-5] + ".html")):
                        os.remove(os.path.join(RUNS, f[:-5] + ".html"))
        snap["files"] = [r["file"] for r in snap["reports"]]
        kept = os.path.join(RUNS, snap["key"] + ".json")
        if date != today and os.path.exists(kept):  # a past run keeps the roster, overrides and rates recorded when
            old = json.load(open(kept, encoding="utf-8"))  # it was built: git history can be cut short (a shallow clone)
            for k in ("roster", "overrides", "rates"):
                if k in old:
                    snap[k] = old[k]
                else:
                    snap.pop(k, None)
        if date == today:
            fill_rates(snap, next((s for s in reversed(load_snaps()) if s["key"] < snap["key"]), None))
        json.dump(snap, open(os.path.join(RUNS, snap["key"] + ".json"), "w", encoding="utf-8"), indent=1)
        built[snap["key"]] = chosen
    snaps = load_snaps()
    keys = [s["key"] for s in snaps]
    for k, s in enumerate(snaps):
        prev = snaps[k - 1] if k > 0 else None
        nxt = snaps[k + 1] if k + 1 < len(snaps) else None
        path = os.path.join(RUNS, s["key"] + ".html")
        if s["key"] in built:
            open(path, "w", encoding="utf-8").write(run_page(s, built[s["key"]], prev, nxt, history=matchup_runs(snaps, s) or [s]))
        elif os.path.exists(path):  # an earlier run keeps its content; only its prev/next links move
            old = open(path, encoding="utf-8").read()
            new = re.sub(r'<nav aria-label="Runs">.*?</nav>', lambda _: nav_html(prev, nxt), old, count=1, flags=re.S)
            if new != old:
                open(path, "w", encoding="utf-8").write(new)
    newest = list(reversed(snaps))
    open(os.path.join(RUNS, "index.html"), "w", encoding="utf-8").write(
        page("Draft Council Runs", index_body(newest, lambda k: f"{k}.html")))
    open(os.path.join(RUNS, "viewer.html"), "w", encoding="utf-8").write(
        page("Draft Council Runs", index_body(newest, lambda k: f"#r-{k}") + VIEWER_JS, standalone=False))
    return keys, list(built)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--date", help="UTC date of the run, YYYYMMDD (default: today)")
    ap.add_argument("--backfill", action="store_true", help="rebuild every date in docs/analysis")
    a = ap.parse_args()
    today = dt.datetime.now(UTC).strftime("%Y%m%d")
    dates = all_dates() if a.backfill else [a.date or today]
    keys, built = build(dates, today)
    if not built:
        raise SystemExit(f"No reports in docs/analysis for {', '.join(dates)}.")
    for k in built:
        print(f"Wrote docs/runs/{k}.html")
    print(f"Wrote docs/runs/index.html and docs/runs/viewer.html: {len(keys)} runs.")


if __name__ == "__main__":
    main()
