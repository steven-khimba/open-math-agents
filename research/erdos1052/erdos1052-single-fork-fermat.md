# A single fork at a Fermat seed with fixed transfer

Let \(D\) be the fixed odd binary transfer of a unitary perfect
number and suppose \(3\nmid D\). Consider the branch where the binary
exponent \(a=v_2(n)\) is a power of two. Suppose the binary simple
forest has at most one fork, and that this fork has exactly two
simple children. If
\[
 3\nmid\operatorname{ord}_q(2)\qquad\text{for every prime }q\mid D,
\]
there are only finitely many solutions in this branch. Other binary
seed roots are allowed, with no bound on their number. Repeated
output may occur anywhere in the binary forest. The order hypothesis
holds, for example, if every prime divisor of \(D\) is \(2\bmod3\).

A separate conclusion covers every fixed \(D\) coprime to 3 when
there is one binary seed root and at most four terminals, provided
that the paths immediately below the fork have no internal repeated
outputs. Their terminals can still supply repeated bases and the
fork can itself have arbitrary repeated output within the fixed
transfer budget.

## The fork is at a seed root and has a simple child 3

Suppose \(a\to\infty\) along powers of two. Every prime of
\(2^a+1\) has order \(2a\) for 2, so no such prime can be among
the fixed prime divisors of \(D\). The seed thus consists entirely
of distinct simple roots, all growing and \(1\bmod4\). Also the
seed is \(2\bmod3\), so at least one root \(P\) is \(2\bmod3\).
Its factor 3 in \(P+1\) cannot be transferred to a repeated base,
because \(3\nmid D\). It therefore supplies the simple child 3.
That child is a terminal, with successor 4. The cost at \(P\) is
one. If its only simple child were 3, then \(P=6m-1\) with
\(m\mid D\), contradicting that \(P\) grows. This makes \(P\)
the unique fork, at a seed root.

If the fork has two children, call the other child \(x\). Its whole
subtree is unary and
\[
 P+1=6m x,\qquad m\mid D,
\]
for the repeated output \(m\) of the fork. The order of 2 modulo
\(P\) gives \(P\equiv1\pmod{2a}\). Hence \(x\equiv1/(3m)\pmod a\),
with growing dyadic precision since \(a\) is a power of two.

## A rational reverse reference with denominator divisible by 3

