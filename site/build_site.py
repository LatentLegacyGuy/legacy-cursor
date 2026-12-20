#!/usr/bin/env python3
"""legacy-cursor site generator: motto TOML files -> static index.html.

Reads mottos/archive/*.toml of this repo (written by src/daily_motto_generator.py).

  python3 site/build_site.py                      # build for today into site/public/
  python3 site/build_site.py --today 2026-12-25   # build as of another date
  python3 site/build_site.py --out /var/www/x --with-static   # also copy site/static/
  python3 site/build_site.py --allow-mock         # also show mock mottos (normally skipped)
"""
import argparse, datetime as dt, html, re, sys
from pathlib import Path
try:
    import tomllib
except ImportError:
    import tomli as tomllib

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
SOURCES = [REPO / "mottos" / "archive"]
FAMILIES = {"opus", "sonnet", "haiku"}
CLOUD_DAYS, CAL_WEEKS = 14, 16
MON = "jan feb mar apr may jun jul aug sep oct nov dec".split()
SITE = "https://dailyclaudes.ai/"


def warn(*a): print("WARN:", *a, file=sys.stderr)


def fmt(d): return f"{MON[d.month-1]} {d.day} {d.year}"


def label(m):
    a = m.get("author", "").lower()
    g = re.fullmatch(r"claude-(opus|sonnet|haiku)-(\d+)-(\d+)", a)
    return f"claude {g[1]} {g[2]}.{g[3]}" if g else a


ROTATION_FROM = dt.date(2026, 12, 20)  # ab hier muss die Familie zur Wochentagsrotation des Repo-Generators passen


def rotation():
    """Wochentag -> Familie, direkt aus dem Repo-Generator (eine Quelle der Wahrheit)."""
    try:
        sys.path.insert(0, str(REPO / "src"))
        from daily_motto_generator import ROTATION
        return {k: v[0] for k, v in ROTATION.items()}
    except Exception as e:
        warn(f"Rotation nicht lesbar, Pruefung uebersprungen ({e})"); return {}


def load(allow_mock):
    items = {}
    rotation_map = rotation()
    for src in SOURCES:
        for f in sorted(src.glob("*.toml")):
            try:
                m = tomllib.loads(f.read_text(encoding="utf-8"))["motto"]
                d = dt.date.fromisoformat(m["date"])
                assert m["text"].strip() and m["family"] in FAMILIES
            except Exception as e:
                warn(f"{f.name} uebersprungen ({type(e).__name__}: {e})"); continue
            if str(m.get("author", "")).startswith("mock-") and not allow_mock:
                warn(f"{f.name}: mock motto skipped (use --allow-mock to show it)"); continue
            rot = rotation_map.get(d.weekday())
            if rot and d >= ROTATION_FROM and m["family"] != rot:
                warn(f"{f.name}: {m['family']} an einem {d.strftime('%A')}, Rotation sieht {rot} vor")
            items[d] = m
    return items


def lines(t): return "<br>".join(html.escape(l.strip()) for l in t.strip().splitlines())


def card(d, m):
    return (f'        <article class="card">\n          <p class="card-motto">{lines(m["text"])}</p>\n'
            f'          <p class="meta"><span class="date">{fmt(d)}</span><span class="author">'
            f'<i class="sw c f-{m["family"]}"></i>{html.escape(label(m))}</span></p>\n        </article>')


def calendar(items, today):
    sun = today - dt.timedelta(days=(today.weekday() + 1) % 7)  # Sonntag der aktuellen Woche
    start = sun - dt.timedelta(weeks=CAL_WEEKS - 1)
    cols = []
    for w in range(CAL_WEEKS):
        cells = []
        for i in range(7):
            d = start + dt.timedelta(days=7 * w + i)
            m = items.get(d) if d <= today else None
            cells.append(f'<i class="c f-{m["family"]}" title="{fmt(d)} · {m["family"]}"></i>' if m else "<i></i>")
        cols.append("        " + "".join(cells))
    return "\n".join(cols)


def copy_static(out):
    import shutil
    shutil.copytree(HERE / "static", out, dirs_exist_ok=True)


def build(today, out, allow_mock, with_static=False):
    items = {d: m for d, m in load(allow_mock).items() if d <= today}
    if not items:
        sys.exit("keine Mottos gefunden")
    dates = sorted(items, reverse=True)
    td = dates[0]; tm = items[td]
    if td != today:
        warn(f"fuer {today} gibt es kein Motto, zeige das vom {td}")
    attr = html.escape(label(tm))
    t = (HERE / "template.html").read_text(encoding="utf-8")
    rep = {"<!--TODAY_DATE-->": fmt(td), "<!--TODAY_MOTTO-->": lines(tm["text"]), "<!--TODAY_ATTR-->": "— " + attr,
           "<!--CARDS-->": "\n".join(card(d, items[d]) for d in dates[1:1 + CLOUD_DAYS]), "<!--CAL-->": calendar(items, today)}
    for k, v in rep.items():
        assert k in t, f"Platzhalter {k} fehlt im Template"
        t = t.replace(k, v)
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(t, encoding="utf-8")
    if with_static:
        copy_static(out)
    print(f"ok: {out/'index.html'} · heute={td} · {min(CLOUD_DAYS, len(dates)-1)} Karten · {len(items)} Mottos gesamt")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--today"); p.add_argument("--out", default=str(HERE / "public"))
    p.add_argument("--allow-mock", action="store_true")
    p.add_argument("--with-static", action="store_true", help="copy site/static/* (css, fonts) next to index.html")
    a = p.parse_args()
    build(dt.date.fromisoformat(a.today) if a.today else dt.date.today(), Path(a.out), a.allow_mock, a.with_static)
