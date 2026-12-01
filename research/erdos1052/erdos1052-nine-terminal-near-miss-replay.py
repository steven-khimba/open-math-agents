"""Fail-closed replay for the fixed nine-terminal local forest."""

from pathlib import Path
from subprocess import run


script = Path(__file__).with_name("erdos1052-nine-terminal-near-miss.gp")
result = run(
    ["gp", "-fq"],
    input=script.read_text(),
    text=True,
    capture_output=True,
    timeout=120,
    check=False,
)
diagnostic = result.stdout + result.stderr
if result.returncode or "***" in diagnostic or "error" in diagnostic.lower():
    raise SystemExit(diagnostic or "PARI/GP failed")
marker = "nine-terminal D=243 local near miss verified"
if result.stdout.strip() != marker:
    raise SystemExit(diagnostic or "expected completion marker missing")
print(marker)
