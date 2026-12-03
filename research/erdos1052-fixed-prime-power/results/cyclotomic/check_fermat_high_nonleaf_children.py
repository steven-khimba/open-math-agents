"""Finite residue certificate for forced large nonleaf Fermat root children."""

from functools import cache
from itertools import combinations

from check_fermat_terminal_star import PROFILES, possible_prime
from check_q3_two_packet_prefixes import indices, local_vertices


def bounded_nonleaf_children(exponent, cutoff, precision=64):
    budget, core = PROFILES[exponent]
    # The shared local sieve excludes vertices of charge above seven.
    assert cutoff + 1 < 2 * 3**8
    primes, charges, children, _ = local_vertices(core, cutoff)
    prime_index = {p: i for i, p in enumerate(primes)}
    modulus = 2**precision

    closures = {}
    nonleaf_indices = []
    for i, child_mask in enumerate(children):
        occupied, charge = 1 << i, charges[i]
        for j in indices(child_mask):
            if j not in closures:
                break
            child_occupied, child_charge = closures[j]
            if occupied & child_occupied:
                break
            occupied |= child_occupied
            charge += child_charge
        else:
            if charge < budget:
                closures[i] = occupied, charge
                if child_mask:
                    nonleaf_indices.append(i)

    def families(start, occupied, spent, product):
        yield occupied, spent, product
        for position in range(start, len(nonleaf_indices)):
            i = nonleaf_indices[position]
            mask, cost = closures[i]
            if spent + cost < budget and not occupied & mask:
                yield from families(position + 1, occupied | mask, spent + cost,
                                    product * primes[i] % modulus)

    @cache
    def leaf_options(k, available):
        allowed = []
        for charge in range(available + 1):
            p = 2**k * 3**charge - 1
            if (p > 3 and p not in core and (charge > 0 or possible_prime(k))
                    and possible_prime(p)):
                allowed.append((charge, p))

        options = []
        for size in range(len(allowed) + 1):
            for selected in combinations(allowed, size):
                charge = sum(j for j, _ in selected)
                if charge <= available:
                    residue, mask = 1, 0
                    for _, p in selected:
                        residue = -residue * p % modulus
                        if p in prime_index:
                            mask |= 1 << prime_index[p]
                    options.append((charge, residue, mask))
        return options

    def scan(target, available, occupied):
        states = {(0, 1)}
        for k in range(1, precision):
            options = leaf_options(k, available)
            prefix = 2**(k+1)
            states = {
                (spent + charge, residue * factor % modulus)
                for spent, residue in states
                for charge, factor, mask in options
                if spent + charge <= available and not occupied & mask
                and (residue * factor - target) % prefix == 0
            }
            if not states:
                return False, k
        return True, precision - 1

    family_count, survivors, last_bit = 0, 0, 0
    for occupied, spent, product in families(0, 0, 0, 1):
        family_count += 1
        for root_charge in range(1, budget - spent + 1):
            for sign in (-1, 1):
                target = pow(sign * 3**root_charge * product, -1, modulus)
                survives, bit = scan(target, budget - spent - root_charge, occupied)
                survivors += survives
                last_bit = max(last_bit, bit)
    return family_count, survivors, last_bit


if __name__ == "__main__":
    for exponent, cutoff, expected in (
        (11, 1000, (75247, 0, 28)),
        (13, 1600, (63678, 0, 36)),
        (19, 2000, (16177, 0, 27)),
    ):
        result = bounded_nonleaf_children(exponent, cutoff)
        assert result == expected, (exponent, cutoff, result)
        families, survivors, height = result
        print(f"core {exponent}, cutoff {cutoff}, families {families}, "
              f"survivors {survivors}, height {height}", flush=True)
