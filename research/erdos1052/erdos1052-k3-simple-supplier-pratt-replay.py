"""Replay the finite Pratt checks and fail on any PARI diagnostic."""

from pathlib import Path
from subprocess import run

script = Path(__file__).with_name('erdos1052-k3-simple-supplier-pratt.gp')
result = run(['gp', '-fq'], input=script.read_text(), text=True, capture_output=True, timeout=60)
marker = 'D=25, D=121 and D=343 finite replay verified'
if result.returncode or result.stderr.strip() or result.stdout.strip() != marker:
    raise SystemExit(result.stderr or result.stdout or 'PARI/GP did not finish')
print(marker)
