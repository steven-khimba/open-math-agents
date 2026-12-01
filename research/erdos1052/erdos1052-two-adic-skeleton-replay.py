"""Fail closed when replaying the two-adic skeleton example."""

from pathlib import Path
from subprocess import run

if not __debug__:
    raise RuntimeError("Run without Python optimisation")


def main() -> None:
    gp = Path(__file__).with_name("erdos1052-two-adic-skeleton.gp")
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
    assert result.stdout.strip() == "two-adic skeleton example verified", diagnostic
    print(result.stdout.strip())


if __name__ == "__main__":
    main()
