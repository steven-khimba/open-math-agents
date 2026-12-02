"""Check binary seed cofactor bounds and recursive order exclusions."""

from collections import defaultdict
from functools import cache
from pathlib import Path
from runpy import run_path
from subprocess import run

from sympy import factorint


DIRECTORY = Path(__file__).parent
SOURCE = run_path(str(DIRECTORY / 'erdos1052-six-candidate-source-phases.py'))
SUPPLIERS = run_path(str(DIRECTORY / 'erdos1052-high-transfer-suppliers.py'))
R, Z = SUPPLIERS['REPEATED']
BINARY_DYADIC_PART = 1 << SOURCE['BINARY_PHASE']
ROOT_MODULUS = 2 * BINARY_DYADIC_PART
COFACTOR_LIMIT = 10**21
DIRECT_COPY_CAP = 64
FIXED_PHASE_EXCEPTION = 2166068409878446081
MINIMUM_TERMINAL_COPIES = (1758, 6838, 1002, 4562, 2506, 3734)
EXPECTED_COFACTOR_ROWS = (
    (67561, 78, 1482), (37751, 19, 372), (54942, 23, 442),
    (43338, 15, 289), (54430, 35, 587), (45751, 19, 338),
)
SMALLEST_NEW_PRIME_WITNESSES = {
    401: ((80731963393, 388931),),
    503: ((42279087636481, 561347),),
    617: ((186327760897, 93163880449, 5),),
}


def odd_part(n):
    return n // (n & -n)


def log_five(value):
    assert value % 4 == 1
    exponent = 0
    for bit in range(ROOT_MODULUS.bit_length() - 3):
        modulus = 1 << (bit + 3)
        if pow(5, exponent, modulus) != value % modulus:
            exponent += 1 << bit
        assert pow(5, exponent, modulus) == value % modulus
    return exponent


