# A square-root lower bound for the part of a second unitary sum outside its original prime

For every odd prime p and positive integer e put N=e log p and Y=p^e+1.
Write [z]ₚ for the largest divisor of z coprime to p. Uniformly as
N tends to infinity, with natural logs,

    log [σ*(Y)]ₚ ≫ √(N log N).                                   (1)

Here σ*(Y) is the product of X+1 over exact prime powers X in Y.
No abc or other approximation theorem is needed.

For #1052 take p^e exactly dividing a unitary perfect n. Let j count
copies of p supplied by primes q dividing Y with v_q(n)=1. Then

    (e−j) log p ≫ √(N log N).                                     (2)

Thus at least this much of the incoming log weight must come from
outside the immediate simple recipients of p. Repeated recipients
and longer paths remain possible. This is a different quantity from
the one in [ReturnLayers](ReturnLayers.md), where long paths count
as returns too.

## A single divisor

For an odd prime power X dividing p^D+1 write X+1=u p^h with p∤u,
H=h log p, V=log u. Assume h>0. Since u is even, V≥log 2,
X≥(5/3)p^h and h≤D. We claim

    H² ≤ 4(D log p)V.                                             (3)

Take k nearest to D/h. As in [CrossGap](CrossGap.md), X divides
p^(D−kh)+u^k if D≥kh, and 1+p^(kh−D)u^k otherwise. Each is
positive and at most 2 exp(H/2+kV). Hence
H≤H/2+(D/h+1)V since log(6/5)≤V/2. This gives (3) by H≤D log p.

## Many divisors together

In fact consider any selection of at most one odd power X=q^f per
prime q, each dividing Y. Fix a large absolute K, and put
R=K√(N/log N). Call a selected power exceptional for this count if
H>RV. By (3) with D=e, each such power satisfies

    H < 4N/R,       V < 4N/R² = (4/K²) log N.

For q dividing e there are only O(log N) such bases, contributing
o(N) to the sum of H for fixed K. Otherwise set 2d=ord_q(p).
Then d|e with e/d odd, X≡1 modulo 2d, and X divides p^d+1
by lifting the exponent since q∤e. Put c=e/d. Applying (3)
again with D=d gives

    H < 4N/(cR),       d log p ≥ H²/(4V) > R² V/4.

Since log p≤H<4N/R, this forces d≥R³ log 2/(16N)≥N^(1/3)
for sufficiently large N. We now exploit this large modulus.

Within one c take two exceptional powers with h₁≥h₂. As both
X are 1 modulo d, we have

    u₁ p^(h₁−h₂) ≡ u₂ mod d.

The integers are unequal by distinctness of the powers. Since
u₂<N^(4/K²)<d, the first is at least d. Consequently for K≥10,

    H₁−H₂ ≥ log d−V₁ ≥ (1/4) log N.

This works for different u as well as equal u. Hence at most
1+16N/(cR log N) exceptional powers occur at c. Summing over
1≤c≤e and using ∑ 1/c²≤2 gives

    ∑_{exceptional} H ≤ o(N) + 128 N/K².                         (4)

The harmonic term is O((N/R)log(2N))=o(N). Take K=32, so that
the left side is at most N/4 eventually. In particular every
selection with ∑ H≥N/2 has ∑ V≥N/(4R). This is the collective
gain over using (3) separately.

## Deductions

At the even prime power 2^f exactly dividing Y, the p-part of
2^f+1 is at most 3. Indeed 2^f≤p+1 by parity and lifting. If
p divides 2^f+1 this forces 2^f=p−1, which divides p+1 only
for p=3. Thus for the full selection the odd powers have
∑(H+V)≥N−log(2^f), and any missing log weight at 2 contributes
to the left side of (1) up to O(1). If ∑ H≥N/2 use (4), otherwise
the left side of (1) is at least N/2−O(1).

Estimate (4) allows arbitrary selections. Replacing full powers by
their prime bases in (1) would additionally require control of the
radical of Y.

For (2), a simple recipient q of p must occur only once in Y,
by ∏(r^e(r)+1)=2n and odd q. The prime 2 can contribute at most
log 3 if simple. Use only these simple odd recipients in (4).
Their ∑(H+V) is at most N+O(1), since their product divides Y
and the product of 1+1/q over them is at most 2 by unitary
perfection. If ∑H<N/2 the claim is immediate, otherwise subtract
∑V≥N/(4R). This proves (2).

## Verification

[Lean](SelfSpacing.lean) checks the spacing implication and two
real inequalities ([axioms](SelfSpacing.log)). [Local tests](check_self_spacing.py)
check exact orders, both collision signs, exceptions from lifting
and variable-cofactor spacing ([counts](self_spacing.log)). The main
proof is written mathematics. Priority has not been checked.
