#!/usr/bin/env python3
"""Count how often each robot climbed, from public The Blue Alliance match pages.

Usage:
  python climb_record.py --year 2026 --events cmptx,arc,cur,dal,gal,hop,joh,mil,new 254 1678
  python climb_record.py --year 2026 --until 05-10 254 1678
  python climb_record.py --year 2026 --list-events 7769

--events takes event codes without the year; leave it out for every event.
--from and --until (MM-DD) keep events that start in that range. Use --until to drop
off-season events, which have different rules and must not be mixed with the season.
Prints one line per team: matches counted, end-of-match results, AUTO results.
Needs only the Python standard library. Fetched pages are cached in the system temp folder.
"""
import argparse
import collections
import concurrent.futures as cf
import json
import pathlib
import re
import tempfile
import time
import urllib.error
import urllib.request

TBA = "https://www.thebluealliance.com"


def fetch(path, cache):
    f = cache / (re.sub(r"\W+", "_", path) + ".html")
    if f.exists():
        return f.read_text(encoding="utf-8")
    for attempt in range(3):
        try:
            req = urllib.request.Request(TBA + path, headers={"User-Agent": "Mozilla/5.0"})
            text = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "ignore")
            f.write_text(text, encoding="utf-8")
            return text
        except urllib.error.HTTPError as e:
            if e.code == 404 or attempt == 2:
                return ""
            time.sleep(2 * (attempt + 1))
        except Exception:
            if attempt == 2:
                return ""
            time.sleep(2 * (attempt + 1))


def match_keys(team, year, cache):
    return sorted(set(re.findall(rf"/match/({year}\w+)", fetch(f"/team/{team}/{year}", cache))))


MONTHS = "January February March April May June July August September October November December".split()


def event_dates(team, year, cache):
    """Return {event code without year: "MM-DD" start date} from the team page."""
    page, out = fetch(f"/team/{team}/{year}", cache), {}
    for m in re.finditer(rf'/event/{year}(\w+)"', page):
        d = re.search(rf"({'|'.join(MONTHS)}) (\d+)", page[m.end():m.end() + 1500])
        if d:
            out.setdefault(m[1], f"{MONTHS.index(d[1]) + 1:02d}-{int(d[2]):02d}")
    return out


def by_station(head, breakdown):
    """Older seasons (2018, 2019) list "Robot 1 to 3" without team numbers: use the station order.

    `head` is the page before the breakdown; it lists the red robots first, then the blue ones.
    """
    teams = []
    for cell in re.findall(r'(?s)class="(?:red|blue)[^"]*"[^>]*>.*?</td>', head):
        m = re.search(r"/team/(\d+\w?)", cell)
        if m and m[1] not in teams:
            teams.append(m[1])
    rows = re.findall(r"(?s)<!-- Robot \d (?:Endgame|HAB Climb).*?</tr>", breakdown)
    if len(teams) < 6 or len(rows) != 3:
        return {}
    end = {}
    for n, row in enumerate(rows):
        sides = re.split(r"<td>\s*Robot \d [^<]*</td>", row)
        if len(sides) != 2:
            return {}
        for team, side in zip((teams[n], teams[n + 3]), sides):
            text = " ".join(re.sub(r"(?s)<!--.*?-->|<[^>]*>", " ", side).split())
            end[team] = re.sub(r"\s*\(\+\d+\)", "", text) or "None"
    return end


def parse(page):
    """Return {team: (end result, auto result)}; auto is None when the page has no robot marks."""
    i = page.find('id="match-breakdown"')
    if i < 0:
        return {}
    head, page = page[:i], page[i:]
    end = {}
    for row in page.split("</tr>"):
        if not re.search(r"Robot \d (Endgame|HAB Climb)", row):
            continue
        for team, res in re.findall(r'title="(\d+\w?)"[^>]*>\s*([^<]*?)\s*<', row):
            end[team] = res
    if not end:
        end = by_station(head, page)
    auto = {}
    m = re.search(r"<!-- Auto Tower -->.*?</tr>", page, re.S)
    if m:
        for icon, team in re.findall(r'glyphicon-(\w+)"[^>]*title="(\d+\w?)"', m[0]):
            auto[team] = "yes" if icon == "ok" else "no"
    return {t: (r, auto.get(t)) for t, r in end.items()}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("teams", nargs="+")
    ap.add_argument("--year", type=int, required=True)
    ap.add_argument("--events", help="comma-separated event codes, without the year")
    ap.add_argument("--from", dest="start", default="01-01", help="MM-DD, first event start date")
    ap.add_argument("--until", default="12-31", help="MM-DD, last event start date")
    ap.add_argument("--list-events", action="store_true")
    ap.add_argument("--json", help="also write the counts to this file")
    a = ap.parse_args()
    cache = pathlib.Path(tempfile.gettempdir()) / "frc-meta-cache"
    cache.mkdir(exist_ok=True)
    with cf.ThreadPoolExecutor(5) as ex:
        keys = dict(zip(a.teams, ex.map(lambda t: match_keys(t, a.year, cache), a.teams)))
        if a.list_events:
            for t, k in keys.items():
                d = event_dates(t, a.year, cache)
                n = collections.Counter(x[4:].split("_")[0] for x in k)
                print(t, {f"{e} ({d.get(e, 'no date')})": c for e, c in n.items()})
            return
        if a.events:
            want = set(a.events.split(","))
            keys = {t: [k for k in ks if k[4:].split("_")[0] in want] for t, ks in keys.items()}
        if (a.start, a.until) != ("01-01", "12-31"):
            for t, ks in keys.items():
                d = event_dates(t, a.year, cache)
                keys[t] = [k for k in ks if a.start <= d.get(k[4:].split("_")[0], "00-00") <= a.until]
        todo = sorted({k for ks in keys.values() for k in ks})
        pages = dict(zip(todo, ex.map(lambda k: parse(fetch(f"/match/{k}", cache)), todo)))
    out = {}
    for t, ks in keys.items():
        res = [pages[k][t] for k in ks if t in pages[k]]
        end = collections.Counter(r[0] for r in res)
        auto = collections.Counter(r[1] for r in res if r[1])
        out[t] = {"listed": len(ks), "counted": len(res), "end": dict(end), "auto": dict(auto)}
        print(f"{t}: {len(res)} of {len(ks)} matches | end {dict(end)} | auto {dict(auto)}")
    if a.json:
        pathlib.Path(a.json).write_text(json.dumps(out, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
