"""Exclude all-growing triples on pure paths at Fermat seeds b >= 128."""

from functools import cache
from itertools import combinations_with_replacement, product
from math import prod
from pathlib import Path
from runpy import run_path


BASE = run_path(str(Path(__file__).with_name('erdos1052-fixed-seed-uniform.py')))
PRIMES = BASE['PRIMES']
PERIOD = BASE['GAP_PERIOD']
preceding = BASE['preceding']
path_options = BASE['path_options']
BITS = 100


@cache
def additions(paths, carry, target_bit):
    options = tuple(map(path_options, paths))
    transitions = []
    for left in (0, 1):
        for middle in (0, 1):
            right = (target_bit - carry - left - middle) & 1
            bits = left, middle, right
            after = tuple(option[bit] for option, bit in zip(options, bits, strict=True))
            if None not in after:
                transitions.append((after, (carry + sum(bits)) >> 1, bits))
    return tuple(transitions)


def initial_paths():
    masks = tuple((1 << prime) - 2 for prime in PRIMES)
    for _ in range(max(PRIMES) - 1):
        masks = preceding(masks, 1)
        assert masks is not None
    assert preceding(masks, 1) == masks
    return ((1, masks),) * 3


def prefixes():
    states = {(tuple((path, 0) for path in initial_paths()), 0)}
    for index in range(BITS):
        after = set()
        for paths_and_values, carry in states:
            paths, values = zip(*paths_and_values, strict=True)
            for states2, carry2, markers in additions(paths, carry, int(index == 0)):
                values2 = tuple(v + (bit << index) for v, bit in zip(values, markers, strict=True))
                after.add((tuple(sorted(zip(states2, values2, strict=True))), carry2))
        states = after

    tagged = set()
    for paths_and_values, carry in states:
        paths, values = zip(*paths_and_values, strict=True)
        a, b, c = (x + 1 for x in values)
        assert a + b + c == 4 + (carry << BITS)
        top = (a*b + b*c + c*a - 4*(a+b+c) - int(carry > 0)) % (1 << BITS)
        # A nonzero negative prefix carry gives a constant run of ones,
        # except that its first bit is zero when the prefix carry is two.
        tagged.update((tuple(sorted(after)), next_carry, int(carry > 0), top)
                      for after, next_carry, _ in additions(paths, 0, carry & 1))
    return frozenset(tagged)


def advance(states):
    return frozenset((tuple(sorted(after)), next_carry, constant, suffix)
                     for paths, carry, constant, suffix in states
                     for after, next_carry, _ in additions(paths, carry, constant))


def accepts_suffix(paths, carry, suffix):
    states = {(paths, carry)}
    for index in range(BITS):
        states = {(tuple(sorted(after)), next_carry)
                  for before, current in states
                  for after, next_carry, _ in additions(before, current, (suffix >> index) & 1)}
        if not states:
            return False
    return True


def freeze(word):
    last = -1
    while word:
        bit = word & -word
        index = bit.bit_length() - 1
        gap = index - last
        if gap % 4 != 1:
            return (3 if gap % 2 == 0 else 5, word != bit)
        last = index
        word ^= bit
    return 0, False


def six_bit_prefixes(distance):
    valid = [word for word in range(64) if not freeze(word)[1]]
    return [arms for arms in combinations_with_replacement(valid, 3)
            if not all(word & 1 for word in arms)
            and sum(arms) % 64 == ((1 << distance) - 3) % 64]


def freezes_remaining(exponent, initial_ones, first, second, precision):
    power = 1 << initial_ones
    divisor = ((1 + (1 << exponent)) * (first*power - 1)
               * (second*power - 1))
    shift = -pow(divisor, -1, 1 << precision) % (1 << precision)
    relative = (((shift + 1) >> initial_ones) - 1) % (1 << (precision - initial_ones))
    return freeze(relative)[0] != 0


def verify_early_zero():
    assert six_bit_prefixes(6) == [(2, 11, 48), (4, 9, 48), (5, 8, 48)]
    frozen_pair = ((3, 12), (5, 10), (6, 9))
    # For r < L, the low relative word is 2^r - s - 1. Once r >= 10,
    # any growing block of ones there is unit and L-r mod 4 depends
    # only on r mod 2. Hence r=10 and 11 cover every later r.
    for r in range(4, 12):
        L = next(x for x in range(max(10, r+1), max(10, r+1)+4) if (x+r) % 4 == 0)
        for arms in six_bit_prefixes(r):
            fixed = tuple(word+1 for word in arms if freeze(word)[0])
            if len(fixed) == 3:
                continue
            assert len(fixed) == 2 and (1 << r) > sum(fixed)
            assert freezes_remaining(L+r, L, *fixed, 2*L+10)

    # If r >= L, the low relative word is 2^L - 16. The high
    # word modulo 1024 depends only on d=b-2L if d < 10, and
    # is constant thereafter. Its gaps are independent of L.
    for d in range(0, 12, 2):
        for first, second in frozen_pair:
            assert freezes_remaining(20+d, 10, first, second, 30)

    # Here L < 10, so use the inverse at its full fixed precision.
    for b in (16, 32, 64, 128):
        for L in range((4*b).bit_length() - 1, min(10, b-3)):
            r = b-L
            for arms in six_bit_prefixes(r):
                fixed = tuple(word+1 for word in arms if freeze(word)[0])
                if len(fixed) == 3:
                    continue
                assert len(fixed) == 2
                assert freezes_remaining(b, L, *fixed, 2*L+20)

    # r=3 uses the separate two-arm certificate for a frozen arm.
    for arms in six_bit_prefixes(3):
        assert any(word in (2, 4, 5) and freeze(word)[0] for word in arms)


