"""Verify the disjoint prescribed-leaf audit and optionally replay its exclusions."""

import argparse
from hashlib import sha256
from pathlib import Path
import subprocess


def audit(ledger, checker):
    menu = Path(__file__).with_name("leaf-prefix-menu.out")
    rows = {tuple(map(int, row.split()[1:])) for row in menu.read_text().splitlines()
            if row.startswith("six ")}
    assert len(rows) == 503
    closed, remaining = set(), set()
    nodes = 0
    for line in ledger.read_text().splitlines():
        terms = line.split()
        if terms[:2] == ["menu", "SHA-256"]:
            assert terms[2] == sha256(menu.read_bytes()).hexdigest()
        elif terms[:2] == ["checker", "SHA-256"]:
            source = Path(__file__).with_name("leaf-prefix-neutral-check.cpp")
            assert terms[2] == sha256(source.read_bytes()).hexdigest()
        elif terms[0] == "closed":
            row = tuple(map(int, terms[1:5]))
            assert row in rows and row not in closed
            closed.add(row)
            count, bits = map(int, terms[5:7])
            nodes += count
            if checker:
                command = [str(checker.resolve()), "e11-fermat", "90", str(count), "0", "1", "0",
                           *map(str, row)]
                result = subprocess.run(command, text=True, capture_output=True, check=True)
                assert result.stdout.strip() == f"proved nodes={count} splits=0 max_bits={bits}"
        elif terms[0] == "remaining":
            row = tuple(map(int, terms[1:5]))
            assert row in rows and row not in remaining
            remaining.add(row)
        elif terms[0] == "summary":
            assert tuple(map(int, terms[1:])) == (len(closed), len(remaining), nodes)
    assert rows == closed | remaining and closed.isdisjoint(remaining)
    print(f"{len(closed)} excluded, {len(remaining)} remaining, {nodes} successful nodes")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    parser.add_argument("--checker", type=Path)
    arguments = parser.parse_args()
    audit(arguments.ledger, arguments.checker)
