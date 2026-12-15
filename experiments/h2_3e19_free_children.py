"""Upper bounds for unclaimed negative children of large odd seed roots."""
import argparse
from collections import Counter
from fractions import Fraction
from math import prod
from pathlib import Path
import subprocess
from h2_3e19_phase2_reverse_prefix import reverse_prefixes
from h2_3e19_charge_replay import native_input

T = Fraction(3**14,2**22)
LOW = T / (1 + Fraction(1,2**257))
BITS = [38]*8 + [50,64,96,128,170]
LIMITS = [(2**b,i+1) for i,b in enumerate(BITS) if i>=7]

def build(directory):
    src = (directory/'deep.cpp').read_text()
    tag = '        ++visits;'
    assert src.count(tag)==1
    src = src.replace(tag,tag+'''
        unsigned count=c;
        for(const auto& v:ep)
            if(mpz_fdiv_ui(v.get_mpz_t(),3)==2) ++count;
        if(count<MINIMUM) return;
        // last stays below every seed root throughout this recursion.
        if(last>=(Z(1)<<170)) { ++open; return; }
''')
    tag = '        if (after>=stop) return;'
    assert src.count(tag)==1
    src = src.replace(tag,tag+'''
        // A possible least row beyond the physical cutoff counts as open.
        if(stop>(Z(1)<<170)) { ++open; return; }
''')
    path = directory/'free.cpp'
    path.write_text(src)
    flags = subprocess.check_output(['pkg-config','--cflags','--libs','gmpxx'],text=True).split()
    for minimum in [9,7,5,3,1]:
        subprocess.run(['c++','-O3','-std=c++17','-Wno-deprecated-literal-operator',
                        '-DFULL_BINARY_FOREST',f'-DMINIMUM={minimum}',str(path),*flags,
                        '-o',str(directory/f'free-{minimum}')],check=True)

def stats(state):
    ep,c,_=state
    negative=[r for r in ep if r%3==2]
    return len(negative)+c,prod(negative)<<sum(BITS[13-c:])

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory',type=Path)
    parser.add_argument('--build',action='store_true')
    parser.add_argument('--counts',nargs='*',type=int,default=[9,7])
    args=parser.parse_args()
    if args.build:
        build(args.directory)
    states=reverse_prefixes(13,LOW,T,True)
    data=list(map(stats,states))
    print('prefixes by available count',sorted(Counter(x for x,_ in data).items()))
    print('product bit bound',max(y for _,y in data).bit_length(),flush=True)
    for count in args.counts:
        keep=[s for s,(n,_) in zip(states,data) if n>=count]
        request=native_input(keep,2**72-1,2**170-1,LOW,0,False,13,LIMITS,T)
        p=subprocess.run([str(args.directory/f'free-{count}')],input=request,
                         text=True,capture_output=True,check=True)
        print('minimum',count,'prefixes',len(keep),'visits/open/refined',p.stdout.strip(),flush=True)
        if int(p.stdout.split()[1]):
            raise RuntimeError('unresolved')

if __name__=='__main__':
    main()
