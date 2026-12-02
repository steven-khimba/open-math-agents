"""Run the finite Pratt-weight check and reject PARI/GP errors."""
from pathlib import Path
import subprocess
import sys

script = Path(__file__).with_name('erdos1052-pratt-transfer.gp')
result = subprocess.run(['gp', '-q', str(script)], text=True, capture_output=True, check=False)
sys.stdout.write(result.stdout)
sys.stderr.write(result.stderr)
if result.returncode or '***' in result.stdout + result.stderr:
    raise SystemExit('PARI/GP reported a certificate error')
if '[14, 20, 25]' not in result.stdout or 'all three supply-collision witnesses verified.' not in result.stdout:
    raise SystemExit('Expected candidate and witness checks did not finish')
