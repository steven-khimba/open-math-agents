"""Replay the lower binary cuts without supply inputs. Based on h2_3e19_short_cut.py."""
from hashlib import sha256
import argparse
from fractions import Fraction
from pathlib import Path
import subprocess
from h2_3e19_free_children import T, native_input, reverse_prefixes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory',type=Path)
    parser.add_argument('--minimum',type=int,choices=(5,7,9,11,13),default=5)
    parser.add_argument('--bits',type=int,required=True,choices=(40,48,52,56,60,64,96,128))
    args = parser.parse_args()
    k = args.bits
    slack = 7 if k == 40 else (8 if k < 64 else 9)
    directory = args.directory
    source = (directory / 'reserve.cpp').read_text()
    if sha256(source.encode()).hexdigest() != '6bf23513e6f27f8bd0f694786698d0f8a377da87e28108847963c24812599375':
        raise ValueError('Unexpected version of the reserve solver')
    old = 'const Z cutoff=Z(1)<<272;'
    if source.count(old)!=1:
        raise ValueError('Run the standard reserve build first')
    path = directory / f'cut-{k}-{args.minimum}.cpp'
    path.write_text(source.replace(old,f'const Z cutoff=Z(1)<<{k};'))
    exe = directory / f'cut-{k}-{args.minimum}'
    flags = subprocess.check_output(['pkg-config','--cflags','--libs','gmpxx'],text=True).split()
    subprocess.run(['c++','-O3','-std=c++17','-Wno-deprecated-literal-operator',
                    '-DFULL_BINARY_FOREST',f'-DMINIMUM={args.minimum}',str(path),*flags,
                    '-o',str(exe)],check=True)
    H = 2**k
    lower = T/(1+Fraction(1,2**(k-slack)))
    # At most k Mersenne leaves, 13 charged resources and one
    # reserved charge. The residual Mersenne-start loss is <= 4/H.
    if T*(1-Fraction(2*(k+13+1)+4,H))/(1+Fraction(1,2**257)) <= lower:
        raise ArithmeticError('truncated abundance lower bound')
    states = reverse_prefixes(13,lower,T,True)
    keep = [s for s in states if s[1]+sum(p%3==2 for p in s[0])>=args.minimum]
    print('retained',len(keep),flush=True)
    request = native_input(keep,2**72-1,H-1,lower,0,False,13,[],T)
    result = subprocess.run([str(exe.resolve())],input=request,text=True,capture_output=True,check=True)
    visits,hits,refined = map(int,result.stdout.split())
    print('visits, open, refined',visits,hits,refined,flush=True)
    if visits<len(keep) or hits or refined:
        raise RuntimeError('unresolved')


if __name__=='__main__':
    main()
