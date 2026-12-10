# Two-arm probe: a common seed and common output do not collide (2026-12-10)

The bounded-boundary escape left by
`erdos1052-uniform-bound-gap-audit-2026-12-10.md` has two increasingly long
simple arms.  A natural local finish would try to couple both ends: require
both roots to divide the same binary seed and both terminals to pay the same
repeated odd base.  This probe gives an exact counterexample already at two
rows per arm.

Replay:

```text
python3 research/erdos1052/erdos1052-two-arm-common-three-seed-replay.py
```

## The exact fragment

Take a binary exponent `a` congruent to 63 modulo 126.  There are two
disjoint pure unary arms

\[
 19\longrightarrow5\longrightarrow3,
 \qquad
 43\longrightarrow11\longrightarrow3.                \tag{1}
\]

The successor identities are

\[
 19+1=2^2\cdot5,\quad5+1=2\cdot3,
\]
\[
 43+1=2^2\cdot11,\quad11+1=2^2\cdot3.                \tag{2}
\]

All four displayed row bases are prime.  The shared seed supplies both roots:

\[
 2^{63}\equiv-1\pmod {19},
 \qquad 2^{63}\equiv-1\pmod {43}.                    \tag{3}
\]

The replay checks both roots occur with valuation exactly one in
`2^63+1`, so they can be simple seed roots.  The simple columns 5 and 11
also have their unique displayed suppliers.  Both terminals then supply one
copy of 3, which is capacity-compatible when 3 is repeated to exponent at
least five: the complete seed factorisation is

\[
 2^{63}+1=3^3\cdot19\cdot43\cdot5419\cdot77158673929,
\]

so the seed and the two terminals together demand five copies of 3.

The order data explain the joint phase.  The orders of 2 modulo 19 and 43
are 18 and 14, so the two seed conditions are

\[
 a\equiv9\pmod {18},\qquad a\equiv7\pmod {14}.
\]

They are compatible and have the least positive common solution `a=63`
modulo `lcm(18,14)=126`.  Thus this progression is the complete set of
binary phases which can supply both roots.

## Search scope

The replay independently enumerates every two-row pure arm of the form

\[
 t=3\cdot2^c-1,\qquad r=t\cdot2^d-1
\]

with `1<=c<=40` and `1<=d<=12`, retaining prime `t,r` for which
`2^a == -1 (mod r)` is possible.  It then applies the exact CRT compatibility
condition to every disjoint pair.  The pair in (1) is recovered rather than
inserted as the only search candidate.

## What this rules out

There is no local contradiction from combining all of the following:

1. two disjoint pure power-of-two unary arms;
2. two simple roots supplied by one binary seed;
3. exact valuation one at both seed roots;
4. one copy sent from each terminal to the same repeated base 3; and
5. the full binary-seed factorisation, with receiver capacity `e_3>=5`.

This is stronger than testing the seed order or the common receiver in
isolation.  It shows that those two endpoint couplings can coexist exactly.

## Full seed closure gives a genuine special-case obstruction

The complementary factors do add a rigorous global restriction.  Since every
common phase is `a=63(2k+1)`, the factorisation of `2^63+1` divides every
corresponding seed.  Equivalently, 2 has orders 42 and 126 at the two
complementary primes, with minus-one phases 21 and 63.  Both also obey

\[
 5419\equiv77158673929\equiv-1\pmod5.                 \tag{4}
\]

The row at 19 already supplies the single copy required by the simple column
5.  If either complementary seed factor had odd exponent `e` in the unitary
perfect number, its successor would also satisfy

\[
 q^e+1\equiv0\pmod5,
\]

giving a second incoming copy at 5.  This is impossible.  Both 5419 and
77158673929 must therefore have positive even exponent.  They are distinct
repeated bases, in addition to the already repeated base 3.

Consequently:

> No unitary perfect number with at most two repeated odd bases can contain
> the two pure arms (1) at any binary phase which supplies both roots.

More precisely, any global realization of this selected fragment forces at
least the three repeated bases
`{3,5419,77158673929}`, with even exponent at the last two.  The replay checks
the seed factorisation, distinctness and the two congruences (4).

The fragment is not a unitary perfect number.  Although all seed factors are
listed and their parity consequence is used, the descendant forests of 5419
and 77158673929 at even exponent, the successor of the repeated `3^e` row,
all other external columns, and the global abundance equation are omitted.
Existing fixed-seed
finiteness results use precisely such complementary closure and abundance
information, so this counterexample does not conflict with them.

## Consequence for the two-arm programme

A successful simultaneous theorem must use a genuinely global condition.
The smallest missing candidates are:

* closure of the complementary cofactor of `2^a+1`;
* the full successor closure of the common repeated receiver; or
* an abundance or collision identity incorporating both omitted systems.

Shared seed phase plus common repeated output is insufficient by itself, even
with pure arms and exact simple-column multiplicities.  Full seed closure
does, however, exclude this exact geometry when there are at most two
repeated odd bases and forces two large even-exponent repeated bases in every
remaining realization.
