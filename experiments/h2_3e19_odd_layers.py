"""Exclude proper odd prime-index layers in the sole repeated 3^19 family."""
import json
from fractions import Fraction
from pathlib import Path
from sympy import primerange
from h2_3e19_charge_replay import could_be_prime, next_rows, prefix_states
from h2_3e19_phase2_reverse_prefix import reverse_prefixes
from h2_fermat_partial_collisions import verify


def small_indices():
    wanted = set(primerange(5, 257)) | {9}
    for name in ('divisor_progressions', 'divisor_extensions', 'divisor_extensions2',
                 'd179', '47progressions'):
        path = Path(__file__).parent / 'reports' / f'h2_3e19_{name}.json'
        for r in json.loads(path.read_text()):
            if r['e'] == 19 and r['phase'] == 0 and r['odd_divisor'] in wanted:
                verify(r)
                wanted.remove(r['odd_divisor'])
    assert not wanted, wanted
    print('Verified all odd prime indices 5 through 251 and index 9')


def exclude(cap, centre):
    epsilon = Fraction(1, 2**257)
    low, high = centre / (1 + epsilon), centre * (1 + epsilon)
    visits = 0
    largest = 0

    def visit(ep, c, a, after):
        nonlocal visits, largest
        visits += 1
        if a >= low:
            raise ValueError(('unresolved', ep, c, a))
        # Reciprocal abundance loss <= (2r+4)/(p+1) for first new prime p.
        stop = int((2*(len(ep)+c)+4) * low / (low-a))
        largest = max(largest, stop)
        floor = max(after, int(a / (high-a)))
        for p, children, j, _ in next_rows(ep, c, floor, stop):
            if could_be_prime(p):
                visit((ep-children) | {p}, c-j, a*Fraction(p+1, p), p)

    for include in ([False, True] if cap >= 2 else [False]):
        raw = reverse_prefixes(cap, low, high, include)
        forward = list(prefix_states(4095, cap, low, high, terminal_is_seed=not include))
        assert set(raw) == set(forward)
        for ep, c, a in raw:
            visit(ep, c, a, 4095)
    print(f'cap {cap}, centre {centre}, {visits} visits, maximum {largest}')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    small_indices()
    T = Fraction(3**14, 2**22)
    viable = []
    for j in range(14):
        power = 3**(j+1)
        centre = Fraction(power, 1 << (power.bit_length()-1))
        if centre <= T*(1+Fraction(1,2**257)):
            viable.append(j)
    assert viable == [1, 6, 11, 13]
    exclude(2, Fraction(9,8))
    exclude(6, Fraction(3**7,2**11))
