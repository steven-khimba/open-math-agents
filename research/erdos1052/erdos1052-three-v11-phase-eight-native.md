# Excluding sole repeated $3^{11}$ at $a=8\ell$

No unitary perfect number whose sole repeated odd component is $3^{11}$ has $a=v_2(n)=8\ell$ with $\ell$ odd. The [forced small forest](erdos1052-three-v11-forced-small-forests.md) starts with $5,19$. If its least further prime is $31$, there are three possible residual prefixes. If the least further prime is $23$, its initial segment is $23,31$. The exact continuation search below excludes all four prefixes. No bound on the number of further rows is assumed.

## The exact state

An increasing physical row prefix leaves a list $R$ of presently unsupplied simple roots, all eligible as children of later rows, and remaining transfer $B$ of the form $3^j$. Use $P=257B\prod_{r\in R}r$ and dyadic exponent coordinate $c$. Immediately after $5,19$, the state is $(P,c,B,R)=(1186569,20,243,\{19\})$. If the next row is $p=2^h u-1$, with $u$ the product of its chosen child roots and its transfer, the exact update is $P\mapsto 2^hP-P/u$ and $c\mapsto c+h$. This gives the following initial states.

| Residual prefix after $5,19$ | $P$ | $c$ | $B$ | $R$ | States with the sharper tail |
|---|---:|---:|---:|---|---:|
| $23,31$ | 282007899 | 28 | 81 | $19,23,31$ | 29,137,999 |
| $31,37,47,61,71$ | 17420611617 | 34 | 9 | $37,47,61,71$ | 490,897 |
| $31,37,47,61,73$ | 4356810747 | 32 | 81 | $47,61,73$ | 4,816,168 |
| $31,37,47,71,73,127$ | 2218299157881 | 41 | 9 | $31,47,71,73,127$ | 531,321 |

