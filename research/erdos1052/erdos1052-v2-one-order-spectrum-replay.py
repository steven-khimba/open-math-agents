"""Run the exact order-spectrum certificate and reject PARI/GP errors."""
from pathlib import Path
import subprocess
import sys

script = Path(__file__).with_name('erdos1052-v2-one-order-spectrum.gp')
result = subprocess.run(['gp', '-q', '-f', '-s', '512M', str(script)], text=True, capture_output=True, check=False)
sys.stdout.write(result.stdout)
sys.stderr.write(result.stderr)
if result.returncode or '***' in result.stdout + result.stderr:
    raise SystemExit('PARI/GP reported a certificate error')
if 'Certified: v2(a)=1 excludes odd prime divisors 5..97' not in result.stdout:
    raise SystemExit('Expected final checks did not finish')
