# A global mod-15 signature in the odd simple-five branch

Consider the threshold-nine branch in which the binary exponent `a` is odd
and the exact stopped complement is

\[
 R=\{3^2,5\},
\]

with the row at base 5 simple.  Let `G` be the union of the complete binary
simple forest and the threshold-nine stopped closure.  Then every odd row
outside `R` belongs to `G`.

The exact complement classification implies a phase signature for the whole
of `G`, not just for a selected seed layer or a bounded subclosure.  The
same residue-ratio mechanism was previously used for the particular
`a=55` residual system after removing a fixed terminal block; the point here
is that the result follows from the exact complement itself, with no
additional high terminal-core hypothesis, and all four admissible odd phases
are covered.  If
`n_r` denotes the number of physical rows `x=p^e` in `G` with
`x = r (mod 15)`, then

\[
\boxed{
\begin{array}{c|c|c}
a\pmod {12}&n_7\pmod2&n_1+3n_{13}\pmod4\\ \hline
1&0&0\\
5&1&2\\
7&1&1\\
11&0&3
\end{array}}
\tag{1}
\]

In particular,

\[
 a\equiv5,7\pmod {12}
 \quad\Longrightarrow\quad
 \text{some physical row of }G\text{ is }7\pmod {15}.       \tag{2}
\]

Such a row has odd exponent, its prime base is `1 mod 3`, and its prime
power is `2 mod 5`.  Formula (1) is unconditional inside the stated exact
branch.  It does not bound `a`; the allowed residue classes contain
arbitrarily large prime powers and simple rows.

## The high system is closed away from the binary origin

The pair `3^2,5` has successors

\[
 3^2+1=2\cdot5,
 \qquad
 5+1=2\cdot3.
\tag{3}
\]

It therefore spends one of the two receiving copies at base 3 internally.
The stopped-complement theorem says that the binary origin and the rows of
`G` supply exactly one further copy.  Since `a` is odd and this branch forces
`3` not to divide `a`, LTE gives

\[
 v_3(2^a+1)=1.                                      \tag{4}
\]

Thus the binary origin's factor 3 is the unique exterior input occurrence
to the row `3^2`, and no
physical row of `G` has successor divisible by 3.  The simple column at 5
is already supplied by `3^2`, so no row of `G` has successor divisible by
5 either.  Also `5` does not divide `2^a+1`, because `a` is odd.

Put

\[
 S={2^a+1\over3}.                                    \tag{5}
\]

After the factor 3 is directed into `R`, every other binary-origin factor
enters `G`.  The set `G` has no odd exterior output.  The two rows in `R`
have total dyadic cost two, while all odd rows have total cost `a+1`.
Hence `G` has cost `a-1` and its exact cut identity is

\[
 \boxed{
 S\prod_{x\in G}(x+1)=2^{a-1}\prod_{x\in G}x.
 }
\tag{6}
\]

This is the global input/output identity used below.  No disjointness of
selected paths, SCC assumption, or bound on the number of rows is needed.

## The three possible row residues

For every `x in G`, the absence of 3 and 5 from `x+1` gives

\[
 x\equiv1\pmod3,
 \qquad
 x\not\equiv-1\pmod5.
\]

As `x` is coprime to 15,

\[
 \boxed{x\pmod {15}\in\{1,7,13\}.}                 \tag{7}
\]

The corresponding abundance factors in the unit group modulo 15 are

\[
 {x+1\over x}\equiv
 \begin{cases}
 2,&x\equiv1,\\
 14=-1,&x\equiv7,\\
 8=2^3,&x\equiv13.
 \end{cases}                                        \tag{8}
\]

The denominators are invertible modulo 15.  Reducing (6) therefore gives

\[
 (-1)^{n_7}2^{n_1+3n_{13}}
 \equiv 2^{a-1}S^{-1}\pmod {15}.                    \tag{9}
\]

Because `a` is odd and `3` does not divide `a`, its residue modulo 12 is
one of `1,5,7,11`.  Division in (5) is evaluated modulo 15 by first
computing the numerator modulo 45.  The four cases are

\[
\begin{array}{c|c|c}
a\pmod {12}&S\pmod {15}&2^{a-1}S^{-1}\pmod {15}\\ \hline
1&1&1=2^0\\
5&11&11=-2^2\\
7&13&13=-2^1\\
11&8&8=2^3.
\end{array}                                         \tag{10}
\]

