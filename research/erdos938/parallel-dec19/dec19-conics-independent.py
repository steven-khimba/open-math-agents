"""Independently recheck every certified conic row with a two-sided split."""
import subprocess
import sys
from pathlib import Path

from sympy import integer_nthroot

HERE = Path(__file__).parent
core_binary, a_binary = sys.argv[1], sys.argv[2]
rows = []
for line in (HERE / 'dec19-conics-cert.log').read_text().splitlines():
    fields = line.split()
    if not fields or fields[0] != 'CLEAN':
        continue
    row = dict(field.split('=') for field in fields[1:] if '=' in field)
    rows.append((int(row['X']), int(row['d'])))
print(f'{len(rows)} certified rows', flush=True)
for X, d in sorted(rows):
    left, right = X*X - d, X*X + d
    K = integer_nthroot(right - 1, 5)[0]
    core = subprocess.run([core_binary, str(left), str(right), '2', str(K)],
                          capture_output=True, text=True, check=True).stdout
    square = subprocess.run([a_binary, str(left), str(right), '1', str(K)],
                            capture_output=True, text=True, check=True).stdout
    print(f'X={X} d={d} K={K} core_hits={core.split(chr(10))[:-1]} '
          f'square_hits={square.split(chr(10))[:-1]}', flush=True)
