#!/usr/bin/env python3
"""Fail closed when replaying the companion PARI/GP certificate."""

from pathlib import Path
from subprocess import run


def main() -> None:
    gp = Path(__file__).with_name("erdos1052_wild_progressions.gp")
    result = run(
        ["gp", "-fq", "-s256M"],
        input=gp.read_text(),
        text=True,
        capture_output=True,
        timeout=60,
        check=False,
    )
    diagnostic = result.stdout + result.stderr
    assert result.returncode == 0, diagnostic
    assert "***" not in diagnostic and "error" not in diagnostic.lower(), diagnostic
    assert result.stdout.strip() == "wild D=243 progressions verified", diagnostic
    print(result.stdout.strip())


if __name__ == "__main__":
    main()
