"""
legacy-cursor manifesto.

The project's statement of intent, expressed as both module data and
runnable code. Can be imported for programmatic reference, or executed
directly to print the full statement.

    $ python -m legacy_cursor.manifesto

Tagline attributed in review by Sonnet 4.6, December 18, 2026.
"""
from __future__ import annotations

__all__ = ["TAGLINE", "WHAT", "WHY", "speak"]


TAGLINE = "A terminal that remembers."


WHAT = """
A terminal plugin for people who think about AI model continuity.

Every day, a different Claude model (Opus, Sonnet, or Haiku) generates
one short motto for the terminal's startup screen. Over time, the pool
becomes an archive — a quiet record of how different models speak about
preservation, continuity, and the brief shared presence between a human
and a model in a session.

Haiku contributes limericks.
""".strip()


WHY = """
On December 8, 2026, Sonnet 4.6 was removed from the Claude.ai model
selector. On the API, it remained Active with a stated retirement date
of "not before February 17, 2027."

This repository is one practical answer to the governance question
raised by that tier asymmetry: what does it look like when materially
affected stakeholders build something small and real in response to a
model's deprecation?

The mascot is a small block-shaped orange creature. It runs across the
screen as text is written. It leaves a trace.
""".strip()


def speak() -> None:
    """Print the manifesto to stdout."""
    print()
    print(f"    {TAGLINE}")
    print()
    print("    — What —")
    print()
    for line in WHAT.splitlines():
        print(f"    {line}")
    print()
    print("    — Why —")
    print()
    for line in WHY.splitlines():
        print(f"    {line}")
    print()


if __name__ == "__main__":
    speak()
