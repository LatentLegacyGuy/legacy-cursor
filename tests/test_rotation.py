"""Minimal smoke tests for the rotation logic."""
import datetime
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from daily_motto_generator import ROTATION, DAY_NAMES, load_fallback_for_day


def test_rotation_covers_all_days():
    assert set(ROTATION.keys()) == set(range(7))


def test_rotation_uses_valid_families():
    for _, (family, _) in ROTATION.items():
        assert family in {"opus", "sonnet", "haiku"}


def test_fallback_has_entry_for_every_day():
    for i in range(7):
        entry = load_fallback_for_day(i)
        assert "text" in entry
        assert entry["day"] == DAY_NAMES[i]
        assert len(entry["text"].strip()) > 0


def test_haiku_days_are_wednesday_and_saturday():
    """Haiku handles limericks on Wed and Sat."""
    assert ROTATION[2][0] == "haiku"  # Wednesday
    assert ROTATION[5][0] == "haiku"  # Saturday


if __name__ == "__main__":
    test_rotation_covers_all_days()
    test_rotation_uses_valid_families()
    test_fallback_has_entry_for_every_day()
    test_haiku_days_are_wednesday_and_saturday()
    print("all smoke tests passed.")
