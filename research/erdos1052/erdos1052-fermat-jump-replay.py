"""Fail if the PARI/GP jump certificate reports an error or misses its final checks."""
from pathlib import Path
import subprocess
import sys

script = Path(__file__).with_name('erdos1052-fermat-jump-chain.gp')
result = subprocess.run(['gp', '-s', '256M', '-q', str(script)], text=True, capture_output=True, check=False)
sys.stdout.write(result.stdout)
sys.stderr.write(result.stderr)
if result.returncode or '***' in result.stdout + result.stderr:
    raise SystemExit('PARI/GP reported a certificate error')
if 'Certified jump chain: d,c,z = 1 (mod 2^65).' not in result.stdout:
    raise SystemExit('Expected final lift was not certified')
if 'First five positive index lifts are composite; z >= 221360928884514619393' not in result.stdout:
    raise SystemExit('Expected proper-divisor checks were not completed')