def pair_prefixes(fixed):
    pair_bits = BASE['SUFFIX_BITS']
    pair_additions = BASE['additions']
    p, q, _ = initial_paths()
    states = {(p, q, 0, 0, 0)}
    for index in range(pair_bits):
        states = {(p2, q2, carry2, v + (i << index), w + (j << index))
                  for p, q, carry, v, w in states
                  for p2, q2, carry2, i, j in
                  pair_additions(p, q, carry, ((6-fixed) >> index) & 1)}
    eta = 8-fixed
    out = set()
    for p, q, carry, v, w in states:
        a, b = v+1, w+1
        assert a+b == eta + (carry << pair_bits)
        suffix = (a*b-eta*(a+b)-8*fixed-carry) % (1 << pair_bits)
        out.add((p, q, 0, carry, suffix))
    return frozenset(out)


def verify_frozen_pair():
    for fixed, start in ((3, 141), (5, 141), (6, 142)):
        history = [pair_prefixes(fixed)]
        for _ in range(start+PERIOD):
            history.append(BASE['advance'](history[-1]))
        assert history[start] == history[start+PERIOD]

        def accepted(length):
            index = length if length < start else start + (length-start) % PERIOD
            return any(BASE['accepts_suffix'](p, q, carry, suffix)
                       for p, q, carry, _, suffix in history[index])

        assert not any(accepted(b-43) for b in (64, 128, 256))
        assert not any(accepted((1 << j)-43) for j in range(9, 21))


SMALL_PRIMES = run_path(str(Path(__file__).with_name('erdos1052-fixed-seed-prefix.py')))['SIEVE_PRIMES']


@cache
def small_preceding(masks, gap):
    out = []
    for prime, mask in zip(SMALL_PRIMES, masks, strict=True):
        inverse = pow(2, -gap, prime)
        predecessors = 0
        while mask:
            low = mask & -mask
            residue = low.bit_length() - 1
            predecessor = (residue + 1) * inverse % prime
            if predecessor:
                predecessors |= 1 << predecessor
            mask ^= low
        if not predecessors:
            return None
        out.append(predecessors)
    return tuple(out)


@cache
def small_options(path):
    frozen = BASE['FROZEN']
    if path == frozen:
        return frozen, None
    age, masks = path
    earlier = small_preceding(masks, age)
    if earlier is not None:
        earlier = frozen if any(mask == 1 << (prime-1)
                                for prime, mask in zip(SMALL_PRIMES, earlier, strict=True)) else (1, earlier)
    return (age+1, masks), earlier


def direct_search(seed, arms, initial_bits, precision):
    target = -1 if arms == 3 else 1
    masks = tuple((1 << prime) - 2 for prime in SMALL_PRIMES)
    for _ in range(initial_bits-1):
        masks = small_preceding(masks, 1)
        assert masks is not None
    shift = (1 << initial_bits) - 1
    assert (seed*shift**arms-target) % (1 << initial_bits) == 0
    states = {(((1, masks), shift),)*arms}
    for index in range(initial_bits, precision):
        extended = set()
        for state in states:
            paths, shifts = zip(*state, strict=True)
            choices = tuple(map(small_options, paths))
            parity = ((seed*prod(shifts)-target) >> index) & 1
            for left_bits in product((0, 1), repeat=arms-1):
                bits = (*left_bits, (parity-sum(left_bits)) & 1)
                after = tuple(choice[bit] for choice, bit in zip(choices, bits, strict=True))
                if None not in after:
                    next_shifts = tuple(value + (bit << index)
                                        for value, bit in zip(shifts, bits, strict=True))
                    extended.add(tuple(sorted(zip(after, next_shifts, strict=True))))
        states = extended
    return len(states)


def verify_smaller():
    for b, lengths in ((16, (33, 34, 40)), (32, (65, 66, 74))):
        for fixed, precision in zip((3, 5, 6), lengths, strict=True):
            seed = ((1 << b) + 1) * (1 - (fixed << (b-3)))
            assert direct_search(seed, 2, b-3, precision) == 0
    for b, precision in ((16, 107), (32, 131), (64, 161)):
        assert direct_search((1 << b) + 1, 3, b-2, precision) == 0
        print(f'b={b} rejected at precision {precision}.')


def verify():
    if not __debug__:
        raise RuntimeError('Run without Python optimization.')
    assert PERIOD == 180
    verify_early_zero()
    verify_frozen_pair()
    cycle_start, cycle_end = 96, 276
    history = [prefixes()]
    for _ in range(cycle_end):
        history.append(advance(history[-1]))
    assert history[cycle_start] == history[cycle_end]

    def has_accepting_suffix(position):
        return any(accepts_suffix(paths, carry, suffix)
                   for paths, carry, _, suffix in history[position])

    for b in (128, 256):
        assert not has_accepting_suffix(b - 3 - BITS)
    assert PERIOD == 4 * 45 and pow(2, 12, 45) == 1
    positions = [cycle_start + ((1 << j) - 3 - BITS - cycle_start) % PERIOD
                 for j in range(9, 21)]
    assert positions == [229, 201, 145, 213, 169, 261, 265, 273, 109, 141, 205, 153]
    assert not any(has_accepting_suffix(position) for position in positions)
    print('The early-zero checks leave at least b - 2 initial ones on all three arms.')
    print('Every power-of-two b >= 128 is rejected.')
    print(f'Exact reachable tagged sets repeat at {cycle_start} and {cycle_end}.')
    verify_smaller()


if __name__ == '__main__':
    verify()
