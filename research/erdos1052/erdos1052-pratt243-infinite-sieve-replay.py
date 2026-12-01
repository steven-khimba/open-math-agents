"""Run the Pratt-weight progression checks and reject PARI/GP errors."""
from pathlib import Path
import subprocess
import sys

script = Path(__file__).with_name('erdos1052-pratt243-infinite-sieve.gp')
result = subprocess.run(['gp', '-q', str(script)], text=True, capture_output=True, check=False)
sys.stdout.write(result.stdout)
sys.stderr.write(result.stderr)
if result.returncode or '***' in result.stdout + result.stderr:
    raise SystemExit('PARI/GP reported a certificate error')
if 'D=243 Pratt-weight progression checks passed.' not in result.stdout:
    raise SystemExit('Expected final checks did not finish')
