"""Price only paths that leave enough negative endpoints unused below 2^272."""
from pathlib import Path
import argparse
import subprocess
from h2_3e19_free_children import T, LOW, LIMITS, native_input, reverse_prefixes
from h2_3e19_charge_replay import prefix_states

def build(directory):
    src=(directory/'deep.cpp').read_text()
    def change(old,new):
        nonlocal src
        if src.count(old)!=1:
            raise RuntimeError(old)
        src=src.replace(old,new)
    change('const std::vector<Z>& ep, unsigned c','const std::vector<Z>& all, unsigned c')
    change('        ++visits;', '''        ++visits;
        unsigned count=c;
        for(const auto& v:all) count+=(mpz_fdiv_ui(v.get_mpz_t(),3)==2);
        if(count<MINIMUM) return;
        std::vector<Z> active,held;
        if(count==MINIMUM) {
            for(const auto& v:all)
                (mpz_fdiv_ui(v.get_mpz_t(),3)==2 ? held : active).push_back(v);
        }
        const auto& ep=count==MINIMUM ? active : all;''')
    change('if (after>=stop) return;', '''const Z cutoff=Z(1)<<272;
        if(stop>cutoff) stop=cutoff;
        if (after>=stop) return;''')
    change('            next.push_back(p);','''            next.insert(next.end(),held.begin(),held.end());
            next.push_back(p);''')
    path=directory/'reserve.cpp'
    path.write_text(src)
    flags=subprocess.check_output(['pkg-config','--cflags','--libs','gmpxx'],text=True).split()
    for minimum in [7,5,3,1]:
        subprocess.run(['c++','-O3','-std=c++17','-Wno-deprecated-literal-operator',
                        '-DFULL_BINARY_FOREST',f'-DMINIMUM={minimum}',str(path),*flags,
                        '-o',str(directory/f'reserve-{minimum}')],check=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('directory',type=Path)
    parser.add_argument('--build',action='store_true')
    parser.add_argument('--counts',nargs='*',type=int,default=[7,5])
    parser.add_argument('--cross',action='store_true')
    parser.add_argument('--no-supply',action='store_true',
                        help='use the reverse enumeration and no earlier supply thresholds')
    args=parser.parse_args()
    if args.build:
        build(args.directory)
    states=(reverse_prefixes(13,LOW,T,True) if args.no_supply
            else list(prefix_states(4095,13,LOW,T)))
    if args.cross:
        reverse=(list(prefix_states(4095,13,LOW,T)) if args.no_supply
                 else reverse_prefixes(13,LOW,T,True))
        if not len(states)==len(reverse)==len(set(states))==82478 or set(states)!=set(reverse):
            raise ValueError('prefix mismatch')
        print('Matched all',len(states),'prefixes')
    for count in args.counts:
        keep=[s for s in states if sum(r%3==2 for r in s[0])+s[1]>=count]
        request=native_input(keep,2**72-1,2**170-1,LOW,0,False,13,[] if args.no_supply else LIMITS,T)
        p=subprocess.run([str(args.directory/f'reserve-{count}')],input=request,
                         text=True,capture_output=True,check=True)
        print('minimum',count,'prefixes',len(keep),'visits/open/refined',p.stdout.strip(),flush=True)
        visits,unresolved,refined=map(int,p.stdout.split())
        if visits<len(keep) or unresolved or refined:
            raise RuntimeError('unresolved')
if __name__=='__main__':
    main()
