"""Check the charge lanes at t=2 and build the prime-square packet prefix replays."""

from fractions import Fraction as F
from pathlib import Path
import re
import sys

from check_q3_early_terminal_reserve import demands, factors
from check_q3_two_packet_prefixes import CORES, eligible_prefixes, local_vertices, write_prefixes

GAIN_CAP = F(9034497,8388608)
SQUAREFREE_LOWER = 1 + F(1,16) - F(1,16)**3 / (1 - F(1,16))
PRIMES = (3,5,7,11,13,17,19,23,29,31)
START = 32768
LOWER_LANE = F(4131,4096)


def lanes(lower, upper):
    return [(v, k) for v in range(1, 13) for k in range(24)
            if lower <= F(3**v, 2**k) <= upper]


def run(work):
    assert GAIN_CAP == F(4782969,4194304)*F(17,18)
    assert lanes(F(16,17), GAIN_CAP/SQUAREFREE_LOWER) == [(5,8), (12,19)]
    assert lanes(F(1), GAIN_CAP*F(17,16)) == [(2,3), (7,11), (12,19)]
    assert lanes(F(4096,4097), GAIN_CAP) == [(7,11), (12,19)]
    neutral = (1+F(13,8*126))/(1-F(8,3*(8192-2)))
    two_charged = neutral*(1+F(3,2*(47-1)))*(1+F(3,2*(191-1)))
    one_charged = neutral*(1+F(3,2*(71-1)))
    assert max(one_charged, two_charged) < F(18,17)
    print("squarefree, even-support and higher prime-power lanes checked")

    work.mkdir(parents=True, exist_ok=True)
    vertices = local_vertices(CORES[19] | {17}, START)
    for ell in (0, *PRIMES):
        lane = LOWER_LANE if ell == 0 else LOWER_LANE / (1+F(1,16**ell))
        eligible = eligible_prefixes(vertices, START, lane, 5)
        write_prefixes(vertices, sorted(eligible), 5, work / f"{ell}.prefixes")
        (work / f"{ell}.lane").write_text(f"{lane}\n")
        print("large prime" if ell == 0 else ell, "prefixes", len(eligible), flush=True)


def verify(work):
    eliminating_roots = {3: 241, 7: 7057}
    for ell in (0, *PRIMES):
        output = (work / f"{ell}.continuation").read_text()
        summary = re.search(r"^Range 0 (\d+) visited (\d+) kept (\d+) capped (\d+)$",
                            output, re.MULTILINE)
        assert summary is not None
        stop, nodes, kept, capped = map(int, summary.groups())
        assert stop == len((work / f"{ell}.prefixes").read_text().splitlines())
        assert capped == 0
        if ell in eliminating_roots:
            p = eliminating_roots[ell]
            assert factors(p) == {p: 1}
            assert pow(2, 4*ell**2, p) == p-1
            tally, seen = demands({p: 1})
            assert seen & CORES[19] or any(tally[q] > 1 for q in seen)
        else:
            assert kept == 0
        print("large prime" if ell == 0 else ell, "states", nodes,
              "endpoints", kept, "closed")


if __name__ == "__main__":
    if len(sys.argv)>2:
        assert sys.argv[2] == "verify"
        verify(Path(sys.argv[1]))
    else:
        run(Path(sys.argv[1]))