def terminal_minimum(w):
    r_log = log_five(-R)
    w_sign = int(w % 4 == 3)
    w_log = log_five(-w if w_sign else w)
    assert r_log % 64 == 32
    r_order = ROOT_MODULUS // 128
    inverse = pow(r_log // 32, -1, r_order)
    best = r_order
    for h in range(1, r_order):
        if w_log * h % 32:
            continue
        i = (-w_log * h // 32 * inverse) % r_order
        if (i + w_sign * h) % 2 == 0:
            assert pow(R, i, ROOT_MODULUS) * pow(w, h, ROOT_MODULUS) % ROOT_MODULUS == 1
            best = min(best, i + h)
    return best


def certify_primes(primes):
    for start in range(0, len(primes), 256):
        chunk = primes[start:start + 256]
        code = f'v={chunk}; print(prod(i=1,#v,isprime(v[i])));\n'
        result = run(['gp', '-fq'], input=code, text=True, capture_output=True, check=True)
        assert result.stdout.strip() == '1' and not result.stderr.strip()


def check_cofactors():
    assert all(w % 3 == 1 for w in SUPPLIERS['CASES'])
    assert (R % 3, Z % 3, Z % ROOT_MODULUS) == (1, 2, 1)
    expected_minima = dict(zip(SUPPLIERS['CASES'], MINIMUM_TERMINAL_COPIES, strict=True))
    assert {w: terminal_minimum(w) for w in expected_minima} == expected_minima
    for j in range(2, DIRECT_COPY_CAP + 1, 2):
        p = 2 * Z**j - 1
        assert pow(2, BINARY_DYADIC_PART * odd_part(p - 1), p) != p - 1

    prime = FIXED_PHASE_EXCEPTION
    d = 3 * 5 * 7 * 29**2 * 731033
    certify_primes([prime, 3, 5, 7, 29, 731033])
    assert prime - 1 == 4 * BINARY_DYADIC_PART * d
    assert pow(2, BINARY_DYADIC_PART * d, prime) == prime - 1
    assert all(pow(2, BINARY_DYADIC_PART * (d // q), prime) != prime - 1
               for q in (3, 5, 7, 29, 731033))
    assert pow(2, 3 * BINARY_DYADIC_PART, 1107296257) == 1107296256
    certify_primes([1107296257])
    assert (1107296257 + 1) % 17 == 0 and SOURCE['forbidden_simple'](1107296257, 17)

    z_powers = [Z**j for j in range(DIRECT_COPY_CAP + 1)]
    for w, expected in zip(SUPPLIERS['CASES'], EXPECTED_COFACTOR_ROWS, strict=True):
        by_child_residue = defaultdict(list)
        for i in range(DIRECT_COPY_CAP + 1):
            for h in range(DIRECT_COPY_CAP + 1 - i):
                transfer = R**i * w**h
                by_child_residue[pow(transfer, -1, ROOT_MODULUS)].append((i + h, transfer))

        catalogue = SUPPLIERS['sparse_cofactor_forests'](COFACTOR_LIMIT, w)
        match_count = 0
        tested = 0
        hits = []
        for child_product in [1, *(value for value, _, _ in catalogue)]:
            assert child_product % 3 == 1
            for copies, transfer in by_child_residue[child_product % ROOT_MODULUS]:
                match_count += 1
                for j in range(0, DIRECT_COPY_CAP - copies + 1, 2):
                    p = 2 * child_product * transfer * z_powers[j] - 1
                    if p <= 1:
                        continue
                    tested += 1
                    if not SUPPLIERS['survives_prime_filter'](p):
                        continue
                    if pow(2, BINARY_DYADIC_PART * odd_part(p - 1), p) == p - 1:
                        hits.append(p)
        assert (len(catalogue), match_count, tested) == expected
        assert hits == ([FIXED_PHASE_EXCEPTION] if w == 15391 else [])
        print(f'w={w}: {tested} low-copy root candidates, all excluded with 3 ∤ m.', flush=True)
    print(f'Terminal copy minima for i+h>0: {MINIMUM_TERMINAL_COPIES}', flush=True)


def check_recursive_witnesses():
    candidates, smallest, small_children = SOURCE['sieve_progression']()
    known = set()
    orders = {}
    forbidden = SOURCE['forbidden_simple']
    possible_repeated = SOURCE['REPEATED']
    for stride, prime_flag in enumerate(candidates):
        if not prime_flag:
            continue
        p = SOURCE['STEP'] * stride + 1
        d = SOURCE['odd_half_order'](p, stride, smallest)
        if d is None or d == 1:
            continue
        orders[p] = d
        if d not in known and (forbidden(2, p) or any(
            (p + 1) % q == 0 and forbidden(p, q) for q in small_children
        )):
            known.add(d)
    assert (len(orders), len(known)) == (43439, 38725)

    @cache
    def descendants(p):
        paths = {p: (p,)}
        for q, multiplicity in factorint(odd_part(p + 1)).items():
            if q in possible_repeated:
                continue
            if multiplicity > 1 or forbidden(p, q):
                return None, ((p, q),)
            child_paths, conflict = descendants(q)
            if conflict:
                return None, tuple((p, *path) for path in conflict)
            for recipient, path in child_paths.items():
                incoming = (p, *path)
                if recipient in paths:
                    return None, (paths[recipient], incoming)
                paths[recipient] = incoming
        return paths, None

    witnesses = {}
    for p, d in orders.items():
        if d in known or d in witnesses:
            continue
        _, conflict = descendants(p)
        if conflict:
            witnesses[d] = conflict
    new_prime_indices = [d for d in sorted(witnesses) if smallest[d] == d]
    assert (len(witnesses), len(new_prime_indices)) == (3881, 213)
    assert {d: witnesses[d] for d in new_prime_indices[:3]} == SMALLEST_NEW_PRIME_WITNESSES

    primes = sorted({q for paths in witnesses.values() for path in paths for q in path})
    assert len(primes) == 8129
    certify_primes(primes)
    for d, paths in witnesses.items():
        for path in paths:
            p = path[0]
            assert pow(2, BINARY_DYADIC_PART * d, p) == p - 1
            assert all(pow(2, BINARY_DYADIC_PART * (d // q), p) != p - 1 for q in factorint(d))
            assert possible_repeated.isdisjoint(path)
            assert all((u + 1) % v == 0 for u, v in zip(path, path[1:]))
        if len(paths) == 1:
            parent, child = paths[0][-2:]
            assert forbidden(parent, child) or (parent + 1) % child**2 == 0
        else:
            assert len(paths) == 2 and paths[0][-1] == paths[1][-1] and paths[0][-2] != paths[1][-2]
    print(f'{len(witnesses)} additional index witnesses, including {len(new_prime_indices)} primes.', flush=True)
    print(f'Certified every witness prime ({len(primes)} distinct primes) with PARI/GP.', flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    check_cofactors()
    check_recursive_witnesses()
