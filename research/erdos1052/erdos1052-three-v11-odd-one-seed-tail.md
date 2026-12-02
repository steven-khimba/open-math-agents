# Reserving a charged child in the odd $1\bmod6$ path-tail bound

For sole repeated $3^{11}$ at an odd prime exponent $a\equiv1\pmod6$, consider a prefix which has sent all seven simple copies of $3$ and has no visible root eligible as a simple seed root $3\bmod8$. The [seed-or-child restriction](erdos1052-three-v11-odd-one-seed-or-child.md) forces one of its visible charged rows $r$ to be an immediate child of a future seed root $q\equiv3\pmod8$. This reserves part of one visible-root path price, even when the earlier restriction allows the prefix to continue.

## The reserved price

Use the [sharp path-tail decomposition](erdos1052-three-v11-phase-eight-native.md#the-sharper-tail) for a cutoff $H$ and scale $S$. Write $b_r$ for the upper-rounded scaled price of visible root $r$. For at least one currently visible charged root, a safe replacement price is

$$
\min\!\left(\left\lceil\frac{2b_r}{3}\right\rceil,
             \left\lceil\frac{S}{\max(H+2,4r,9188)}\right\rceil\right).
$$

To see this, choose a future seed root $q\equiv3\pmod8$ and one of its visible charged children $r$. If $q$ has an unseen child, $q$ is not the bottom of its path. No other row can consume $r$, so its price is unused by every bottom path. If $q$ has no unseen child, it is both the bottom and the top of its path because it is a seed root. Suppose it has $k$ visible children. For this possible bottom, the original price of each child is at least $3S/(2k(q+1))$. This holds also for the default price when $q>4H$, or when the bottom's usual per-unit price is already below the default. Reducing one child's price to two thirds still pays at least $S/(q+1)$ for the path, since $3(k-1/3)/(2k)\ge1$.

Independently, $q+1\ge4r$ since $v_2(q+1)=2$, and $q+1\ge H+2$ since it is unseen (all rows and cutoffs under consideration are integers). Also $q=2ja+1$ for odd $j$, and $j=1$ would make $q$ a multiple of $3$ because $a\equiv1\pmod6$. Since $a\ge1531$ by the [completed odd $5\bmod6$ exclusion](erdos1052-three-v11-odd-five-phase.md), $q+1\ge6a+2\ge9188$. The alternative price $\lceil S/\max(H+2,4r,9188)\rceil$ therefore pays for the whole singleton path by itself. Each price bound is sufficient separately, so the smaller can be used.

Taking the least saving across all visible charged roots bounds every possible choice of $r$. This applies to the actual prefix cutoff and to every trial cutoff used to bound the next row. If there are no such roots, the earlier [seed-or-child restriction](erdos1052-three-v11-odd-one-seed-or-child.md) rules out the state directly.

## Bounded native check

This changes only the optional `-5` search. The counter records tail comparisons that crossed the required gain threshold using the reserved child price, including comparisons at trial cutoffs. The bounded check returned `LIMIT 1000001` and counted $24{,}512$ such comparisons.

~~~sh
python3 - <<'PY'
from pathlib import Path
import os
import re
import shlex
import subprocess
from tempfile import TemporaryDirectory

note = Path('erdos1052-three-v11-odd-one-seed-or-child.md').read_text()
block = note.split("python3 - <<'PY'\n", 1)[1].split('\nPY\n', 1)[0]
scope = {}
exec(block.split('\nrequest = ', 1)[0], scope)
source = scope['source']

def change(old, new):
    global source
    assert source.count(old) == 1, old
    source = source.replace(old, new)

start = source.index('            if (state.budget == 1 && phase_ == -5 &&')
end = source.index('            int power = bit_length(cutoff + 1);', start)
previous = source[start:end]
seed_test = previous.split('[](Wide q) {\n', 1)[1].split('                })) continue;', 1)[0]
seed_test = seed_test.replace('                    if (q % 3 == 2) return true;\n', '')
source = (source[:start] + '''            bool reserve_charged_child = false;
            if (state.budget == 1 && phase_ == -5) {
                const auto possible_seed = [](Wide q) {
''' + seed_test + '''                };
                reserve_charged_child = std::none_of(state.roots.begin(), state.roots.end(), possible_seed);
                if (reserve_charged_child && std::none_of(state.roots.begin(), state.roots.end(),
                    [](Wide q) { return q % 3 == 2; })) continue;
            }
''' + source[end:])
change('smart_below_required(state, cutoff, required_num, required_den)',
       'smart_below_required(state, cutoff, required_num, required_den, reserve_charged_child)')
change('smart_below_required(state,mid,required_num,required_den)',
       'smart_below_required(state, mid, required_num, required_den, reserve_charged_child)')
change('''    bool smart_below_required(const State& state, Wide cutoff,
                             const Integer& required_num, const Integer& required_den) {''',
       '''    bool smart_below_required(const State& state, Wide cutoff, const Integer& required_num,
                             const Integer& required_den, bool reserve_charged_child) {''')
change('''        return to_integer(total)*required_den < required_num*to_integer(scale);''',
       '''        const Integer target = required_num * to_integer(scale);
        if (to_integer(total) * required_den < target) return true;
        if (!reserve_charged_child) return false;
        Word least_saving = std::numeric_limits<Word>::max();
        for (std::size_t i = 0; i < state.roots.size(); ++i) {
            const Wide root = state.roots[i];
            if (root % 3 != 2) continue;
            const Word price = prices[i];
            const Wide minimum = std::max({cutoff + 2, 4 * root, Wide(9188)});
            const Word solo = static_cast<Word>(ceil_divide(scale, minimum));
            const Word reserved = std::min(price - price / 3, solo);
            least_saving = std::min(least_saving, price - reserved);
        }
        if (least_saving == std::numeric_limits<Word>::max()) {
            throw std::logic_error("missing reserved charged child");
        }
        if (to_integer(total - least_saving) * required_den >= target) return false;
        ++discount_only_;
        return true;''')
change('''private:
    std::uint64_t phase_exponent''',
       '''    std::uint64_t discount_only() const { return discount_only_; }

private:
    std::uint64_t phase_exponent''')
change('''    std::uint64_t visited_ = 0;''', '''    std::uint64_t visited_ = 0;
    std::uint64_t discount_only_ = 0;''')
change('''            const auto [status, visits] = search.run();''',
       '''            const auto [status, visits] = search.run();
            std::cerr << "extra tail comparisons " << search.discount_only() << '\\n';''')

request = '40095 15 243 -5 1259 9 3 5 7 11 17 67 83 331 661 2 5 11\n'
flags = shlex.split(subprocess.check_output(['pkg-config', '--cflags', '--libs', 'gmpxx'],
                                           text=True))
with TemporaryDirectory() as work:
    cpp = Path(work) / 'verify.cpp'
    exe = Path(work) / 'verify'
    cpp.write_text(source)
    subprocess.run([os.environ.get('CXX', 'c++'), '-O3', '-std=c++20',
                    str(cpp), *flags, '-o', str(exe)], check=True)
    result = subprocess.run([str(exe), '1000000'], input=request, text=True,
                            capture_output=True, check=True)
    assert result.stdout.strip() == 'LIMIT 1000001', (result.stdout, result.stderr)
    count = re.search(r'(?m)^extra tail comparisons (\d+)$', result.stderr)
    assert count and int(count[1]) == 24512, result.stderr
    print(result.stdout.strip())
    print(count[0])
PY
~~~
