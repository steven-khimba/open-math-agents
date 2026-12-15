"""Standalone verification for A = 4 mod 8, sole repeated odd component 3^19.

Requires Python, PARI/GP and the compiled path-cover executable. No saved
checkpoint, supply bound or primality assumption on the odd index is used.
"""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from itertools import chain
import json
from hashlib import sha256
import gzip
from math import isqrt, prod
from pathlib import Path
import subprocess

from h2_3e19_phase2_reverse_prefix import OMIT, T, W, reverse_prefixes


def check_small():
    data=json.loads((Path(__file__).parent/'reports/h2_3e19_4mod8_small.json').read_text())
    indices=[d for d in range(3,353,2) if all(d%i for i in range(2,isqrt(d)+1))]
    assert set(map(str,indices))==set(data)
    # Verify the fixed simple primes independently of the ledger.
    fixed=OMIT-{17}
    assert 3**19+1==4*2851*101917
    assert prod(p+1 for p in fixed)*4*2851*101917==2**23*3**5*prod(fixed)
    reached={2851,101917}
    for _ in range(len(fixed)):
        reached|={q for q in fixed if any((p+1)%q==0 for p in reached)}
    assert reached==fixed and 17+1==2*3**2
    primes=set(OMIT)
    for d in indices:
        seeds,edges,collision=data[str(d)]
        assert len(set(seeds))==len(seeds)>0
        assert all(p>3 and pow(16,d,p)==p-1 for p in seeds)
        primes.update(seeds)
        demand=Counter(seeds)
        used=set()
        for p,q,w in edges:
            assert p==3 or demand[p]>0
            assert q>=3 and w>0 and (p,q) not in used
            assert ((3**19 if p==3 else p)+1)%q**w==0
            primes.add(q)
            used.add((p,q))
            demand[q]+=w
        assert demand[collision]>(19 if collision==3 else 1)
    # Check every individual output, including any interrupted or failed test.
    script=''.join(f'print(isprime({p}))\n' for p in sorted(primes))+'quit\n'
    result=subprocess.run(['gp','-q','-s','128M'],text=True,input=script,
                          capture_output=True,check=True)
    if result.stdout.split()!=['1']*len(primes):
        raise RuntimeError('Uncertified prime in collision ledger: '+result.stderr[:300])
    print(f'Fixed closure and {len(indices)} small-index collisions verified with {len(primes)} certified primes.')


def request(states,with_supply=False):
    assert W.numerator==9034497 and W.denominator==8388608
    bounds=[(1<<38,6),(1<<50,7),(1<<64,8),(1<<96,9)] if with_supply else []
    head=[2**72-1,2**170-1,T.numerator,T.denominator,W.numerator,W.denominator,1,12,len(bounds),0,len(states)]
    rows=([c,a.numerator,a.denominator,len(ep),*sorted(ep)] for ep,c,a in states)
    return ''.join(' '.join(map(str,row))+'\n' for row in chain([head],bounds,rows))


def audit_manifest(raw):
    path=Path(__file__).parent/'reports/h2_3e19_4mod8_manifest.json.gz'
    with gzip.open(path,'rt') as f:
        manifest=json.load(f)
    digest=bytes.fromhex(manifest['binary_sha256'])
    rows=manifest['results']
    assert len(rows)==len(raw)==manifest['covered']==manifest['prefixes']==11632
    assert len({r['digest'] for r in rows})==len(rows)
    for state,row in zip(raw,rows,strict=True):
        assert type(row['supply']) is bool
        assert type(row['visits']) is int and row['visits']>0
        data=request([state],row['supply']).encode()
        assert sha256(digest+data).hexdigest()==row['digest']
    assert sum(r['visits'] for r in rows)==manifest['visits']==153221924
    assert sum(r['supply'] for r in rows)==1721
    print('All 11,632 recorded inputs matched. This checks provenance only.')


def main():
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--native',type=Path,help='compiled h2_3e19_phase2_path_cover.cpp')
    parser.add_argument('--jobs',type=int,default=1)
    parser.add_argument('--small-only',action='store_true')
    parser.add_argument('--audit-inputs',action='store_true',help='verify input digests only, without replaying the large-case searches')
    args=parser.parse_args()
    check_small()
    if args.small_only:
        print('Only the small-index part was requested.')
        return
    if args.audit_inputs:
        audit_manifest(reverse_prefixes())
        return
    if not args.native or args.jobs<1:
        parser.error('specify --native and a positive job count')
    raw=reverse_prefixes()
    assert len(set(raw))==len(raw)==11632
    def verify(block):
        run=subprocess.run([str(args.native.resolve())],input=request(block),text=True,
                           capture_output=True,check=True)
        visits,unresolved,refined=map(int,run.stdout.split())
        if visits<len(block) or unresolved or refined:
            raise RuntimeError('Unverified block: '+run.stdout)
        return visits
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        total=sum(pool.map(verify,(raw[i:i+32] for i in range(0,len(raw),32))))
    print(f'All {len(raw)} prefixes exhausted in {total} visits, zero unresolved.')


if __name__=='__main__':
    main()
