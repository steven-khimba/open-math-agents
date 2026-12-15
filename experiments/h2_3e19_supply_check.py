"""Regenerate full binary forest supply checks independently of earlier cutoffs."""
from argparse import ArgumentParser
from fractions import Fraction
from pathlib import Path
from subprocess import run
from h2_3e19_phase2_reverse_prefix import reverse_prefixes

def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('native',type=Path)
    parser.add_argument('--caps',nargs='+',type=int,choices=[7,8,9,10,11,12,13],default=[7,8,9,10])
    args=parser.parse_args()
    upper=Fraction(3**14,2**22)
    for cap in args.caps:
        t={7:38,8:50,9:64,10:96,11:128,12:170,13:224}[cap]
        lower=upper/(1+Fraction(1,2**257))/(1+Fraction(2,2**t))**(14-cap)
        states=reverse_prefixes(cap,lower,upper,True)
        if not states or len(states)!=len(set(states)):
            raise ValueError('empty or repeated states')
        head=[2**72-1,2**170-1,lower.numerator,lower.denominator,
              upper.numerator,upper.denominator,1,cap,0,0,len(states)]
        rows=[[c,a.numerator,a.denominator,len(ep),*sorted(ep)] for ep,c,a in states]
        request=''.join(' '.join(map(str,row))+'\n' for row in [head,*rows])
        result=run([str(args.native.resolve())],input=request,text=True,capture_output=True,check=True)
        visits,unresolved,refined=map(int,result.stdout.split())
        if visits<len(states) or unresolved or refined:
            raise RuntimeError(f'cap {cap} unverified: {result.stdout}')
        print(f'At least {cap+1} copies through 2^{t}, {visits} visits, zero unresolved.')

if __name__=='__main__':
    main()
