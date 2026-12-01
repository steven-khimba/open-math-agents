"""Fail-closed replay for the high-phase pure-root example."""
from pathlib import Path
from subprocess import run

if not __debug__:
    raise RuntimeError("Run without Python optimisation")

gp = Path(__file__).with_name("erdos1052-high-phase-pure-root.gp")
result = run(["gp", "-fq"], input=gp.read_text(), text=True,
             capture_output=True, timeout=60, check=False)
diagnostic = result.stdout + result.stderr
assert result.returncode == 0, diagnostic
assert "***" not in diagnostic and "error" not in diagnostic.lower(), diagnostic
assert result.stdout.strip() == "high-phase pure-root example verified", diagnostic
print(result.stdout.strip())
