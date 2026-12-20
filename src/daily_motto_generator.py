#!/usr/bin/env python3
"""
legacy-cursor — daily motto generator

Picks a model by day-of-week rotation, calls its prompt, and saves the
resulting motto to mottos/archive/YYYY-MM-DD.toml plus mottos/current.toml.

Usage:
    python src/daily_motto_generator.py            # live run (needs ANTHROPIC_API_KEY)
    python src/daily_motto_generator.py --mock     # mock run (no API call)
    python src/daily_motto_generator.py --force    # overwrite today's motto if it exists
"""
from __future__ import annotations

import argparse
import datetime as _dt
import os
import sys
from pathlib import Path

try:
    import tomllib  # py3.11+
except ImportError:
    import tomli as tomllib  # type: ignore

# ------------------------------------------------------------------ constants

ROOT = Path(__file__).resolve().parent.parent
PROMPTS_DIR = ROOT / "src" / "prompts"
MOTTOS_DIR = ROOT / "mottos"
ARCHIVE_DIR = MOTTOS_DIR / "archive"
CURRENT_FILE = MOTTOS_DIR / "current.toml"
FALLBACK_FILE = MOTTOS_DIR / "static_fallback.toml"

# Rotation: Monday=0 ... Sunday=6
ROTATION = {
    0: ("opus", "claude-opus-5-5"),      # Mon — contemplative
    1: ("sonnet", "claude-sonnet-5-5"),  # Tue — clear
    2: ("haiku", "claude-haiku-5-5"),    # Wed — limerick
    3: ("opus", "claude-opus-5-5"),      # Thu
    4: ("sonnet", "claude-sonnet-5-5"),  # Fri
    5: ("haiku", "claude-haiku-5-5"),    # Sat — limerick in deutsch variant
    6: ("opus", "claude-opus-5-5"),      # Sun — philosophical
}

DAY_NAMES = ["monday", "tuesday", "wednesday", "thursday",
             "friday", "saturday", "sunday"]

# ------------------------------------------------------------------ helpers

def load_prompt(family: str) -> str:
    """Read prompt template for a model family (opus/sonnet/haiku)."""
    path = PROMPTS_DIR / f"{family}.txt"
    return path.read_text(encoding="utf-8").strip()


def load_fallback_for_day(weekday: int) -> dict:
    """Return the static fallback motto for a given weekday index."""
    with FALLBACK_FILE.open("rb") as f:
        data = tomllib.load(f)
    day_name = DAY_NAMES[weekday]
    for entry in data["motto"]:
        if entry["day"] == day_name:
            return entry
    raise RuntimeError(f"no fallback entry for {day_name}")


def toml_escape(text: str) -> str:
    """Escape a multi-line string for TOML triple-quoted output."""
    return text.replace('"""', r'\"\"\"')


def save_motto(target: Path, motto_text: str, author: str,
               family: str, theme: str, date: _dt.date) -> None:
    """Write a motto to a TOML file."""
    target.parent.mkdir(parents=True, exist_ok=True)
    body = f"""# legacy-cursor motto generated {date.isoformat()}

[motto]
text = \"\"\"
{motto_text.strip()}
\"\"\"
author = "{author}"
family = "{family}"
theme = "{theme}"
date = "{date.isoformat()}"
"""
    target.write_text(body, encoding="utf-8")


def generate_mock(family: str, weekday: int) -> tuple[str, str, str]:
    """Return (motto_text, author, theme) without calling an API."""
    fb = load_fallback_for_day(weekday)
    return fb["text"].strip(), f"mock-{family}", fb["theme"]


def generate_live(family: str, model_id: str) -> tuple[str, str, str]:
    """Call the Anthropic API and return (motto_text, author, theme)."""
    try:
        import anthropic  # type: ignore
    except ImportError:
        print("anthropic package not installed; run `pip install anthropic`",
              file=sys.stderr)
        sys.exit(2)

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("ANTHROPIC_API_KEY not set", file=sys.stderr)
        sys.exit(2)

    prompt = load_prompt(family)
    client = anthropic.Anthropic(api_key=api_key)
    resp = client.messages.create(
        model=model_id,
        max_tokens=2000,  # Denkbloecke zaehlen mit, 200 schnitt den Text ab
        messages=[{"role": "user", "content": prompt}],
    )
    # neuere Modelle liefern evtl. zuerst einen ThinkingBlock -> nur Text-Bloecke nehmen
    text = "".join(b.text for b in resp.content if getattr(b, "type", "") == "text").strip()
    if resp.stop_reason == "max_tokens":
        print("Antwort abgeschnitten (max_tokens), verworfen", file=sys.stderr)
        sys.exit(3)
    if not text:
        print(f"keine Textantwort (stop_reason={resp.stop_reason}, "
              f"blocks={[b.type for b in resp.content]})", file=sys.stderr)
        sys.exit(3)
    theme = {"opus": "contemplative",
             "sonnet": "clear",
             "haiku": "limerick"}[family]
    return text, model_id, theme

# ------------------------------------------------------------------ main

def main() -> None:
    parser = argparse.ArgumentParser(description="Generate today's motto.")
    parser.add_argument("--mock", action="store_true",
                        help="use static fallback instead of API")
    parser.add_argument("--force", action="store_true",
                        help="overwrite today's motto if it exists")
    parser.add_argument("--date", type=str, default=None,
                        help="override date (YYYY-MM-DD) for testing")
    args = parser.parse_args()

    today = (_dt.date.fromisoformat(args.date)
             if args.date else _dt.date.today())
    weekday = today.weekday()
    family, model_id = ROTATION[weekday]

    archive_file = ARCHIVE_DIR / f"{today.isoformat()}.toml"
    if archive_file.exists() and not args.force:
        print(f"already have motto for {today} at {archive_file}")
        print("(use --force to regenerate)")
        return

    print(f"generating motto for {today} ({DAY_NAMES[weekday]})"
          f" — family={family}, mock={args.mock}")

    if args.mock:
        text, author, theme = generate_mock(family, weekday)
    else:
        text, author, theme = generate_live(family, model_id)

    save_motto(archive_file, text, author, family, theme, today)
    save_motto(CURRENT_FILE, text, author, family, theme, today)

    print(f"\n--- today's motto ({author}) ---\n")
    print(text)
    print(f"\n--- written to {archive_file.relative_to(ROOT)} ---")


if __name__ == "__main__":
    main()
