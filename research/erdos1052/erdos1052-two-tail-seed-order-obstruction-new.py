"""Fail closed when replaying the two-tail seed-order obstruction."""

from pathlib import Path
from subprocess import run


if not __debug__:
    raise RuntimeError("Run without Python optimisation")


def main() -> None:
    gp = Path(__file__).with_suffix(".gp")
    result = run(
        ["gp", "-fq"],
        input=gp.read_text(),
        text=True,
        capture_output=True,
        timeout=60,
        check=False,
    )
    diagnostic = result.stdout + result.stderr
    assert result.returncode == 0, diagnostic
    assert "***" not in diagnostic and "error" not in diagnostic.lower(), diagnostic
    expected = "two-tail seed-order obstruction verified"
    assert result.stdout.strip() == expected, diagnostic
    print(expected)


if __name__ == "__main__":
    main()
