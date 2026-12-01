# Finiteness with terminal outputs and one interior multiplier 5

Fix an odd total binary transfer \(T\) in a unitary perfect
number. Suppose the only Fermat number that can have a nontrivial
common divisor with \(T\) is 5, where a Fermat number means
\(2^{2^n}+1\) with \(n\ge0\). Suppose the binary simple forest
has at most three seed roots, each simple tree is a unary path,
and the product of repeated odd outputs at all interior rows
divides 5. There are finitely many such unitary perfect numbers.
The condition excludes factors of 3 in \(T\).

In particular this holds at every fixed \(T=5^e\), without a bound
on \(e\) or a mantissa restriction, when the repeated odd outputs
outside the seed and the terminals have product dividing 5.
For example, it also applies at every fixed \(T=5^e7^f\).
Equivalently, 5 is the only allowed prime factor of \(T\) for
which the order of 2 is a power of two. Terminal rows may
spend any remaining factors of \(T\).

## Reading the arms from their terminals

The direct repeated output of the binary seed is \(D_0\mid T\).
Reading a unary arm backwards from its terminal, start at the
odd part \(x\mid T\) of the terminal successor. The terminal prime
is \(2^u x-1\) for \(u\ge1\). Each following step toward a simple
seed root is \(p\mapsto 2^v m p-1\), where \(m\) records the
repeated odd outputs of that interior row. Thus all terminal
outputs are absorbed into fixed choices of initial anchors,
and the odd step product across all arms divides 5.

The seed equation is \(D_0\prod P_i=2^a+1\), with at most
three endpoints \(P_i\). In an infinite family at fixed \(T\),
\(a\) must grow by the
[bounded-transfer residual enumeration](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite).
Fix the terminal anchors and \(D_0\) on a subsequence. Pass to
a further subsequence on which each endpoint is fixed or grows
without bound. Absorb the fixed endpoints into an effective
direct seed factor \(E\). If at most one endpoint grows, the
[charged one-root theorem](erdos1052-charged-root-factorization.md#a-single-root-at-fixed-multiplier)
already gives a contradiction.

For two or three growing endpoints and \(E>1\), the
[charged layer count](erdos1052-charged-layer-count.md#consequences-for-two-and-three-layers)
forces \(E\) to be a Fermat number. The odd part of \(a\) is a
growing prime and the dyadic part \(b\) is fixed. The growing
roots have order \(2bm\) for 2, where \(m\) is that growing prime.
Reducing the seed equation modulo \(m\) gives \(E=2^b+1\).

## Nonunit direct seed

If \(D_0>1\), the Fermat value \(E\) has a common divisor with \(T\)
and must equal 5. Therefore \(D_0=5\), and no root was fixed.
Two growing endpoints at seed 5 and budget dividing 5 are
excluded by the
[49-bit weighted pair certificate](erdos1052-charged-two-root-prefix.md#finite-certificates).
Three are excluded by the
[seed-five one-charge theorem](erdos1052-seed-five-rotation.md).
These bounds allow arbitrary fixed positive odd anchors.

## Unit direct seed

If \(D_0=1\) and \(a\) is odd, at least one endpoint is 3. With
two remaining growing endpoints the effective seed is 3.
The weighted pair sieve rejects seed 3 and budget dividing
5 at 57 bits, with a peak of 564 states. This also follows
by containment in the previously certified
[seed-3 budget-25 sieve](erdos1052-seed-five-odd-charge.md#the-separate-unit-direct-branch-for-powers-of-5).
For a direct replay, run this from the research directory:

```sh
python3 -c "from runpy import run_path; run_path('erdos1052-charged-two-root-prefix.py')['verify_case'](3, 5, 57, 564)"
```

If \(D_0=1\) and \(a\) is even, all endpoint orders for 2 are
divisible by 4, so all endpoints are \(1\pmod4\). The seed is
\(2\pmod3\), forcing some endpoint \(P\equiv2\pmod3\).
Its final step has dyadic cost one and is \(P=2mp-1\).
Since \(m\in\{1,5\}\), its predecessor is divisible by 3. It
cannot be a terminal anchor \(x\mid T\), so it is the prime 3.
The endpoint is therefore fixed at 5 or 29. If two other
endpoints grow, their effective seed is this fixed prime.
The value 29 is not Fermat. The value 5 is excluded by the
weighted pair certificate above.

The cases bound \(a\) for every fixed \(T\) satisfying the
theorem, so bounded-transfer residual enumeration completes
the finiteness argument.

## Four arms with a forced fixed endpoint

There is a separate four-arm criterion at any fixed odd \(T\)
when the direct seed \(D_0\) is divisible by 5. Count the
terminal anchors \(x>5\) whose residue modulo 15 lies in
\(\{0,7,11,13,14\}\). If this count exceeds the number of
arms carrying repeated interior output, the family is finite.
Here the interior multipliers on the other arms need no
additional bound beyond divisibility of their product by \(T\).

At least one counted arm is pure. Divisibility of the seed by
5 makes \(a\equiv2\pmod4\), so every endpoint is \(1\pmod4\)
and every pure final step has cost one. The
[pure anchor test](erdos1052-four-pure-at-five.md#an-anchor-residue-can-force-finiteness)
then bounds the endpoint at residues \(7,11,13,14\). If the
anchor is \(0\pmod{15}\), the first prime is \(14\pmod{15}\).
It can already be the endpoint only with a unit step, giving
the fixed value \(2x-1\). Otherwise the modulo-3 test forces the
next pure step to have even cost. The modulo-5 test then sends
the vertex to residue three. This even step cannot be the final
one. After it, all costs must be odd to avoid a multiple of 3.
The residue three modulo 5 is trapped until a unit step produces
zero, as in the pure anchor test. So this anchor also forces a
bounded endpoint.

Absorbing that fixed endpoint leaves at most three growing
roots and an effective seed \(E>5\) divisible by 5. With at
least two growing roots \(E\) would be a Fermat value, and
the only such value divisible by 5 is 5. With at most one,
the charged one-root theorem applies.
