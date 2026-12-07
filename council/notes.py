#!/usr/bin/env python3
"""Notes: findings worth remembering about players, brought back by the reports.

`council/notes.csv` holds one finding per row:

  added    the date it was recorded (YYYY-MM-DD)
  player   the player the finding is about
  when     what brings it up:
             (blank)     whenever the player appears in a report
             out:NAME    when NAME is out: in ESPN's injury feed (any status),
                         or held out by a `return` or `sit` row in
                         council/news_overrides.csv
  note     the finding, in plain words
  source   a link, the box scores it rests on, or "user"
  until    optional last date it applies (blank: no end)

A note whose teammate is out is **triggered**. The injury watch, news watch,
matchup and form reports print a Notes section: triggered notes first, then
the other notes about players the report shows (an `out:` note whose teammate
is playing says so, which warns that the player's numbers came without him).

Usage:
  python council/notes.py add "Ousmane Dieng" --when-out "Jaime Jaquez Jr." \\
      --note "57 FP in 28 min and 43 FP in 31 min in the two games Jaquez missed (28 and 30 Nov)" \\
      --source "ESPN box scores, 28 and 30 Nov"
  python council/notes.py add "Dominick Barlow" --note "..." --until 2026-12-31
  python council/notes.py list          # every note, numbered (expired ones marked)
  python council/notes.py now           # the notes ESPN's injury feed triggers today
  python council/notes.py remove 3 [5 ...]

`add` checks both names against ESPN's player pool and stores them as ESPN
spells them (--no-check skips that, for offline use).
"""
import argparse
import csv
import datetime as dt
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PATH = ROOT / "notes.csv"
FIELDS = ["added", "player", "when", "note", "source", "until"]


def norm(s):
    s = unicodedata.normalize("NFKD", s or "")
    return "".join(c for c in s if not unicodedata.combining(c)).lower().replace(".", "").strip()


def load(today=None, path=PATH):
    """Every note, numbered from 1 in file order, with its trigger and whether it has expired."""
    today = today or dt.date.today()
    if not path.exists():
        return []
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for n, raw in enumerate(csv.DictReader(f), 1):
            r = {k: (raw.get(k) or "").strip() for k in FIELDS}
            r["n"] = n
            r["trigger"] = r["when"][4:].strip() if r["when"].lower().startswith("out:") else ""
            r["expired"] = bool(r["until"]) and dt.date.fromisoformat(r["until"]) < today
            rows.append(r)
    return rows


def save(rows, path=PATH):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows({k: r[k] for k in FIELDS} for r in rows)


def absent_from(feed, news=None, today=None):
    """Who counts as out, as norm(name) -> a short status: ESPN's injury feed (any status), plus
    council/news_overrides.csv rows that hold a player out (a return date ahead, or a sit today)."""
    today = today or dt.date.today()
    out = {}
    for i in (feed or {}).values():
        st = i["status"].lower() + (f', ESPN est. {i["return"]:%d %b}' if i.get("return") else "")
        out[norm(i["player"])] = st
    for name, o in (news or {}).items():
        if o.get("return") and o["return"] > today:
            out[norm(name)] = (out.get(norm(name), "out") + f', news: back {o["return"]:%d %b}')
        elif today in o.get("sit", ()):
            out[norm(name)] = out.get(norm(name), "active") + ", news: sits today"
    return out


def pick(notes, shown, absent):
    """(triggered, about): notes whose teammate is out, then the other live notes about players in `shown`."""
    shown = {norm(x) for x in shown}
    trig, about = [], []
    for r in notes:
        if r["expired"]:
            continue
        if r["trigger"] and norm(r["trigger"]) in absent:
            trig.append(r)
        elif norm(r["player"]) in shown:
            about.append(r)
    return trig, about


def _date(s):
    try:
        return f"{dt.date.fromisoformat(s):%d %b}"
    except ValueError:
        return s


def _named(name, rate_of=None):
    """'Zach Edey (27.0)' when rate_of gives his rate tag, else the bare name."""
    tag = rate_of(name) if rate_of else ""
    return f"{name} ({tag})" if tag else name


def rate_lookup(rows):
    """rate_of for section(), bullet() and text(): name -> his rate tag ('27.0', '33.9 ‡ (23.9)', '29.6 †', or '')."""
    from gamelog import rate_tag  # imported here: the CLI's list and remove stay offline
    by = {norm(r["player"]): r for r in rows}
    return lambda n: rate_tag(by[norm(n)]) if norm(n) in by else ""


def text(r, absent, rate_of=None):
    """A note without the player's name: its condition, the finding and where it came from.

    rate_of (name -> rate tag) puts the teammate's rate beside his name."""
    cond = ""
    if r["trigger"]:
        st, who = absent.get(norm(r["trigger"])), _named(r["trigger"], rate_of)
        cond = (f'when {who} is out (now: **{st}**): ' if st
                else f'when {who} is out ({who} is playing now, so this is not in force): ')
    src = r["source"]
    src = f"[source]({src})" if src.startswith("http") else src
    tail = "Recorded " + _date(r["added"]) + (f"; {src}" if src else "") + (f"; until {_date(r['until'])}" if r["until"] else "")
    return f"{cond}{r['note']} *({tail}.)*"


