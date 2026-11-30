from collections import Counter
from itertools import product
from math import gcd, lcm


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def primes_distinct(n):
    primes = []
    trial = 2
    while trial * trial <= n:
        if n % trial == 0:
            primes.append(trial)
            while n % trial == 0:
                n //= trial
        trial += 1
    if n > 1:
        primes.append(n)
    return primes


def check_overlapping_periods(width, word, denominator, width_pairs, counts):
    for period_a, period_b in width_pairs:
        shared = gcd(period_a, period_b)
        compatible = all(
            all(word[j] == word[(j + period_a) % width]
                for j in range(residue, width, shared))
            or all(word[j] == word[(j + period_b) % width]
                   for j in range(residue, width, shared))
            for residue in range(shared)
        )
        implied = ((3**period_a - 1) * (3**period_b - 1)) % denominator == 0
        if compatible != implied:
            raise ValueError((width, word, denominator, period_a, period_b))
        if compatible:
            counts[period_a, period_b] += 1


def check_difference_sets(width, denominator):
    for step in divisors(width):
        n = width // step
        common = gcd(denominator, 3**step - 1)
        modulus = denominator // common
        residues = [(3**(step * i) - 1) // common % modulus for i in range(n)]
        differences = {
            (left - right) % modulus
            for i, left in enumerate(residues)
            for j, right in enumerate(residues)
            if i != j
        }
        if n % 2:
            count = n * (n - 1)
        else:
            base = 3**step
            retained = denominator // gcd(denominator, base**(n // 2) + 1)
            local_order = next(d for d in divisors(n) if (base**d - 1) % retained == 0)
            count = n*n - n*n // (2 * local_order)
        if 0 in differences or len(differences) != count:
            raise ValueError((width, denominator, step))


def check_missing_order(width, denominator, full_moduli):
    present = any(
        denominator % modulus_power == 0
        for modulus_power in full_moduli
    )
    prime_a, prime_b = primes_distinct(width)
    mixed_coefficient = (3**(width // prime_a) - 1) * (3**(width // prime_b) - 1)
    if present == (mixed_coefficient % denominator == 0):
        raise ValueError((width, denominator, full_moduli))


def main():
    total_words = total_comparisons = tested_differences = tested_missing_orders = 0
    for width in range(1, 19):
        period_counts = Counter()
        denominators = set()
        repunit = 3**width - 1
        places = [3**i for i in range(width - 2, -1, -1)]
        width_pairs = [
            (a, b) for a in divisors(width) for b in divisors(width)
            if a < b < width and lcm(a, b) == width
        ]
        smaller_widths = divisors(width)[:-1]
        primes = primes_distinct(repunit)
        primitive_primes = [p for p in primes if all(pow(3, d, p) != 1 for d in smaller_widths)]
        full_moduli = []
        for prime in primes:
            modulus_power = prime
            while repunit % modulus_power == 0:
                if all(pow(3, d, modulus_power) != 1 for d in smaller_widths):
                    full_moduli.append(modulus_power)
                    break
                modulus_power *= prime
        for tail in product((0, 1), repeat=width - 1):
            value = 3**(width - 1) + sum(bit * place for bit, place in zip(tail, places))
            denominator = repunit // gcd(repunit, value)
            check_overlapping_periods(width, (1, *tail), denominator, width_pairs, period_counts)
            denominators.add(denominator)
        for denominator in denominators:
            if any(denominator % q == 0 for q in primitive_primes):
                check_difference_sets(width, denominator)
                tested_differences += 1
            if len(primes_distinct(width)) == 2:
                check_missing_order(width, denominator, full_moduli)
                tested_missing_orders += 1
        for a, b in width_pairs:
            shared = gcd(a, b)
            expected = (2**(a // shared) + 2**(b // shared) - 2)**shared // 2
            if period_counts[a, b] != expected:
                raise ValueError((width, a, b, period_counts[a, b], expected))
        total_words += 2**(width - 1)
        total_comparisons += len(width_pairs) * 2**(width - 1)
        if width_pairs:
            print(width, sorted(period_counts.items()))
    print(f'PASS {total_words} words, {total_comparisons} period comparisons, '
          f'{tested_differences} width-denominator pairs for the exact difference count, '
          f'{tested_missing_orders} for the missing-order equivalence')


if __name__ == '__main__':
    main()
