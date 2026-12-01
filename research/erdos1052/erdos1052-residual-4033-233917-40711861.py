"""Exclude the residual prefix (73, 757, 1753, 233917, 40711861)."""
from collections import Counter
from math import prod
from pathlib import Path
from runpy import run_path

PREFIX = (73, 757, 1753, 233917, 40711861)


def verify():
    if not __debug__:
        raise RuntimeError('Run without Python -O so the certificate assertions are checked.')
    directory = Path(__file__).resolve().parent
    residual = run_path(str(directory / 'erdos1052-residual-4033.py'))
    binary = run_path(str(directory / 'erdos1052-small-binary-transfer.py'))
    shared = run_path(str(directory / 'erdos1052-residual-4033-757-prefixes.py'))
    factor_counts = binary['factor_counts']
    abundance = shared['abundance']
    least_power, valuation = shared['least_power'], shared['valuation']
    known = set(PREFIX)
    incoming = Counter({37: 1, 109: 1})
    for p in PREFIX:
        assert factor_counts(p) == {p: 1}
        outgoing = factor_counts(p + 1).copy()
        assert outgoing.pop(2) == 1
        incoming.update(outgoing)
    assert incoming == {37: 2, 109: 1, 379: 1, 877: 1, 116959: 1, 20355931: 1}
    assert max(incoming) < PREFIX[-1] and known.isdisjoint(incoming)
    known.update(incoming)
    assert residual['COST'] == 12
    assert binary['binary_group'](18, residual['TRANSFER'], set()) == residual['RESERVED']
    target = residual['TARGET'] / prod(map(abundance, PREFIX))
    assert target.numerator % 3 == (-target.denominator) % 3 != 0
    low = (1 / (target - 1)).__ceil__()
    assert low == 39_875_333_142_015
    # Six mandatory repeats and parity give seven remaining unit-cost
    # components. At most one destination is outside this fixed support.
    floors = {37: 3, 109: 4, 379: 2, 877: 2, 116959: 2, 20355931: 2}
    for base in (37, 877, 20355931):
        power = least_power(base, floors[base], low)
        outside = factor_counts(power + 1).keys() - known - {2}
        assert len(outside) > 1
        floors[base] = valuation(power, base) + 1
    assert floors == {37: 10, 109: 4, 379: 2, 877: 6, 116959: 2, 20355931: 3}
    residual['verify_mandatory_exponents']()
    residual['verify_extra_successors'](factor_counts)
    # The forbidden two-adic phases at each fixed repeat either contain
    # a reserved prime or require two new distinct repeated bases.
    forced = {
        (109, 2): (41, 1721441),
        (109, 3): (17, 97),
        (37, 2): (89, 10529),
        (37, 3): (17, 103308219233),
        (877, 2): (7057, 41912953),
    }
    for (base, phase), extra in forced.items():
        assert len(set(extra)) == 2
        for q in extra:
            assert q < low and q not in known and factor_counts(q) == {q: 1}
            assert pow(base, 1 << phase, q) == q - 1
    floors[109] = 16
    def fixed_cap():
        return prod(abundance(least_power(p, e, low)) for p, e in floors.items())
    # If e37 or e877 is odd, the sole extra base is 19 or 439.
    assert factor_counts(38) == {2: 1, 19: 1} and factor_counts(878) == {2: 1, 439: 1}
    assert (877**2 + 1) % 5 == 0
    cap = fixed_cap()
    assert target > cap
    high = (1 / (target / cap - 1)).__floor__()
    for p in (19, 439):
        assert p not in known and p < low and least_power(p, 2, low) > high
    floors[37] = 16
    floors[877] = 8
    cap = fixed_cap()
    assert target > cap
    high = (1 / (target / cap - 1)).__floor__()
    assert high == 39_875_345_378_893
    # The remaining component can send only to one of the known bases.
    # Enumerate its exact unit-cost successors without factoring outside
    # the fixed powers or using a numerical search cap.
    candidates = tuple(shared['smooth_successors'](residual['smooth_parts'], low, high, known))
    assert not candidates
    print(f'{PREFIX}: excluded, no smooth optional successor in [{low}, {high}].', flush=True)


if __name__ == '__main__':
    verify()
