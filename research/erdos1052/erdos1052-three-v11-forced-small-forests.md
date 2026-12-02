# The forced small forest at $a=8\ell$ for sole repeated $3^{11}$

Let $a=v_2(n)=8\ell$ for a unitary perfect number whose sole repeated odd component is $3^{11}$, with $\ell$ odd. Then $\ell$ is a prime at least $241$ by the [prime-index restriction](erdos1052-three-v11-prime-index.md#the-phase-k8). The additional simple forest contains $5$ and $19$, with $19$ the unique supplier of $5$, and contains at least one of $23$ and $31$. Combining this with the [existing exact prefix checks](erdos1052-terminal-prime-bounds.md#a-sharper-tail-bound-for-the-two-stripped-minima) forces $31$ in both branches and gives four possible initial segments after $5,19$.

- $(23,31)$.
- $(31,37,47,61,71)$.
- $(31,37,47,61,73)$.
- $(31,37,47,71,73,127)$.

This applies without a bound on the number of simple rows, roots or terminals. In particular every [seed restriction conditional on $19$](erdos1052-terminal-prime-bounds.md#further-seed-restrictions-when-19-is-present) applies to the whole prime-index branch.

The [native continuation replay](erdos1052-three-v11-phase-eight-native.md) excludes every one of these four initial segments, completing the phase exclusion.

## The small primes and their suppliers

The core and the initial Fermat factor $257$ force the simple branches $67\to17$, $661\to331\to83\to7$ and $257\to43\to11$. Delete these complete components. The remaining forest omits $E=\{3,7,11,17,43,67,83,257,331,661\}$, spends six copies of $3$, and has abundance

$$
A=\frac{W}{1+2^{-a}},\qquad W=\frac{187353}{131072}.
$$

Thus $0<W-A<2^{1-a}$, inside each tested interval since $a\ge1928$. The omitted-prime tests below force $5$, $19$, and one of $23,31$. The factorisation $19+1=4\cdot5$ shows that the copy of $5$ already has its supplier. No other prime below $19$ is eligible after $5$, since the only other primes below $19$ lie in $E$. Between $19$ and $31$, the row $29$ would use a second copy of $5$. The remaining least-prime branch therefore starts at $23$ or $31$. Once $5,19$ are removed, the residual abundance cap is $1186569/1048576$, with the simple factor $19$ still available and five copies of $3$ to spend. This is the exact stripped balance to which the cited prefix checks apply. The $23$-minimum branch then forces $31$, and the $31$-minimum branch has the other three displayed prefixes.

## Exact omission checks

Run the following from the research directory. The [bounded-return verifier](erdos1052-semiprime-three-intervals.py) builds forests in increasing order and bounds the contribution of unseen rows using path tails. Its primality filter may retain extra candidates, so the verified gaps also cover forests of actual primes.

~~~sh
python3 - <<'PY'
from fractions import Fraction
from runpy import run_path

pure = run_path('erdos1052-pure-forest-gap.py')
verify = run_path('erdos1052-semiprime-three-intervals.py')['verify_gap']
fixed = {3, 7, 11, 17, 43, 67, 83, 257, 331, 661}
centre = Fraction(187353, 131072)
for missing, bits, expected in (
    ({5}, 24, (40, 102)),
    ({19}, 40, (11367, 149871949678)),
    ({23, 31}, 16, (364, 824)),
):
    omitted = fixed | missing

    def uncharged(roots, cutoff, horizon):
        return (row for row in pure['next_vertices'](roots, cutoff, horizon)
                if row[0] not in omitted)

    def charged_candidate(p):
        return p not in omitted and pure['could_be_prime'](p)

    result = verify(centre - Fraction(1, 1 << bits), centre, uncharged,
                    charged_candidate, budget=6, omit_three=True)
    assert result == expected
    print(sorted(missing), bits, *result)
PY
~~~
