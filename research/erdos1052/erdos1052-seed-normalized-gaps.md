# Seed-normalized transfer gaps above four thirds

Let \(T\) be odd transfer from the binary group and let
\(W=T/2^{\lfloor\log_2T\rfloor}\). For arbitrary forests, arbitrary
exponents on the listed support and \(T>65\), the following
mantissa windows are impossible. The
[exact replay](erdos1052-seed-normalized-gaps.py) verifies the seed
restrictions, abundance gaps and interval arithmetic.

| Prime support of \(T\) | Forbidden mantissas |
| --- | ---: |
| 7 | \([9453/5000,2)\) |
| 47 | \([489/250,1226/625]\) |
| 97 | \([467/250,1176/625]\) |
| 47 and 97 | \([469/250,1176/625]\) |

For \(T=7^e\), the new interval excludes a set of exponents of natural
density \(\log_2(10000/9453)\), about 8.1%. This is disjoint from the
elementary exclusion \(W\le4/3\). Together these two intervals exclude
about 49.6% of exponents. For powers of 7 with odd \(a=v_2(n)\) or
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
| 7 | \([1.182,1.5)\) | \([1.182,1.5)\), sharpened below with forced edges |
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
the gap \([1.087,1.111)\) in 222 states. For \(1.873\le W<1.894\),
it gives \(2^a<121744<2^{18}\). Since \(a\equiv6\pmod{12}\), this
leaves only \(a=6\), incompatible with \(T>65\).

## The parent of 13 near the upper cutoff

Suppose \(T=7^e>65\), \(a\equiv2\pmod4\) and \(W\ge47/25\).
Then \(3\nmid m\), and simple 13 occurs with parent 103 or 181.
That parent must itself have a simple parent.

After removing \(5\to3\), all remaining simple primes are 1 modulo
3. Otherwise they would supply 3 again. Likewise no remaining vertex
can supply 5. Their dyadic costs are odd because every odd factor
in a successor is 1 modulo 3. If 13 is absent, the replay bounds
the normalized abundance by 1.086. If 13 is present, it cannot
be a seed root since 2 has order 12 at 13 and \(3\nmid m\).
A fork at its parent needs another simple child at least 31, so
the parent would be at least \(2\cdot13\cdot31-1\). With no other
child, the only prime values below 727 of the form
\(2^u13\cdot7^j-1\), with \(u\) positive and odd, are 103 and 181.

If the parent were at least 727, deleting 13 and the parent's
upward path would reduce the normalized abundance by a factor at
most \((14/13)(728/726)\). Since \(a\ge10\), the resulting bound
\((8/5)(1+2^{-10})(1.086)(14/13)(728/726)<47/25\) gives a
contradiction. Finally, 2 has odd order at 103 and order 180 at
181. The latter could be a seed root only if \(3\mid a\).

If the parent is 181, its own parent is at least 1,447. For a unary
parent, 361 is the only smaller candidate and is composite. A fork
requires another simple child at least 31. Removing 13, 181 and
the path above 181 then bounds
\[
W<\frac{112}{65}\frac{1025}{1024}(1.086)
       \frac{182}{181}\frac{1448}{1446}<1.887.
\]

For \(W\ge1.89\), 13's parent is therefore 103. The mantissa of
\(7^3\) is smaller than 1.89, so \(e\ge4\) and the phase
\(a\equiv2\pmod4\) has \(a\ge14\). If the parent of 103 were at
least 8,300, the analogous bound using 104/103, 8301/8299 and
\(1+2^{-14}\) would give \(W<1.89\). The only unary parent below
8,300 is 823. A fork below 8,300 must have exactly one extra child,
31 or 37. The latter would supply 19, which supplies the already
occupied 5. Using 31 at cost one with no return gives the composite
6,385. Increasing dyadic cost or odd return exceeds 8,300.
Thus \(823\to103\to13\) is forced, and 823 itself cannot be a seed
root since 2 has odd order there.

With those two required edges, the exact search excludes normalized
abundances in \([1.1815,1.5)\) in 58,655 states. The next-row
enumerator keeps all required vertices in the increasing sequence and
checks the designated parent when it consumes a required child.
The abundance bound becomes
\((8/5)(1+2^{-14})(1.1815)<1.8906\), proving the advertised cutoff.

## Extra large receivers above four thirds

Allow additional transfer primes in a set \(R\) above 4,096, with
\(\prod_{q\in R}q/(q-1)\le1001/1000\). For each \(q\in R\), require
\(q\equiv1\pmod3\) or odd order for base 2. Keep 7 in the support.
Then \(T>65\) excludes \(W\ge381/200\).

The seed restrictions remain valid since the simple seed parent
of 3 has residue 2 modulo 3 and even order. Apply the
[large-receiver deletion estimate](erdos1052-uncapped-terminal-tail.md#extra-large-receiving-primes-with-small-reciprocal-mass)
in the normalized forest. Its deficit is below \(1/175\), and the
retained forest omits 3 and has abundance below 1.182. Thus normalized
abundance is below \(1.182\cdot175/174\). Restore the seed factors
and multiply by \(1+2^{-a}\), using \(a\ge7,10,64\) for odd,
dyadic part two and high even phases respectively. The replay verifies
each resulting upper bound is below \(381/200\).

For exactly \(T=7^e>65\), the refined exclusion is
\(W(1-7^{-e})\ge2363/1250\). Indeed \(T\le2^a+1\) gives
\(A\ge W(1-1/T)\). The displayed criterion implies \(W\ge1.89\),
so the forced-chain gap bounds \(A<(8/5)\cdot1.1815\) when
\(a\equiv2\pmod4\). The other phases already exclude \(W\ge8/5\).
