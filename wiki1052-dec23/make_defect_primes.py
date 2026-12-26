"""Generate PARI input from the integer keys in the factor table."""
from pathlib import Path
from classify_defect import records
print(Path(__file__).with_name('defect_primes.gp').read_text())
for q in sorted({q for _,row in records('defect_whole_factors.txt') for q in row}):
    print(f'certify({q});')
print('quit')
