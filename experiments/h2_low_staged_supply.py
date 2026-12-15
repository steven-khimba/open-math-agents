"""Successive necessary charge bounds for one exact low prefix."""
from pathlib import Path
import subprocess
from h2_low_forest import setup, prefixes, Q
from h2_3e19_charge_replay import native_input


def staged(e, index):
    fixed, b, u = setup(e, None)
    cap = b - 1
    binary = Path('.cache_hargrave') / f'low-{e}-None-{cap}-200' / 'cover'
    ep, remaining, value = prefixes(fixed, cap, u)[index]
    consumed = cap - remaining
    bounds = []
    for k in range(consumed, cap + 1):
        for power in (16, 24, 32, 48, 64, 96, 128, 160, 200):
            if bounds and power < bounds[-1][0].bit_length() - 1:
                continue
            # At most b-k paths must be removed: each removed path
            # reduces the charge by at least one, possibly more.
            lower = u / (1 + Q(1, 2**257)) / (1 + Q(2, 2**power)) ** (b-k)
            # The executable subtracts remaining charge from cap.
            # Translate the previously proved thresholds accordingly.
            shifted = [(limit, required + cap-k) for limit, required in bounds]
            request = native_input([(ep,k-consumed,value)], 2**72-1,2**170-1,
                                   lower,0,True,cap,shifted,u)
            print(e,index,k,power,flush=True)
            out = subprocess.check_output([binary],input=request,text=True)
            visits,unresolved,extra = map(int,out.split())
            print(visits,unresolved,extra,flush=True)
            if visits < 1 or extra:
                raise ValueError(out)
            if not unresolved:
                bounds.append((2**power,k+1))
                break
        else:
            raise RuntimeError('unresolved')
    return bounds


if __name__ == '__main__':
    import sys
    print(staged(*map(int,sys.argv[1:])))
