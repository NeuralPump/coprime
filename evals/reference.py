"""Reference labels for every benchmark.

The labels come from leetcode/412_fizz_buzz.py, which predates the lab. We have audited it
repeatedly and have not found an error. Do not move that file without updating this one.
"""
from __future__ import annotations

import runpy
from functools import cache
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent / "leetcode" / "412_fizz_buzz.py"


@cache
def _generator():
    return runpy.run_path(str(SOURCE))["fizzBuzz"]


def labels(start: int, stop: int) -> dict[int, str]:
    """Gold answers for start..stop, inclusive."""
    gold = _generator()(stop)
    return {n: gold[n - 1] for n in range(start, stop + 1)}
