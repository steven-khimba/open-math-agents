"""Recover known one-step extensions while holding negative endpoints."""
from fractions import Fraction
from pathlib import Path
from sys import argv
from sympy import isprime
from h2_3e19_charge_replay import next_rows, native_input, run_native_input
from h2_3e19_free_children import T, LOW, reverse_prefixes, stats

def main(directory):
    states = reverse_prefixes(13, LOW, T, True)
    for count in [7,5,3,1]:
        groups = [0,0,0]
        exe = directory / f'reserve-{count}'
        for state in states:
            ep,c,a = state
            available = stats(state)[0]
            if available not in (count,count+1):
                continue
            for p,kids,j,_ in next_rows(ep,c,4095,100000):
                if not isprime(p):
                    continue
                target=a*Fraction(p+1,p)
                nxt=((ep-kids)|{p},c-j,target)
                if target>=T or stats(nxt)[0]<count:
                    continue
                if available==count+1:
                    if not any(r%3==2 for r in kids):
                        continue
                    group=2
                else:
                    group=int(j>0)
                if groups[group]>=10:
                    continue
                request=native_input([state],2**72-1,2**170-1,target,0,False,13,[],T)
                visits,hits,_=run_native_input(exe,request)
                if hits<1 or visits<2:
                    raise RuntimeError((count,state,nxt,visits,hits))
                groups[group]+=1
                break
            if min(groups)==10:
                break
        if min(groups)<1:
            raise RuntimeError((count,groups))
        print(count,'retained, new negative, consumed spare:',groups,flush=True)
if __name__=='__main__':
    main(Path(argv[1]))
