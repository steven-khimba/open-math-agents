"""Independent exact path-cap proof for a ≡ 10 mod 20 and repeated prime 5."""

from fractions import Fraction
from math import prod

from check_complete_isolated_three_cut import eligible_subtrees
from check_q257_two_packet_cut import omitted_leaf_tail
from check_q5_odd import refined_chain_bound


if __name__ == '__main__':
    bits = 20
    assert 2**10+1 == 5**2*41 and 41+1 == 2*3*7
    _, leaves = eligible_subtrees(5, 2**bits)
    ordinary = [p for p in leaves if p != 7]
    tail = omitted_leaf_tail(bits, True, 5)
    cap = prod(refined_chain_bound(p, 3) for p in ordinary)/(1-tail)
    total = Fraction(64, 41)*Fraction(26, 25)*Fraction(1025, 1024)*cap
    assert total < 2
    print('Residual leaves', len(ordinary), '; complete abundance cap', float(total), '< 2')
