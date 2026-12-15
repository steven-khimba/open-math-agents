"""Count possible residue-3 roots already seen, leaving all endpoints available."""
import argparse
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import subprocess

from h2_3e19_free_children import T, native_input, reverse_prefixes


def build(directory):
    src = (directory / 'reserve.cpp').read_text()
    if sha256(src.encode()).hexdigest() != '6bf23513e6f27f8bd0f694786698d0f8a377da87e28108847963c24812599375':
        raise ValueError('Unexpected version of the reserve solver')

    def change(old, new):
        nonlocal src
        if src.count(old) != 1:
            raise ValueError(old)
        src = src.replace(old, new)

    change('const Z& last) {', 'const Z& last, unsigned done=0) {')
    change('unsigned count=c;', 'unsigned count=c+done;')
    # A future marked root may use a negative child even at equality.
    start = src.index('        std::vector<Z> active,held;')
    end = src.index('        const Z right=', start)
    change(src[start:end], '        const auto& ep=all;\n')
    change('            next.insert(next.end(),held.begin(),held.end());', '')
    change('const Z cutoff=Z(1)<<272;', 'const Z cutoff=Z(1)<<170;')
    change('extend(next,c-row.charge,a*exact(p+1,d),exact(b,d)*p,p);','''unsigned mark=0;
            if (mpz_fdiv_ui(p.get_mpz_t(),8)==3) {
                for (unsigned A : {1433,1697,1777,1913,1993}) {
                    if(mpz_fdiv_ui(p.get_mpz_t(),2*A)!=1) continue;
                    Z t=2;
                    mpz_powm_ui(t.get_mpz_t(),t.get_mpz_t(),A,p.get_mpz_t());
                    if(t==p-1) {mark=1;break;}
                }
            }
            extend(next,c-row.charge,a*exact(p+1,d),exact(b,d)*p,p,done+mark);''')
    path = directory / 'marked.cpp'
    path.write_text(src)
    flags = subprocess.check_output(['pkg-config','--cflags','--libs','gmpxx'],text=True).split()
    exe = directory / 'marked'
    subprocess.run(['c++','-O3','-std=c++17','-Wno-deprecated-literal-operator',
                    '-DFULL_BINARY_FOREST','-DMINIMUM=7',str(path),*flags,'-o',str(exe)],check=True)
    return exe.resolve()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory',type=Path)
    exe = build(parser.parse_args().directory)
    low = T / (1 + Fraction(1,2**160))
    states = reverse_prefixes(13,low,T,True)
    # No eligible root through 4095. The smallest possible 3 mod 8
    # candidate for each A is checked here without using the large sieve.
    for a in (1433,1697,1777,1913,1993):
        for p in range(2*a+1,4096,2*a):
            if pow(2,a,p)==p-1:
                raise RuntimeError('unexpected root in the prefix')
    keep = [s for s in states if s[1]+sum(p%3==2 for p in s[0])>=7]
    request = native_input(keep,2**72-1,2**170-1,low,0,False,13,[],T)
    result = subprocess.run([str(exe)],input=request,text=True,capture_output=True,check=True)
    counts = tuple(map(int,result.stdout.split()))
    print('retained',len(keep),'visits/open/refined',counts)
    if (len(states),len(keep),counts) != (82478,4635,(707041,0,0)):
        raise RuntimeError('unexpected replay counts')


if __name__ == '__main__':
    main()
