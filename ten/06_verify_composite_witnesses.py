#!/usr/bin/env python3
"""Dependency-free verifier for experiment 6's discarded-child witnesses."""

from __future__ import annotations

import json
import sys
from pathlib import Path


def main() -> None:
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "ten/06_composite_witnesses.json")
    payload = json.loads(path.read_text())
    assert payload["schema"] == "erdos1052-hyperbola-composite-witnesses-v1"
    witnesses = payload["witnesses"]
    assert payload["discarded_count"] == len(witnesses)
    seen: set[int] = set()
    for item in witnesses:
        value = int(item["n"])
        factor = int(item["factor"])
        assert value not in seen
        assert 1 < factor < value
        assert value % factor == 0
        seen.add(value)
    print(f"PASS: {len(witnesses)} distinct discarded values have explicit proper factors")


if __name__ == "__main__":
    main()
