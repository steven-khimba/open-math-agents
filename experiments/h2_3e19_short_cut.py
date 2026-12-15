"""Recheck the reserved endpoint bound at the lower cut, without supply tests."""
import argparse
from fractions import Fraction
from pathlib import Path
import subprocess
from h2_3e19_free_children import T, native_input, reverse_prefixes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory',type=Path)
    parser.add_argument('--minimum',type=int,choices=(1,3,5,7),default=5)
    args = parser.parse_args()
    directory = args.directory
    source = (directory / 'reserve.cpp').read_text()
    old = 'const Z cutoff=Z(1)<<272;'
    if source.count(old)!=1:
        raise ValueError('Run the standard reserve build first')
    path = directory / 'short.cpp'
    path.write_text(source.replace(old,'const Z cutoff=Z(1)<<170;'))
    exe = directory / f'short-{args.minimum}'
    flags = subprocess.check_output(['pkg-config','--cflags','--libs','gmpxx'],text=True).split()
    subprocess.run(['c++','-O3','-std=c++17','-Wno-deprecated-literal-operator',
                    '-DFULL_BINARY_FOREST',f'-DMINIMUM={args.minimum}',str(path),*flags,
                    '-o',str(exe)],check=True)
    H = 2**170
    lower = T/(1+Fraction(1,2**160))
    # At most 170 Mersenne leaves, 13 charged resources and one
    # reserved charge. The residual Mersenne-start loss is <= 4/H.
    if T*(1-Fraction(2*(170+13+1)+4,H))/(1+Fraction(1,2**257)) <= lower:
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
