"""Adversarial checks for the 15 December defect/transfer programme.

This file deliberately tests implications that are tempting but unavailable:

* a large exact-once factor mass need not mean many prime factors;
* a large missing q-adic capacity need not mean many boundary rows;
* a defect bound cannot follow from the prefix formula alone;
* the sharpened periodic-block obstruction really is polynomial.

Nothing here enumerates unitary perfect numbers.  The first three sections are
countermodels to proposed intermediate implications.  The last section checks
an exact lemma that is valid for the bounded-defect transition system.
"""

from math import floor, gcd, log2

from sympy import factorint, isprime


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def odd_part(n: int) -> int:
    return n >> v2(n)


def least_single_supplier(q: int, demand: int) -> tuple[int, int]:
    """Find p prime with p == -1 mod q**demand and return (p, multiplier)."""
    modulus = q**demand
    multiplier = 2
    while True:
        p = multiplier * modulus - 1
        if isprime(p):
            assert v_q(p + 1, q) >= demand
            return p, multiplier
        multiplier += 2


def v_q(n: int, q: int) -> int:
    result = 0
    while n % q == 0:
        result += 1
        n //= q
    return result


def audit_concentration_countermodels() -> None:
    # Actual cyclotomic examples.  All exact-once mass is carried by one prime.
    fermat_prime_exponents = (1, 2, 4, 8, 16)
    for a in fermat_prime_exponents:
        value = 2**a + 1
        assert isprime(value)
        assert factorint(value) == {value: 1}

    # A single simple boundary row can pay an arbitrarily prescribed finite
    # q-adic deficit.  Dirichlet proves existence in general; this finite replay
    # gives explicit witnesses without invoking it.
    suppliers = []
    for demand in range(1, 17):
        p, multiplier = least_single_supplier(3, demand)
        assert p % 2 == 1 and p != 3
        suppliers.append((demand, p, multiplier, v_q(p + 1, 3)))

    # An exact-once binary factor can be a repeated component prime: n=90 has
    # a=1, 2^a+1=3, and its odd component is 3^2.
    n = 90
    assert 2 * n == (2 + 1) * (3**2 + 1) * (5 + 1)
    assert factorint(n)[3] == 2 and factorint(2**1 + 1) == {3: 1}

    print("one-prime exact-once mass at a =", fermat_prime_exponents)
    print("single-row 3-adic suppliers (demand, p, multiplier, valuation):")
    for row in suppliers:
        print(" ", row)
    print("n=90: seed factor 3 occurs once in 2^a+1 and is repeated in n")


def audit_defect_countermodel() -> None:
    # For one odd row x, half-abundance is (x+1)/(2x), reduced by two,
    # so the defect is (x-1)/2.  Prime-power rows alone therefore admit
    # unbounded defect.  Global unitary-perfect closure is indispensable.
    rows = (3, 5, 17, 257, 65537)
    defects = []
    for x in rows:
        numerator = (x + 1) // 2
        denominator = x
        assert gcd(numerator, denominator) == 1
        defect = denominator - numerator
        assert defect == (x - 1) // 2
        defects.append((x, defect))
    print("singleton prime-power defects:", defects)


def cycles(R: int, M: int):
    """Cycles of the backward map f -> oddpart(R+f) on odd states <= M."""
    done = set()
    for start in range(1, M + 1, 2):
        path = {}
        x = start
        while x <= M and x not in done and x not in path:
            path[x] = len(path)
            x = odd_part(R + x)
        if x in path:
            ordered = list(path)
            yield ordered[path[x] :]
        done.update(path)


def compatible_phase_systems(R: int, cycle: list[int]):
    """Return all phase-labelled versions of one backward-map cycle."""
    costs = [v2(R + f) for f in cycle]
    total = sum(costs)
    systems = []
    for initial_phase in range(total):
        if (pow(2, initial_phase, R) + cycle[0]) % R:
            continue
        phase = initial_phase
        system = []
        for f, cost in zip(cycle, costs):
            assert (pow(2, phase, R) + f) % R == 0
            system.append((f, phase))
            # The listed cycle follows the backward map, hence subtracts cost.
            phase = (phase - cost) % total
        assert phase == initial_phase
        systems.append(tuple(system))
    return total, costs, tuple(dict.fromkeys(systems))


def phase_just_above(R: int, total: int, phases, threshold: float):
    """Choose the first compatible periodic phase above a real threshold."""
    candidates = []
    for f, phase in phases:
        r = phase
        while r <= threshold:
            r += total
        candidates.append((r, f, phase))
    return min(candidates)


