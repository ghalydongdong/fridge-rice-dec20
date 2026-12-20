#!/usr/bin/env python3
"""Fridge at 2 AM: specific time, restraining order, pen last."""
from pathlib import Path

PARTS = ("2:04 AM, third visit: the leftover rice filed a restraining ",
         "order against you, and I'm the one holding the pen.")


def build_line():
    line = "".join(PARTS).strip()
    assert "2:04 AM" in line
    assert line.endswith("pen.")
    assert "\n" not in line
    assert len(line) <= 139, len(line)
    return line


def emit():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_line(), encoding="utf-8")


if __name__ == "__main__":
    emit()
