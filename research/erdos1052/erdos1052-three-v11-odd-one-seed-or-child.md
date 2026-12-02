# A seed-root restriction for the sole $3^{11}$ phase $a\equiv1\pmod6$

Let $a=v_2(n)$ be an odd prime with $a\equiv1\pmod6$. In the [odd continuation search](erdos1052-three-v11-odd-five-phase.md), suppose the remaining transfer is $B=1$. The prefix is impossible if its visible roots include neither a possible seed root $q\equiv3\pmod8$ nor a charged row. This gives an optional stronger exact search of the $1\bmod6$ phase using the saved native verifier as a baseline.

## The necessary condition

For all simple seed roots $q$, the order of $2$ is $2a$, so $q\equiv1$ or $3\pmod8$ by the [seed-order argument](erdos1052-three-v11-odd-five-phase.md#the-seed-root-restriction-after-the-last-transfer). Their product is $(2^a+1)/3\equiv3\pmod8$, so at least one such root is $3\bmod8$.

If that root has already appeared in the prefix, it is visible because it is a seed root. If it has yet to appear, the exhaustion $B=1$ implies it is uncharged, hence $q\equiv1\pmod3$. Also $q\equiv3\pmod8$ gives $v_2(q+1)=2$. Its simple children therefore have product $(q+1)/4\equiv-1\pmod3$. Some child is charged, so it has already appeared because $B=1$. It remains visible until its parent is added by uniqueness of the supplier.

The possible-seed test uses $q\ge2519$. For $q<10^8$ it also checks whether some prime divisor $l$ of $(q-1)/2$ satisfies $l\ge1259$, $l\equiv1\pmod6$, and $2^l\equiv-1\pmod q$. An actual seed root passes with $l=a$. Every visible charged row is allowed by this filter irrespective of its eligibility to be a seed, because it could be the charged child of a future seed root.

## Replay

This compiles a separate variant from the byte-preserved [native source](erdos1052-three-v11-prime-phases-native.cpp). The search uses input phase `-5`, which denotes exponents $1\bmod6$. A `GAP` excludes the entire phase. A `LIMIT` leaves the phase open, and a `HIT` is a candidate passing the verifier's necessary conditions.

~~~sh
python3 - <<'PY'
from pathlib import Path
import hashlib
import os
import shlex
import subprocess
from tempfile import TemporaryDirectory

source = Path('erdos1052-three-v11-prime-phases-native.cpp').read_text()
baseline = hashlib.sha256(source.encode()).hexdigest()
assert baseline == '4d39242d9f54c06093c97688fb7c4474db762176290cceec90f490bb68620df4'
marker = '            int power = bit_length(cutoff + 1);'
assert source.count(marker) == 1
prune = '''            if (state.budget == 1 && phase_ == -5 &&
                std::none_of(state.roots.begin(), state.roots.end(), [](Wide q) {
                    if (q % 3 == 2) return true;
                    if (q < 2519 || q % 8 != 3) return false;
                    if (q >= 100000000) return true;
                    const Word root = static_cast<Word>(q);
                    Word half = (root - 1) / 2;
                    const auto matches = [root](Word l) {
                        return l >= 1259 && l % 6 == 1 && modular_power(2, l, root) == root - 1;
                    };
                    for (Word l = 2; l * l <= half; l += l == 2 ? 1 : 2) {
                        if (half % l) continue;
                        if (matches(l)) return true;
                        while (half % l == 0) half /= l;
                    }
                    return matches(half);
                })) continue;
'''
source = source.replace(marker, prune + marker)
assert hashlib.sha256(source.encode()).hexdigest() == \
    '9ce9548b0e7106617fcee1fea6064f351508e8ebd097215e41738b1cf6e64cec'
request = '40095 15 243 -5 1259 9 3 5 7 11 17 67 83 331 661 2 5 11\n'
flags = shlex.split(subprocess.check_output(['pkg-config', '--cflags', '--libs', 'gmpxx'],
                                           text=True))
with TemporaryDirectory() as work:
    cpp = Path(work) / 'verify.cpp'
    exe = Path(work) / 'verify'
    cpp.write_text(source)
    subprocess.run([os.environ.get('CXX', 'c++'), '-O3', '-std=c++20',
                    str(cpp), *flags, '-o', str(exe)], check=True)
    result = subprocess.run([str(exe), '500000000'], input=request, text=True, check=True)
PY
~~~
