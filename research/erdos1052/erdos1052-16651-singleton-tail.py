"""Check the singleton denominator at 16651 with its own terminal support."""

from fractions import Fraction
from math import gcd
from pathlib import Path
from runpy import run_path


CAPPING = run_path(str(Path(__file__).with_name('erdos1052-six-candidate-capping-paths.py')))
BINARY = CAPPING['BINARY']
W = 16651
TERMINALS = (131071, 524287, 2147483647, 33301, 34101247, 545619967, 2218046407)


def terminal_cap():
    candidates = []
    remainder = Fraction(2, W**6 * (W - 1))
    for exponent in range(7):
        odd = W**exponent
        cost = 1
        while (value := (odd << cost) - 1) <= 10**10:
            if value > 30000:
                candidates.append(value)
            cost += 2
        remainder += Fraction(8, 3 * (odd << cost))
    assert BINARY['CERTIFY_PRIMES'](candidates) == TERMINALS
    terminal = 131071
    parent = 14 * terminal - 1
    assert BINARY['CERTIFY_PRIMES']([k * terminal - 1 for k in (2, 8, 14)]) == (parent,)
    upper = Fraction(terminal + 1, terminal) * CAPPING['path_cap'](parent)
    tail = remainder + sum(Fraction(2, p + 1) for p in TERMINALS if p != terminal) + 1 - 1 / upper
    cap = 1 / (1 - tail)
    assert cap < Fraction(1_000_073, 1_000_000)
    return cap


def verify():
    cap = terminal_cap()
    root_error = Fraction(1, 2**800)
    intervals = CAPPING['tightened_intervals'](W, cap, error=root_error)
    assert BINARY['small_groups'](W)[2][0] == 7933
    first_profile = Fraction(2**7096, W**506)
    assert first_profile / intervals[10][2] > Fraction(1_000_073, 1_000_000) > cap
    power = 1
    admitted = []
    for h in range(1, 300):
        power *= W
        m = power.bit_length()
        if gcd(m, h) != 1:
            continue
        top, bottom, k = 1 << m, power, 1
        while top < 2 * bottom:
            for mask, (lo, hi, _) in enumerate(intervals):
                if mask & 4:
                    continue
                if lo.numerator * bottom <= top * lo.denominator and top * hi.denominator <= hi.numerator * bottom:
                    admitted.append((h, m, k, mask))
            top <<= m
            bottom *= power
            k += 1
    assert admitted == [(299, 4193, 28, 9)], admitted
    print('Singleton matches through denominator 299:', admitted)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run the verifier with Python assertions enabled.')
    verify()
