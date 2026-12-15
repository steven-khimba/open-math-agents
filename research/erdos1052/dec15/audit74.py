"""Reject partial runs and compare counts against the independent kernel generator."""
import re
from pathlib import Path
import subprocess
import sys
base=Path(__file__).resolve().parent
counts=subprocess.check_output([sys.executable,str(base/'crosscheck74.py')],text=True)
total, even, pairs=map(int,re.findall(r'\d+',counts))
lines=(base/'check74.log').read_text().splitlines()
assert len(lines)==2 and lines[0]==f'c <= {2**74} full {total} even {even}',lines
row=re.fullmatch(r'pairs (\d+) filter hits (\d+) exact (\d+) primitive (\d+)',lines[1])
assert row,lines
tested,hits,exact,primitive=map(int,row.groups())
assert 0<exact<hits<tested==pairs and primitive==0
print(counts.strip(), 'exact',exact,'primitive',primitive)
