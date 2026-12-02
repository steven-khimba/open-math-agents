# Excluding sole repeated $3^{11}$ at odd prime exponents $a\equiv5\pmod6$

Let $a=v_2(n)$ for a unitary perfect number whose sole repeated odd component is $3^{11}$. The exact continuation search below excludes all odd prime $a\equiv5\pmod6$. The initial restriction $a\ge1259$ comes from the [prior seed screen](erdos1052-three-v11-odd-prime-screen.md). The search exhausted its states and returned `GAP 175832115`. It allows arbitrary numbers of simple rows and uses no bound on $a$.

## The state and necessary conditions

The [fixed core and forced rows](erdos1052-three-v11-final-phase-anchors.md) give the remaining abundance $W/(1+2^{-a})$, with $W=3^8/2^{12}$. The binary seed supplies one copy of $3$ directly, so the remaining simple forest supplies seven copies. Its first rows are $5,11$, supplying one copy each and incurring dyadic costs one and two, respectively. If $B$ is the remaining product of the copies of $3$, and $R$ is the current list of visible simple roots, set $P=3B\prod_{r\in R}r$. The normalised abundance of the prefix is $2^c/P$, where $c$ is twelve plus its total dyadic cost. Immediately after $5,11$ the state $(P,c,B,R)$ is $(40095,15,243,[5,11])$.

Adding a row $p=2^h u-1$ removes its chosen simple children from $R$, adds $p$, updates $B$ by its charge, and gives $P'=2^hP-P/u$ and $c'=c+h$. Here $u$ is the chosen children’s product times its transfer to $3$. Since any prefix has normalised abundance strictly below one, the positive gap $\Delta=P-2^c$ implies $p>2^c/\Delta$ for the next row. The next row also exceeds the largest current root, which is the latest row added. Once the lower cutoff reaches $31$, the prefix must have included at least one of $19,23,31$. Once it reaches $79$, $5$ cannot still be visible. The same [forced-row results](erdos1052-three-v11-final-phase-anchors.md#the-forced-rows-and-their-suppliers) require the supplier of $5$ to lie in $\{19,29,59,79\}$ and forbid it from supplying $11$.

At completion $B=1$, $c=a$, and $P=2^a+1$. Every simple seed root $q$ is a prime divisor of $2^a+1$ other than $3$, and has base-two order $2a$. Thus $q>2a$ and $q\equiv1\pmod{2a}$. The verifier only uses these necessary root conditions at completion. To bound unfinished states, let $d$ be the distance from $c$ to the first admissible integer exponent above $c$ and at least $1259$. A completion would require relative gain at least $(\Delta-2^{-d})/P$. The verifier uses $\min(d,32)$ and the [sharp path-tail bound](erdos1052-three-v11-phase-eight-native.md#the-sharper-tail), which applies uniformly to every continuation after the cutoff. It returns `LIMIT` if the next-row calculation would exceed its representable horizon or the state count exceeds its configured limit. This run returned `GAP` by emptying the stack.

## The seed-root restriction after the last transfer

Since $a\equiv5\pmod6$, the seed product $(2^a+1)/3$ is $-1\bmod3$. It has at least one simple prime factor $q\equiv2\pmod3$. This root supplies a copy of $3$ through its successor. At any prefix with $B=1$, $q$ has already occurred and is still in $R$, since a seed root is never consumed by a later simple row.

Write $q=2ja+1$. Euler's criterion gives $(2/q)=(-1)^j$. If $j$ is even, $q$ is $1$ or $5\bmod8$, and quadratic reciprocity for the base $2$ leaves $1$. If $j$ is odd, $q$ is $3$ or $7\bmod8$, and the criterion leaves $3$. Thus the verifier requires at least one visible root $q\equiv2\pmod3$, $q\equiv1$ or $3\pmod8$, and $q\ge2519$. For $q<10^8$ it additionally tests the prime divisors $l$ of $(q-1)/2$ for $l\ge1259$, $l\equiv5\pmod6$, and $2^l\equiv-1\pmod q$. The actual exponent $a$ is one of those factors. For larger $q$ it accepts the stated residue and size conditions alone.

## The remaining odd phase

The [prior screen](erdos1052-three-v11-odd-prime-screen.md), the [exclusion of 1459](erdos1052-three-v11-final-phase-anchors.md) and this replay leave only primes $a\equiv1\pmod6$ with $a\ge1531$ in the odd phase. A single simple seed root would allow [prime-seed descent](erdos1052-incomparable-large-binary-primes.md) to a solution with the same repeated core and odd exponent $a-2\equiv5\pmod6$. The [prime-index restriction](erdos1052-three-v11-prime-index.md) makes that exponent prime, so this replay excludes it. The remaining odd phase therefore requires at least two simple seed roots.

## Exact replay

Run from the research directory with C++20 and GMP. The [saved source](erdos1052-three-v11-prime-phases-native.cpp) is byte-identical to the source used for the terminal run, with SHA-256 `4d39242d9f54c06093c97688fb7c4474db762176290cceec90f490bb68620df4`. The input phase `-4` restricts the integer exponent to $5\bmod6$, with the primality filter applied at completion. The filter only rejects proved composites.

~~~sh
python3 - <<'PY'
from pathlib import Path
import os
import shlex
import subprocess
from tempfile import TemporaryDirectory

source = Path('erdos1052-three-v11-prime-phases-native.cpp')
request = '40095 15 243 -4 1259 9 3 5 7 11 17 67 83 331 661 2 5 11\n'
flags = shlex.split(subprocess.check_output(['pkg-config', '--cflags', '--libs', 'gmpxx'],
                                           text=True))
with TemporaryDirectory() as work:
    verifier = Path(work) / 'verify'
    subprocess.run([os.environ.get('CXX', 'c++'), '-O3', '-std=c++20',
                    str(source), *flags, '-o', str(verifier)], check=True)
    result = subprocess.run([str(verifier), '500000000'], input=request, text=True,
                            stdout=subprocess.PIPE, check=True)
    assert result.stdout.strip() == 'GAP 175832115', result.stdout
    print(result.stdout, end='')
PY
~~~
