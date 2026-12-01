"""Use coprime successor factors to exclude fixed transfer-4033 prefixes."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, prod
from pathlib import Path
from runpy import run_path


PREFIXES = tuple(
    (73, 673, 2473, w) for w in (176977, 177013, 177217, 177301, 177433, 177481, 177493, 177601)
)


def coprime_blocks(values):
    """Split overlaps by gcd, retaining pairwise coprime factors."""
    blocks = []
    pending = list(values)
    while pending:
        value = pending.pop()
        if value == 1 or value in blocks:
            continue
        for index, block in enumerate(blocks):
            common = gcd(value, block)
            if common > 1:
                blocks.pop(index)
                pending.extend((common, value // common, block // common))
                break
        else:
            blocks.append(value)
    assert all(gcd(block, earlier) == 1 for index, block in enumerate(blocks) for earlier in blocks[:index])
    return blocks


def support_bound(prefix, residual, factor):
    supplied = Counter({p: 1 for p in residual['BASES']})
    used = {}
    for w in prefix:
        [(base, exponent)] = factor(w).items()
        assert base not in used
        used[base] = exponent
        supplied.update({p: e for p, e in factor(w + 1).items() if p != 2})
    assert not residual['RESERVED'] & (used.keys() | supplied.keys())
    assert all(supplied[p] <= exponent for p, exponent in used.items())
    mandatory = supplied.keys() - used.keys()
    known = mandatory | used.keys()
    width = residual['COST'] - sum(residual['twos'](w + 1) for w in prefix)
    assert 0 < len(mandatory) <= width

    target = residual['TARGET'] / prod(Fraction(w + 1, w) for w in prefix)
    numerator, denominator = target.as_integer_ratio()
    assert numerator > denominator
    caps = [width * numerator // (numerator - denominator)]
    # The next least value with k atoms left and abundance R is at
    # most k*R/(R-1). The difference of the unreduced numerator and
    # denominator after earlier atoms is a positive integer.
    for count in range(width - 1, 0, -1):
        caps.append(count * numerator * prod(caps))

    modulus = prod(residual['RESERVED'])
    choices = []
    for p in sorted(mandatory):
        successors = []
        power = p
        while power <= caps[-1]:
            # If e has dyadic part 2^j, p^(2^j)+1 divides p^e+1.
            successor = (power + 1) >> residual['twos'](power + 1)
            if gcd(successor, modulus) == 1:
                for existing in known:
                    while successor % existing == 0:
                        successor //= existing
                successors.append(successor)
            power *= power
        assert successors
        choices.append(successors)

    blocks = coprime_blocks(value for successors in choices for value in successors)
    supports = [
        [frozenset(block for block in blocks if gcd(value, block) > 1) for value in successors]
        for successors in choices
    ]
    # Each touched block contains an outside recipient. Coprimality
    # gives different bases even when a block itself is composite.
    outside = min(len(frozenset().union(*combination)) for combination in product(*supports))
    return outside, width - len(mandatory), len(blocks), prod(map(len, supports))


def verify():
    if not __debug__:
        raise RuntimeError('Run the verifier without Python optimization.')
    directory = Path(__file__).parent
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    assert binary['binary_group'](18, residual['TRANSFER'], set()) == residual['RESERVED']
    for prefix in PREFIXES:
        needed, available, blocks, combinations = support_bound(prefix, residual, binary['factor_counts'])
        assert needed > available
        print(f'{prefix}: excluded, {needed} outside bases for {available} available slots '
              f'({combinations:,} phase tuples, {blocks} coprime blocks).')


if __name__ == '__main__':
    verify()
