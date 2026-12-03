"""Verify the charged Fermat terminal floor for the 3^11, 3^13 and 3^19 cores."""

from collections import Counter
from math import isqrt

FLOOR = 2_000_000_000
EARLY = {1: 5, 2: 17, 3: 257, 4: 65537, 5: 6700417, 6: 274177}
HITS = {
    9: (2424833,),
    10: (45592577,),
    11: (974849,),
    12: (114689, 26017793, 63766529),
    18: (13631489,),
    23: (167772161,),
}


def factors(n):
    answer = Counter()
    for trial in range(2, isqrt(n) + 1):
        while n % trial == 0:
            answer[trial] += 1
            n //= trial
        if n == 1:
            break
        if trial * trial > n:
            break
    if n > 1:
        answer[n] += 1
    return answer


def demands(roots):
    total = Counter(roots)
    pending = list(roots)
    seen = set()
    while pending:
        p = pending.pop()
        if p in seen or p in (2, 3):
            continue
        seen.add(p)
        children = factors(p+1)
        total.update(children)
        pending.extend(children)
    return total, seen


cores = {}
for exponent in (11, 13, 19):
    tally, seen = demands(factors(3**exponent+1))
    assert all(tally[p] == 1 for p in seen)
    cores[exponent] = seen


def incompatible_cores(height, root):
    assert factors(root) == Counter({root: 1})
    assert pow(2, 2**height, root) == root-1
    tally, seen = demands({root: 1})
    repeated = sorted(p for p in seen if tally[p] > 1)
    return [exponent for exponent, core in cores.items() if repeated or seen & core]


def run():
    assert 1 + 2**(29+2) > FLOOR
    observed = {}
    for height in range(7, 29):
        step = 2**(height+2)
        candidates = tuple(
            p for p in range(1+(step%3)*step, FLOOR+1, 3*step)
            if pow(2, 2**height, p) == p-1
        )
        if candidates:
            observed[height] = candidates
    assert observed == HITS
    print("charged terminal candidates", sorted(observed.items()))
    for height, candidates in observed.items():
        assert incompatible_cores(height, candidates[0]) == [11, 13, 19]
    print("every listed height forces a collision for all three cores")

    early = {t: incompatible_cores(t, root) for t, root in EARLY.items()}
    assert early == {1: [13, 19], 2: [11, 13], 3: [19],
                     4: [11, 13, 19], 5: [11, 13, 19], 6: [11, 13, 19]}
    print("excluded cores at heights 1 through 6", sorted(early.items()))


if __name__ == "__main__":
    run()
