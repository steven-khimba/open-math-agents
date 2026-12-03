# Square-class layers in the transported Fermat tree

Take a pure Fermat packet \(2^E+1\), \(E=2^t\), for an odd repeated
part \(3^e\). All ordinary seed and descendant primes are distinct,
and each has at most one ordinary supplier. Write \(w\) for the total
3-charge of the packet, counting the valuation of 3 in each shift.
In particular there are at most \(w\) positively charged vertices.

Use [exact seed transport](fermat-exact-seed-transport.md) at a root
\(r\) with complement \(P=(2^E+1)/r\). At a given descendant \(p_i\),
transport defines integers \(A_i,C_i\) with
\[
 2^E=A_i p_i-C_i,
 \qquad C_{i+1}=C_i+A_i,
 \qquad A_{i+1}=A_i\frac{p_i+1}{p_{i+1}}.
\]
Here \(A_0=P\), \(C_0=1\), and the last equation is evaluated along
any choice of ordinary child. In particular \(1\le C_i\le A_i\le2^{E-1}\),
\(C_i\equiv1\pmod P\), and \(\gcd(A_i,C_i)\) is a power of 2. At
positive depth \(v_2(C_i)=v_2(A_i)\), since \(p_i\) is odd and
\(v_2(A_i)<E\). The odd square class of \(C_i\) means the odd
squarefree kernel left after removing its dyadic factor.

## Unconditional square-class alternation below a charged root

For a charged root, \(r\equiv2\pmod3\) and \(2^E+1\equiv2\pmod3\),
so \(P\equiv1\pmod3\). Every positive-depth \(A_i\) is divisible by
3, because the root's shift contributes a positive charge. Therefore
\(C_i\equiv P+1\equiv2\pmod3\) at every positive depth. Writing
\(d_i=v_2(A_i)\) and \(c_i=C_i/2^{d_i}\), we obtain
\[
 c_i\equiv (-1)^{d_i+1}\pmod3.
\]
In particular every vertex at even dyadic transport depth has
nonsquare odd part. Its squarefree kernel contains an odd prime
\(2\pmod3\).

A neutral vertex all of whose ordinary children are neutral has odd
shift valuation, by reducing its shift equation modulo 3. Thus every
edge from such a vertex flips the dyadic-depth parity. At most
\(2(w-j_r)\) vertices below a charged root of charge \(j_r\) can fail
this rule, since each is charged itself or supplies a charged prime.
Ordinary suppliers are unique. On a descending path of \(n\) vertices
strictly below the charged root, this gives at least
\((n-1-2(w-j_r))/2\) nonsquare odd parts. More generally, in a subtree
strictly below that root with \(V\) internal vertices, there are at
least \((V-2(w-j_r))/2\) vertices at even dyadic depth. To see the
second assertion, send each regular internal even-depth vertex to
itself, and each regular internal odd-depth vertex to one child of
even depth. Each even-depth target has at most two preimages, itself
and its unique parent. Both bounds allow arbitrary branching and
arbitrary deeper leaves. They apply to the pure lanes of cores
\(3^{11},3^{13},3^{19}\), where the total charges are \(8,9,14\),
respectively.

The odd squareclass 3 is impossible anywhere in the entire packet.
It is impossible below a charged root because all its transported
constants are coprime to 3. If the root is neutral, its complement
contains a charged seed prime \(p\equiv2\pmod3\), since the full seed
is 2 modulo 3. A transported class 3 at that root would give
\(\bigl(\frac3p\bigr)=1\), from \(C_i\equiv1\pmod p\); this contradicts
quadratic reciprocity because every seed prime is \(1\pmod4\).

At the charged root's outgoing constant, the odd part is
\((P+1)/2\equiv1\pmod{24}\) for \(t\ge2\). Its squarefree odd kernel
is therefore also \(1\pmod{24}\), since an odd square coprime to 3 is
1 modulo 24. A negative folded immediate child forces this kernel to
be nonsquare by the [exact seed character](fermat-fork-signed-masks.md),
so the kernel is at least 73. In particular a kernel supported on
\(\{3,5,7\}\) forces the odd part to be square and forbids every
negative folded immediate child of this charged root.