The eight units modulo 15 decompose uniquely as
`(-1)^epsilon 2^k`, with `epsilon in {0,1}` and `k mod 4`.
Comparing (9) with (10) proves (1).

Finally, a row `x=p^e` congruent to 7 modulo 15 is `1 mod 3` and `2 mod 5`.
The exponent `e` cannot be even, because an even power modulo 5 is `1` or
`4`.  Thus `e` is odd, and then `p` itself is `1 mod 3`.  This proves the
last assertion following (2).

## The rooted descendant consequence

Assume `a=5` or `7 mod 12`, and choose one of the forced physical rows
`x=7 mod 15`.  If this row is repeated, (2) has already forced a repeated
row in the specified residue class.  Suppose instead that `x` is simple,
so `x` is its prime base.

Follow all odd physical recipients below `x`.  A simple receiving column
has capacity one, so two simple branches cannot merge at another simple
row.  An all-simple directed cycle is also impossible by strict descent:
if a simple prime `q` divides `p+1` for another simple prime `p`, then
`q< p` (the complementary factor is even and at least two).  Finiteness
therefore gives the alternatives:

1. the descendant closure reaches a repeated row, necessarily a high row
   of `U_9`; or
2. every descendant is simple and the closure ends at one or more simple
   Mersenne terminals.

The topology in this alternative is not new: it is the existing
terminal-or-repeated-cycle argument applied at the forced anchor.  In the
second case, however, the anchor fixes the cost exactly.  Let `K_x` be `x`
and all its simple descendants, and let `C_x` be their total dyadic cost.
The unique exterior input to `K_x` is the single column occurrence at `x`,
and there is no odd exterior output.  Cancelling its internal simple edges
gives

\[
 x A_{K_x}=2^{C_x}.                                  \tag{11}
\]

As `K_x` is a nonempty proper collection of odd rows,

\[
 1<A_{K_x}<\frac{2^{a+1}}{2^a+1}<2.
\]

Since `x` is odd, (11) has the unique solution

\[
 \boxed{C_x=\lceil\log_2x\rceil.}                   \tag{12}
\]

Every terminal in this pure closure is `2^c-1`.  Its exponent `c` is prime,
and `c=2` would give the unavailable row at base 3.  Hence `c` is an odd
prime and each terminal costs at least three.  Formula (12), rather than
that constant lower bound, is the useful added consequence: a large forced
simple row consumes its full bit length in a disjoint pure descendant tree.
The identity `C=ceil(log_2(I/O))` is the standard component budget identity;
the new point is only its application to the phase-forced residue-7 anchor.

There is no contradiction from this exact cost.  The physical prime chain

\[
 487+1=2^3\cdot61,
 \qquad61+1=2\cdot31,
 \qquad31+1=2^5                                      \tag{13}
\]

avoids successor factors 3 and 5, begins at `487=7 mod 15`, and has total
cost `3+1+5=9=ceil(log_2 487)`.  It is an exact local simple tree, not a
unitary perfect number or proof that the required incoming column at 487
can occur in the relevant binary phase.  It shows that the pure-terminal
escape and the equality in (12) are physically realisable.  The residue
condition also gives no direct cost bound when the forced row is repeated:
for example `37^5=7 mod 15` and `v_2(37^5+1)=1`.

## Scope and obstruction

The result genuinely uses the exact threshold-nine complement: it needs
the binary origin to be the unique exterior supplier of 3 and the row
`3^2` to be the unique supplier of the simple column at 5.  It does not
apply unchanged to even `a` or to the repeated-five singleton branch.

The signature advances the global high-seed reduction by forcing a
specific physical residue class in half of the admissible odd phases,
regardless of the number, depth, overlap, or SCC structure of the high
closure.  It is nevertheless only a necessary condition.  A row
congruent to 7 modulo 15 can be a simple terminal such as 7, a nonterminal
simple row with the exact-cost escape (12), or a repeated odd power.
Excluding all three possibilities would require further physical successor
information.

[`erdos1052-x9-odd-simple-five-mod15-replay.py`](erdos1052-x9-odd-simple-five-mod15-replay.py)
checks the four phase residues, the unit decomposition, and the row-factor
table exhaustively modulo 15.  It is arithmetic evidence for the displayed
finite congruences, not a proof of the threshold-nine classification used
as input.