In a completed state, $c=a\ge1928$, $a\equiv8\bmod16$, $B=1$ and $P=2^a+1$. The last identity follows because the remaining root product is $(2^a+1)/257$. Its roots must all exceed $10^9$ by the [small seed exclusion](erdos1052-terminal-prime-bounds.md#all-additional-seed-primes-exceed-109), and they are all $1\bmod32$ by quadratic reciprocity for the base $2$. The full normalised abundance is $2^a/(2^a+1)$.

At a prefix with positive gap $\Delta=P-2^c$, a completion with exponent at least $c+d$ needs relative abundance gain at least $(\Delta-2^{-d})/P$. The existing native verifier uses this exact bound and excludes branches whose path-tail gain cannot attain it. Its dyadic distance is rounded down to at most $32$, which only weakens the bound. The horizon limits a single next row after applying a tail bound to every prospective continuation. A reported `GAP` requires exhaustion; reaching a state or horizon limit instead reports `LIMIT`.

## The sharper tail

Suppose all unseen rows exceed a cutoff $H$. Select one smaller unseen simple child when a row has such a child. Unique supply to each simple row makes the selected edges disjoint paths. A bottom row $p$ has no unseen simple child; its odd successor factors are visible roots and copies of $3$. If it consumes none, it is a pure Mersenne terminal and is covered by the ordinary dyadic terminal bound. Otherwise price its path against the number of visible roots and copies of $3$ the bottom consumes. These units are disjoint across paths.

The relative abundance deficit of a path from $p$ is at most $2/(p+1)$ by telescoping the growth $x\mapsto2x-1$. If $2p-1$ is forbidden or proved composite, the next ancestor, when present, is at least $4p-1$. The deficit is then at most $1/(p+1)+2p/((p+1)4p)=3/(2(p+1))$. For $p>4H$ the bound $2/(4H+1)$ is sufficient, charged to one unit. For $H<p\le4H$ enumerate every eligible bottom and divide its bound by its number of units. At each visible root take the maximum price among the eligible paths that use it, and do the same for one common price per remaining copy of $3$. Adding these prices bounds the total deficit because the deficit of a product is at most the sum of its factors' deficits. The code rounds prices upwards to fixed-point integers and uses the existing pure terminal bound on a possibly larger dyadic interval. Both roundings increase the upper bound.

In addition to pruning at the current cutoff, this bound can lower the next-row horizon: if the same deficit cannot be reached with all unseen rows above a smaller trial horizon, the next row is at most that trial horizon. The replay uses two such trials per state.

## Independent checks with the ordinary tail

The three minimum-$31$ prefixes also close in the ordinary native verifier, using $1{,}585{,}663$, $15{,}619{,}204$, and $1{,}720{,}117$ states in the displayed order.

The forced $23,31$ prefix has $(P,c,B,R)=(282007899,28,81,\{19,23,31\})$. Set $H=458$. A continuation beginning above $H$ has relative gain at most $(2|R|+2v_3(B)+8)/H=22/458$. Indeed each path beginning above $H$ either starts by consuming a visible root or a copy of $3$, or starts at a pure Mersenne terminal. There are at most $|R|+v_3(B)$ paths of the first kind, each with relative gain at most $2/H$. The sum of the terminal path bounds over all eligible powers of two is at most $8/H$. But $22/458<(P-2^{28}-2^{-32})/P$, so the next row is at most $458$.

The exact successor rule gives $37,47,53,61,71,107,113,127,137,151,191,227,367,383,431$ as the only possible next primes up to that horizon. The ordinary tail independently excludes all fifteen choices. In increasing order, the checked state counts are $14{,}600{,}131$, $74{,}794{,}338$, $441{,}390$, $5{,}593{,}506$, $891$, $41$, $39$, $70$, $11$, $10$, $5$, $1$, $1$, $1$, $1$. Thus every branch gives `GAP` with both tail bounds.

## Replay

Run from the research directory with a C++20 compiler and GMP. The replay seeds the existing native verifier with the displayed root lists and checks necessary root conditions at a proposed completion. It uses the sharper tail by default. Set `ORDINARY_TAIL=1` to rerun the independent checks. No probabilistic primality assumption is needed, since the prime filter only rejects proved composites.

~~~sh
python3 - <<'PY'
from fractions import Fraction
from pathlib import Path
import os
from runpy import run_path
import shlex
import subprocess
from tempfile import TemporaryDirectory

source = Path('erdos1052-low-transfer-native.cpp').read_text()

def change(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)

change('constexpr int horizon_bits = 80;', 'constexpr int horizon_bits = 86;')
change('std::unordered_set<Wide, WideHash> excluded, std::uint64_t state_limit)',
       'std::unordered_set<Wide, WideHash> excluded, std::uint64_t state_limit, '
       'std::vector<Wide> start_roots)')
change('excluded_(std::move(excluded)), state_limit_(state_limit) {}',
       'excluded_(std::move(excluded)), start_roots_(std::move(start_roots)), '
       'state_limit_(state_limit) {}')
change('initial_budget_, {}}', 'initial_budget_, start_roots_}')
change('    std::vector<State> stack_;',
       '    std::vector<Wide> start_roots_;\n    std::vector<State> stack_;')
change('if (gap == 1 && state.exponent == phase_exponent(std::max(least_, state.exponent))) {',
       '''if (gap == 1 && state.budget == 1
                && state.exponent == phase_exponent(std::max(least_, state.exponent))
                && std::all_of(state.roots.begin(), state.roots.end(),
                               [](Wide root) { return root > 1000000000 && root % 32 == 1; })) {''')
change('''            Search search(Integer(product_text), exponent, budget, phase, least, std::move(excluded),
                          state_limit);''',
       '''            std::uint64_t start_count;
            if (!(std::cin >> start_count)) throw std::runtime_error("missing start count");
            std::vector<Wide> starts;
            for (std::uint64_t i=0; i<start_count; ++i) {
                std::string value;
                if (!(std::cin >> value)) throw std::runtime_error("missing start prime");
                starts.push_back(parse_wide(value));
            }
            Search search(Integer(product_text), exponent, budget, phase, least, std::move(excluded),
                          state_limit, std::move(starts));''')

ordinary = os.environ.get('ORDINARY_TAIL') == '1'
if not ordinary:
    change('            while (!tail_below_required(state, cutoff, power, required_num, required_den, false)) {',
           '''            if (smart_below_required(state, cutoff, required_num, required_den)) continue;
            while (!tail_below_required(state, cutoff, power, required_num, required_den, false)) {''')
    change('            const Wide horizon = (Wide(1) << power) - 2;',
           '''            Wide horizon = (Wide(1) << power) - 2;
            if (horizon > cutoff + 16) {
                Wide lo=cutoff;
                for (int i=0;i<2;++i) {
                    Wide mid=(lo+horizon)/2;
                    if (smart_below_required(state,mid,required_num,required_den)) horizon=mid;
                    else lo=mid;
                }
            }''')
    marker = '    void visit_children(const State& state, const Integer& gap, Wide cutoff, Wide horizon,'
    change(marker, r'''    bool smart_below_required(const State& state, Wide cutoff,
                             const Integer& required_num, const Integer& required_den) {
        const int power=bit_length(cutoff+1)-1;
        const Wide scale=Wide(1) << (power+precision);
        const Wide top=cutoff*4;
        const Wide numerator=2*scale;
        const auto ceil_divide=[](Wide a,Wide b) {return (a+b-1)/b;};
        const Word floor=static_cast<Word>(ceil_divide(numerator,top+1));
        std::vector<Word> prices(state.roots.size(),floor);
        std::vector<std::size_t> children;
        Word repeat_price=floor;
        auto assess = [&](Wide child_product) {
            for (std::uint32_t charge32 : divisors(state.budget)) {
                if (charge32==1 && children.empty()) continue;
                const int charge_count=omega(charge32);
                const Word units=children.size()+charge_count;
                if (child_product>(top+1)/(2*charge32)) break;
                const Wide odd=child_product*charge32;
                const int cost=std::max(1,bit_length((cutoff+1)/odd));
                for (Wide successor=odd << cost; successor<=top+1; successor<<=1) {
                    if (ceil_divide(numerator,successor*units)<=floor) break;
                    const Wide p=successor-1;
                    if (!allowed(p) || !could_be_prime(p)) continue;
                    const Wide parent=2*p-1;
                    const Word payment=static_cast<Word>(
                        allowed(parent)&&could_be_prime(parent)
                        ? ceil_divide(numerator,successor*units)
                        : ceil_divide(3*scale,2*successor*units));
                    for(auto i:children) prices[i]=std::max(prices[i],payment);
                    if (charge_count) repeat_price=std::max(repeat_price,payment);
                }
            }
        };
        auto visit = [&](auto&& recurse,std::size_t index,Wide product)->void {
            assess(product);
            for (std::size_t i=index;i<state.roots.size();++i) {
                const Wide r=state.roots[i];
                if (product>(top+1)/(2*r)) break;
                children.push_back(i);
                recurse(recurse,i+1,product*r);
                children.pop_back();
            }
        };
        visit(visit,0,1);
        Word total=terminal_bound(power,1)+omega(state.budget)*repeat_price;
        for(Word payment:prices) total+=payment;
        return to_integer(total)*required_den < required_num*to_integer(scale);
    }

''' + marker)

omitted = [3, 5, 7, 11, 17, 19, 43, 67, 83, 257, 331, 661]
states = [
    (17420611617, 34, 9, [37, 47, 61, 71]),
    (4356810747, 32, 81, [47, 61, 73]),
    (2218299157881, 41, 9, [31, 47, 71, 73, 127]),
]
if ordinary:
    expected = [1585663, 15619204, 1720117]
    product, cost, budget, roots = 282007899, 28, 81, (19, 23, 31)
    needed = Fraction(((product - 2**cost) << 32) - 1, product << 32)
    assert Fraction(22, 458) < needed
    next_vertices = run_path('erdos1052-small-sole-core.py')['next_vertices']
    vertices = sorted(next_vertices(3, 4, set(omitted), roots, 31, 458))
    assert [p for p, *_ in vertices] == [37, 47, 53, 61, 71, 107, 113, 127, 137, 151,
                                        191, 227, 367, 383, 431]
    for p, children, spent, dyadic in vertices:
        updated = (product << dyadic) - product // ((p + 1) >> dyadic)
        new_roots = sorted((set(roots) - set(children)) | {p})
        states.append((updated, cost + dyadic, budget // 3**spent, new_roots))
    expected.extend([14600131, 74794338, 441390, 5593506, 891, 41, 39, 70, 11, 10, 5, 1, 1, 1, 1])
else:
    states.append((282007899, 28, 81, [19, 23, 31]))
    expected = [490897, 4816168, 531321, 29137999]
requests = []
for product, cost, budget, roots in states:
    fields = (product, cost, budget, 8, 1928, len(omitted), *omitted, len(roots), *roots)
    requests.append(' '.join(map(str, fields)))
with TemporaryDirectory() as work:
    path = Path(work)
    (path / 'main.cpp').write_text(source)
    flags = shlex.split(subprocess.check_output(['pkg-config', '--cflags', '--libs', 'gmpxx'],
                                               text=True))
    subprocess.run([os.environ.get('CXX', 'c++'), '-O3', '-std=c++20',
                    str(path / 'main.cpp'), *flags, '-o', str(path / 'verify')], check=True)
    result = subprocess.run([str(path / 'verify'), '100000000'],
                            input='\n'.join(requests) + '\n', capture_output=True,
                            text=True, check=True)
    output = result.stdout.splitlines()
    assert output == [f'GAP {count}' for count in expected], (result.stdout, result.stderr)
    print(result.stdout, end='')
PY
~~~