## A simultaneous law for sibling rows

At any transported parent with parameters \(A,C\), put
\[
 D=C+A,\qquad L=2^E+D=A(p+1).
\]
Every ordinary child \(u\) of that parent has incoming constant \(D\)
and incoming multiplier \(A_u=L/u\). Its outgoing constant, common
to the next layer below it, is
\[
 D'_u=D+L/u.
\]
For different ordinary children \(u,v\), we have \(D'_u\equiv D\equiv
-2^E\pmod v\). Consequently the Legendre character of \(D'_u\) at
\(v\) is exactly \(\bigl(\frac{-1}v\bigr)\). In particular one negative
folded child \(v\equiv7\pmod8\) forces the odd part of *every other*
sibling's outgoing constant to be nonsquare. It also excludes class 3
on all those siblings if it is charged, since then \(\bigl(\frac3v\bigr)=1\).

This controls the rank of the whole immediate layer. Restrict to
children \(u_j\equiv7\pmod8\), and let \(S\) be the union of the
odd squarefree kernel supports of their outgoing constants. On the
matrix evaluating these classes at these children, every off-diagonal
entry is the negative character. If no evaluated child is itself in
\(S\), subtracting the all-ones matrix over \(\mathbb F_2\) leaves a
diagonal matrix. The number of positive diagonal characters is thus
at most \(|S|+1\). If some evaluated children are in \(S\), remove
their rows and columns first. Their primes occur in no other column,
by the exact off-diagonal congruence, so the remaining support size
falls by the number removed. The same bound on positive actual
diagonals follows. This bounds the number of such exceptional
characters in terms of union support even if the support grows, with
no uniform small-squareclass assumption.

At an odd-charge prime full Fermat seed, at least one ordinary child
\(v\) is \(3\pmod8\), by the [exact seed-complement
argument](fermat-fork-signed-masks.md). If a different child \(u\)
has odd shift valuation, its outgoing constant \(D'_u\) has even
2-valuation \(1+v_2(u+1)\). The off-diagonal character at \(v\) is
negative, so the odd part of \(D'_u\) is nonsquare. If \(v\) is charged,
it also excludes odd squareclass 3 there. For core \(3^{11}\) and
odd \(t\ge95\), all immediate children of the full Fermat prime are
neutral: their orders are \(2(2^t-1)\) after the [odd-exponent
reduction](fermat-exact-seed-transport.md), and the ordinary charge
cutoff is \(2^{95}\). All but at most seven of these children have no
charged child of their own, as the root spends one unit. Their
outgoing odd parts are therefore nonsquare. This does not assume a
bound on the number of these branches.

## Quantitative spacing of siblings with repeated square class

For any odd divisor \(\delta\) of \(D'_u\), we have \(\gcd(\delta,D)=1\),
since \(\gcd(D,L)\) is a power of 2. Multiplying \(D'_u\) by \(u\)
then gives the exact residue condition
\[
 u\equiv-LD^{-1}\pmod\delta.
\]
In particular the odd part of \(\gcd(D'_u,D'_v)\) divides \(u-v\),
including its multiplicities. Among children with a common odd
squarefree kernel \(\delta\) and a common folded sign at precision
\(h\), their labels lie in a single residue class modulo \(2^h\delta\).
Thus if there are \(m\) of them,
\[
 \log_2(p+1)\ 
 \ge (m-1)(h+\log_2\delta)+\log_2((m-1)!).
\]
Indeed their positive ordered labels after the first dominate the
positive multiples of the spacing \(2^h\delta\), and their product
divides the parent shift. This quantifies the real dyadic cost of
repeating an unknown square class, not merely a fixed class.

If two children \(u,v\) share even the *full* squareclass \(\delta\),
write \(D'_u=\delta a^2\), \(D'_v=\delta b^2\), with \(a,b>0\).
Any third child \(z\) divides either \(a-b\) or \(a+b\), because both
constants are congruent to \(D\ne0\pmod z\). The constants are
distinct, so \(a\ne b\). As \(D\le2A\le2L/u\) and similarly for
\(v\), this implies the uniform threshold
\[
 z\le a+b\le 2\sqrt{\frac{3L}{\delta\min(u,v)}}.
\]
A dominant sibling satisfying \(z^2>12L/Y\) thus forces pairwise
distinct full outgoing squareclasses among all other children at
least \(Y\). In any group of positive folded children those full
classes differ exactly when their odd classes differ, because every
such child has shift valuation 1 and hence the same outgoing
2-valuation.

## Persistent negative-side character rows

If a negative folded child \(q\equiv7\pmod8\) leaves a retained path
at some level, it divides all subsequent \(A_i\). Every subsequent
\(C_i\) is therefore \(-2^E\pmod q\), and its odd squareclass must be
a nonsquare at \(q\). These constraints accumulate, without any
assumption on the intervening forks. Consecutive transported constants
have coprime odd parts, since their difference is \(A_i\) and
\(\gcd(A_i,C_i)\) is a power of 2.

For a negative folded neutral Mersenne leaf \(q=2^k-1\) with prime
\(k>3\), the characters at \(3,5,7\) are easily read off. The first is
always negative. The second is positive exactly when \(k\equiv1\pmod4\),
and the third is negative exactly when \(k\equiv1\pmod3\). Thus the
four possible prime residue classes modulo 12 give all four rows for
the last two characters. If three different rows have been attached
along a path, any subsequent transported odd squareclass supported
on \(\{3,5,7\}\) would have to be 3, since all three rows must evaluate
to the negative sign. This is impossible by the pure Fermat
squareclass-3 exclusion. The same three rows at a single parent force
all other siblings' outgoing transport classes outside that support.

In a charged component a single negative Mersenne leaf with
\(k\equiv5\pmod{12}\) already forces this escape, since the 5 and 7
characters there are both positive and 3 cannot occur. A leaf of
class 1 forces every later supported odd squareclass to contain 7,
and class 11 similarly forces it to contain 5. Neither permits two
consecutive supported constants, by their odd coprimality. Class 7
permits 5 or 7, and the depth parity modulo 3 forces these to
alternate along neutral odd shifts if the small-support assumption
persists. Such a path demands both squareclasses globally. Since
5 and 7 each have negative total Jacobi symbol at the seed, its root
would have to be the sole nonresidue seed prime for each of 5 and 7,
in addition to being the sole charged seed root for 3 if that is
otherwise known. These are restrictions on repeated branching and
transport supports, not an assumption that bounded squareclasses
must persist in an arbitrary packet.

## Charge inheritance and the neutral-prefix alternative

The parity formula after a charged seed root in fact holds after the
first charged vertex on *any* path. If \(p_i\equiv-1\pmod3\) is the
first charged vertex then \(A_i\) is prime to 3, and
\(C_{i+1}=A_i(p_i+1)-2^E\equiv-1\pmod3\). From then on 3 divides
all subsequent \(A\)'s, so this residue freezes. Consequently the
nonsquare density argument applies to the whole descendant basin of
any charged vertex, even in a neutral seed component. With no prior
charge, along neutral edges \(A_i\) alternates between its two nonzero
residues modulo 3 and \(C_i\) alternates between 0 and 1 modulo 3.
This follows from \(A_{i+1}/A_i=(p_i+1)/p_{i+1}\equiv-1\pmod3\).

Consider a path segment of neutral vertices before any charge enters
\(A_i\), with all labels above 7. Let \(m\) be the number of its
positions where \(3\mid C_i\), let \(G\) count the positions where
\(v_3(C_i)=1\), and let \(L\) count edges whose actual multiplier
\(M_i=(p_i+1)/p_{i+1}\) is at least 32. The 3-divisible positions
occur at every other index. If two successive ones \(i,i+2\) are both
divisible by 9, then
\[
 0\equiv C_{i+2}-C_i=A_i(1+M_i)\pmod9,
\]
so \(M_i\equiv-1\pmod9\). The only smaller multipliers below 32 with
this congruence are 8 and 26. The latter requires an ordinary side
prime 13, unavailable in the three cores. In cores \(3^{13},3^{19}\)
that prime is already in the core. For \(3^{11}\) it would supply
ordinary 7 again.

A small multiplier below 32 that has any ordinary side prime uses
a side prime below 16. Once 7 and 13 are excluded, such steps use
5 or 11, and each occurs at most once by supplier uniqueness. Write
\(s\) for their number, at most 2, 1, and 0 in cores
\(3^{11},3^{13},3^{19}\), respectively, according to which labels
already lie in their cores. Splitting at these edges and the \(L\)
large edges gives at most \(L+s+1\) pure segments of gaps 1 and 3.
Each has at most six gap-3 steps by the
[modulo 5 and 7 transition calculation](local-multiplier-terminal-geometry.md).
The number of indices with \(M_i\equiv-1\pmod9\) is therefore at most
\(7L+6s+6\). Among the \(m-1\) pairs of successive 3-divisible
positions, at most \(2G\) include one with valuation exactly 1.
Consequently
\[
 G\ge\frac{m-7L-6s-7}{2}.
\]
Every counted odd squarefree kernel contains 3 and at least one other
odd prime, by the packet-wide squareclass-3 exclusion. More precisely
the product of those other squarefree prime factors is a nonsquare
at every charged seed prime in the complement. This follows by
removing the factor 3 from \(C_i\equiv1\) at such a prime.

For a real-growth form, if the path has \(n\) edges and
\(B=\log_2(p_{\rm start}/p_{\rm end})\), then
\(\sum_i\log_2 M_i<B+1\) by telescoping the vertex gains, whereas
\(\sum_i\log_2M_i\ge n+4L\). Thus a nearly unit growth rate
\(B\le(1+\epsilon)n\) for \(\epsilon<2/7\) forces
\(G\ge(1/4-7\epsilon/8)n-O(1)\). Large side arities are allowed
and are counted by the actual multipliers rather than by a branch
size cap.

## Escaping the classes 3, 5 and 7 at a neutral unit stretch

In a precharge unit stretch, write \(C_i=T+A2^i\) relative to its
first position. Here \(A\) is prime to 3 and \(T\equiv-2^E\pmod3\),
so \(T\) is also a unit modulo 3. Modulo 9 there is exactly one
position class modulo 6 where \(C_i\equiv0\), since 2 generates the
units modulo 9. Two other index classes modulo 6, of the same parity
and different residues modulo 3, give valuation exactly 1 at 3.
Therefore every twelve consecutive positions contain four with
\(v_3(C_i)=1\).

Divisibility by 5 is possible on at most one progression modulo 4,
and divisibility by 7 on at most one progression modulo 3. This
follows from the displayed form for \(C_i\) and odd coprimality of
\(T,A\), since the respective orders of 2 are 4 and 3. The 5
progression covers at most one of the two occurrences in each of
the two relevant modulo-3 classes. The 7 progression covers at most
one entire modulo-3 class. Thus at least one of the four positions
with \(v_3(C_i)=1\) is divisible by neither 5 nor 7. Its squareclass
contains 3 and a prime at least 11, by the squareclass-3 exclusion.
This gives the unconditional density of at least one such constant
in every complete block of twelve neutral unit positions with no
prior charge.

This also extends to near-unit real growth. Cut a neutral precharge
path of \(n\) edges at each nonunit multiplier. Such a multiplier is
at least 8, since it is even and is 2 modulo 3. The number of cuts
is at most \((B+1-n)/2\). The complete length-twelve blocks in the
unit stretches total at least \(n/12-(11/24)(B+1-n)-O(1)\). In
particular if \(B\le(1+\epsilon)n\), with fixed \(\epsilon<2/11\),
there are at least \((1/12-11\epsilon/24)n-O(1)\) constants whose
squareclass contains 3 and another prime at least 11, without any
assumption on the rest of the relevant subtree.

## Escaping the same support below a charge

On a path after a charge has entered \(A_i\), suppose the retained
path vertices are neutral and every off-path child on the segment is
a neutral Mersenne leaf. The local shift valuations are all odd.
After the first such side leaf is attached, no three consecutive
transported odd squareclasses can all be supported on \(\{3,5,7\}\).
This does not require the side exponents to occupy different residue
classes, or require any bound on local gaps or arity.

Indeed, a side leaf of exponent 1 or 11 modulo 12 forces a common
factor 7 or 5 in all later supported classes, respectively, and so
forbids two consecutive ones. Class 5 modulo 12 forbids even one.
The only remaining possibility for a three-constant block is that
all previously attached side leaves have exponents 7 modulo 12,
and the supported classes alternate 5 and 7, by the parity relation
modulo 3. A leaf of a different exponent class at the first
transition would already forbid having both 5 and 7 on the last
two constants.

Let \(U_i=A_i/2^{d_i}\). For a transition of odd valuation \(b_i\),
\(2^{b_i}c_{i+1}=c_i+U_i\). If the squareclasses go from 5 to 7, this
makes \((U_i/7)=+1\), because \(-5\) is a square modulo 7. For 7 to
5 it makes \((U_i/7)=-1\), because 5 is a nonsquare and 2 a square
modulo 7. The square factors at the class-5 vertex are coprime to
7 by adjacent coprimality. On the other hand, the odd multiplier
\(U_{i+1}/U_i\) is the product of the leaves added at the first
transition, as the path vertex is neutral. All have exponent 7
modulo 12 and therefore each is 1 modulo 7. The character of \(U_i\)
cannot change, a contradiction. This proves the claimed density of
at least one out-of-support squareclass in every three consecutive
positions on such a segment after its first side leaf.

## Private prime factors in short real-height windows

For two vertices \(p_i\) and \(p_j\) on a path with \(i<j\), set
\(M_h=(p_h+1)/p_{h+1}\). Iterating exact transport gives
\[
 C_j-C_i=A_i(1+M_i+M_iM_{i+1}+\cdots+M_i\cdots M_{j-2}).
\]
Any common odd divisor of \(C_i,C_j\) is coprime to \(A_i\) and
therefore divides the parenthesis. Since every \(M_h\ge2\), the
parenthesis is strictly less than \(\prod_{h=i}^{j-1}M_h\). Telescoping
that last product and using the upper bound 2 for the forest gain
shows that every shared odd prime factor is less than \(2p_i/p_j\).
For unit stretches this recovers the sharper divisor bound
\(2^{j-i}-1\), and the order for 2 at a shared prime must divide the
index difference.

For roots with \(\log_2r\le(1-\eta)E\), for fixed \(\eta>0\), the
[transported smoothness obstruction](fermat-exact-seed-transport.md)
provides a bound \(Y(E)\to\infty\), chosen sufficiently slowly, such
that every positive-depth transported constant has an odd prime
factor greater than \(Y(E)\). This follows by applying the theorem
to the finitely many primes up to each fixed cutoff and taking an
increasing diagonal sequence of cutoffs. On any path segment in
one of these components with total label drop less than
\(\log_2Y(E)-1\) bits, each transported constant consequently has a
large prime factor absent from all other transported constants in
that segment. This applies to arbitrary side branching and does not
assume unit shifts. Likewise, siblings in any interval of width less
than \(Y(E)\) have pairwise private large primes in their outgoing
constants, by the sibling gcd bound. For an outgoing constant at a
leaf the same smoothness proof applies: it is still 1 modulo \(P\)
and at most \(2A_i\le2^E\), even though no child uses it. These are
assertions about prime divisors, which need not occur to odd
multiplicity.
