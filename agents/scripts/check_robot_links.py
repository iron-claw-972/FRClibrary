"""Check the web links in every seasons/*/top-robots.md.

- every robot section has at least 3 pictures; 2005-2019 may have fewer, but a
  section with none must say "No working pictures found."
- every picture is a local file in assets/robots/ and is listed in credits.md
- Onshape documents open without a login (anonymous API); links whose line says
  "login" are skipped
- Chief Delphi limits fast requests, so its threads are checked one at a time
- GrabCAD blocks scripts (403), so those links are listed for a browser check

Usage: python agents/scripts/check_robot_links.py [--season 2026-rebuilt]
Exit code 1 when anything is broken.
"""
import argparse
import re
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

from lib import SEASONS_DIR

UA = {"User-Agent": "Mozilla/5.0"}


def fetch(url):
    """Read the start of the reply; raises when the page does not load."""
    for attempt in (1, 2):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20) as r:
                r.read(512)
                return
        except urllib.error.HTTPError:
            raise
        except OSError:
            if attempt == 2:
                raise


def check(job):
    kind, url = job
    try:
        m = re.match(r"https://[\w.-]*onshape\.com/documents/(\w+)", url)
        fetch(f"https://cad.onshape.com/api/documents/{m[1]}" if m else url)
        return kind, url, ""
    except Exception as e:  # report every failure, do not stop the run
        return kind, url, str(e)


def check_slowly(jobs):
    """Chief Delphi answers 429 when requests come faster than this."""
    out = []
    for job in jobs:
        out.append(check(job))
        if "429" in out[-1][2]:
            time.sleep(10)
            out[-1] = check(job)
        time.sleep(1.5)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--season")
    a = ap.parse_args()
    jobs, slow, browser, bad = set(), set(), set(), []
    pages = sorted(SEASONS_DIR.glob(f"{a.season or '*'}/top-robots.md"))
    for p in pages:
        text = p.read_text(encoding="utf-8")
        cr = p.parent / "assets" / "robots" / "credits.md"
        credits = cr.read_text(encoding="utf-8") if cr.exists() else ""
        for sec in re.split(r"^## ", text, flags=re.M)[1:]:
            if re.match(r"\d+ ", sec):
                pics = re.findall(r'<img src="([^"]+)"', sec)
                old = p.parent.name < "2020"
                if (not pics and "No working pictures found." not in sec) if old else len(pics) < 3:
                    bad.append(f"{p.parent.name}: {sec.splitlines()[0]} has {len(pics)} pictures")
                for pic in pics:
                    if not (p.parent / pic).is_file():
                        bad.append(f"{p.parent.name}: {pic} is not a local file")
                    elif f"]({pic.split('/')[-1]})" not in credits:
                        bad.append(f"{p.parent.name}: {pic} is not in credits.md")
        for line in text.splitlines():
            for u in set(re.findall(r"\]\((https?://[^)\s]+)\)", line)):
                if "grabcad.com" in u:
                    browser.add(u)
                elif "chiefdelphi.com/t/" in u:
                    slow.add(("link", re.match(r".*?/t/\d+", u)[0]))
                elif not ("onshape.com" in u and "login" in line):
                    jobs.add(("link", u))
    with ThreadPoolExecutor(10) as ex:
        threads = ex.submit(check_slowly, sorted(slow))
        for kind, url, err in [*ex.map(check, sorted(jobs)), *threads.result()]:
            if err:
                bad.append(f"{kind} {url}: {err}")
    print(f"{len(pages)} pages, {len(jobs) + len(slow)} links checked, {len(bad)} problems")
    for b in bad:
        print("  BAD", b)
    for u in sorted(browser):
        print("  open in a browser:", u)
    return 1 if bad or not pages else 0


if __name__ == "__main__":
    sys.exit(main())
