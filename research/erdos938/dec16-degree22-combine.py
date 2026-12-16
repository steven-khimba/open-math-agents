"""Combine sharded degree-22 residual logs into one log per odd-part degree."""
import sys
from pathlib import Path

HERE = Path(__file__).parent
for text in sys.argv[1:]:
    d = int(text)
    pairs, count = [], 0
    for index in range(7):
        path = HERE / f'dec16-degree22-d{d}-shard{index}.log'
        for line in path.read_text().splitlines():
            task, *row = line.split()
            if task == 'pair':
                pairs.append(line)
            elif task == 'count':
                n, degree, value = map(int, row)
                assert n == 22 and degree == d
                count += value
    (HERE / f'dec16-degree22-d{d}.log').write_text(
        '\n'.join(pairs + [f'count 22 {d} {count}', 'total 22 0']) + '\n')
    print(f'd={d} pairs={len(pairs)} count={count}')
