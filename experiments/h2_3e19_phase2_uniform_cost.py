"""Dyadic recurrence constants after the two through-64 replays."""
from fractions import Fraction as F

# start, initial cost, initial scale, resource allowance, fixed cost,
# roots already paid. In the second case the first 12 rows are retained
# by cost, not by tree position, and each may support a nontrivial root.
cases = [(11,309,17*3**12,13,23,2),
         (12,586,151168291785698650676417*3**12,22,77,0)]


def increment(case,i,cap=None):
    k,_,scale,resources,_,paid_roots = case
    roots = resources+i
    if cap is not None:
        roots = min(roots,cap-paid_roots)
    return (scale * 3**i * 15**roots // 7**roots).bit_length() - i - (12 if k==12 else 0)


def ceiling(case,n):
    k,total,_,_,fixed,r = case
    for i in range(n-k):
        total = 2*total+increment(case,i,n)
    return (total+fixed+n-r)//4


def main():
    assert 45**10 < 14**10 * 2**17
    for case in cases:
        k,total,_,_,fixed,r = case
        terms = [increment(case,i) for i in range(10)]
        allowance = (sum(F(x,2**(i+1)) for i,x in enumerate(terms))+F(17,1024))*F(1024,1023)
        # Discarded terms supply at least fixed+n-r after rescaling.
        assert all(x >= fixed+k-r+i for i,x in enumerate(terms))
        constant = (total+allowance)*2**(12-k)
        assert constant < 698
        print(k,terms,constant)
    for n in (14,15,16,20,60,61):
        print(n,*(ceiling(case,n) for case in cases))
    assert 698 * 2**46 < 49152329973540045


if __name__ == '__main__':
    main()
