"""Refine the failed 4408-bit run by checking the four exceptions exactly."""
from check_ninth import F, Path, indices, left_gap

ts = indices + [4253, 4423]
masks = set()
for i in range(4):
    lines = Path(__file__).with_name(f'farey9-9689-4408-9600-{i}.log').read_text().splitlines()
    assert list(map(int, lines[0].split())) == ts
    assert lines[1] == "K=9689 BITS=4408 PREC=9600"
    failures = [int(s.split()[2]) for s in lines if s.startswith('failure mask ')]
    assert lines[-1].startswith('subsets 262144 steps ')
    assert lines[-1].endswith(f' failed {len(failures)}')
    assert all(m % 4 == i for m in failures)
    masks.update(failures)
assert masks == {163840, 163841, 294912, 294913}
for m in sorted(masks):
    p = F(1)
    for i, t in enumerate(ts):
        if m >> i & 1:
            p *= 1 - F(1, 2**t)
    gaps = [left_gap(p.numerator, p.denominator-p.numerator, 2**b) for b in (4406,4407)]
    assert gaps[0] > F(1, 2**9600) >= gaps[1]
    print(m, [(1//g).bit_length() for g in gaps])
