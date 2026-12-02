"""Exact seed search with an initial Fermat layer and a remaining transfer budget."""

from argparse import ArgumentParser
from collections import Counter
from contextlib import contextmanager
from fractions import Fraction
from functools import cache
from hashlib import sha256
from math import prod
from pathlib import Path
from runpy import run_path
from subprocess import PIPE, Popen
import sys


HERE = Path(__file__).parent
LOW = run_path(str(HERE / 'erdos1052-low-transfer-exclusions.py'))
INTERVALS = run_path(str(HERE / 'erdos1052-prime-transfer-intervals.py'))
bounded_children = run_path(str(HERE / 'erdos1052-uncapped-terminal-tail.py'))['bounded_children']
could_be_prime = run_path(str(HERE / 'erdos1052-pure-forest-gap.py'))['could_be_prime']
factor_counts = LOW['factor_counts']
MAX_MANTISSA = Fraction(4, 3)
HORIZON_BITS = 80
STATE_LIMIT = 20_000


@cache
def divisors(value, factor_budget=factor_counts):
    result = [1]
    for prime, exponent in factor_budget(value).items():
        result = [d * prime**e for e in range(exponent + 1) for d in result]
    return tuple(sorted(result))


def tail_bound(excluded, factor_budget=factor_counts):
    @cache
    def deficit(power, budget):
        end = max(power + 16, 31)
        boundary = (1 << power) - 1
        total = Fraction(4 + 2 * sum(factor_budget(budget).values()), 1 << end)
        for odd in divisors(budget, factor_budget):
            successor = odd << max(1, (boundary // odd).bit_length())
            while successor < 1 << end:
                prime = successor - 1
                if prime not in excluded and could_be_prime(prime):
                    total += Fraction(2, successor)
                successor <<= 1
        return total

    return deficit


def phase_exponent(k, lower):
    """The least allowed exponent at or above lower."""
    if k is None:
        return lower
    if k == 0:
        return lower + (lower & 1)
    return k * (((lower + k - 1) // k) | 1)


def search_phase(product, exponent, budget, excluded, k, least_a, *, state_limit=STATE_LIMIT,
                 factor_budget=factor_counts, required_parents=(), initial_cutoff=3):
    # product = fixed_factor * unspent_transfer * product_of_visible_roots.
    # The ratio 2**exponent/product equals the prefix abundance divided by
    # the limiting abundance of this layer.
    if product <= 1 << exponent:
        return 'GAP', 0
    terminal_deficit = tail_bound(excluded, factor_budget)
    stack = [(product, exponent, budget, ())]
    visited = 0
    while stack:
        product, exponent, budget, roots = stack.pop()
        visited += 1
        if visited > state_limit:
            return 'LIMIT', visited
        dyadic = 1 << exponent
        gap = product - dyadic
        last = roots[-1] if roots else initial_cutoff
        pending_parents = [parent for child, parent in required_parents if child in roots]
        if any(parent <= last for parent in pending_parents):
            continue
        if not pending_parents and gap == 1 and exponent == phase_exponent(k, max(least_a, exponent)):
            return 'HIT', visited

        # A nonempty continuation increases the cost by at least one.
        # Capping the distance only weakens the required abundance gain.
        first_a = phase_exponent(k, max(least_a, exponent + 1))
        distance = min(32, first_a - exponent)
        deficit = Fraction((gap << distance) - 1, product << distance)
        cutoff = max(last, dyadic // gap)
        power = (cutoff + 1).bit_length()
        if power > HORIZON_BITS:
            return 'LIMIT', visited
        if Fraction(2 * len(roots), cutoff + 1) + terminal_deficit(power - 1, budget) < deficit:
            continue
        while Fraction(2 * len(roots), 1 << power) + terminal_deficit(power, budget) >= deficit:
            power += 1
            if power > HORIZON_BITS:
                return 'LIMIT', visited

        horizon = (1 << power) - 2
        for children_product, children in bounded_children(roots, (horizon + 1) // 2):
            other_roots = tuple(root for root in roots if root not in children)
            for charge in divisors(budget, factor_budget):
                odd = children_product * charge
                if odd > (horizon + 1) // 2:
                    break
                cost = max(1, ((cutoff + 1) // odd).bit_length())
                successor = odd << cost
                if successor > horizon + 1:
                    continue
                factor, remainder = divmod(product, odd)
                assert remainder == 0
                while successor <= horizon + 1:
                    prime = successor - 1
                    if (prime not in excluded and could_be_prime(prime)
                            and all((child in children) == (parent == prime) for child, parent in required_parents)):
                        assert (gap << cost) > factor
                        stack.append(((product << cost) - factor, exponent + cost,
                                      budget // charge, (*other_roots, prime)))
                    successor <<= 1
                    cost += 1
    return 'GAP', visited


def search_transfer(transfer, search=search_phase):
    assert transfer > 1 and transfer % 2 == 1 and transfer % 3 != 0
    dyadic = transfer.bit_length() - 1
    mantissa = Fraction(transfer, 1 << dyadic)
    assert mantissa < MAX_MANTISSA
    support = factor_counts(transfer)
    phases = {LOW['fermat_index'](p) for p in support if p % 3 == 2} - {None}
    least_a = (transfer - 2).bit_length()
    visits = 0
    for k in sorted(phases):
        direct = LOW['subtract_initial_factors'](k, support)
        if direct is None:
            continue
        omitted = frozenset(support)
        seed_factor = 1
        prefix_cost = 0
        remaining = direct
        if k <= LOW['DIRECT_SEED_LIMIT']:
            seed_factor = (1 << k) + 1
            closure = LOW['seed_closure'](seed_factor, support, mantissa)
            if closure is None:
                continue
            remaining, prefix_cost, simple_rows = closure
            omitted |= simple_rows
        budget = prod(p**e for p, e in remaining.items())
        product = seed_factor * budget if seed_factor > 1 else transfer
        status, states = search(product, dyadic + prefix_cost, budget, omitted, k, least_a)
        visits += states
        if status != 'GAP':
            return status, visits
    return 'GAP', visits


@contextmanager
def native_backend(path, state_limit=STATE_LIMIT):
    with Popen([str(path.resolve()), str(state_limit)], stdin=PIPE, stdout=PIPE,
               text=True, bufsize=1) as process:
        def search(product, exponent, budget, omitted, k, least_a):
            fields = (product, exponent, budget, -1 if k is None else k, least_a,
                      len(omitted), *sorted(omitted))
            process.stdin.write(' '.join(map(str, fields)) + '\n')
            process.stdin.flush()
            response = process.stdout.readline().split()
            if len(response) != 2 or response[0] not in {'GAP', 'HIT', 'LIMIT'}:
                raise RuntimeError(f'invalid native response for phase {k}: {response}')
            return response[0], int(response[1])

        try:
            yield search
        finally:
            process.stdin.close()
        if process.wait() != 0:
            raise RuntimeError('native backend failed')


def replay(start, limit, list_results, search=search_phase, *, progress=False):
    gaps = tuple((Fraction(low, 1000), Fraction(high, 1000))
                 for low, high in INTERVALS['NO_THREE_GAPS']
                 if Fraction(low, 1000) < MAX_MANTISSA)
    results = Counter()
    excluded = []
    max_states = 0
    for transfer in range(start | 1, limit + 1, 2):
        if progress and transfer % 100_000 == 99_999:
            print(f'Through {transfer - 2:,}: {sum(results.values()):,} survivors checked.',
                  file=sys.stderr, flush=True)
        if transfer % 3 == 0:
            continue
        mantissa = Fraction(transfer, 1 << (transfer.bit_length() - 1))
        if mantissa >= MAX_MANTISSA or not LOW['survives'](transfer, mantissa, gaps):
            continue
        status, states = search_transfer(transfer, search)
        max_states = max(max_states, states)
        results[status] += 1
        if status == 'GAP':
            excluded.append(transfer)

    digest = sha256(','.join(map(str, excluded)).encode()).hexdigest()
    print(f'{sum(results.values()):,} previous survivors: {results["GAP"]:,} excluded, '
          f'{results["HIT"]:,} exact relaxed matches, {results["LIMIT"]:,} limits.')
    print(f'Maximum search states per transfer: {max_states:,}. Exclusion list SHA-256: {digest}')
    if list_results:
        print(*excluded)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O so the certificate assertions are checked.')
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--start', type=int, default=5)
    parser.add_argument('--limit', type=int, default=100_000)
    parser.add_argument('--lists', action='store_true', help='print each excluded transfer')
    parser.add_argument('--native', type=Path, help='run an independently compiled exact backend')
    parser.add_argument('--progress', action='store_true', help='report interval progress on stderr')
    options = parser.parse_args()
    if options.start < 5 or options.limit < options.start:
        parser.error('expected 5 <= start <= limit')
    if options.native is None:
        replay(options.start, options.limit, options.lists, progress=options.progress)
    else:
        with native_backend(options.native) as search:
            replay(options.start, options.limit, options.lists, search, progress=options.progress)
