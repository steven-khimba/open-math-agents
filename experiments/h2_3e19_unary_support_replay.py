"""Screen bare unary continuations below a charged Fermat root."""

import argparse
from functools import lru_cache
from pathlib import Path
import subprocess

from sympy import primerange

from h2_3e19_support_replay import MIN_ABUNDANCE, supports, tail_ceiling, v2


@lru_cache(maxsize=16384)
def bound(endpoints, charge):
    return tail_ceiling(4095, endpoints, charge)


def first_even_cost(denominator, height, numerator=1):
    spent = steps = 0
    leaf_height = 0
    seen = set()
    while numerator not in seen:
        seen.add(numerator)
        numerator += denominator
        cost = v2(numerator)
        spent += cost
        if spent > height:
            break
        steps += 1
        if cost % 2 == 0:
            return steps, spent, leaf_height
        numerator >>= cost
        # A bare Mersenne leaf would need denominator congruent to
        # this new numerator after consuming cost more bits.
        assert 0 < numerator < denominator
        leaf_height = max(leaf_height, spent + v2(denominator - numerator))
    return None


cached_first_even_cost = lru_cache(maxsize=131072)(first_even_cost)


def small_products(endpoints, max_children):
    products = [(1, 0)]
    for prime in sorted(endpoints):
        products += [(value * prime, count + 1) for value, count in products
                     if count < max_children]
    return products


def small_mersenne_leaves():
    # A Mersenne prime above 4095 and below exponent 72 must have
    # prime exponent at least 13. Lucas–Lehmer checks those exponents.
    for exponent in primerange(13, 72):
        leaf = (1 << exponent) - 1
        residue = 4
        for _ in range(exponent - 2):
            residue = (residue * residue - 2) % leaf
        if residue == 0:
            yield exponent, leaf


def replay_small_mersenne_siblings(height, max_children):
    denominators = set()
    state_count = 0
    for _, endpoints, charge, abundance in supports(4095, {17}):
        if abundance * bound(len(endpoints), charge) < MIN_ABUNDANCE:
            continue
        state_count += 1
        for odd_part, _ in small_products(endpoints, max_children):
            denominators.update(odd_part * 3**j for j in range(1, min(charge, 3) + 1))
    assert state_count == 167446
    print(f"{len(denominators)} distinct root odd factors.", flush=True)
    for exponent, leaf in small_mersenne_leaves():
        survivors = []
        for denominator in denominators:
            result = first_even_cost(denominator * leaf, height)
            if result is None or result[2] > height:
                survivors.append(denominator)
        print(f"Mersenne exponent {exponent}: {len(survivors)} surviving root factors.",
              flush=True)
        if survivors:
            print(f"First surviving factors: {sorted(survivors)[:10]}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--height", type=int, default=94)
    parser.add_argument("--max-small-children", type=int, default=100)
    sibling = parser.add_mutually_exclusive_group()
    sibling.add_argument("--mersenne-sibling", action="store_true",
                         help="assume a sibling congruent to -1 at the input precision")
    sibling.add_argument("--small-mersenne-sibling", action="store_true",
                         help="test all direct Mersenne leaves with exponent below 72")
    parser.add_argument("--attached-native", type=Path,
                        help="check further small attachments using this native binary")
    parser.add_argument("--state-limit", type=int,
                        help="benchmark the first given number of attached-chain states")
    args = parser.parse_args()
    if args.height < 94 or args.max_small_children < 0:
        parser.error("require height at least 94 and a nonnegative child limit")
    if args.state_limit is not None and (not args.attached_native or args.state_limit < 1):
        parser.error("state limit requires the native backend and a positive limit")
    if (args.mersenne_sibling or args.small_mersenne_sibling) and args.attached_native:
        parser.error("the sibling screen requires the bare unary backend")
    if args.small_mersenne_sibling:
        replay_small_mersenne_siblings(args.height, args.max_small_children)
        return
    if args.attached_native:
        rows = []
        for _, endpoints, charge, abundance in supports(4095, {17}):
            if abundance * bound(len(endpoints), charge) >= MIN_ABUNDANCE:
                rows.append(" ".join(map(str, (charge, len(endpoints), *sorted(endpoints)))))
                if len(rows) == args.state_limit:
                    break
        if args.state_limit is None:
            assert len(rows) == 167446
        else:
            print(f"Benchmark restricted to the first {len(rows)} support states.", flush=True)
        subprocess.run(
            [str(args.attached_native.resolve())],
            input=f"{args.height} {len(rows)}\n" + "\n".join(rows) + "\n",
            text=True, check=True,
        )
        return

    states = tested = 0
    max_steps = max_spent = max_leaf_height = 0
    survivors = set()
    maxima = {}
    numerator = -1 if args.mersenne_sibling else 1
    for _, endpoints, charge, abundance in supports(4095, {17}):
        if abundance * bound(len(endpoints), charge) < MIN_ABUNDANCE:
            continue
        states += 1
        for odd_part, count in small_products(endpoints, args.max_small_children):
            for payment in range(1, min(charge, 3) + 1):
                denominator = odd_part * 3**payment
                result = cached_first_even_cost(denominator, args.height, numerator)
                tested += 1
                if result is None:
                    survivors.add((count, payment, denominator))
                else:
                    steps, spent, leaf_height = result
                    maxima[count, payment] = max(
                        maxima.get((count, payment), (0, 0)), (steps, spent),
                    )
                    max_steps = max(max_steps, steps)
                    max_spent = max(max_spent, spent)
                    max_leaf_height = max(max_leaf_height, leaf_height)

    assert states == 167446
    print(f"Starting numerator {numerator} over the root odd factor.")
    print(f"{states} support states and {tested} charged root inputs tested.")
    print(f"{len(survivors)} distinct inputs permit the bare unary pattern "
          f"through height {args.height}.")
    print(f"Even costs found by step {max_steps}, consuming at most {max_spent} bits.")
    print(f"Earlier bare Mersenne leaves impossible at heights >= {max_leaf_height} "
          "for inputs reaching an even cost.")
    for key, result in sorted(maxima.items()):
        print(f"Small children {key[0]}, payment {key[1]}: "
              f"latest even cost at step {result[0]} (using {result[1]} bits).")
    print("Unresolved by number of small children:")
    for count in sorted({count for count, _, _ in survivors}):
        group = sorted((pay, d) for k, pay, d in survivors if k == count)
        print(f"{count}: {len(group)} such inputs, first five {group[:5]}")


if __name__ == "__main__":
    main()
