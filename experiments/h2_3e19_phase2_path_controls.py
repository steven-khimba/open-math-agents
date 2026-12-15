"""Undo the largest rows of loss-58 records and require the solver to recover hits."""
import argparse
from fractions import Fraction
from math import prod
from pathlib import Path
from sympy import factorint, isprime

from subprocess import run

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('native', type=Path)
    parser.add_argument('records', type=Path)
    parser.add_argument('--depth', type=int, default=3)
    args = parser.parse_args()
    states = []
    upper = Fraction(9034497,8388608)
    for line in args.records.read_text().splitlines():
        _, _, _, stop, c, num, den, count, *ep = map(int,line.split())
        target = Fraction(num,den)
        assert stop and target < upper and len(ep)==count and prod(ep)==den
        a = target
        for depth in range(1,args.depth+1):
            p = max(ep)
            assert p > 4095 and isprime(p)
            ep.remove(p)
            factors = factorint(p+1)
            assert factors.pop(2)>0
            c += factors.pop(3,0)
            assert all(e==1 and q not in ep and q<p for q,e in factors.items())
            ep.extend(factors)
            a *= Fraction(p,p+1)
            assert a.denominator == prod(ep) and a < target and c <= 12
            header=[2**72-1,2**170-1,target.numerator,target.denominator,
                    upper.numerator,upper.denominator,1,12,0,0,1]
            row=[c,a.numerator,a.denominator,len(ep),*sorted(ep)]
            request=''.join(' '.join(map(str,x))+'\n' for x in (header,row))
            result=run([str(args.native.resolve())],input=request,text=True,capture_output=True,check=True)
            visits,hits,_=map(int,result.stdout.split())
            assert hits>0 and visits>depth, (p,depth,visits,hits)
            states.append(visits)
    assert len(states)==46*args.depth
    print(len(states),'positive controls recovered in',sum(states),'visits')

if __name__ == '__main__':
    main()