Start the reverse reference at \(x\) with rational value \(1/(3m)\).
This uses the [reverse-reference recurrence](erdos1052-one-terminal-chain.md#unary-paths-from-a-fermat-seed).
At a node \(p\) with current reference \(n/d\equiv p\pmod{2^R}\),
where \(0<n<d\) and \(n,d\) are odd and coprime, the actual cost is
\(u=v_2(n+d)\) whenever \(R>v_2(n+d)\). Across the next downward
edge, if its repeated output is \(m'\), the new reference is
\((n+d)/(2^u d m')\), reduced. In the present arm the reduced
denominator always divides \(3D\), and its 3-adic valuation stays
exactly one: no \(m'\) is divisible by 3, while \(n+d\) is prime to
3. This also keeps the reference strictly between zero and one.
The predicted cost is uniformly bounded because \(n+d<2d\le6D\).

During a run with no repeated outputs the denominator stays \(d\).
Let \(L=\operatorname{ord}_d(2)\). For each prime power
\(q^j\mid d\) with \(q\ne3\), its order divides
\(q^{j-1}\operatorname{ord}_q(2)\), so is prime to 3. At 3 the
prime-power exponent is exactly one and the order is two. Thus
\(3\nmid L\) and \(L\) is even. By lifting at 3 the integer
\[
 C=\frac{n(2^L-1)}d
\]
is prime to 3. Its \(L\)-bit word begins with a low one and repeats
in the 2-adic expansion of \(-n/d=C/(1-2^L)\). Hence, if the
pure run and the available precision permit two full periods,
there are prime vertices at reverse costs \(0,L,2L\). The map
between these vertices is \(z\mapsto(z+C)/2^L\), since the
reverse shift over each period is exactly \(C\). Modulo 3 this
adds a nonzero residue, so one of these three primes is 3. But
3 is the other simple child of the fork and cannot occur in this arm.

The possible denominators and periods are bounded in terms of \(D\).
While sufficient precision remains, each pure run therefore has
bounded total cost. The arm has at most \(\Omega(D)\) edges with
nontrivial repeated output, each with bounded cost by the same
reference test. More explicitly take \(U=1+\lfloor\log_2(6D)\rfloor\)
and the maximum \(L_*\) of the periods for the allowed denominators.
If the first downward prefix were to exceed
\((\Omega(D)+1)(2L_*+U)+\Omega(D)U\) in cost, one of its pure runs
would have crossed reverse cost \(2L_*\), contradicting the preceding
argument. The extra \(U\) per run allows an incomplete last gap.
For all sufficiently large \(a\), the available precision exceeds
this bound plus \(2L_*+2U\), so exhaustion of precision cannot halt
the argument. At the terminal the same reference bounds its
dyadic cost, and its odd successor product divides \(D\). The
terminal prime is bounded, so reversing the bounded path bounds
\(x\) and hence \(P\). This contradicts the growing order \(2a\).

## The same argument with any fixed simple sibling prime

The high-congruence argument does not require the fork to be a seed
root. Suppose a fork \(P\) has one child \(x\) heading a unary arm
and all its other simple children are drawn from a fixed finite set.
Let \(U\) be their product, and fix one sibling prime \(r\mid U\).
If the fork is \(1\bmod 2^s\) for growing \(s\), its cost is one
and the arm starts with reference \(1/(mU)\) and precision \(s-1\),
where \(m\mid D\) is the fork's repeated output. The sibling \(r\)
is simple, so it cannot divide \(D\) or occur later in the unary
arm. Its valuation in the reference denominator stays one.

Assume \(v_r(2^{\operatorname{ord}_r(2)}-1)=1\), and that
\(r\nmid\operatorname{ord}_q(2)\) for each other prime \(q\mid UD\).
Every period \(L\) from the reference denominator is then prime to
\(r\). Lifting at \(r\) makes \(C=n(2^L-1)/d\) a unit modulo \(r\),
and the period map adds that unit since \(2^L\equiv1\pmod r\).
At most \(r-1\) full periods force a vertex divisible by \(r\),
which cannot lie in the arm. The same bounded-charge and precision
argument applies with denominators dividing \(UD\) and the threshold
\((r-1)L\) in place of \(2L\). Thus such a fork cannot have growing
precision \(s\) at fixed transfer. This applies independently of
the shape of the rest of the binary forest.

## One Fermat seed root and at most four terminals

If the binary seed has one simple root in an unbounded Fermat
family, it is \(P=2^a+1\). Its unique fork has cost one and one child
3 by the argument above. Write its other children as \(x_1,\ldots,x_t\),
with \(1\le t\le3\). Because the fork is unique, these children head
unary paths. With \(m\mid D\) the repeated output of the fork,
\[
 3m\prod_{i=1}^{t}x_i=2^{a-1}+1.
\]
If no internal row on those paths supplies repeated output, the
paths are pure from the odd parts of their terminal successors.
These positive odd anchors divide \(D\) and hence range over a
finite set. The one-root assertion, the
[two-root theorem](erdos1052-fixed-seed-odd-anchors.md), and the
[three-root theorem](erdos1052-three-root-uniform.md#every-fixed-odd-seed-and-arbitrary-odd-anchors)
therefore bound \(a-1\) for each fixed choice. No order restriction
on the primes of \(D\) is needed in this second case.

In both cases, a bound on \(a\) leaves a finite set of solutions at
fixed transfer by the
[residual enumeration](erdos1052-compressed-suppliers.md#fixing-the-binary-transfer-makes-the-other-groups-finite).

## Transfers without a Fermat divisor

If the binary seed has one simple root in an unbounded family, its
equation is \(D_0P=2^a+1\) with \(D_0\mid D\). Write \(a=bm\) with
\(b\) a power of two and \(m\) odd. If \(m>1\) and \(b\) grows,
\(2^b+1\) and the complementary quotient are both larger than
\(D_0\) eventually. This is impossible with just one prime copy
\(P\) outside \(D_0\). If \(b\) is fixed and composite \(m\) grows,
its largest proper divisor \(d\ge\sqrt m\) gives the same split
using \(2^{bd}+1\). Thus an unbounded family outside the Fermat
exponent branch must have fixed \(b\) and growing prime \(m\).
Then the fixed factor \(2^b+1\) divides \(D_0\), since it cannot
contain the growing prime \(P\).

Consequently, any fixed \(D\) with no Fermat divisor greater than
one has only finitely many solutions with one simple seed root,
one fork of degree at most four, and pure child arms below the
fork. Indeed 3 is a Fermat value, so the Fermat exponent case
above applies. This includes powers of any non-Fermat prime.
It also gives finiteness for every fixed prime transfer under the
same forest hypothesis: if the prime transfer is itself a Fermat
value, the [Fermat-transfer bound](erdos1052-direct-fermat-pure-forest.md)
or the small-transfer checks handle it directly.

## The numerator-one kernel at any binary exponent

There is a separate finiteness case without the power-of-two condition
on \(a\) or the requirement \(3\nmid D\). Suppose the binary forest is
a single tree with one fork of degree at most three, and the arms
below the fork have no internal repeated output. As in the
[fork kernel identity](erdos1052-fork-and-layer-bounds.md#a-short-trunk-with-two-terminal-primes),
write the child product as \(Y=\prod_i x_i\), the cumulative dyadic
cost through the fork and trunk as \(S\), and the reduced kernel as
\(dY=2^{a-S}+k\). The identity at a fork of degree three is the same:
the abundance prior to the fork has denominator \(Y\), and
the fork recurrence uses the abstract head \(Y\).

If the kernel numerator \(k\) is one, the one-, two-, and three-root
theorems bound \(a-S\) and all the children \(x_i\). They apply to
\(dY=2^{a-S}+1\) because \(d\mid D\) and the terminal odd anchors also
divide \(D\). The exponent \(a-S\) is positive, as the equation has an
odd integer on the left. This leaves only finitely many abstract
heads \(Y\). From each fixed \(Y\), the fork and its upper trunk form
a single path of steps \(p\mapsto2^u m p-1\) with total odd multiplier
bounded by \(D\). Its prime endpoint \(P\) satisfies
\(D_0P=2^a+1\), with direct repeated factor \(D_0\mid D\). Thus the
[charged one-root theorem](erdos1052-charged-root-factorization.md#a-single-root-at-fixed-multiplier)
bounds \(a\) directly. This handles arbitrarily long upper trunks
and does not require the transfer primes to be non-Wieferich.

The remaining fixed-dyadic-part prime-index branch can still have a
kernel numerator greater than one or internal charges on moving
child arms.

## A perfect-power kernel with moving charged child arms

The [charged single-root theorem](erdos1052-charged-root-factorization.md#a-single-root-at-fixed-multiplier)
also gives finiteness for \(EP=2^n+u\) for any fixed positive odd
\(E,u\), with fixed odd anchor and bounded odd multiplier product.
In its proof the normalised endpoint converges to a rational target
strictly from above, now with additive correction \(u/(E2^S)\) in
place of \(1/(E2^S)\). A first unbounded step still approaches its
limit strictly from below. If every fixed prefix stabilises instead,
the limiting pure tail is still rational and eventually periodic.
Thus both contradictions are unchanged.

Return to the single-tree fork identity \(dY=2^{a-S}+k\), and
suppose \(k=u^t>1\) for some odd \(t>1\) dividing \(n=a-S\). If the
fork has **two children**, this case is finite even with arbitrary
internal repeated outputs on the child arms. The same holds for
**three children when \(t\) is composite**. To see it, fix \(k,d,u,t\)
along a subsequence and suppose \(n\) grows. Then \(X=2^{n/t}\) grows.
For two children the two factors
\[
 X+u,\qquad \frac{X^t+u^t}{X+u}
\]
both grow. For three children write \(t=rs\) with odd \(r,s>1\),
and split into the three growing factors
\[
 X+u,\qquad \frac{X^r+u^r}{X+u},\qquad
 \frac{X^t+u^t}{X^r+u^r}.
\]
The factor count equals the number of child prime copies, so
each factor contains exactly one child copy after allocating the
fixed factor \(d\). In particular \(X+u=EP\) for one child endpoint
\(P\) and some \(E\mid d\). That endpoint comes from a unary arm
with bounded odd multiplier product, and the positive-intercept
single-root theorem makes this impossible as \(n/t\) grows.

If \(n\) stays bounded, then so do \(Y\) and all the children.
The upper path to the seed root is again a charged unary path
starting from the fixed odd anchor \(Y\), so the charged single-root
theorem bounds \(a\). This perfect-power argument allows any
fixed transfer and does not require the transfer primes to be
non-Wieferich.

For three children, one can also take \(t\) prime if some prime
\(q\mid u\) has even order for 2. In this case the two-factor split
still has a factor containing only one child copy. The first factor
is ruled out as above. For the other, fix \(E\mid d\) and consider
\[
 EP=Q=\frac{X^t+u^t}{X+u},\qquad X=2^B,
\]
with \(B\to\infty\). This quotient is asymptotic to
\(2^{(t-1)B}\). Apply the
[single-root layer argument](erdos1052-charged-layer-count.md#a-single-root-cannot-absorb-a-growing-layer)
up to the point where it leaves the exceptional anchor 1. Its
normalised rational-limit argument depends only on the indicated
asymptotic, and shows that the path must be pure from anchor 1,
\(E=1\), and its total cost is \((t-1)B\) on a subsequence.

The exact shift \(X^{t-1}-Q\) has first two base-\(X\) digits
\(u-1\) and \(X-u^2\) for sufficiently large \(X\), by the
alternating geometric expansion. The first bit of the second
block is therefore a marker at forward cost \(B+1\). Its vertex
is \(2^{B+1}-(2u-1)\), since the first block and this first bit give
shift prefix \(2(u-1)+1\). It is followed by \(B-O_u(1)\)
unit steps from the leading ones of \(X-u^2\). Modulo \(q\), its
shifted value \(p-1\) is \(2^{B+1}\). Unit steps double this
residue, and an even order of 2 makes one of those residues
\(-1\), producing a multiple of \(q\) beyond \(q\). This
contradiction eliminates the remaining singleton factor.

There is a second test on \(u\) that does not require \(q\mid u\).
If 2 has full order modulo a fixed auxiliary prime \(q\), then a
unit run that long forces its first prime \(p_0\) to be \(1\bmod q\).
Otherwise the doubling orbit of \(p_0-1\) would hit \(-1\).
Thus \(2^B\equiv u\pmod q\). This holds simultaneously for every
fixed auxiliary prime of full order. Taking
\[
 q\in\{3,5,11,13,19,29,37,53,59,61\}
\]
makes the least compatible positive odd \(u>1\) equal to
34,150,549. The exact residue check is:

```python
from math import lcm, prod

primes = (3, 5, 11, 13, 19, 29, 37, 53, 59, 61)
for q in primes:
    assert len({pow(2, j, q) for j in range(q - 1)}) == q - 1
modulus = prod(primes)
period = lcm(*(q - 1 for q in primes))
assert period == 475020
residue = 1
minimum = modulus
for _ in range(period):
    if residue > 1 and residue % 2:
        minimum = min(minimum, residue)
    residue = (2 * residue) % modulus
assert residue == 1 and minimum == 34150549
```

Here an even residue has no positive odd representative below
\(\prod q\), and the next odd representative of residue one is
also above that product. Thus for any fixed transfer
\(D<34{,}150{,}549^3\), the prime-degree perfect-power criterion
for three children needs no hypothesis on the prime factors of
\(u\): since \(k=u^t\le d\le D\) and \(t\ge3\), the requisite
base is less than this minimum.
