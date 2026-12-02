# Six bounded transfers for the sole $3^{11}$ core

In both [remaining phases for sole repeated $3^{11}$](erdos1052-three-v11-final-phase-anchors.md), rows at most $2^{85}$ already supply at least six copies of $3$ in the simple binary forest. Thus at most one simple copy is supplied above that cutoff for odd prime $a=v_2(n)$, or at most two for power-of-two $a$.

In particular, for odd prime $a\ge2^{84}$, all seed roots are above the cutoff. If $a\equiv1\pmod6$ no seed root is charged, and if $a\equiv5\pmod6$ exactly one is charged and supplies exactly one copy. For power-of-two $a\ge2^{83}$ exactly one seed root is charged and supplies one or two copies. These are restrictions on a possible unitary perfect number, rather than complete exclusions of those phases.

## The cap-five gap

Put $W=6561/4096$. With the same core omissions as before, consider a simple forest with at most five copies of $3$ to send. Keep the two simple primes $5,11$, one of the rows $19,23,31$, the restriction on the supplier of $5$, and the requirement that suppliers of $5$ and $11$ are distinct. The exact search below excludes such a forest in the normalised abundance interval $[1-2^{-80},1)$ relative to $W$. It examines 2,088,946 states.

The two smallest rows are necessarily $5,11$. After those rows, the normalised abundance of the prefix is $2^{15}/40095$; the list of visible roots is $(5,11)$, and the remaining budget is at most three copies. As in the [phase-eight search](erdos1052-three-v11-phase-eight-native.md), write the current normalised abundance as $2^c/P$. The required gain to reach the lower endpoint of the interval is

$$
1-\frac{2^c/P}{1-2^{-80}}=\frac{(P-2^c)2^{80}-P}{P2^{80}-P}.
$$

This replaces the phase-dependent gain in that verifier. Its ordinary and sharper path-tail bounds still apply. The code also prunes at the [three localisation cutoffs](erdos1052-three-v11-charge-localisation.md). The same localisation proof applies to a forest in the present interval, with initial relative deficit at most $2^{-80}$ in place of $2^{-1259}$. The exact comparisons with the three localisation radii are included in the replay. Hence after cutoffs $821,2^{45},2^{57}$ there are at most two, one, or zero copies left to spend.

In a candidate unitary perfect number, delete all charged rows above $2^{85}$ and their ancestors. The relative abundance deficit in the remaining forest is at most $2^{-a}+16/(2^{85}+1)<2^{-80}$. This deletion preserves all of the required small rows and the supply restrictions. If at most five copies were supplied below the cutoff, the retained forest would contradict the verified gap. The direct claims now follow from the seed root lower bounds and the [charge parity rule](erdos1052-three-v11-charge-localisation.md#the-deletion-argument).

## Native replay

Run the shell block from `research/erdos1052`. It reuses the C++ source transformation in the phase-eight note up to the point where inputs are declared, then makes the interval and pruning changes described above. A numeric hit or a search limit fails the assertion.

~~~sh
python3 - <<'PY'
from fractions import Fraction
from pathlib import Path
import os
import shlex
import subprocess
from tempfile import TemporaryDirectory

note = Path('erdos1052-three-v11-phase-eight-native.md').read_text()
block = note.split("python3 - <<'PY'\n", 1)[1].split('\nPY\n', 1)[0]
os.environ.pop('ORDINARY_TAIL', None)
scope = {}
exec(block.split('\nomitted =', 1)[0], scope)
source = scope['source']

def change(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)

start = source.index('            if (gap == 1')
end = source.index('            const Integer quotient', start)
source = source[:start] + '''            const auto bits=static_cast<int>(least_);
            const Integer required_num = (gap << bits) - state.product;
            const Integer required_den = (state.product << bits) - state.product;
            if (required_num<=0) return {"HIT",visited_};

''' + source[end:]
change('''    std::uint32_t budget;
    std::vector<Wide> roots;
};''', '''    std::uint32_t budget;
    std::vector<Wide> roots;
    bool saw_required;
};''')
change('initial_budget_, start_roots_}', 'initial_budget_, start_roots_, false}')
change('''            else cutoff = std::max(cutoff, Wide(3));
            int power = bit_length(cutoff + 1);''',
       '''            else cutoff = std::max(cutoff, Wide(3));
            if (cutoff>=31 && !state.saw_required) continue;
            if (cutoff>=79 && std::binary_search(state.roots.begin(),state.roots.end(),Wide(5))) continue;
            if (cutoff>=821 && omega(state.budget)>2) continue;
            if (cutoff>=(Wide(1)<<45) && omega(state.budget)>1) continue;
            if (cutoff>=(Wide(1)<<57) && omega(state.budget)>0) continue;
            int power = bit_length(cutoff + 1);''')
change('''    bool allowed(Wide value) const { return excluded_.find(value) == excluded_.end(); }''',
       '''    bool allowed(Wide value) const {
        if (excluded_.find(value)!=excluded_.end()) return false;
        if ((value+1)%5==0) {
            if ((value+1)%11==0) return false;
            if (value!=19 && value!=29 && value!=59 && value!=79) return false;
        }
        return true;
    }''')
change('static_cast<std::uint32_t>(state.budget / charge32), other};',
       '''static_cast<std::uint32_t>(state.budget / charge32), other,
                           state.saw_required || value==19 || value==23 || value==31};''')
assert Fraction(1, 2**1259) + Fraction(16, 2**85 + 1) < Fraction(1, 2**80)
for cutoff, bits in [(821, 5), (2**45, 40), (2**57, 52)]:
    assert Fraction(6561, 4096) * (Fraction(1, 2**80) + Fraction(16, cutoff + 1)) < Fraction(1, 2**bits)

omitted = [3, 5, 7, 11, 17, 67, 83, 331, 661]
fields = (40095, 15, 27, -1, 80, len(omitted), *omitted, 2, 5, 11)
request = ' '.join(map(str, fields)) + '\n'
with TemporaryDirectory() as work:
    path = Path(work)
    (path / 'main.cpp').write_text(source)
    flags = shlex.split(subprocess.check_output(['pkg-config', '--cflags', '--libs', 'gmpxx'],
                                               text=True))
    subprocess.run([os.environ.get('CXX', 'c++'), '-O3', '-std=c++20',
                    str(path / 'main.cpp'), *flags, '-o', str(path / 'verify')], check=True)
    result = subprocess.run([str(path / 'verify'), '12000000'], input=request, capture_output=True,
                            text=True, check=True)
    assert result.stdout.strip() == 'GAP 2088946', (result.stdout, result.stderr)
    print(result.stdout, end='')
PY
~~~
