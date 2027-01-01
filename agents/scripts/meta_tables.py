#!/usr/bin/env python3
"""Build the count and robot tables of a season META page from its CSV.

Usage:
  python meta_tables.py <season folder>/data/meta_robots_<year>.csv <season folder>/meta.md
  python meta_tables.py ... --check     (change nothing; fail if the page is out of date)

CSV columns: team, name, role, epa_rank, <one column per category>, evidence, cad, first_design, note
  - category columns are every column between epa_rank and evidence
  - end a value with " ?" when it is a judgement, not confirmed
  - "Not confirmed" means no usable evidence; "Non-standard: ..." is a one-off
  - evidence and cad are "label|url" pairs separated by ";"
  - CAD links in top-robots.md are added by themselves; the cad column is for other CAD
  - first_design is filled in only for robots that were rebuilt into another design
The page needs three marker pairs: counts, robots and shift, each written
<!-- counts:start --> and <!-- counts:end -->.
The shift table shows the first two categories of the final robot. To show others, add
<!-- shift-columns: Outtake, Indexer --> anywhere in the page.
Leave the shift pair out when no robot has a first_design.
Fails when a category has more than 3 main types, or a robot in robot-lists.md is missing.
"""
import collections
import csv
import pathlib
import re
import sys


def base(v):
    v = v.strip()
    v = v[:-1].strip() if v.endswith("?") else v
    return "Non-standard" if v.startswith("Non-standard") else v


def links(text):
    return [tuple(e.split("|")) for e in text.split(";") if e]


def doc_id(url):
    m = re.search(r"/(?:documents|d|folders)/([\w-]+)", url)
    return m[1] if m else url


def top_robot_cad(folder):
    """CAD links by team from the season's top-robots.md."""
    f, out, team = folder / "top-robots.md", collections.defaultdict(list), None
    if not f.exists():
        return out
    for line in f.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            m = re.match(r"## (\d+)", line)
            team = m[1] if m else None
        other = re.match(r"- \*\*(\d+):\*\*", line)
        if other or (team and line.startswith("- **Full CAD:**")):
            out[other[1] if other else team] += re.findall(r"\[([^\]]+)\]\((http[^)]+)\)", line)
    return out


def main():
    args = [a for a in sys.argv[1:] if a != "--check"]
    if len(args) != 2:
        sys.exit(__doc__)
    src, page = map(pathlib.Path, args)
    rows = list(csv.DictReader(src.open(encoding="utf-8", newline="")))
    cols = list(rows[0])
    cats = cols[cols.index("epa_rank") + 1:cols.index("evidence")]
    year = re.search(r"(\d{4})", src.name)[1]
    problems = []

    lists = page.parent / "robot-lists.md"
    want = set(re.findall(rf"thebluealliance\.com/team/(\d+)/{year}", lists.read_text(encoding="utf-8")))
    have = [r["team"] for r in rows]
    problems += [f"missing robot {t}" for t in sorted(want - set(have), key=int)]
    problems += [f"extra robot {t}" for t in sorted(set(have) - want, key=int)]
    problems += [f"listed twice: {t}" for t, n in collections.Counter(have).items() if n > 1]

    top = [r for r in rows if re.search(r"captain|Pick 1", r["role"])]
    epa = [r for r in rows if r["epa_rank"]]
    groups = [(f"All {len(rows)}", rows), (f"{'Division' if any('Division' in r['role'] for r in rows) else 'Einstein'} captains and Pick 1 ({len(top)})", top), (f"EPA top 20 ({len(epa)})", epa)]
    # A season without a Championship or without EPA data drops that column, and also a repeat of "All".
    groups = groups[:1] + [g for g in groups[1:] if g[1] and len(g[1]) < len(rows)]
    c = ["| Category | Type | " + " | ".join(g[0] for g in groups) + " | Judged, not confirmed |", "|---" * (len(groups) + 3) + "|"]
    for cat in cats:
        n = collections.Counter(base(r[cat]) for r in rows)
        main_types = [t for t in n if t not in ("Non-standard", "Not confirmed")]
        if len(main_types) > 3:
            problems.append(f"{cat}: {len(main_types)} main types, limit is 3")
        order = sorted(main_types, key=lambda t: -n[t]) + [t for t in ("Non-standard", "Not confirmed") if t in n]
        for t in order:
            cnt = lambda rs: sum(base(r[cat]) == t for r in rs)
            q = sum(base(r[cat]) == t and r[cat].strip().endswith("?") for r in rows)
            c.append(f"| {cat} | {t} | " + " | ".join(str(cnt(g[1])) for g in groups) + f" | {q or '-'} |")

    t = ["| Robot | Why listed | " + " | ".join(cats) + " | CAD | Evidence | Note |", "|" + "---|" * (len(cats) + 5)]
    cad = top_robot_cad(page.parent)
    old = page.read_text(encoding="utf-8")
    m = re.search(r"<!-- shift-columns: (.+?) -->", old)
    final = [x.strip() for x in m[1].split(",")] if m else cats[:2]
    problems += [f"shift column '{x}' is not a category" for x in final if x not in cats]
    final = [x for x in final if x in cats]
    shift = ["| Robot | First robot | " + " | ".join(f"Final {x.lower()}" for x in final) + " |", "|" + "---|" * (len(final) + 2)]
    for r in rows:
        why = r["role"] + ("; " if r["role"] and r["epa_rank"] else "") + (f"EPA #{r['epa_rank']}" if r["epa_rank"] else "")
        show = lambda pairs: "<br>".join("[{}]({})".format(*p) for p in pairs)
        known = {doc_id(u) for _, u in cad[r["team"]]}
        own = cad[r["team"]] + [p for p in links(r["cad"]) if doc_id(p[1]) not in known]
        if r["first_design"]:
            shift.append(f"| {r['team']} {r['name']} | {r['first_design']} | " + " | ".join(r[x] for x in final) + " |")
        name = f"[{r['team']} {r['name']}](https://www.thebluealliance.com/team/{r['team']}/{year})"
        t.append(f"| {name} | {why} | " + " | ".join(r[k] for k in cats) + f" | {show(own) or '-'} | {show(links(r['evidence']))} | {r['note']} |")

    new = old
    for key, body in (("counts", c), ("robots", t), ("shift", shift)):
        if key == "shift" and f"<!-- {key}:" not in old and not any(r["first_design"] for r in rows):
            continue  # no robot changed, so the page needs no change table
        new, k = re.subn(rf"(<!-- {key}:start -->\n).*?(<!-- {key}:end -->)",
                         lambda m: m[1] + "\n" + "\n".join(body) + "\n\n" + m[2], new, flags=re.S)
        if k != 1:
            problems.append(f"marker pair '{key}' found {k} times")
    if "--check" in sys.argv:
        if new != old:
            problems.append("page tables are out of date; run without --check")
    elif not problems:
        page.write_text(new, encoding="utf-8", newline="\n")
    print("\n".join(problems) or f"OK: {len(rows)} robots, {len(cats)} categories")
    sys.exit(bool(problems))


if __name__ == "__main__":
    main()