def audit_polynomial_cycle_obstruction() -> None:
    checked_cycles = checked_periods = 0
    for M in (1, 3, 7, 15, 31, 63):
        for R in range(1, 301, 2):
            for cycle in cycles(R, M):
                checked_cycles += 1
                assert max(cycle) <= R
                T, costs, systems = compatible_phase_systems(R, cycle)
                # The obstruction applies to phases compatible with a binary
                # residue.  Other abstract cycles cannot occur in a block.
                if not systems:
                    continue
                for phases in systems:
                    # A genuine compatible cycle has gcd(R,f)=1 and hence
                    # 2^T=1 mod R.
                    f0, _ = phases[0]
                    if gcd(R, f0) != 1:
                        continue
                    assert pow(2, T, R) == 1 % R

                    # The first strictly positive point has an incoming gap at
                    # least as large as the point itself.
                    h, fh, _ = phase_just_above(R, T, phases, 0.0)
                    assert 2**h <= R + M
                    if R > M:
                        assert 2**h + fh == R
                        assert h == 1
                        assert R <= M + 2

                    r, f, _ = phase_just_above(R, T, phases, log2(R))
                    ordered = sorted(
                        phase + k * T
                        for _, phase in phases
                        for k in range(-2, 3)
                    )
                    previous = max(x for x in ordered if x <= log2(R))
                    assert r - previous <= max(costs)
                    assert (2**r + f) % R == 0
                    Y = (2**r + f) // R
                    assert Y > 1 and Y % 2 == 1
                    assert 2**r <= 2 * R * R
                    assert Y <= 2 * R + 1

                    # Direct affine recurrence for the corresponding physical
                    # primes.  It is a permutation modulo Y and returns to zero
                    # in at most Y steps.
                    A = 2**T
                    assert (A - 1) * f % R == 0
                    c = (A - 1) * f // R
                    x = 0
                    affine_period = None
                    for j in range(1, Y + 1):
                        x = (A * x - c) % Y
                        if x == 0:
                            affine_period = j
                            break
                    assert affine_period is not None

                    q = min(factorint(Y))
                    # The older lifted-period formulation also remains valid
                    # when q divides R.
                    period = q * (q - 1)
                    assert pow(pow(2, T, R * q), period, R * q) == 1 % (R * q)
                    checked_periods += 1

    assert checked_periods > 0
    print(
        "polynomial cycle obstruction:",
        checked_cycles,
        "abstract cycles and",
        checked_periods,
        "compatible lifted periods checked",
    )


def audit_residue_automata() -> None:
    # Once the physical primes exceed 3, mod 3 forces every cost in a
    # repeatedly traversed defect cycle to be odd.
    for residue in (1, 2):
        allowed = []
        for parity in (0, 1):
            target = (pow(2, parity, 3) * residue - 1) % 3
            if target:
                allowed.append((parity, target))
        expected = [(1, 1)] if residue == 1 else [(0, 1)]
        assert allowed == expected

    # For odd costs, label a transition by t mod 4 in {1,3}.  This is the
    # complete partial automaton on nonzero prime residues modulo five.
    transitions = {
        1: {1: 1, 3: 2},
        2: {1: 3},
        3: {3: 3},
        4: {1: 2, 3: 1},
    }
    for source in range(1, 5):
        observed = {}
        for label in (1, 3):
            target = (pow(2, label, 5) * source - 1) % 5
            if target:
                observed[label] = target
        assert observed == transitions[source]

    # A mixed word cannot be read three consecutive times.  Checking words
    # through length 12 is redundant: the four-state automaton proves this
    # after two repetitions, but the replay guards the transition table and
    # the stated threshold independently.
    from itertools import product

    def survives(start, word, repetitions):
        state = start
        for label in word * repetitions:
            if label not in transitions[state]:
                return False
            state = transitions[state][label]
        return True

    tested_mixed = 0
    for length in range(2, 13):
        for word in product((1, 3), repeat=length):
            if len(set(word)) == 1:
                continue
            tested_mixed += 1
            assert not any(survives(start, word, 3) for start in transitions)
    print("mod-5 repeated-word obstruction:", tested_mixed, "mixed words checked")


if __name__ == "__main__":
    audit_concentration_countermodels()
    audit_defect_countermodel()
    audit_polynomial_cycle_obstruction()
    audit_residue_automata()
