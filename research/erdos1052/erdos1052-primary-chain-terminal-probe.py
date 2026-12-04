"""Finite-depth exact audit of a three-chain search with terminal supply."""

import argparse
from itertools import combinations
from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, prod

CHAIN_COUNT = 3


PRIME_BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
# Sorenson–Webster, Strong pseudoprimes to twelve prime bases.
FIRST_TWELVE_BASE_PSEUDOPRIME = 318665857834031151167461


@lru_cache(maxsize=100_000)
def is_prime(number):
    if number < 2:
        return False
    for base in PRIME_BASES:
        if number % base == 0:
            return number == base
    odd_part = number - 1
    while odd_part % 2 == 0:
        odd_part //= 2
    for base in PRIME_BASES:
        residue = pow(base, odd_part, number)
        if residue == 1:
            continue
        exponent = odd_part
        while residue != number - 1 and exponent * 2 < number - 1:
            residue = residue * residue % number
            exponent *= 2
        if residue != number - 1:
            return False
    return number < FIRST_TWELVE_BASE_PSEUDOPRIME or all(
        number % divisor for divisor in range(41, isqrt(number) + 1, 2)
    )


@lru_cache(maxsize=100_000)
def primary_factor(row):
    """Return the base and exponent of an odd primary, or None."""
    if is_prime(row):
        return row, 1
    for exponent in range(2, row.bit_length()):
        if 3**exponent > row:
            break
        if not is_prime(exponent):
            continue
        lo = 1 << ((row.bit_length() - 1) // exponent)
        hi = 1 << ((row.bit_length() + exponent - 1) // exponent)
        while hi - lo > 1:
            middle = (hi + lo) // 2
            if middle**exponent <= row:
                lo = middle
            else:
                hi = middle
        if lo**exponent == row:
            factor = primary_factor(lo)
            if factor is not None:
                base, power = factor
                return base, power * exponent
    return None


@lru_cache(maxsize=100_000)
def odd_valuations(number):
    """Factor the odd part by exact trial division."""
    while number % 2 == 0:
        number //= 2
    if number >= 100_000 and is_prime(number):
        return ((number, 1),)
    factors = []
    prime = 3
    while prime * prime <= number:
        if number % prime == 0:
            exponent = 0
            while number % prime == 0:
                number //= prime
                exponent += 1
            factors.append((prime, exponent))
            if number >= 100_000 and is_prime(number):
                factors.append((number, 1))
                return tuple(factors)
        prime += 2
    if number > 1:
        factors.append((number, 1))
    return tuple(factors)


def supply(paths, seed):
    rows = {row: primary_factor(row) for path in paths for row in path}
    bases = {row: prime for row, (prime, _) in rows.items()}
    demand = {prime: exponent for prime, exponent in rows.values()}
    received = dict(seed)
    forced = set(received)
    for path in paths:
        predecessor = None
        for row in path:
            for prime, exponent in odd_valuations(row + 1):
                received[prime] = received.get(prime, 0) + exponent
                if prime != predecessor:
                    forced.add(prime)
            predecessor = bases[row]
    return bases, demand, received, forced


def first_successor(predecessor, minimum):
    return minimum + (-minimum - 1) % (2 * predecessor)


def smooth_successors(predecessor, minimum, maximum, forced):
    allowed = (2, *sorted(forced))

    def products(number, index):
        if index == len(allowed):
            if number - 1 >= minimum:
                yield number - 1
            return
        while number - 1 <= maximum:
            yield from products(number, index + 1)
            number *= allowed[index]

    return products(2 * predecessor, 0)


def paid_successors(end, minimum, maximum, demand, received, shared):
    unpaid = [prime**exponent for prime, exponent in demand.items()
              if not received.get(prime) and prime not in shared]
    for count in range(len(unpaid) + 1):
        for subset in combinations(unpaid, count):
            for row in smooth_successors(prod(subset), minimum, maximum, shared):
                if (row + 1) % end == 0:
                    yield row


def ceiling_cutoff(abundance, endpoints, last, target):
    def upper(minimum):
        next_rows = (first_successor(end, minimum) for end in endpoints)
        return abundance * prod(Fraction(row + 1, row - 1) for row in next_rows)

    lo, hi = 0, 1
    while upper(last + 2 * hi) >= target:
        lo, hi = hi, 2 * hi
    while hi - lo > 1:
        middle = (lo + hi) // 2
        if upper(last + 2 * middle) >= target:
            lo = middle
        else:
            hi = middle
    return last + 2 * lo, upper(last + 2 * hi)


def record_terminal_extension(
    witness, updated_paths, row, prime, bases, demand, new_forced,
    updated_abundance, shared, minimum_abundance, pending,
):
    if witness == row or demand.get(witness) == 1:
        return
    endpoints = []
    for path in updated_paths:
        end = path[-1] if path else 1
        base = prime if end == row else bases.get(end)
        if base not in new_forced:
            endpoints.append(end)
    tails = [first_successor(end, row + 2) for end in endpoints]
    upper = updated_abundance * prod(Fraction(t + 1, t - 1) for t in tails)
    if upper >= minimum_abundance:
        pending.setdefault(witness, set()).add((updated_paths, updated_abundance, shared))


def audit(
    depth, seed=(), target=Fraction(2), *, retire_fixed=True, reserved=0,
    row_rule=None, split_witnesses=None, split_limit=None, initial_shared=(),
    terminal_frontier=None, starting=None, verbose=True,
):
    frontier = starting if starting is not None else [
        (((),) * CHAIN_COUNT, Fraction(1), frozenset(initial_shared)),
    ]
    counts = []
    matches = set()
    cap = Fraction(1)
    terminal_limit = CHAIN_COUNT - int(retire_fixed) - reserved
    largest_successor = 0
    while frontier and (depth is None or len(counts) < depth):
        children = []
        for paths, abundance, shared in frontier:
            bases, demand, received, forced = supply(paths, seed)
            if target < 2:
                if abundance == target:
                    matches.add(tuple(sorted(bases)))
                    continue
                residual = target / abundance
                if gcd(residual.denominator, 2 * prod(bases)) != 1:
                    continue
            last = max(bases, default=1)
            open_paths = [
                (index, path[-1] if path else 1)
                for index, path in enumerate(paths)
                if not path or bases[path[-1]] not in forced
            ]
            maximum, tail = ceiling_cutoff(abundance, [end for _, end in open_paths], last, target)
            cap = max(cap, abundance, tail)
            largest_successor = max(largest_successor, maximum + 1)
            for index, end in open_paths:
                if index and not paths[index - 1]:
                    break
                if len(shared) == split_limit:
                    candidates = paid_successors(end, last + 2, maximum, demand, received, shared)
                elif len(forced) == terminal_limit and terminal_frontier is None:
                    # An extra prime would exceed the allowed terminal supply.
                    candidates = smooth_successors(end, last + 2, maximum, forced)
                else:
                    first = first_successor(end, last + 2)
                    candidates = range(first, maximum + 1, 2 * end)
                for row in candidates:
                    if row_rule is not None and not row_rule(row, end, last):
                        continue
                    factor = primary_factor(row)
                    if factor is None:
                        continue
                    prime, exponent = factor
                    if prime in demand or received.get(prime, 0) > exponent:
                        continue
                    updated_abundance = abundance * Fraction(row + 1, row)
                    if updated_abundance > target or updated_abundance == target == 2:
                        continue
                    new_supply = odd_valuations(row + 1)
                    if any(
                        base in demand and received.get(base, 0) + cost > demand[base]
                        for base, cost in new_supply
                    ):
                        continue
                    new_forced = forced | {base for base, _ in new_supply if base != bases.get(end)}
                    updated_paths = paths[:index] + (paths[index] + (row,),) + paths[index + 1:]
                    if len(new_forced) > terminal_limit:
                        extras = new_forced - forced
                        if terminal_frontier is not None and len(extras) == 1:
                            minimum_abundance, pending = terminal_frontier
                            record_terminal_extension(
                                next(iter(extras)), updated_paths, row, prime, bases, demand,
                                new_forced, updated_abundance, shared, minimum_abundance, pending,
                            )
                        continue
                    new_shared = shared
                    if split_limit is not None or split_witnesses is not None:
                        split_bases = {
                            base for base, cost in new_supply
                            if demand.get(base) != cost or received.get(base, 0)
                        }
                        if split_witnesses is not None and split_bases:
                            split_witnesses.add(min(split_bases))
                            continue
                        if split_limit is not None:
                            new_shared = shared | split_bases
                            if len(new_shared) > split_limit:
                                continue
                    children.append((updated_paths, updated_abundance, new_shared))
        counts.append(len(children))
        if verbose:
            print(f"Depth {len(counts)}: {counts[-1]} live prefixes", flush=True)
        frontier = children
    return counts, cap, matches, largest_successor


def external_three_bound():
    counts, cap, _, largest = audit(None, ((3, 1),), retire_fixed=False)
    assert counts == [3, 5, 7, 4, 2, 0]
    assert cap == Fraction(160, 81)
    assert largest == 26
    return cap, largest


def odd_census():
    cap, _ = external_three_bound()
    limit = cap / (2 - cap)
    solutions = set()
    for a in range(1, (limit.numerator // limit.denominator).bit_length(), 2):
        binary = 2**a
        target = Fraction(2 * binary, binary + 1)
        _, _, matches, _ = audit(None, odd_valuations(binary + 1), target, retire_fixed=False)
        solutions.update(binary * prod(rows) for rows in matches)
    assert solutions == {6, 90}
    print(f"Odd exponent audit: abundance at most {cap}, solutions {sorted(solutions)}")


def audit_two_large_seed_primes():
    counts, cap, _, largest = audit(None, retire_fixed=False, reserved=2)
    assert counts == [
        3, 9, 13, 27, 72, 234, 461, 497, 314, 346, 961, 3242,
        726, 321, 171, 97, 60, 48, 20, 10, 3, 2, 1, 0,
    ]
    assert largest == 22_732_654_077_552
    assert cap == Fraction(
        263723465977797583831040000000000000,
        131861732988898791915823891843593309,
    )
    limit = cap / (2 - cap)
    assert limit < 2**69
    assert (largest + 1)**2 > limit + 1
    print(f"For a >= 69, at most one terminal base exceeds {largest}.")
    print(f"Two distinct seed primes cannot both exceed {largest}.")


def three_profile(power, donors, *, linked=False):
    mandatory = (power, *donors)

    def supports_profile(row, predecessor, last):
        if any(last < required < row for required in mandatory):
            return False
        if row % 3 == 0:
            return row == power
        if linked and (row in donors or predecessor == power):
            return row in donors and predecessor == power
        return row % 3 != 2 or row in donors

    return supports_profile


def three_supply_reduction():
    external_cap, largest = external_three_bound()
    assert external_cap / (2 - external_cap) == 80
    suppliers = {
        row: dict(odd_valuations(row + 1))[3]
        for row in range(5, largest, 6)
        if len(odd_valuations(row)) == 1
    }
    assert suppliers == {5: 1, 11: 1, 17: 2, 23: 1}

    terminal_cap = Fraction(1)
    for count in range(1, len(suppliers) + 1):
        for donors in combinations(suppliers, count):
            power = 3**sum(suppliers[row] for row in donors)
            rule = three_profile(power, donors)
            counts, cap, _, _ = audit(12, ((3, 0),), retire_fixed=False, row_rule=rule)
            assert counts[-1] == 0
            terminal_cap = max(terminal_cap, cap)
    assert terminal_cap == Fraction(36372480, 18186259)
    limit = terminal_cap / (2 - terminal_cap)
    assert limit < 2**20

    solutions = set()
    for a in range(1, (limit.numerator // limit.denominator).bit_length()):
        binary = 2**a
        seed = odd_valuations(binary + 1)
        if len(seed) > CHAIN_COUNT:
            continue
        target = Fraction(2 * binary, binary + 1)
        _, _, matches, _ = audit(None, seed, target, retire_fixed=False)
        solutions.update(binary * prod(rows) for rows in matches)
    assert solutions == {6, 60, 90, 87360}
    print(f"Three-chain census through a=19: {sorted(solutions)}")

    chain_seven = max(Fraction(32, 27), Fraction(64, 51), Fraction(128, 99))
    outside_chains = max(Fraction(35, 27), Fraction(112, 81), chain_seven * Fraction(10, 9))
    assert outside_chains == Fraction(1280, 891)
    large_target = Fraction(2**21, 2**20 + 1)
    assert Fraction(140, 81) < large_target
    assert Fraction(35, 18) < large_target
    assert Fraction(4, 3) * outside_chains * Fraction(48, 46) < large_target
    candidates = [
        row for row in range(5, 47, 6)
        if len(odd_valuations(row)) == 1 and dict(odd_valuations(row + 1))[3] == 1
    ]
    assert candidates == [5, 11, 23, 29, 41]
    for donor in (23, 29, 41):
        rule = three_profile(3, (donor,), linked=True)
        counts, cap, _, _ = audit(12, retire_fixed=False, row_rule=rule)
        assert counts[-1] == 0
        assert cap == (Fraction(576, 289) if donor == 41 else Fraction(1024, 513))
        assert cap < large_target
    print("For a >= 20, the simple nonterminal 3 has unique donor 5 or 11.")


def shared_supply_bounds():
    expected = {
        5: (Fraction(171523813933056, 85761907157507), 3607, 219, 29),
        11: (Fraction(27122770013847552, 13561385007599975), 194269, 2952, 35),
    }
    for donor, (expected_cap, prime_bound, witness_count, exponent_floor) in expected.items():
        witnesses = set()
        rule = three_profile(3, (donor,), linked=True)
        counts, cap, _, _ = audit(
            None, retire_fixed=False, row_rule=rule, split_witnesses=witnesses,
        )
        assert counts[-1] == 0
        assert cap == expected_cap
        assert max(witnesses) == prime_bound and len(witnesses) == witness_count
        assert cap / (2 - cap) < 2**exponent_floor
        print(f"Donor {donor}, a >= {exponent_floor}: a shared base is at most {prime_bound}.")


def prime_sieve(largest):
    prime_flags = bytearray(b"\x01") * (largest + 1)
    prime_flags[:2] = b"\x00\x00"
    for prime in range(2, isqrt(largest) + 1):
        if prime_flags[prime]:
            start = prime * prime
            prime_flags[start::prime] = b"\x00" * ((largest - start) // prime + 1)

    return prime_flags


def twice_odd_exponent_with_donor_five():
    profile = three_profile(3, (5,), linked=True)
    counts, cap, _, largest = audit(
        None, ((5, 1),), retire_fixed=False, reserved=1, row_rule=profile,
    )
    assert counts == [1, 1, 2, 4, 14, 27, 25, 7, 2, 1, 0]
    assert cap == Fraction(5178392576, 2589196415)
    assert cap / (2 - cap) < 2**25
    assert largest == 738248

    prime_flags = prime_sieve(largest)

    weights = []
    for prime in range(9, largest + 1, 4):
        if not prime_flags[prime]:
            continue
        weight = prime
        while pow(2, prime - 1, weight * prime) == 1:
            weight *= prime
        weights.append(weight)
    weights.sort(reverse=True)
    assert weights[:2] == [1194649, 738217]
    coefficient = 5 * weights[0] * weights[1]
    assert 2**47 + 1 > coefficient * 47 // 2

    checked = []
    for a in range(22, 47, 4):
        binary = 2**a
        seed = odd_valuations(binary + 1)
        if len(seed) > CHAIN_COUNT or dict(seed).get(5) != 1:
            continue
        if a >= 26 and seed[-1][0] > largest:
            continue
        target = Fraction(2 * binary, binary + 1)
        _, _, matches, _ = audit(None, seed, target, retire_fixed=False, row_rule=profile)
        assert not matches
        checked.append(a)
    assert checked == [22]
    print("No additional three-chain solution with a twice odd and donor 5.")


def two_shared_supply_bounds():
    expectations = (
        (5, 22, 1_444_820_297_204, 55,
         Fraction(1463059111203549880266863704801280, 731529555601774967090267077296499)),
        (11, 24, 22_732_654_077_552, 69,
         Fraction(263723465977797583831040000000000000, 131861732988898791915823891843593309)),
    )
    for donor, depth, successor_bound, floor, expected_cap in expectations:
        rule = three_profile(3, (donor,), linked=True)
        counts, cap, _, largest = audit(
            depth, retire_fixed=False, row_rule=rule, split_limit=1,
        )
        assert len(counts) == depth and counts[-1] == 0
        assert cap == expected_cap and largest == successor_bound
        assert cap / (2 - cap) < 2**floor
        print(f"Donor {donor}, a >= {floor}: two shared bases at most {largest // 2}.")


def shared_base_by_phase():
    expected = (
        (2, 5, 11, 24, 69, 22732654077552),
        (4, 17, 5, 13, 46, 574108286),
        (4, 17, 11, 16, 42, 83908272),
        (8, 257, 5, 13, 29, 1320764),
        (8, 257, 11, 15, 35, 16715494),
        (16, 65537, 5, 13, 29, 1320764),
        (16, 65537, 11, 15, 35, 16715494),
    )
    for b, seed_prime, donor, depth, floor, successor_bound in expected:
        rule = three_profile(3, (donor,), linked=True)
        counts, cap, _, largest = audit(
            depth, ((seed_prime, 1),), retire_fixed=False, reserved=1,
            row_rule=rule, split_limit=1, initial_shared=(seed_prime,),
        )
        assert len(counts) == depth and counts[-1] == 0
        assert cap / (2 - cap) < 2**floor and largest == successor_bound
        print(f"Phase {b}, donor {donor}: the second bounded shared base is at most {largest // 2}.")


def small_fermat_divisors(largest):
    flags = prime_sieve(largest)
    divisors = {}
    for prime in range(3, largest + 1, 2):
        if not flags[prime]:
            continue
        b, residue = 1, 2
        while 2 * b < prime and residue != 1:
            if residue == prime - 1:
                divisors.setdefault(b, []).append(prime)
                break
            b *= 2
            residue = residue * residue % prime
    return divisors


def prime_index_phases():
    assert small_fermat_divisors(194269) == {
        1: [3], 2: [5], 4: [17], 8: [257], 16: [65537], 32: [641], 4096: [114689],
    }
    for prime in (114689, 26017793, 63766529):
        assert odd_valuations(prime) == ((prime, 1),)
        assert pow(2, 4096, prime) == prime - 1

    seed = odd_valuations(2**32 + 1)
    assert seed == ((641, 1), (6700417, 1))
    bound = 0
    for donor in (5, 11):
        rule = three_profile(3, (donor,), linked=True)
        counts, cap, _, largest = audit(
            13, seed, retire_fixed=False, reserved=1, row_rule=rule,
        )
        assert len(counts) == 13 and counts[-1] == 0
        assert cap / (2 - cap) < 2**35
        bound = max(bound, largest)

        target = Fraction(2**33, 2**32 + 1)
        counts, _, matches, _ = audit(20, seed, target, retire_fixed=False, row_rule=rule)
        assert counts[-1] == 0 and not matches

    assert bound == 16_715_494
    flags = prime_sieve(bound)
    for prime in range(65, bound + 1, 64):
        if flags[prime] and prime not in (641, 6700417):
            assert pow(2, prime - 1, prime**3) != 1
    assert (2**32 + 1) * bound**2 * 96 < 2**96 + 1
    print("No three-chain solution with dyadic part 32 in the binary exponent.")


def prime_index_terminal_seven():
    for index, b in enumerate((2, 4, 8, 16), 1):
        r = 2**b + 1
        for m in (1, 5):
            p_mod_seven = (pow(2, b * m, 7) + 1) * pow(r, -1, 7) % 7
            for v in (2, 3):
                assert (pow(p_mod_seven, 2**v, 7) == 4) == (m == 5 and index % 2 == v % 2)
        for donor in (5, 11):
            if b == 2 and donor == 5:
                continue
            profile = three_profile(3, (donor,), linked=True)

            def rule(row, predecessor, last):
                return row not in (7, r) and profile(row, predecessor, last)

            counts, cap, _, largest = audit(
                26, ((r, 1), (7, 0)), retire_fixed=False, reserved=1, row_rule=rule,
            )
            assert counts[-1] == 0
            assert cap / (2 - cap) < 2**100
            assert largest <= 7_689_518_833_998_452
            print(f"Terminal 7 excluded for phase {b}, donor {donor}.")


def prime_index_residue_grid():
    cutoff = 10**7
    flags = prime_sieve(cutoff)
    pool = []
    for prime in range(5, cutoff + 1, 2):
        if flags[prime]:
            even_part = (prime - 1) & -(prime - 1)
            if (2**24 - 1) % ((prime - 1) // even_part) == 0:
                pool.append(prime)
    assert len(pool) == 278

    for b, expected in ((2, 608), (4, 640), (8, 656), (16, 672)):
        r = 2**b + 1
        primes = [prime for prime in pool if prime != r and pow(2, 360 * b, prime) == 1]
        excluded = 0
        for m in range(1, 360):
            if gcd(m, 360) != 1:
                continue
            seed_residues = [
                (prime, (pow(2, b * m, prime) + 1) * pow(r, -1, prime) % prime)
                for prime in primes
            ]
            for v in range(24, 48):
                divisors = [
                    prime for prime, residue in seed_residues
                    if residue and (pow(residue, pow(2, v, prime - 1), prime) + 3) % prime == 0
                ]
                excluded += len(divisors) >= 2 or 7 in divisors
        assert excluded == expected
        print(f"Phase {b}: {excluded} of 2304 residue classes excluded.")


def fermat_early_transfer():
    path_primes = (7, 11, 61, 41, 19, 113, 29, 43)
    triple_primes = (7, 19, 31, 37, 43, 61, 79, 103, 157, 613, 937, 1021, 1447, 2521, 3061, 8191)
    for prime in set(path_primes + triple_primes):
        assert odd_valuations(prime) == ((prime, 1),)
        even_part = (prime - 1) & -(prime - 1)
        assert even_part <= 2**24
        assert (2**24 - 1) % ((prime - 1) // even_part) == 0

    def terminal_mod(prime, u, v):
        seed = (pow(2, pow(2, u, prime - 1), prime) + 1) % prime
        if not seed:
            return None
        return pow(seed, pow(2, v, prime - 1), prime)

    triples = set()
    parity = set()
    for u in range(24, 48):
        for v in range(24, 48):
            covered = False
            for prime in path_primes:
                terminal = terminal_mod(prime, u, v)
                if terminal is not None and any(
                    (terminal + 2**step - 1) % prime == 0 for step in range(2, 7)
                ):
                    covered = True
                    break
            assert covered, (u, v)

            factors = sum(
                terminal_mod(prime, u, v) == (-3) % prime for prime in triple_primes
            )
            if factors >= 3:
                triples.add((u, v))
            if terminal_mod(7, u, v) == 4:
                parity.add((u, v))
            assert ((u, v) in parity) == (u % 2 == v % 2)

    assert len(triples) == 70 and len(triples | parity) == 304
    print("Every large Fermat profile has an odd transfer by index 5.")
    print("Fermat residue exclusions: 70 for both profiles, 304 with donor 11.")


def large_prime_index_exclusion():
    large_base_cutoff = 22_732_654_077_552
    assert 5 * (large_base_cutoff + 128) < 2**62
    minimum_abundance = Fraction(2**101, 2**100 + 1)
    profiles = (
        (4, 5, 3703, 138407, 9996),
        (4, 11, 12809, 975619, 23023),
        (8, 5, 218, 3607, None),
        (8, 11, 2947, 194269, 3454),
        (16, 5, None, 3607, None),
        (16, 11, 2947, 194269, None),
    )
    for b, donor, expected_count, second_base_bound, expected_prefixes in profiles:
        r = 2**b + 1
        profile = three_profile(3, (donor,), linked=True)
        if expected_count is None:
            # The donor-5 shared-base bound cannot refer to r=65537 or to p.
            flags = prime_sieve(second_base_bound)
            pending = {base: None for base in range(7, second_base_bound + 1) if flags[base]}
            assert len(pending) == 501
        else:
            def before_transfer(row, predecessor, last):
                return row != r and profile(row, predecessor, last)

            pending = {}
            counts, cap, _, largest = audit(
                26, ((r, 1),), retire_fixed=False, reserved=2,
                row_rule=before_transfer, terminal_frontier=(minimum_abundance, pending),
                verbose=False,
            )
            assert counts[-1] == 0 and cap < minimum_abundance
            assert largest < 2 * large_base_cutoff**2
            assert len(pending) == expected_count and max(pending) == second_base_bound
            if expected_prefixes is not None:
                assert sum(map(len, pending.values())) == expected_prefixes

        largest_successor = 0
        for other, starts in sorted(pending.items()):
            def after_transfer(row, predecessor, last):
                return row not in (r, other) and profile(row, predecessor, last)

            counts, cap, _, largest = audit(
                45, ((r, 1), (other, 0)), retire_fixed=False, reserved=1,
                row_rule=after_transfer, starting=starts, verbose=False,
            )
            assert counts[-1] == 0, (b, donor, other, counts[-1])
            assert cap < minimum_abundance, (b, donor, other, cap)
            largest_successor = max(largest_successor, largest)
            assert largest < 2 * large_base_cutoff**2

        print(
            f"Phase {b}, donor {donor}: all {len(pending)} terminal pairs close; "
            f"maximum inspected successor {largest_successor}.", flush=True,
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--depth", type=int, default=9)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--odd-census", action="store_true")
    mode.add_argument("--two-large-seed-primes", action="store_true")
    mode.add_argument("--three-supply", action="store_true")
    mode.add_argument("--shared-supply", action="store_true")
    mode.add_argument("--twice-odd-donor-five", action="store_true")
    mode.add_argument("--two-shared-bases", action="store_true")
    mode.add_argument("--prime-index-phases", action="store_true")
    mode.add_argument("--shared-base-by-phase", action="store_true")
    mode.add_argument("--prime-index-terminal-seven", action="store_true")
    mode.add_argument("--large-prime-index-exclusion", action="store_true")
    mode.add_argument("--fermat-early-transfer", action="store_true")
    args = parser.parse_args()
    if args.odd_census:
        odd_census()
    elif args.two_large_seed_primes:
        audit_two_large_seed_primes()
    elif args.three_supply:
        three_supply_reduction()
    elif args.shared_supply:
        shared_supply_bounds()
    elif args.twice_odd_donor_five:
        twice_odd_exponent_with_donor_five()
    elif args.two_shared_bases:
        two_shared_supply_bounds()
    elif args.prime_index_phases:
        prime_index_phases()
    elif args.shared_base_by_phase:
        shared_base_by_phase()
    elif args.prime_index_terminal_seven:
        prime_index_terminal_seven()
        prime_index_residue_grid()
    elif args.large_prime_index_exclusion:
        large_prime_index_exclusion()
    elif args.fermat_early_transfer:
        fermat_early_transfer()
    else:
        counts, _, _, _ = audit(args.depth)
        expected = [3, 10, 17, 31, 84, 554, 3669, 12612, 14160, 14921, 30336]
        assert counts[:len(expected)] == expected[:len(counts)]
