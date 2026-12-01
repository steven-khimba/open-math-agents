# Seed-normalized transfer gaps above four thirds

Let \(T\) be odd transfer from the binary group and let
\(W=T/2^{\lfloor\log_2T\rfloor}\). For arbitrary forests, arbitrary
exponents on the listed support and \(T>65\), the following
mantissa windows are impossible. The
[exact replay](erdos1052-seed-normalized-gaps.py) verifies the seed
restrictions, abundance gaps and interval arithmetic.

| Prime support of \(T\) | Forbidden mantissas |
| --- | ---: |
| 7 | \([19/10,2)\) |
| 47 | \([489/250,1226/625]\) |
| 97 | \([467/250,1176/625]\) |
| 47 and 97 | \([469/250,1176/625]\) |

For \(T=7^e\), the new interval excludes a set of exponents of natural
density \(\log_2(20/19)\), about 7.4%. This is disjoint from the
elementary exclusion \(W\le4/3\). Together these two intervals exclude
about 48.9% of exponents. For powers of 7 with odd \(a=v_2(n)\) or
\(64\mid a\), the stronger exclusion \(8/5\le W<2\) holds when \(T>33\).

## The simple-3 component

For each listed support, 3 is forbidden as a repeated receiver. The
primes 7 and 47 have odd order for base 2, so neither can divide the
binary seed \(2^a+1\). Prime 97 is 1 modulo 3.

If \(a\) is odd, 3 is a simple root supplied by the seed. It has no
children. Remove that component and divide the abundance by \(4/3\).

If \(a=2^s m\) is even with \(m\) odd, then \(F_s=2^{2^s}+1\) divides
the seed and is 2 modulo 3. Therefore some prime factor \(p\equiv2\pmod3\)
of \(F_s\) is a simple seed root and supplies 3. There cannot be a
second supplier of 3. This also proves the elementary exclusion
\(W\le4/3\) for all listed supports, since simple abundance is
strictly below \(W\) and contains the factor \(4/3\).

- At \(s=1\), the component is \(5\to3\). Remove it and divide by \(8/5\).
- At \(s=2,4\), the mandatory simple roots 17 and 65,537 respectively
  supply at least two copies of 3.
- At \(s=3\), the root 257 supplies 3 and 43. The path \(43\to11\to3\)
  supplies 3 again.
- At \(s=5\), the root 641 supplies 3 and 107, and 107 supplies
  three more copies of 3.
- At \(s\ge6\), the order of 2 at \(p\mid F_s\) is \(2^{s+1}\), so
  \(p\ge129\). Remove the root \(p\) and its terminal child 3, keeping
  all the other children and their subtrees. Divide the abundance by
  \((4/3)(1+1/p)\), which is at most \((4/3)(130/129)\).

## Transfer bounds after removing the component

The [uncapped search](erdos1052-uncapped-terminal-tail.md#the-unseen-terminal-tail)
can omit 3. The gaps for its remaining abundance are shown by phase.
The retained rows only supply repeated primes from the original support.

| Support | Odd \(a\) or \(64\mid a\) | \(a\equiv2\pmod4\) |
| --- | ---: | ---: |
| 7 | \([1.186,1.5)\) | \([1.186,1.5)\) |
| 47 | \([1.321,1.5)\) | \([1.221,1.226)\) |
| 97 | \([1.331,1.5)\) | \([1.166,1.176)\) |
| 47 and 97 | \([1.331,1.5)\) | \([1.171,1.176)\) |

Write \(C\) for the factor divided out. If \(CL<W\le CU\), a gap
\([L,U)\) forces \(2^a<CL/(W-CL)\). For the advertised windows
the bound is below 128 in the odd phase, giving \(a\le5\) and
\(T\le33\). It is below 1,024 if \(a\equiv2\pmod4\), giving
\(a\le6\) and \(T\le65\). In the high even phase, use the upper
bound on \(C\) in the inequality and the lower bound on \(C\) for
the upper endpoint of the window. The resulting limit on \(2^a\)
is below \(2^{64}\), contradicting that phase.

## The middle mantissas at dyadic part two

For any transfer supported on \(\{7,47,97\}\), write \(a=2m\) with
\(m\) odd. The odd part \(m\) cannot be divisible by any prime in
\(\{5,7,11,13,17,19,23,29,31,37,41,43,47\}\) or by 9.
The seed already supplies simple 5, which supplies simple 3. If
\(5\mid m\), the seed itself supplies \(5^2\). For each other
forbidden divisor \(d\), the replay gives a prime dividing \(2^{2d}+1\)
and a forced simple path bringing a further copy of 3 or 5.
For example, \(9\mid m\) forces \(37\to19\to5\) and \(11\mid m\)
forces \(397\to199\to5\). If any intermediate row had already
received a copy of its base, that would itself contradict simplicity.

If \(3\mid m\), simple 13 is a seed root. It supplies 7, so this
phase requires 7 in the transfer support and has
\(W>(8/5)(14/13)=112/65\). In particular all surviving powers of 7
with \(a\equiv2\pmod4\) and \(W\le112/65\) require \(3\nmid m\).

For \(T=7^e>65\) and \(3\mid m\), removing the separate root 13
together with \(5\to3\) leaves a forest omitting 3 and 13, with
abundance reduced by the factor \(112/65\). The exact replay finds
the gap \([1.087,1.111)\) in 222 states. For \(1.873\le W<1.9\),
it gives \(2^a<121744<2^{18}\). Since \(a\equiv6\pmod{12}\), this
leaves only \(a=6\), incompatible with \(T>65\).