def about_player(notes, name):
    """The live notes about one player."""
    return [r for r in notes if not r["expired"] and norm(r["player"]) == norm(name)]


def bullet(r, absent, label=None, rate_of=None):
    """One markdown bullet for a note: '- **Name** (27.0) (UTAH, free agent), ...' with rate_of, else without the rate."""
    tag, rt = label(r["player"]) if label else "", rate_of(r["player"]) if rate_of else ""
    return (f'- **{r["player"]}**' + (f" ({rt})" if rt else "") + (f" ({tag})" if tag else "") + ", "
            + text(r, absent, rate_of))


def section(notes, shown, absent, label=None, heading="## Notes", rate_of=None):
    """The report's Notes section as a list of lines, or [] when nothing applies.

    label: name -> 'TEAM, league'; rate_of: name -> rate tag (rate_lookup), '' for none."""
    trig, about = pick(notes, shown, absent)
    if not trig and not about:
        return []
    out = [heading, "",
           "Findings recorded in `council/notes.csv` (`python council/notes.py add`). A note is *triggered* when the "
           "teammate it names is out (ESPN's injury feed, any status, or a news override)."]
    if trig:
        out += ["", "**Triggered now:**", ""] + [bullet(r, absent, label, rate_of) for r in trig]
    if about:
        out += ["", "**About players in this report:**", ""] + [bullet(r, absent, label, rate_of) for r in about]
    return out + [""]


def _resolve(pool, name):
    """ESPN's spelling of a name: an exact match ignoring accents, dots and case, else a unique partial match."""
    key = norm(name)
    exact = [r for r in pool.values() if norm(r["player"]) == key]
    hits = exact or [r for r in pool.values() if key in norm(r["player"])]
    names = sorted({r["player"] for r in hits})
    if len(names) != 1:
        sys.exit(f"'{name}': " + ("no such player in ESPN's pool" if not names else "ambiguous: " + ", ".join(names[:8]))
                 + ". Use the full name, or --no-check.")
    return names[0]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add", help="record a finding")
    a.add_argument("player", help="the player the finding is about")
    a.add_argument("--note", required=True, help="the finding, in plain words")
    a.add_argument("--when-out", metavar="NAME", help="bring it up only when this player is out")
    a.add_argument("--source", default="user", help="a link, the box scores it rests on, or 'user' (default)")
    a.add_argument("--until", help="last date it applies, YYYY-MM-DD")
    a.add_argument("--no-check", action="store_true", help="skip checking the names against ESPN's pool")
    lp = sub.add_parser("list", help="every note, numbered")
    lp.add_argument("--all", action="store_true", help="also list expired notes (they are always numbered)")
    sub.add_parser("now", help="the notes ESPN's injury feed and the news overrides trigger today")
    rm = sub.add_parser("remove", help="delete notes by number (from `list`)")
    rm.add_argument("numbers", nargs="+", type=int)
    args = ap.parse_args()

    today = dt.date.today()
    notes = load(today)
    if args.cmd == "add":
        if args.until:
            dt.date.fromisoformat(args.until)  # fails loudly on a bad date
        player, trigger = args.player.strip(), (args.when_out or "").strip()
        if not args.no_check:
            sys.path.insert(0, str(ROOT))
            from injury_watch import player_pool
            pool, _ = player_pool()
            player = _resolve(pool, player)
            trigger = _resolve(pool, trigger) if trigger else ""
        row = {"added": today.isoformat(), "player": player, "when": f"out:{trigger}" if trigger else "",
               "note": " ".join(args.note.split()), "source": args.source.strip(), "until": args.until or ""}
        save(notes + [row])
        print(f"Added note {len(notes) + 1}: {player}" + (f" (when {trigger} is out)" if trigger else "") + f": {row['note']}")
    elif args.cmd == "list":
        shown = [r for r in notes if args.all or not r["expired"]]
        if not shown:
            print("No notes." if not notes else "No live notes (pass --all for expired ones).")
        for r in shown:
            print(f'{r["n"]:>3}. {r["player"]}' + (f' [when {r["trigger"]} is out]' if r["trigger"] else "")
                  + (" [expired]" if r["expired"] else "") + f': {r["note"]} ({r["source"] or "no source"}; '
                  f'recorded {r["added"]}' + (f'; until {r["until"]}' if r["until"] else "") + ")")
    elif args.cmd == "now":
        sys.path.insert(0, str(ROOT))
        from injuries import injuries as injury_feed
        from news_watch import overrides
        absent = absent_from(injury_feed(), overrides(today), today)
        trig, _ = pick(notes, [], absent)
        print("\n".join(bullet(r, absent) for r in trig) if trig else "No note is triggered today.")
    elif args.cmd == "remove":
        gone = set(args.numbers)
        bad = gone - {r["n"] for r in notes}
        if bad:
            sys.exit("No such note: " + ", ".join(map(str, sorted(bad))))
        save([r for r in notes if r["n"] not in gone])
        print("Removed " + "; ".join(f'{r["n"]}. {r["player"]}' for r in notes if r["n"] in gone))


if __name__ == "__main__":
    main()
